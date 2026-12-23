"""Supplement the three long-term mouse captures and audit count differences for all 25."""
import sys
import re
from pathlib import Path as P

import numpy as np
import pandas as pd
from dialogue_keys_v2 import MOU, cross, save

out = P(sys.argv[1])
old = pd.read_csv("analysis/research/runs/nb3_keys_v2/keys.tsv.gz",sep="\t")
old = old[old.species=="mouse"].copy()
m = pd.read_csv(MOU/"GSE262927_CellMetaData.csv",dtype=str,keep_default_na=False).rename(
        columns={"cb":"barcode","orig.ident":"prefix","celltype":"label","nCount_RNA":"umi","nFeature_RNA":"genes"})
m["subject"] = m.prefix.str.extract(r"(scRNA-\d+)")[0]
assert m.subject.notna().all()
added = []
for p in sorted((MOU/"GSE262927_RAW").glob("*.h5")):
    key = p.stem.split("EEM-")[-1]
    if key in set(old.subject) or key not in set(m.subject):
        continue
    df, *_ = cross(p,m[m.subject==key].copy())
    df["species"],df["gsm"] = "mouse",p.name.split("_")[0]
    added.append(df[old.columns])
full = pd.concat([old]+added,ignore_index=True)
assert not full.duplicated(["subject","barcode"]).any()
assert len(full)==len(m)
full = full.merge(m[["subject","barcode","sacrifice_day","experimental_group","lineage"]],on=["subject","barcode"],validate="1:1")
save(full[~full.subject.isin(old.subject)],out/"supplement.tsv")
stats=[]
for k,d in full.groupby("subject"):
    g = d[d.kept]
    r = dict(subject=k,gsm=d.gsm.iloc[0],day=d.sacrifice_day.iloc[0],condition=d.experimental_group.iloc[0],
             annotations=len(d),linked=len(g),AT2=(g.label=="AT2").sum(),basal=(g.label=="Krt5").sum())
    for s in ("umi","genes"):
        x = g["count_"+s].astype(float)
        y = g[s].astype(float)
        delta = x-y
        r.update({s+"_rho":x.corr(y,method="spearman"),s+"_min":delta.min(),s+"_max":delta.max(),
                  s+"_median":delta.median(),s+"_q99_frac":(delta.abs()/y.clip(lower=1)).quantile(.99),
                  s+"_exact":(delta==0).sum(),s+"_shift":x.corr(pd.Series(np.roll(y,1),index=x.index),method="spearman")})
    stats.append(r)
save(pd.DataFrame(stats),out/"checks.tsv")
