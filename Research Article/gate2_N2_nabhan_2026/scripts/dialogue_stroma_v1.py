"""Estimate technical fibroblast marker differences only in the frozen matched wells."""
import sys
from pathlib import Path as P
import hashlib
import json
import numpy as np
import pandas as pd

out=P(sys.argv[1])
a=P("Research Article/gate2_N2_nabhan_2026")
runs=P("analysis/research/runs")
raw=P("raw_data/GSE307112/Nb3_v1")
r2=a/"runs/R2_v1"
r=runs/"nb3_matching_v1"
def rd(f):
    return pd.read_csv(f,sep="\t",low_memory=False)
def save(d,n):
    d.to_csv(out/n,sep="\t",index=False,lineterminator="\n",na_rep="NA")

d=rd(r/"design.tsv").set_index("library")
p=rd(r/"pairs.tsv")
t=rd(r/"targets.tsv")
assert len(p) and d.index.is_unique
d=d[d.status.isin(["target","control"])].copy()
norm=rd(r2/"human_normalization.tsv").set_index("library").loc[d.index]
assert (norm.target==d.target).all() and (norm.plate==d.plate).all()
assert np.array_equal(norm.total_reads,d.total_reads_human)
markers=["CTHRC1","PLIN2","ACTA2","TAGLN"]
genes=rd(raw/"human_genes.tsv")
libs=pd.Index(rd(raw/"human_libraries.tsv").library)
assert libs.is_unique
info=json.loads((r2/"extraction_record.json").read_text())["species"]["human"]
with (raw/"human_counts.bin").open("rb") as f:
    assert hashlib.file_digest(f,"sha256").hexdigest()==info["matrix_sha256"]
ct=np.memmap(raw/"human_counts.bin",mode="r",dtype="<i4",shape=(len(genes),len(libs)))
idx=libs.get_indexer(d.index)
assert idx.min()>=0
assert np.array_equal(ct.sum(axis=0)[idx],norm.total_reads)
cpm=rd(raw/"human_selected_symbol_cpm.tsv").set_index("gene")[d.index]
for g in markers:
    rows=np.where(genes.symbol==g)[0]
    assert len(rows)>0
    n=ct[rows].sum(axis=0)[idx]
    new=n*1e6/norm.effective_library_size
    assert np.allclose(cpm.loc[g].to_numpy(),new,rtol=1e-9)
    d[g]=np.log2(new+.5)
    d[g+"_raw"]=n
    d[g+"_unscaled"]=np.log2(n*1e6/norm.total_reads+.5)
hp=rd(r2/"human_panel_scores.tsv").pivot(index="library",columns="program",values="score").loc[d.index]
assert np.allclose(d.PLIN2,hp.PLIN2_sentinel)
assert np.allclose(np.log2(cpm.loc[["COL1A1","CTHRC1","ACTA2","TAGLN"]]+.5).mean(),hp.wound_figure4)
d["mouse_log"]=np.log2(d.total_reads_mouse)
d["human_log"]=np.log2(d.total_reads_human)
Z=d[["mouse_log","human_log"]]
X=Z-Z.groupby(d.block).transform("mean")
ctl=d.status.eq("control")
assert np.linalg.matrix_rank(X[ctl])==2
for g in markers:
    # Estimate within-block nuisance slopes on controls alone.
    x0=Z[ctl]-Z[ctl].groupby(d.loc[ctl,"block"]).transform("mean")
    y0=d.loc[ctl,g]-d[ctl].groupby("block")[g].transform("mean")
    beta=np.linalg.lstsq(x0,y0,rcond=None)[0]
    d[g+"_depth"]=d[g]-X.to_numpy()@beta
    for ref,types in {"TIGIT":["TIGIT"],"tdTomato":["TDTOMATO"],"joint":["TIGIT","TDTOMATO"]}.items():
        anchor=d[d.target.isin(types)].groupby("block")[g].median()
        d[g+"_"+ref]=d[g]-d.block.map(anchor)
save(d.reset_index(),"wells.tsv")
fields=["area","size","count","transition_figure3","gastric_maintext","AT2_figure3","hypoxia_figure3",
        "IFN_figure3","human_log","mouse_log"]+[g+s for g in markers for s in ["","_depth","_unscaled","_TIGIT","_tdTomato","_joint"]]
u=d.loc[p.upper].reset_index(drop=True)
l=d.loc[p.lower].reset_index(drop=True)
assert (u.block==l.block).all() and (u.block==p.block).all() and (u.target==p.upper_target).all() and (l.target==p.lower_target).all()
assert np.allclose(u.area-l.area,p.area_gap) and (u.transition_figure3>l.transition_figure3).all()
gaps=pd.concat([p,u[fields]-l[fields]],axis=1)
for g in markers:
    for ref in ["TIGIT","tdTomato","joint"]:
        v=gaps[g+"_"+ref].dropna()
        assert np.allclose(v,gaps.loc[v.index,g])
save(gaps,"differences.tsv")
core=fields[:10]+markers+[g+s for g in markers for s in ["_depth","_unscaled"]]
def summarize(sub,side):
    return sub.groupby(["plate",side+"_target"])[core].median()

arm=[]; plates=[]
for (spec,pl),sub in gaps.groupby(["spec","plate"]):
    for side in ["upper","lower"]:
        tt=summarize(sub,side)
        arm.append(tt.assign(spec=spec,side=side,n_pairs=sub.groupby(["plate",side+"_target"]).size())
                   .reset_index().rename(columns={side+"_target":"target"}))
        plates.append(dict(spec=spec,plate=pl,side=side,targets=len(tt),pairs=len(sub),**tt.median().to_dict()))
td=pd.concat(arm,ignore_index=True)
plate=pd.DataFrame(plates)
save(td,"target_gaps.tsv")
save(plate,"plates.tsv")
overview=plate.groupby(["spec","side"])[core].median().reset_index()
save(overview,"summaries.tsv")
z=gaps[gaps.spec.eq("primary")]
deletions=[]
for target in sorted(set(z.upper_target)|set(z.lower_target)):
    w=z[(z.upper_target!=target)&(z.lower_target!=target)]
    vals=w.groupby(["plate","upper_target"])[markers].median().groupby(level=0).median()
    deletions.append(dict(removed=target,retained=len(w),**vals.median().to_dict()))
save(pd.DataFrame(deletions),"drop_target.tsv")
ctx=[]
for side in ["upper","lower"]:
    one=d.loc[z[side]].reset_index()
    for g in markers:
        for ref in ["TIGIT","tdTomato","joint"]:
            col=g+"_"+ref
            vals=one.groupby(["plate","target"])[col].median().groupby(level=0).median()
            ctx.append(dict(side=side,gene=g,reference=ref,n=one[col].count(),estimate=vals.median()))
save(pd.DataFrame(ctx),"references.tsv")
print(len(z),len(deletions),len(plate),flush=True)
