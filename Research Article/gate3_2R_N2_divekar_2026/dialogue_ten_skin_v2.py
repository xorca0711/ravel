"""Support for a granular-state proxy and cell-compartment measurements."""
import gzip
from pathlib import Path
import re
import shutil
import sys
import tarfile
from tempfile import TemporaryFile

import h5py
import numpy as np
import pandas as pd
from scipy.io import mmread
from scipy.sparse import csr_matrix
from dialogue_ad_cells import field

D = Path("raw_data/dv26")
R = Path("analysis/research/runs")
GROUPS = {
    "epidermal": "KRT5 KRT14 KRT10 KRT15 DSG1 IVL KRTDAP LOR".split(),
    "immune": "PTPRC CD3D CD3E CD79A LST1 TYROBP NKG7 FCER1G".split(),
    "stromal": "COL1A1 COL1A2 DCN LUM COL3A1 PDGFRA COL6A1 COL6A2".split(),
}
NICHE = {"epidermal": ["WTAP", "S100A9", "CCL27"],
         "immune": ["IL13", "CCL17", "CCL22"], "stromal": ["POSTN"]}
DIFF = ["KRT10", "IVL", "DSG1", "KRTDAP", "LOR"]
READOUT = ["WTAP", "FLG", "KRT1"]
GENES = DIFF + ["CNFN", "KLK7"] + READOUT


def save(rows, out, name):
    pd.DataFrame(rows).to_csv(out / (name + ".tsv"), sep="\t", index=False,
                              float_format="%.10g", na_rep="NA", lineterminator="\n")


def read(path):
    return pd.read_csv(path, sep="\t")


def extract(x, names, target):
    assert all(names.count(g) == 1 for g in target)
    assert np.isfinite(x.data).all() and (x.data >= 0).all() and np.equal(x.data, x.data.round()).all()
    x = x.astype(np.int64, copy=False)
    df = pd.DataFrame(x[:, [names.index(g) for g in target]].toarray(), columns=target)
    df["depth"] = np.asarray(x.sum(axis=1)).ravel()
    return df


def atlas(out):
    data = read(R / "dv26_adcells_v1/counts.tsv")
    selected = read(R / "dv26_granular_v1/eligibility.tsv")
    sel = selected.loc[selected.eligible, "donor"]
    assert len(sel) == 6
    for (donor, site), records in data[data.donor.isin(sel)].groupby(["donor", "site"]):
        pieces = []
        for gsm, rows in records.groupby("gsm"):
            path, = D.glob(gsm + "_*.h5ad.gz")
            with TemporaryFile(dir=out) as tmp:
                with gzip.open(path, "rb") as obj:
                    shutil.copyfileobj(obj, tmp, 2**20)
                tmp.seek(0)
                with h5py.File(tmp, "r") as f:
                    assert set(field(f, "channel")) == {path.name.split("_", 1)[1].split(".")[0]}
                    assert set(field(f, "lesional")) == {"Yes" if site == "LS" else "No"}
                    keep = np.isin(field(f, "Cell type"), ["Keratinocytes", "Cornified keratinocytes"])
                    raw = f["layers/counts"]
                    assert raw.attrs["encoding-type"] == "csr_matrix"
                    x = csr_matrix((raw["data"][:], raw["indices"][:], raw["indptr"][:]),
                                   shape=tuple(raw.attrs["shape"]))[keep]
                    frame = extract(x, f["var/_index"].asstr()[:].tolist(), GENES)
                    frame["state"] = field(f, "Cell type granular v2")[keep]
            frame = frame.loc[frame.depth > 0]
            ref = rows.loc[rows.keratinocyte]
            assert len(frame) == ref.cells.sum() and frame.depth.sum() == ref.umis.sum()
            assert all(frame[g].sum() == ref[g].sum() for g in READOUT)
            pieces.append(frame)
        print(donor, site, "verified", flush=True)
        yield donor, site, pd.concat(pieces, ignore_index=True)


def treated():
    source = read(R / "dv26_cells_v1/source.tsv")
    meta = {}
    for block in (D / "158432.soft").read_text(encoding="utf8").split("^SAMPLE = ")[1:]:
        meta[block.splitlines()[0]] = re.search("ch1 = treatment: (.+)", block)[1]
    assert len(meta) == 10
    cols = sorted(set(GENES + sum(GROUPS.values(), []) + sum(NICHE.values(), [])))
    with tarfile.open(D / "GSE158432_RAW.tar") as archive:
        for gsm, treatment in meta.items():
            def part(suffix):
                path, = [p for p in archive.getnames() if p.startswith(gsm + "_")
                         and p.endswith(suffix + ".gz")]
                return gzip.open(archive.extractfile(path), "rb")
            with part("features.tsv") as f:
                names = [l.decode().split("\t")[1] for l in f]
            with part("barcodes.tsv") as f:
                barcodes = [l.strip() for l in f]
            with part("matrix.mtx") as f:
                x = mmread(f).T.tocsr()
            assert x.shape == (len(barcodes), len(names)) and len(barcodes) == len(set(barcodes))
            df = extract(x, names, cols)
            mt = np.asarray(x[:, [i for i, g in enumerate(names) if g.startswith("MT-")]].sum(axis=1)).ravel()
            keep = (np.diff(x.indptr) >= 200) & (mt / np.maximum(df.depth, 1) <= .2)
            df = df.loc[keep].copy()
            for cutoff in (2, 3):
                called = pd.DataFrame({key: df[marks].gt(0).sum(axis=1) >= cutoff
                                       for key, marks in GROUPS.items()})
                for group in GROUPS:
                    cells = df.loc[called[group] & (called.sum(axis=1) == 1)].copy()
                    match = source.loc[(source["sample"] == gsm) & (source.cutoff == cutoff)
                                       & (source.compartment == group) & (source.gene == "WTAP")]
                    assert len(match) == 1 and match.exposure.iloc[0] == treatment
                    ref = match.iloc[0]
                    assert (len(cells), cells.depth.sum(), cells.WTAP.sum()) == (ref.n, ref.library, ref["count"])
                    yield gsm, treatment, cutoff, group, cells


