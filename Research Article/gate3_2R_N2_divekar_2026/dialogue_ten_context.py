"""Reference-window frequencies and partial identification of barrier recovery."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

RUN = Path("analysis/research/runs")
LOCAL = Path("raw_data/dv26/p9")


def read(path):
    return pd.read_csv(path, sep="\t", low_memory=False)


def save(tab, out, name):
    pd.DataFrame(tab).to_csv(out / (name + ".tsv"), sep="\t", index=False,
                             float_format="%.10g", na_rep="NA", lineterminator="\n")


def context(out):
    w = read(RUN / "naik2017_s6c_d180_proxy_v1_retry1/window_effects.tsv.gz")
    targets = read(RUN / "dv26_recall_v1/accessibility.tsv")
    targets = targets.loc[targets.gene_name == "Wtap"]
    assert set(targets.flank) == {1000, 2000} and len(targets) == 2
    cols = [f"GSM{j}__percentile" for j in range(2441005, 2441009)]
    assert w.window_id.is_unique and w[cols].notna().all().all()
    np.testing.assert_allclose(w[cols[2:]].mean(axis=1) - w[cols[:2]].mean(axis=1),
                               w.D30_delta, atol=1e-7)
    w["pooled"] = w[cols].mean(axis=1)
    assert w.pooled.between(0, 100).all()
    w["decile"] = np.minimum(np.floor(w.pooled / 10).astype(int), 9)
    rows = []
    for gene in targets.itertuples():
        block = w.loc[w.flank == gene.flank]
        assert len(block) == 21760
        candidate = block.loc[block.window_id == gene.window_id].iloc[0]
        for col in ("D6_delta", "D30_delta", "D180_delta"):
            np.testing.assert_allclose(candidate[col], getattr(gene, col), atol=1e-7)
        others = block.loc[block.window_id != gene.window_id]
        for strata, ref in [("all", others), ("decile", others.loc[others.decile == candidate.decile])]:
            greater = ref.D30_delta.abs() >= abs(candidate.D30_delta)
            same = (ref.D30_range_min > 0) | (ref.D30_range_max < 0)
            rows.append(dict(flank=gene.flank, window=gene.window_id, stratum=strata,
                             pooled_rank=candidate.pooled, bin_start=10*int(candidate.decile),
                             D6=candidate.D6_delta, D30=candidate.D30_delta, D180=candidate.D180_delta,
                             n=len(ref), as_large=int(greater.sum()), fraction=greater.mean(),
                             consistent=int(same.sum()), consistent_fraction=same.mean(),
                             reference_median_abs=ref.D30_delta.abs().median()))
    save(rows, out, "context")


def bounds(out):
    margins = read(LOCAL / "ferrucci.tsv")
    assert margins.week.tolist() == [4, 16, 32]
    rows = []
    for r in margins.itertuples():
        assert 0 <= r.normalized <= r.above_baseline <= r.n and 0 < r.easi75 <= r.n
        n, a, b = r.n, r.easi75, r.above_baseline - r.normalized
        lo, hi = max(0, a+b-n), min(a, b)
        feasible = [i for i in range(n+1) if min(i, a-i, b-i, n-a-b+i) >= 0]
        assert feasible == list(range(lo, hi+1))
        rows.append(dict(week=r.week, n=n, above_baseline=r.above_baseline,
                         normalized=r.normalized, without_documented_normalization=b,
                         easi75=a, lower=lo, upper=hi, lower_fraction=lo/a, upper_fraction=hi/a))
    save(rows, out, "bounds")
    contrasts = read(LOCAL / "tewl.tsv")
    assert len(contrasts) == 4 and contrasts.groupby("comparator").week.nunique().tolist() == [2, 2]
    assert set(contrasts.week) == {0, 16} and set(contrasts.comparator) == {"healthy", "nonlesional"}
    assert ((contrasts.lower < contrasts.difference) & (contrasts.difference < contrasts.upper)).all()
    contrasts["units"] = "g/m2/h"
    contrasts["source"] = "PMC13695803 Fig 2B and Results"
    save(contrasts, out, "tewl")


if __name__ == "__main__":
    context(Path(sys.argv[1]))
    bounds(Path(sys.argv[1]))
