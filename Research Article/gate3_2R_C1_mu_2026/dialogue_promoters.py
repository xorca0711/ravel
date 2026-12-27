"""Mu 3B-C. Relative promoter signal, deliberately separate from raw read inference."""
import gzip
from pathlib import Path
import shutil
import sys
import tarfile
import tempfile

import numpy as np
import pandas as pd
import pybigtools

from dialogue_sources import DATA, PANEL, audit, save, tss

ASSAYS = {"307123": "ATAC", "307432": "H3K18la", "335257": "H3K4me3"}
W = 1000


def bigwig(stream, ref):
    x = np.zeros(len(ref))
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "library.bw"
        with path.open("wb") as fh:
            shutil.copyfileobj(stream, fh)
        with pybigtools.open(str(path)) as bw:
            assert set(ref.chrom).issubset(bw.chroms())
            for idx, chrom, center in ref[["chrom", "tss"]].itertuples():
                lo, hi = int(center)-W, int(center)+W
                vals = bw.values(chrom, lo, hi, exact=True, uncovered=0, fillna=0)
                x[idx] = np.sum(vals, dtype=np.float64) / (2*W)
                if idx % 500 == 0:
                    area = sum((min(e, hi)-max(s, lo))*v for s, e, v in bw.records(chrom, lo, hi))
                    assert np.isclose(x[idx], area/(2*W), rtol=1e-5, atol=1e-6)
    return x


def integral(q, left, right, values):
    """Area of non-overlapping intervals to the left of each query point."""
    sums = np.r_[0, np.cumsum((right-left)*values)]
    n = np.searchsorted(right, q, side="right")
    i = n.clip(max=len(left)-1)
    return sums[n] + np.where(n < len(left), np.maximum(0, q-left[i])*values[i], 0)


def bedgraph(stream, ref):
    x = np.zeros(len(ref))
    prev = {}
    with gzip.open(stream) as handle:
        for df in pd.read_csv(handle, sep="\t", names=["chrom", "left", "right", "value"],
                              chunksize=500000, header=None):
            for chrom, frame in df.groupby("chrom", sort=False):
                ids = ref.index[ref.chrom == chrom]
                if not len(ids):
                    continue
                l, r, v = [frame[k].to_numpy() for k in ("left", "right", "value")]
                assert l[0] >= prev.get(chrom, 0) and (l[1:] >= r[:-1]).all() and (r > l).all()
                assert (v >= 0).all() and np.isfinite(v).all()
                prev[chrom] = r[-1]
                mid = ref.loc[ids, "tss"].to_numpy()
                area = integral(mid+W, l, r, v)-integral(mid-W, l, r, v)
                x[ids] += area / (2*W)
    assert set(prev) == set(ref.chrom)
    return x


def profiles(out, ref):
    records = []
    data = ref.copy()
    for series, assay in ASSAYS.items():
        table = audit(series)
        table["assay"] = assay
        with tarfile.open(DATA / f"GSE{series}_RAW.tar") as tf:
            for row in table.itertuples():
                print("Reading", row.gsm, flush=True)
                parser = bigwig if row.file.endswith(".bw") else bedgraph
                values = parser(tf.extractfile(row.file), ref)
                assert np.isfinite(values).all() and values.min() >= 0 and values.sum() > 0
                data[row.gsm] = values
                table.loc[row.Index, "covered"] = (values > 0).sum()
                table.loc[row.Index, "sum_window_means"] = values.sum()
        records.append(table)
    libs = pd.concat(records, ignore_index=True)
    save(libs, out, "libraries")
    save(data, out, "signal")
    return data, libs


def compare(data, libs):
    df = data[["gene", "chrom", "tss"]].copy()
    df["target"] = df.gene.isin(PANEL)
    df["eligible"] = True
    df["complete"] = True
    for assay in ASSAYS.values():
        lib = libs[libs.assay == assay]
        a, b = [lib.loc[lib.group == k, "gsm"].tolist() for k in ("control", "T3")]
        z = data[a+b]
        df["eligible"] &= (z[a] > 0).any(axis=1) & (z[b] > 0).any(axis=1)
        df["complete"] &= (z > 0).all(axis=1)
        rank = z.rank(pct=True, method="average") * 100
        rel = z / z.sum() * 1e6
        df[assay+"_base"] = rank[a].mean(axis=1)
        df[assay] = rank[b].mean(axis=1)-rank[a].mean(axis=1)
        df[assay+"_scaled"] = rel[b].mean(axis=1)-rel[a].mean(axis=1)
        omit = pd.concat([rank[[k for k in b if k != j]].mean(axis=1) -
                          rank[[k for k in a if k != j]].mean(axis=1) for j in a+b], axis=1)
        df[assay+"_min"] = omit.min(axis=1)
        df[assay+"_max"] = omit.max(axis=1)
        df[assay+"_stable"] = (omit.min(axis=1) > 0) | (omit.max(axis=1) < 0)
    df["all_stable"] = df[[k+"_stable" for k in ASSAYS.values()]].all(axis=1)
    for tag in ("", "_scaled"):
        mat = df[[k+tag for k in ASSAYS.values()]]
        df["all_down"+tag] = (mat < 0).all(axis=1)
        df["all_up"+tag] = (mat > 0).all(axis=1)
        df["marks_agree"+tag] = (df["H3K18la"+tag]*df["H3K4me3"+tag] > 0)
    return df


def summarize(df, out):
    rows, matches = [], []

    def describe(subset, name, select):
        row = dict(universe=select, population=name, n=len(subset))
        for c in ["all_down", "all_up", "marks_agree", "all_down_scaled", "all_up_scaled", "marks_agree_scaled"]:
            row[c] = subset[c].mean()
        row["stable_down"] = (subset.all_stable & subset.all_down).mean()
        for k in ASSAYS.values():
            row[k+"_mean"] = subset[k].mean()
            row[k+"_median"] = subset[k].median()
            row[k+"_absolute"] = subset[k].abs().mean()
        rows.append(row)

    cols = [s+"_base" for s in ASSAYS.values()]
    for rule in ["eligible", "complete"]:
        good = df[df[rule]]
        panel, pool = good[good.target], good[~good.target]
        describe(good, "all", rule)
        describe(panel, "panel", rule)
        chosen, ctrl = [], []
        for i, target in panel.iterrows():
            delta = pool[cols].sub(target[cols].astype(float), axis=1)
            usable = (delta.abs().max(axis=1) <= 10) & (
                (pool.chrom != target.chrom) | ((pool.tss-target.tss).abs() >= 2*W))
            dist = (delta[usable]**2).sum(axis=1)**0.5
            if len(dist) < 5:
                continue
            nearest = dist.nsmallest(5)
            chosen.append(i)
            ctrl.extend(nearest.index)
            for j, d in nearest.items():
                matches.append(dict(universe=rule, target=target.gene, control=df.loc[j, "gene"],
                                    distance=d, worst_gap=delta.loc[j].abs().max()))
        describe(df.loc[chosen], "matched panel", rule)
        describe(df.loc[ctrl], "matched reference", rule)
    save(pd.DataFrame(matches, columns=["universe", "target", "control", "distance", "worst_gap"]), out, "matches")
    save(pd.DataFrame(rows), out, "summary")


def main(out):
    ref = tss("mm10")
    assert set(PANEL) <= set(ref.gene)
    data, libs = profiles(out, ref)
    df = compare(data, libs)
    save(df, out, "promoters")
    save(df[df.target], out, "panel")
    summarize(df, out)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