def markers(df, cohort, sample, site, counts, effects):
    m = df[["CNFN", "KLK7"]].gt(0).sum(axis=1)
    late = df[DIFF].gt(0).sum(axis=1) >= 2
    groups = {"neither": df.loc[late & (m == 0)], "one": df.loc[late & (m == 1)],
              "both": df.loc[late & (m == 2)], "outside": df.loc[~late]}
    info = dict(cohort=cohort, sample=sample, site=site)
    assert sum(map(len, groups.values())) == len(df)
    for name, sub in groups.items():
        labels = {k: int((sub.state == "KC " + k[-1]).sum()) if "state" in sub else np.nan
                  for k in ("KC4", "KC5")}
        counts.append(dict(**info, group=name, cells=len(sub), **labels))
    left, right = groups["neither"], groups["both"]
    bins = [np.floor(2 * np.log2(t.depth)) for t in (left, right)]
    common = pd.concat([b.value_counts() for b in bins], axis=1).fillna(0).min(axis=1)
    for mode in ("all", "matched"):
        weights = [np.ones(len(b)) if mode == "all" else
                   (b.map(common) / b.map(b.value_counts())).to_numpy(dtype=float) for b in bins]
        ns = [int(round(w.sum())) for w in weights]
        if mode == "matched":
            assert ns[0] == ns[1] == int(common.sum())
        for gene in READOUT:
            vals = [np.log2(1 + 1e6 * np.dot(w, t[gene]) / np.dot(w, t.depth))
                    if min(ns) >= 20 else np.nan for w, t in zip(weights, (left, right))]
            effects.append(dict(**info, mode=mode, gene=gene, neither_n=ns[0], both_n=ns[1],
                                neither=vals[0], both=vals[1], difference=vals[1] - vals[0]))


def coefficient(x):
    if len(x) < 3 or (x.signal_detected > 0).sum() < 2 or x.signal.nunique() < 2 or x.wtap.nunique() < 2:
        return np.nan
    return np.corrcoef(x.signal.rank(), x.wtap.rank())[0, 1]


def association(niche):
    table = pd.DataFrame(niche)
    result = []
    for (t, k), frame in table.loc[table.exposure != "untreated"].groupby(["exposure", "cutoff"]):
        base = frame.loc[frame.gene == "WTAP", ["sample", "cells", "logCPM"]].rename(
            columns={"cells": "kc", "logCPM": "wtap"})
        for gene in ["CCL27", "IL13", "CCL17", "CCL22", "POSTN"]:
            s = frame.loc[frame.gene == gene].merge(base, on="sample", validate="1:1").rename(
                columns={"logCPM": "signal", "detected": "signal_detected"})
            s = s.loc[(s.kc >= 20) & (s.cells >= 20)]
            loo = np.array([coefficient(s.drop(i)) for i in s.index])
            valid = loo[np.isfinite(loo)]
            result.append(dict(exposure=t, cutoff=k, gene=gene, eligible=len(s),
                               with_signal=int((s.signal_detected > 0).sum()), rho=coefficient(s),
                               valid_deletions=len(valid), deletion_min=min(valid, default=np.nan),
                               deletion_max=max(valid, default=np.nan)))
    return result


def main(out):
    counts, effects, niche = [], [], []
    for donor, site, frame in atlas(out):
        markers(frame, "atlas", donor, site, counts, effects)
    for gsm, exposure, cutoff, group, frame in treated():
        if group == "epidermal" and cutoff == 2:
            markers(frame, "skin", gsm, exposure, counts, effects)
        for gene in NICHE[group]:
            total, value = frame.depth.sum(), frame[gene].sum()
            niche.append(dict(sample=gsm, exposure=exposure, cutoff=cutoff, compartment=group,
                              gene=gene, cells=len(frame), detected=int((frame[gene] > 0).sum()),
                              umis=total, count=value, logCPM=np.log2(1+1e6*value/total) if total else np.nan))
    save(counts, out, "calibration")
    save(effects, out, "contrasts")
    save(niche, out, "compartments")
    save(association(niche), out, "associations")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
