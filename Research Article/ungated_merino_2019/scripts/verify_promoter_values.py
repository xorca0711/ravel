"""Independently verify Merino target values against the submitted matrix."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

raw = Path("raw_data/merino_2019")
run = Path("analysis/research/runs/merino19_promoter_v1")
pairs = pd.read_csv(run / "paired_beta.tsv", sep="\t", dtype={"donor":str})
sites = pd.read_csv(run / "sites.tsv", sep="\t")
promoters = pd.read_csv(run / "promoters.tsv", sep="\t")
mapping = pd.read_csv(run / "sample_map.tsv", sep="\t", dtype={"donor":str})
assert len(mapping.query("disposition == 'included'")) == 14
assert len(mapping.query("disposition == 'ambiguous_donor_1089'")) == 3
selected = set(pairs.probe)
source = pd.concat([chunk.loc[chunk.ID_REF.isin(selected)]
                    for chunk in pd.read_csv(raw/"GSE131973_normalized.txt.gz", sep="\t", chunksize=50000)]).set_index("ID_REF")
synthetic = []
for row in pairs.itertuples():
    data = source.loc[row.probe] if row.probe in source.index else pd.Series(dtype=float)
    subset = mapping.loc[mapping.donor.eq(row.donor)]
    columns = [subset.loc[subset.geo_arm.eq(arm), "column_label"].item() + ".AVG_Beta"
               for arm in ["isotype", "anti-NKG2C"]]
    a,b = pd.to_numeric(data.reindex(columns).replace(r"^\s*$", np.nan, regex=True), errors="raise").to_numpy(dtype=float)
    np.testing.assert_allclose([row.isotype_beta, row.anti_NKG2C_beta, row.delta_pp], [a,b,100*(b-a)],
                               atol=1e-10, rtol=0, equal_nan=True)
    synthetic.append(100*(b-a))
pairs["check"] = synthetic
for row in promoters.itertuples():
    grouped = pairs.loc[pairs.gene.eq(row.gene)].groupby("probe").check
    group_stats = grouped.agg(["count","median"])
    centers = group_stats.loc[group_stats["count"].eq(7),"median"].to_numpy()
    assert (len(group_stats),len(centers)) == (row.annotated_sites,row.complete_sites)
    np.testing.assert_allclose([np.median(centers),min(centers),max(centers)],
                               [row.median_site_median_pp,row.min_site_median_pp,row.max_site_median_pp])
    assert int(np.count_nonzero(centers < 0)) == row.negative_site_medians
    assert int(np.count_nonzero(centers > 0)) == row.positive_site_medians
    assert sum(g.notna().all() and (g>0).any() and (g<0).any() for _,g in grouped) == row.mixed_donor_sites
assert len(pairs) == 7 * len(sites)
print(f"Independent matrix read verified {len(pairs)} donor-by-site entries and three promoter summaries.")
print(sites.loc[sites.status.ne("complete")].to_string(index=False))

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, required=True)
output = parser.parse_args().output
(output / "verification.txt").write_text(
    f"Verified {len(pairs)} donor-by-site entries and all three promoter summaries.\n"
)
