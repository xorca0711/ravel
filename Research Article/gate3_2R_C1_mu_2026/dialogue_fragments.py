"""File-level composition sensitivity. Each fragment row contributes one midpoint."""
from collections import Counter
import gzip
from pathlib import Path
import sys
import tarfile

import numpy as np
import pandas as pd

from dialogue_sources import DATA, PANEL, audit, save, tss

MODULES = {
    "primitive": "Hlf Mecom Procr Meis1 Mpl Fgd5 Hoxa9 Gata2 Hoxb5 Prdm16 Kit",
    "myeloid": "Lyz2 Mpo Elane Csf1r Csf3r Cebpa Fcgr3 Itgam Ms4a3 S100a8 Ltf",
    "lymphoid": "Ebf1 Pax5 Il7r Rag1 Rag2 Dntt Cd79a Cd79b Igll1 Cd19 Blnk",
    "erythroid": "Klf1 Gypa Epor Slc4a1 Gfi1b Fech Tfrc Add2 Ermap Rhd Car1",
}
LABELS = list(MODULES) + ["unassigned"]
DEPTH = [1000, 2000, 4000, 8000, 16000, 32000, 64000, np.inf]


def sites():
    tags = {g: k for k, genes in MODULES.items() for g in genes.split()}
    assert len(tags) == 44 and not set(tags).intersection(PANEL)
    tags.update({k: "panel" for k in PANEL})
    ref = tss("mm39")
    ref = ref[ref.gene.isin(tags)].copy()
    assert len(ref) == len(tags)
    ref["module"] = ref.gene.map(tags)
    ref["point"] = ref.chrom.str[3:].astype("int64") * 10**9 + ref.tss
    return ref.sort_values(["point", "gene"]).reset_index(drop=True)


def count(stream, ref, group):
    depth = Counter()
    hits = []
    pos = ref.point.to_numpy()
    n = 0
    with gzip.open(stream) as reader:
        for chunk in pd.read_csv(reader, comment="#", sep="\t", header=None, chunksize=600000,
                                 usecols=[0, 1, 2, 3], dtype={0: str, 1: np.int64, 2: np.int64, 3: str}):
            n += len(chunk)
            chunk = chunk[chunk[0].isin([str(i) for i in range(1, 20)])]
            if chunk.empty:
                continue
            depth.update(chunk[3].value_counts().to_dict())
            mid = (chunk[0].astype("int64") * 10**9 + (chunk[1]+chunk[2])//2).to_numpy()
            idx = np.searchsorted(pos, mid).clip(1, len(pos)-1)
            idx -= (mid - pos[idx-1] <= pos[idx] - mid).astype(int)
            keep = abs(mid - pos[idx]) < 2000
            if keep.any():
                hits.append(pd.DataFrame(dict(barcode=chunk.loc[keep, 3].to_numpy(), site=idx[keep])))
    d = pd.Series(depth, name="depth")
    cells = d[d >= DEPTH[0]].sort_index().to_frame()
    h = pd.concat(hits, ignore_index=True)
    h = h[h.barcode.isin(cells.index)].copy()
    h["module"] = ref.module.to_numpy()[h.site]
    counts = h.groupby(["barcode", "module"]).size().unstack(fill_value=0)
    genes = h.drop_duplicates(["barcode", "site"]).groupby(["barcode", "module"]).size().unstack(fill_value=0)
    for k in list(MODULES) + ["panel"]:
        cells[k] = counts[k].reindex(cells.index, fill_value=0)
        cells[k + "_genes"] = genes[k].reindex(cells.index, fill_value=0)
    cells["file"] = group
    cells["bin"] = pd.cut(cells.depth, DEPTH, right=False, labels=False)
    cells["rate"] = 10000 * cells.panel / cells.depth
    qc = dict(file=group, rows=n, autosomal=d.sum(), observed_barcodes=len(d), retained=len(cells),
              median_depth=cells.depth.median(), panel_positive=(cells.panel > 0).mean())
    return cells.rename_axis("barcode").reset_index(), qc


def label(cells, suffix):
    scores = cells[[k+suffix for k in MODULES]].to_numpy()
    mx = scores.max(axis=1)
    good = (mx >= 2) & ((scores == mx[:, None]).sum(1) == 1)
    return np.where(good, np.array(list(MODULES))[scores.argmax(axis=1)], "unassigned")


def standardize(cells, method, depth):
    strata = ["state", "bin"] if depth else ["state"]
    by = cells.groupby(strata + ["file"], observed=True).agg(n=("rate", "size"), rate=("rate", "mean"),
                                                               mean_depth=("depth", "mean")).reset_index()
    by["share"] = by.n / by.groupby("file").n.transform("sum")
    common = by.groupby(strata).file.transform("size") == 2
    by["weight"] = by.groupby(strata).share.transform("mean").where(common, 0)
    denom = by.loc[by.file == "control", "weight"].sum()
    by["weight"] /= denom if denom else np.nan
    by["annotation"] = method
    by["balance"] = "state + depth" if depth else "state"
    rows = []
    for f in ["control", "T3"]:
        b = by[by.file == f]
        rows.append(dict(annotation=method, balance=by.balance.iloc[0], file=f,
                         observed=(b.share*b.rate).sum(), retained_share=b.loc[b.weight > 0, "share"].sum(),
                         standardized=(b.rate*b.weight).sum(min_count=1)))
    return by, rows


def main(out):
    lib = audit("307908")
    ref = sites()
    save(ref, out, "sites")
    save(lib, out, "libraries")
    data, qc = [], []
    with tarfile.open(DATA / "GSE307908_RAW.tar") as tf:
        for r in lib.itertuples():
            print("Reading", r.gsm, flush=True)
            df, q = count(tf.extractfile(r.file), ref, r.group)
            data.append(df)
            qc.append(q)
    cells = pd.concat(data, ignore_index=True)
    cells["markers"] = label(cells, "_genes")
    cells["fragments"] = label(cells, "")
    checks, strata = [], []
    for method, lower in [("markers", 1000), ("fragments", 1000), ("markers", 4000)]:
        sub = cells.loc[cells.depth >= lower].copy()
        sub["state"] = sub[method]
        for depth in (False, True):
            frame, rows = standardize(sub, method + str(lower), depth)
            checks.extend(rows)
            strata.append(frame)
    df = pd.DataFrame(checks)
    for col in ("observed", "standardized"):
        df[col + "_T3_minus_control"] = df.groupby(["annotation", "balance"])[col].transform(
            lambda x: x.iloc[1]-x.iloc[0])
    save(pd.DataFrame(qc), out, "quality")
    save(df, out, "standardized")
    save(pd.concat(strata, ignore_index=True), out, "composition")
    save(cells, out, "barcodes")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
