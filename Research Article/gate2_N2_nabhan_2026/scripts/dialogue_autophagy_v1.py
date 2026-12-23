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

import subprocess
subprocess.run(["Rscript","--vanilla",str(a/"scripts/dialogue_q1_fit_v1.R"),str(out)],check=True)
s=read(out/"summary.tsv")
previous=read(runs/"nb3_binding_v1/effects.tsv").query("window==1000 and group=='b'")
old=previous.groupby(["target","reference"]).difference.median().sort_index()
replayed=s.set_index(["target","reference"]).loc[old.index,"paired"]
assert np.max(np.abs(replayed-old))<1e-6
w=read(out/"wells.tsv")
match=w[w.plate=="plate1"].pivot(index="block",columns="target",values="gastric")
z=match.rsub(match.BECN1,axis=0).drop(columns="BECN1")
save(z.reset_index(),"paired_repeats")
details=[]
for ref,y in s.groupby("reference"):
    for name,mask in [("all",y.target.notna()),("plate1",y.plate.eq("plate1")&y.target.ne("NKX21")),
                       ("plate1_no_Becn1",y.plate.eq("plate1")&~y.target.isin(["NKX21","BECN1"]))]:
        sub=y[mask]
        for val in ["ER","oxidative","paired","identity","AT2","transition"]:
            details.append(dict(reference=ref,subset=name,variable=val,n=len(sub),
                                rho=sub.gastric.corr(sub[val],method="spearman")))
save(pd.DataFrame(details),"correlations")
print("Prior matched group max deviation",np.max(np.abs(replayed-old)))
