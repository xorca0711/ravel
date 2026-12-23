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

from zipfile import ZipFile
from scipy.io import mmread
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.stats import rankdata
from contextlib import nullcontext
meta,sizes=registry("234198")
panels=dict(AT2="Sftpc Sftpd Slc34a2 Abca3 Nkx2-1",transition="Krt8 Cldn4 Clu Sprr1a",
    wound="Cthrc1 Postn Col1a1 Acta2",resident="Plin2 Tcf21 Pdgfra Wnt2",
    ep="Epcam Cdh1 Cldn18 Napsa Lamp3 Ager",stroma="Dcn Lum Col1a2",damage="Spp1 Lgals3 Fn1")
panels={k:v.split() for k,v in panels.items()}
genes=sorted(set(sum(panels.values(),[])))
def partial(x,y,Z):
    ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(Z).all(axis=1)
    if ok.sum()<20:
        return np.nan
    vals=rankdata(np.column_stack([x[ok],y[ok]]),axis=0)
    mat=np.column_stack([np.ones(ok.sum()),rankdata(Z[ok],axis=0)])
    r=vals-mat@np.linalg.lstsq(mat,vals,rcond=None)[0]
    if np.ptp(r,axis=0).min()<1e-6:
        return np.nan
    return np.corrcoef(r.T)[0,1]
inventory=[];regions=[];summary=[];availability=[]
for fn in sorted(base.glob("GSM7454*.zip")):
    verify(fn,meta,sizes)
    gsm,sample=fn.stem.split("_",1)
    with ZipFile(fn) as z:
        def tab(end):
            key=next(q for q in z.namelist() if q.endswith(end))
            return pd.read_csv(z.open(key),sep="\t" if end.endswith("gz") else ",",header=None,compression="gzip" if end.endswith("gz") else None)
        g=tab("features.tsv.gz")
        bc=tab("barcodes.tsv.gz")[0]
        coords=tab("tissue_positions_list.csv")
        coords.columns=["bc","tissue","row","col","ypix","xpix"]
        pos=coords.set_index("bc").loc[bc].reset_index()
        assert bc.is_unique and pos.bc.is_unique and (pos.tissue==1).all()
        key=next(q for q in z.namelist() if q.endswith("matrix.mtx.gz"))
        with gzip.GzipFile(fileobj=z.open(key)) as handle:
            with nullcontext():
                mat=mmread(handle).tocsc()
    assert mat.shape==(len(g),len(bc)) and mat.data.min()>=0
    dep=np.asarray(mat.sum(axis=0)).ravel()
    det=np.asarray((mat>0).sum(axis=0)).ravel()
    keep=not sample.endswith("bis")
    detail=dict(gsm=gsm,section=sample,age="young" if sample.startswith("Young") else "old",
                day=int(re.search("D([0-9]+)",sample).group(1)))
    inventory.append(dict(**detail,retained=keep,n=len(bc),median_counts=np.median(dep),median_genes=np.median(det)))
    if not keep:
        continue
    rows={gene:np.flatnonzero(g[1].eq(gene)) for gene in genes}
    availability.extend(dict(section=sample,gene=gene,features=len(v)) for gene,v in rows.items())
    symbols=[v for v in genes if len(rows[v])]
    cnt=pd.DataFrame({k:np.asarray(mat[rows[k]].sum(axis=0)).ravel() for k in symbols})
    norm=np.log1p(cnt.div(np.maximum(dep,1),axis=0)*1e4)
    score=pd.DataFrame({k:norm[[v for v in val if v in symbols]].mean(axis=1) for k,val in panels.items()})
    assert "Cthrc1" in norm and not score.isna().any().any()
    target=(cnt[panels["ep"]].gt(0).sum(axis=1)>=2).to_numpy()&(dep>=500)
    coords=np.c_[pos.col.to_numpy()/2,pos.row.to_numpy()*np.sqrt(3)/2]
    assert len(np.unique(coords,axis=0))==len(coords)
    t=cKDTree(coords)
    for radius in [1,2]:
        pairs=t.query_pairs(radius+1e-5,output_type="ndarray")
        if radius==2:
            pairs=pairs[np.linalg.norm(coords[pairs[:,0]]-coords[pairs[:,1]],axis=1)>1.01]
        row,col=np.concatenate([pairs,pairs[:,::-1]]).T
        W=csr_matrix((np.ones(len(row)),(row,col)),shape=(len(dep),len(dep)))
        degree=np.asarray(W.sum(axis=1)).ravel()
        assert degree.max()<=radius*6 and np.all(W.diagonal()==0)
        nb=lambda vec: (W@np.asarray(vec))/np.maximum(degree,1)
        use=target&(degree>=3*radius)
        exposure=nb(norm.Cthrc1)
        if radius==1:
            regions.append(pd.concat([pos.assign(section=sample,counts=dep,eligible=use,neighbors=degree,
                exposure=exposure,near_stroma=nb(score.stroma),near_damage=nb(score.damage)),score],axis=1))
        adj=np.c_[np.log1p(dep),score.ep,nb(score.stroma),nb(score.damage),score.damage,degree]
        for label,zz in [("Cthrc1",exposure),("Postn",nb(norm.Postn))]:
            for k in ["AT2","transition","resident","wound"]:
                y=score[k].values
                for adjustment,indices in [("raw",[]),("tissue",[0,1,2,5]),("injury",[0,1,2,3,4,5])]:
                    Z=adj[:,indices] if indices else np.ones((len(dep),1))
                    r=partial(zz[use],y[use],Z[use])
                    summary.append(dict(**detail,ring=radius,source=label,program=k,model=adjustment,
                        n=use.sum(),exposed=(zz[use]>0).sum(),rho=r,
                        mean_score=y[use].mean() if use.any() else np.nan))
    print(sample,len(pos),int(target.sum()),flush=True)
assert len(inventory)==8 and len(regions)==6
save(pd.DataFrame(inventory),"sections")
save(pd.concat(regions,ignore_index=True),"spots")
save(pd.DataFrame(summary),"estimates")
save(pd.DataFrame(availability),"features")
