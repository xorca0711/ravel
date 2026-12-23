"""Choose coverage-matched, same-repeat well pairs before importing human marker values."""
import sys
from pathlib import Path as P
import hashlib
import json
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import pdist

a=P("Research Article/gate2_N2_nabhan_2026")
out=P(sys.argv[1])
def read(p):
    return pd.read_csv(p,sep="\t",low_memory=False)
def save(d,n):
    d.to_csv(out/n,sep="\t",index=False,na_rep="NA",lineterminator="\n")

source=json.loads((a/"config/Nb3_execution_v1.json").read_text(encoding="utf8"))["inputs"]["imaging"]
assert hashlib.sha256(P(source["path"]).read_bytes()).hexdigest()==source["sha256"]
im=pd.read_csv(source["path"])
im=im[im.day=="day14"].copy()
assert im.segmentation_model.nunique()==1
im=im.rename(columns={"plate_replicate":"block","well":"position","organoids_area_prop":"area",
                      "organoids_area_mean":"size","organoids_count":"count"})
im["target_image"]=im.crispr_target.str.upper()
idx=["plate","block","position"]
assert not im.duplicated(idx).any()
cw=read("raw_data/GSE307112/Nb3_v1/crosswalk.tsv").rename(columns={"deposited_repeat_label":"block"})
w=read("RQ_Specified/A10_organoid_growth_outcome/tables/well_join.tsv").rename(columns={"library name":"library"})
assert cw.library.is_unique and w.library.is_unique
paired=read(a/"runs/R4_v1/paired_library_QC.tsv")
assert paired.library.is_unique and set(paired.library)<=set(cw.library)
d=cw.merge(im[idx+["area","size","count","target_image"]],on=idx,how="left",validate="1:1")
d=d.merge(w,on=["library","plate"],how="left",validate="1:1")
assert (d.position==d.well_key).all() and (d.target==d.crispr_target).all()
assert (d.block==d.unit.str.replace("-rep","-",regex=False)).all()
assert (d.target==d.target_image.fillna(d.target)).all()
for x,y in [("area","organoids_area_prop_day14"),("count","organoids_count_day14"),
            ("size","organoids_area_mean_day14"),("size","day14_area")]:
    assert np.allclose(d[x],d[y],equal_nan=True), (x,y)
m=read(a/"runs/R2_v1/mouse_panel_scores.tsv")
ep=m.pivot(index="library",columns="program",values="score").reset_index()
d=d.merge(paired,on=["library","plate","target"],how="left",validate="1:1")
assert d.total_reads_human.notna().sum()==len(paired)
d=d.merge(ep,on="library",how="left",validate="1:1")
assert d.loc[d.total_reads_human.notna(),"transition_figure3"].notna().all()
ctrl=["TIGIT","TDTOMATO"]
d["status"]=np.select([d.total_reads_human.isna(),d[["area","size","count"]].isna().any(axis=1),
                      d.target.isin(ctrl)],["outside_paired_QC","missing_image","control"],default="target")
save(d[["library","target","plate","block","position","status","area","size","count","total_reads_mouse",
        "total_reads_human","transition_figure3","gastric_maintext","IFN_figure3","hypoxia_figure3","AT2_figure3"]],"design.tsv")
tr=d[d.status=="target"].copy()
keys=["plate","target"]
targets=tr.groupby(keys).agg(n=("library","size"),repeats=("block","nunique"),low=("area","min"),
       high=("area","max"),transition=("transition_figure3","median")).reset_index()
targets["group"]="insufficient"
targets["cut"]=np.nan
tols=[]
for pl,v in d[d.status.eq("control") & d.target.eq("TIGIT")].groupby("plate"):
    scale={"plate":pl}
    for col in ["area","size","count"]:
        dist=np.concatenate([pdist(y[[col]]) for _,y in v.groupby("block")])
        scale[col]=np.median(dist[dist>0])
    tols.append(scale)
    mask=(targets.plate==pl)&(targets.repeats>=2)
    cut=targets.loc[mask,"transition"].median()
    targets.loc[mask,"cut"]=cut
    targets.loc[mask,"group"]=np.where(targets.loc[mask,"transition"]>cut,"upper",
                       np.where(targets.loc[mask,"transition"]<cut,"lower","tie"))
tol=pd.DataFrame(tols).set_index("plate")
save(tol.reset_index(),"calipers.tsv")
tr=tr.merge(targets,on=keys,validate="m:1")
pairs=[]
for spec in ["primary","half","three_metrics","exclude_NKX21"]:
    z=tr[tr.target!="NKX21"] if spec=="exclude_NKX21" else tr
    for (pl,block),y in z.groupby(["plate","block"]):
        l=y[y.group=="upper"].sort_values("library")
        r=y[y.group=="lower"].sort_values("library")
        if not len(l) or not len(r):
            continue
        def diff(c):
            return l[c].to_numpy()[:,None]-r[c].to_numpy()
        da=abs(diff("area"))/tol.at[pl,"area"]
        use=(l.low.to_numpy()[:,None]<=r.high.to_numpy()) & (r.low.to_numpy()<=l.high.to_numpy()[:,None])
        use &= (diff("transition_figure3")>0) & (da<=(.5 if spec=="half" else 1))
        if spec=="three_metrics":
            for metric in ["count","size"]:
                use &= abs(diff(metric))<=tol.at[pl,metric]
        # One extra unsupported edge costs more than all allowable distances combined.
        i,j=linear_sum_assignment(np.where(use,da,len(y)+1))
        for h,k in zip(i,j):
            if not use[h,k]:
                continue
            pairs.append(dict(spec=spec,plate=pl,block=block,upper=l.iloc[h].library,lower=r.iloc[k].library,
                upper_target=l.iloc[h].target,lower_target=r.iloc[k].target,area_gap=diff("area")[h,k],
                count_gap=diff("count")[h,k],size_gap=diff("size")[h,k],transition_gap=diff("transition_figure3")[h,k]))
p=pd.DataFrame(pairs,columns=["spec","plate","block","upper","lower","upper_target","lower_target",
                             "area_gap","count_gap","size_gap","transition_gap"])
for spec,v in p.groupby("spec"):
    assert pd.concat([v.upper,v.lower]).is_unique
    cnt=pd.concat([v.upper,v.lower]).value_counts()
    matched=tr.assign(support=tr.library.map(cnt).fillna(0)).groupby(keys).support.sum()
    targets[spec]=targets.set_index(keys).index.map(matched)
save(p,"pairs.tsv")
save(targets,"targets.tsv")
print(d.status.value_counts().to_dict(),p.spec.value_counts().to_dict())
