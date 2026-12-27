"""History at a common skin wound and clinical comparability after AD clearance.

Two sources and two units. No individual-level cross-study join.
"""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

RUNS = Path("analysis/research/runs")
S4 = RUNS / "naik2017_s4_recall_description_v1"
S4B = RUNS / "naik2017_s4b_baseline_reference_v1"
S6C = RUNS / "naik2017_s6c_d180_proxy_v1_retry1"
PANEL = ("Wtap", "Mettl3", "Ythdc1", "Krt1", "Flg", "S100a9", "Aim2")


def read(path):
    return pd.read_csv(path, sep="\t", low_memory=False)


def save(df, out, name):
    df.to_csv(out / (name + ".tsv"), sep="\t", index=False, na_rep="NA",
              float_format="%.10g", lineterminator="\n")


def mouse(out):
    def panel(path):
        data = read(path)
        return data.loc[data.gene_name.isin(PANEL)].copy()

    rna = panel(S4 / "gene_effects.tsv.gz")
    ref = panel(S4B / "reference_effects.tsv.gz")
    assert rna.gene_name.value_counts().to_dict() == {g: 7 if g == "Flg" else 1 for g in PANEL}
    keys = ["gene_id", "gene_name"]
    alt = [p + "_" + v + "_mor" for p in ("W6", "W12")
           for v in ("primary", "c1_h1", "c2_h2")]
    x = rna.merge(ref[keys + alt], on=keys, validate="1:1")
    assert len(rna) == len(x) == len(ref)
    x = x.sort_values("gene_id").sort_values("gene_name", key=lambda s: s.map(PANEL.index), kind="stable")
    stages, effects = [], []
    for p in ("B0", "W6", "W12"):
        c, h = (x[p + "_mean_" + s + "_mor"] for s in ("control", "exposed"))
        d = x[p + "_log2_effect_mor"]
        np.testing.assert_allclose(np.log2((1 + h) / (1 + c)), d, atol=1e-5)
        stages.append(x[keys].assign(stage=p, control=c, history=h, history_difference=d,
                                    qualified=x[p + "_qualified_cpm"], zeros=x[p + "_zero_libraries"],
                                    low=x[p + "_pair_min"], high=x[p + "_pair_max"]))
        if p == "B0":
            continue
        a = x[p + "_adjusted_mor"]
        ch = x[p + "_control_wound_baseline_mor"]
        hh = x[p + "_exposed_wound_baseline_mor"]
        for check in (hh - ch, d - x.B0_log2_effect_mor, x[p + "_primary_mor"]):
            np.testing.assert_allclose(check, a, atol=1e-5)
        np.testing.assert_allclose(x[p + "_log2_effect_total"] - x.B0_log2_effect_total,
                                   x[p + "_adjusted_total"], atol=1e-5)
        effects.append(x[keys].assign(stage=p, control_response=ch, history_response=hh,
                      interaction=a, total_count=x[p + "_adjusted_total"],
                      reference_1=x[p + "_c1_h1_mor"], reference_2=x[p + "_c2_h2_mor"],
                      low=x[p + "_adjustment_min"], high=x[p + "_adjustment_max"],
                      both_qualified=x[p + "_both_qualified"]))
    save(pd.concat(stages), out, "rna")
    save(pd.concat(effects), out, "response")

    mapping = panel(S6C / "gene_window_map.tsv.gz")
    w = read(S6C / "window_effects.tsv.gz")
    widths = sorted(w.flank.unique())
    targets = x[keys].merge(pd.DataFrame({"flank": widths}), how="cross")
    links = targets.merge(mapping, on=keys + ["flank"], how="left", validate="1:m")
    col = ["window_id", "anchor_id", "flank"]
    fields = ["delta", "range_min", "range_max", "computational_zero"]
    use = col + [d + "_" + z for d in ("D6", "D30", "D180") for z in fields]
    linked = links.merge(w[use], on=col, how="left", validate="m:1", indicator="window_match")
    assert linked.loc[linked.window_id.notna(), "window_match"].eq("both").all()
    save(linked, out, "accessibility")


def comparisons(data, group):
    # Cross-outcome pairs are comparisons, never independent biological units.
    d = data.loc[data.cubital == 1] if group == "cubital" else data
    r, n = (d.loc[d.outcome == v] for v in ("Relapsing", "Nonrelapsing"))
    pairs = r.merge(n, how="cross", suffixes=("_r", "_n"))
    if group != "all":
        pairs = pairs.loc[(pairs.therapy_r == pairs.therapy_n) & (pairs.sex_r == pairs.sex_n)]
    return pairs


def fraction(pairs, score):
    if pairs.empty:
        return np.nan
    diff = pairs[score + "_r"] - pairs[score + "_n"]
    return ((diff > 0).sum() + 0.5 * (diff == 0).sum()) / len(diff)


def clinical(out):
    data = pd.read_csv("raw_data/dv26/p9/relapse_key.tsv", sep="\t", keep_default_na=False)
    assert data.id.tolist() == [f"ExL{i}" for i in range(1, 25)]
    assert data.outcome.value_counts().to_dict() == dict(Relapsing=13, Nonrelapsing=9, Discontinued=2)
    assert data.loc[data.outcome == "Discontinued", "days"].eq("NA").all()
    assert data.loc[data.outcome == "Nonrelapsing", "days"].eq("NR").all()
    events = data.loc[data.outcome == "Relapsing", "days"].astype(int)
    assert events.between(1, 56).all()
    counts = pd.cut(events, bins=[0, 7, 14, 56]).value_counts(sort=False).tolist()
    assert counts == [5, 5, 3]
    save(pd.DataFrame({"period": ["day1_7", "day8_14", "day15_56", "no_relapse", "discontinued"],
                       "participants": counts + [9, 2]}), out, "followup")
    d = data.loc[data.outcome != "Discontinued"].copy()
    for s in ("scorad", "easi"):
        d[s] = pd.to_numeric(d[s], errors="raise")
        assert np.isfinite(d[s]).all()
    assert set(d.sex) == {"F", "M"} and set(d.therapy) == {"PT", "TCS"}
    assert set(d.cubital) == {0, 1}
    rows = []
    for k, z in d.groupby("outcome"):
        rows.append(dict(outcome=k, n=len(z), female=z.sex.eq("F").sum(),
                         topical=z.therapy.eq("TCS").sum(), cubital=z.cubital.sum(),
                         scorad_median=z.scorad.median(), easi_median=z.easi.median()))
    save(pd.DataFrame(rows), out, "clinical")
    overlap = d.groupby(["therapy", "sex", "outcome"]).size().unstack(fill_value=0).reset_index()
    save(overlap, out, "overlap")
    records = []
    for group in ("all", "therapy_sex", "cubital"):
        p = comparisons(d, group)
        if group == "all":
            assert len(p) == 13 * 9
        for score in ("easi", "scorad"):
            value = fraction(p, score)
            loo = [fraction(p.loc[(p.id_r != i) & (p.id_n != i)], score) for i in d.id]
            valid = [v for v in loo if np.isfinite(v)]
            records.append(dict(group=group, score=score, relapsers=p.id_r.nunique(),
                                nonrelapsers=p.id_n.nunique(), comparisons=len(p),
                                higher=(p[score + "_r"] > p[score + "_n"]).sum(),
                                ties=(p[score + "_r"] == p[score + "_n"]).sum(),
                                fraction=value, deletions_available=len(valid),
                                deletion_min=min(valid, default=np.nan),
                                deletion_max=max(valid, default=np.nan)))
    save(pd.DataFrame(records), out, "comparisons")


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    mouse(destination)
    clinical(destination)
