from pathlib import Path as P
import sys,gzip,json,re,hashlib
import numpy as np
import pandas as pd
base=P("raw_data/Nb3_57")
out=P(sys.argv[1])
a=P("Research Article/gate2_N2_nabhan_2026")
runs=P("analysis/research/runs")
def read(p):
    return pd.read_csv(p,sep="\t",low_memory=False)
def save(d,name):
    d.to_csv(out/(name+".tsv"),sep="\t",index=False,lineterminator="\n",na_rep="NA")
def registry(s):
    meta=gzip.open(base/(s+".soft.gz"),"rt",encoding="utf8").read()
    sizes={t[1]:int(t[3]) for x in (base/(s+"files.txt")).read_text().splitlines()
           if len(t:=x.split("\t"))>=4 and t[0]=="File"}
    return meta,sizes
def verify(p,meta,sizes):
    assert p.name in meta and p.stat().st_size==sizes[p.name],p

from statistics import median
from scipy.stats import spearmanr
z=runs/"nb3_autophagy_v1"
c=runs/"nb3_chromatin_v1"
t=runs/"nb3_timecourse_v2"
r=runs/"nb3_recovery_v1"
g=read(z/"linked.tsv")
a1=read(z/"summary.tsv")
site=read(c/"sites.tsv").query("kind=='matched'")
assert site.gene.is_unique and len(site)==349
# Apply frozen, external ATAC grouping to all 11 targets. Comparison exploratory.
q=g.merge(site[["gene","loss","change","repeat_chip"]],on="gene",validate="many_to_one")
checks=[]
def verify_gap(name,vals,tol=1e-7):
    vals=np.array(vals)
    worst=np.max(abs(vals))
    assert np.isfinite(worst) and worst<tol,(name,worst)
    checks.append(dict(test=name,n=len(vals),max_error=worst))
est=[]
for (target,ref),grp in q.groupby(["target","reference"]):
    assert grp.gene.is_unique and len(grp)==349
    left=grp[grp.loss].difference.to_numpy()
    right=grp[~grp.loss].difference.to_numpy()
    dose=median(left)-median(right)
    # Sensitivity to any individual gene within each set. Sites are not replicate organisms.
    drop=[median(np.delete(left,i))-median(right) for i in range(len(left))]
    drop.extend(median(left)-median(np.delete(right,i)) for i in range(len(right)))
    est.append(dict(target=target,reference=ref,n=len(left),low=median(left),rest=median(right),
        delta=dose,omit_min=min(drop),omit_max=max(drop),rho=grp.change.corr(grp.difference,method="spearman")))
qq=pd.DataFrame(est)
save(qq,"all_targets")
first=read(c/"specificity.tsv").query("subset=='all'").merge(qq,on=["target","reference"],validate="one_to_one")
verify_gap("Five previous contrasts by ATAC subset",first.delta-first.selectivity)
markers=read(z/"markers.tsv")
gas=markers[markers.gene.isin(["Hnf4a","Onecut2","Vsig1","Tff1"])].groupby(["target","reference"]).logFC.agg(["size","median"]).reset_index()
assert gas["size"].eq(4).all()
cmp=gas.merge(a1,on=["target","reference"],validate="one_to_one")
verify_gap("Four gastric gene medians",cmp["median"]-cmp.gastric)
xy=site[[k for k in site if k.startswith("signal_")]].to_numpy()
low=(np.max(xy[:,2:],axis=1)<np.min(xy[:,:2],axis=1)) & (site.calls_4785410>0)&(site.calls_4785411>0)
assert np.array_equal(low,site.loss)
supported=xy.sum(1)>0
direction=(xy[supported,2:].sum(1)-xy[supported,:2].sum(1))/xy[supported].sum(1)
verify_gap("Available ATAC directions",direction-site.loc[supported,"change"].values,1e-6)
x=read(t/"samples.tsv")
m=read(t/"summary.tsv")
assert not x.duplicated(["spec","tag"]).any()
signal=["AT2","transition","wound","resident"]
diff=[]
for row in m[m.metric.isin(signal)].itertuples():
    v=x[(x.spec==row.spec)&(x.arm==row.arm)&(x.day==row.day)][row.metric].dropna()
    assert len(v)==row.n
    if len(v):
        diff.append(median(v)-row.median)
verify_gap("Sample medians",diff)
# No repeated units across times. Omit-one ranges are sensitivity, not intervals.
rec=[]
for (spec,arm),v in x.groupby(["spec","arm"]):
    if arm not in ["BLM1.25mg","LPS"]:continue
    for stop in ([42,63] if arm=="BLM1.25mg" else [42]):
        for name in signal+[k+"_fraction" for k in signal]+["resident3"]:
            early=v[v.day==14][name].dropna().to_numpy()
            late=v[v.day==stop][name].dropna().to_numpy()
            d=dict(spec=spec,arm=arm,from_day=14,to_day=stop,metric=name,n1=len(early),n2=len(late))
            if min(len(early),len(late))>=2:
                omit=[median(late)-median(np.delete(early,i)) for i in range(len(early))]
                omit.extend(median(np.delete(late,i))-median(early) for i in range(len(late)))
                d.update(delta=median(late)-median(early),omit_min=min(omit),omit_max=max(omit))
            rec.append(d)
save(pd.DataFrame(rec),"recovery")
# Check hexagon neighborhoods independently using integer offsets and recompute ranks.
spots=read(r/"spots.tsv")
est=read(r/"estimates.tsv")
errors=[];edge=[]
for key,s in spots.groupby("section"):
    present=set(zip(s.row,s.col))
    deg=[sum((i+di,j+dj) in present for di,dj in ((-1,-1),(-1,1),(0,-2),(0,2),(1,-1),(1,1))) for i,j in present]
    edge.append(sum(deg)-s.neighbors.sum())
    v=s[s.eligible]
    for label in signal:
        row=est[(est.section==key)&(est.source=="Cthrc1")&(est.program==label)&(est.model=="raw")&(est.ring==1)]
        assert len(row)==1
        errors.append(spearmanr(v.exposure,v[label]).statistic-row.rho.iloc[0])
verify_gap("First ring directed edge totals",edge)
verify_gap("Unadjusted Visium ranks",errors)
save(pd.DataFrame(checks),"readback")
