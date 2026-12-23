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

import h5py
from scipy.sparse import csc_matrix
cells=pd.read_csv(sys.stdin)
loc=read(runs/"nb3_chromatin_v1/locus.tsv")
with h5py.File(base/"GSE247130_Aggregate7-wk_filtered_feature_bc_matrix.h5","r") as f:
    z=f["matrix"]
    assert z["features/genome"][0]==b"mm10"
    feat=z["features/name"].asstr()[:]
    name=z["features/feature_type"].asstr()[:]
    bc=pd.Index(z["barcodes"].asstr()[:])
    j=bc.get_indexer(cells.barcode)
    assert min(j)>=0 and bc.is_unique
    use=z["indptr"][:]
    # Sum only selected genes or peaks, and compute per-modality depths in blocks.
    ge=name=="Gene Expression"
    at=name=="Peaks"
    assert np.all(ge|at)
    g=["Slc34a2","Nkx2-1","Cebpa","Sftpc","Sftpd","Abca3","Napsa","Krt8","Cldn4","Clu","Epcam","Cdh1","Cldn18","Lamp3","Ager","Ptprc","Pecam1","Col1a1"]
    loci={k:np.flatnonzero((feat==k)&ge) for k in g}
    assert all(len(ix)==1 for ix in loci.values())
    hits={k:[] for k in loc.site}
    for i in np.flatnonzero(at):
        m=re.fullmatch(r"chr5:(\d+)-(\d+)",feat[i])
        if not m:continue
        lo,hi=map(int,m.groups())
        for k,st,en in zip(loc.site,loc.start,loc.end):
            if st<hi and en>lo:
                hits[k].append(i)
    mapping=loci|hits
    mats=[]
    for h in range(0,len(bc),800):
        end=min(len(bc),h+800)
        sli=slice(use[h],use[end])
        sub=csc_matrix((z["data"][sli].astype(np.int32),z["indices"][sli],use[h:end+1]-use[h]),shape=(len(feat),end-h))
        ge_sum=np.asarray(sub.T@ge.astype(np.int32)).ravel()
        atac_sum=np.asarray(sub.T@at.astype(np.int32)).ravel()
        group={"GE":ge_sum,"ATAC":atac_sum}
        ix=np.concatenate([np.array(v,dtype=int) for v in mapping.values() if len(v)])
        slim=sub[np.unique(ix)].toarray()
        u=np.unique(ix)
        for key,ids in mapping.items():
            if len(ids):group[key]=slim[np.searchsorted(u,ids)].sum(axis=0)
        mats.append(pd.DataFrame(group))
d=pd.concat(mats,ignore_index=True).iloc[j].reset_index(drop=True)
assert (d.GE>0).all() and (d.ATAC>0).all()
d["condition"]=cells.condition
d["ep"]=d[["Epcam","Cdh1","Cldn18","Lamp3"]].gt(0).sum(axis=1)>=2
rows=[]
for label,t in [("retained",d),("epithelial",d[d.ep])]:
    for gen,y in t.groupby("condition"):
        for k,idx in mapping.items():
            dep="GE" if k in loci else "ATAC"
            rows.append(dict(selection=label,condition=gen,n=len(y),modality=dep,feature=k,peaks=len(idx),
                mean_depth=y[dep].mean(),fraction=y[k].gt(0).mean() if len(idx) else np.nan,
                mean=np.log1p(y[k]/y[dep]*1e4).mean() if len(idx) else np.nan,
                counts_per_10k=y[k].sum()/y[dep].sum()*1e4 if len(idx) else np.nan))
save(pd.DataFrame(rows),"joint")
save(pd.DataFrame([dict(site=k,peak=feat[i]) for k,v in hits.items() for i in v]),"peak_map")
print("Barcodes in author metadata and source matrix",len(cells),"of",len(bc),"peaks",sum(len(v) for v in hits.values()))
