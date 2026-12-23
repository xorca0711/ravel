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

from concurrent.futures import ThreadPoolExecutor
from scipy.stats import spearmanr
panels=dict(AT2="Sftpc Sftpd Slc34a2 Abca3 Nkx2-1",transition="Krt8 Cldn4 Clu Sprr1a",
            wound="Cthrc1 Postn Col1a1 Acta2",resident="Plin2 Tcf21 Pdgfra Wnt2")
lineage=dict(ep="Epcam Cdh1 Krt18 Krt19 Cldn18",alveolar="Cldn18 Napsa Lamp3 Etv5 Sftpb Ager Hopx",
             fib="Dcn Lum Col1a2 Col3a1 Col6a1 Pdgfrb",other="Ptprc Lyz2 Cd68 Pecam1 Cdh5 Vwf",
             airway="Scgb1a1 Foxj1 Krt5 Scgb3a2",mural="Myh11 Rgs5 Cspg4")
marks={k:v.split() for k,v in (panels|lineage).items()}
needed=sorted(set(sum(marks.values(),[])))
meta,sizes=registry("264278")
def process(p):
    verify(p,meta,sizes)
    hits={};nrows=0
    with gzip.open(p,"rb") as fil:
        ids=fil.readline().strip().split(b"\t")
        tag=pd.Series([i.decode().split("_")[0] for i in ids])
        assert len(ids)==len(set(ids))
        dep=np.zeros(len(ids),dtype=np.int64)
        for line in fil:
            sym,line=line.split(b"\t",1)
            vec=np.fromstring(line,sep="\t",dtype=np.int32)
            assert vec.size==len(ids) and vec.min()>=0
            dep+=vec
            nrows+=1
            sym=sym.decode().strip('"')
            if sym in needed:
                hits[sym]=hits.get(sym,0)+vec
    assert nrows>10000 and len(hits)>20,(nrows,len(hits))
    full=pd.DataFrame(hits).reindex(columns=needed,fill_value=0)
    avail=[dict(file=p.name,feature=gene,represented=gene in hits,detected=int((full[gene]>0).sum())) for gene in needed]
    num={k:full[v].gt(0).sum(axis=1).values for k,v in marks.items()}
    lib=np.maximum(dep,1)
    sc=np.log1p(full.div(lib,axis=0)*1e4)
    rows=[];inventory=[];single=[]
    for key,idx in tag.groupby(tag).groups.items():
        m=re.fullmatch(r"day(\d+)(UT|BLM1\.25mg|BLM3mg|LPS)-(\d+)",key)
        inv=dict(gsm=p.name.split("_")[0],tag=key,cells=len(idx),median_depth=np.median(dep[idx]),rows=nrows,status="retained" if m else "discard")
        inventory.append(inv)
        if not m:
            assert key in ["doublet","not-detected"],key
            continue
        day,tr,sid=m.groups()
        info=dict(day=int(day),arm=tr,tag=key)
        d=np.zeros(len(ids),bool);d[idx]=True
        for spec,minN,minD in [("primary",2,500),("strict",3,1000),("broad",2,250)]:
            ok=d&(dep>=minD)&(num["other"]<2)
            epi=ok&(num["fib"]<2)&(num["airway"]==0)&(num["ep"]>=1)
            if spec!="broad":
                epi&=num["alveolar"]>=1
            epi&=(num["ep"]+num["alveolar"]-(full.Cldn18>0).to_numpy()>=minN)
            fb=ok&(num["fib"]>=minN)&(num["ep"]==0)&(num["mural"]==0)
            assert not np.logical_and(epi,fb).any()
            record=dict(**info,spec=spec,input_cells=len(idx),eligible=int(ok.sum()))
            for pop,mask,modules in [("ep",epi,["AT2","transition"]),("fb",fb,["wound","resident"])]:
                n=int(mask.sum());record[pop]=n;record[pop+"_depth"]=np.median(dep[mask]) if n else np.nan
                # Ten cells is a stability screen, not a power claim.
                for mod in modules:
                    g=[v for v in marks[mod] if v in hits]
                    valid=n>=10 and len(g)>=2
                    record[mod]=sc.loc[mask,g].mean().mean() if valid else np.nan
                    record[mod+"_fraction"]=(num[mod][mask]>=2).mean() if valid else np.nan
                    if spec=="primary":
                        for v in g:
                            single.append(dict(**info,pop=pop,program=mod,gene=v,n=n,
                              logmean=sc.loc[mask,v].mean() if valid else np.nan,
                              fraction=full.loc[mask,v].gt(0).mean() if valid else np.nan))
                if pop=="fb":
                    record["resident3"]=sc.loc[mask,["Plin2","Tcf21","Pdgfra"]].mean().mean() if n>=10 else np.nan
            rows.append(record)
    print(p.name,len(ids),len(rows),len(hits),flush=True)
    return rows,inventory,single,avail
files=sorted(base.glob("GSM8215*matrix*gz"))
assert len(files)==9
with ThreadPoolExecutor(max_workers=3) as pool:
    blocks=list(pool.map(process,files))
x,inv,genes,features=[pd.DataFrame(sum(v,[])) for v in zip(*blocks)]
for y,k in zip([x,inv,genes,features],["samples","tags","genes","features"]):
    save(y,k)
assert not x.duplicated(["tag","spec"]).any()
groups=["spec","arm","day"]
metrics=list(panels)+[v+"_fraction" for v in panels]+["resident3","ep","fb","ep_depth","fb_depth"]
outrows=[];assoc=[]
for key,z in x.groupby(groups):
    info=dict(zip(groups,key))
    assert len(z)==(2 if key[1]=="BLM3mg" and key[2]==14 else 5)
    for q in metrics:
        vals=z[q].dropna().values
        omit=[np.median(np.delete(vals,i)) for i in range(len(vals))] if len(vals)>1 else [np.nan]
        outrows.append(dict(**info,metric=q,n=len(vals),median=np.median(vals) if len(vals) else np.nan,
                        lo=min(omit),hi=max(omit)))
    for col in ["AT2","transition"]:
        r=z[["wound",col]].dropna()
        rho=spearmanr(r.wound,r[col]).statistic if len(r)>=4 and r.nunique().min()>1 else np.nan
        assoc.append(dict(**info,marker=col,n=len(r),rho=rho))
save(pd.DataFrame(outrows),"summary")
save(pd.DataFrame(assoc),"within_day")
print("Sample tags",x.tag.nunique(),flush=True)
