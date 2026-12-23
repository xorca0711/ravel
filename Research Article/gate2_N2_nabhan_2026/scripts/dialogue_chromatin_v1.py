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

import openpyxl
from scipy.stats import spearmanr
prior=runs/"nb3_binding_v1"
atac=registry("158024")
chip=registry("247271")
assert "mm10" in atac[0] and "mm10" in chip[0]
def named(g,pat,reg):
    files=list(base.glob("GSM"+str(g)+"_*"+pat+"*gz"))
    assert len(files)==1
    verify(files[0],*reg)
    return files[0]
w=openpyxl.load_workbook(P("raw_data/Little2021/41467_2021_22817_MOESM4_ESM.xlsx"),read_only=True,data_only=True)
rows=w.worksheets[0].iter_rows(min_row=3,max_col=7,values_only=True)
peaks=pd.DataFrame(rows,columns=["type","order","gene","chrom","start","end","offset"])
peaks["offset"]=pd.to_numeric(peaks.offset,errors="coerce")
peaks["dist"]=peaks.offset.abs()
peaks=peaks[peaks.type.isin(list("abcd"))&peaks.gene.notna()].copy()
links=read(prior/"effects.tsv").query("window==1000 and group=='b'").copy()
genes=links.gene.unique()
sel=peaks[(peaks.dist<=1000)&peaks.type.eq("b")&peaks.gene.isin(genes)].sort_values(["gene","dist","start","end"]).drop_duplicates("gene")
assert len(sel)==len(genes)==349
prom=sel.assign(kind="matched")
ref=pd.read_csv(base/"mm10.refGene.txt.gz",sep="\t",header=None,low_memory=False)
ref=ref[(ref[12]=="Slc34a2")&ref[2].str.fullmatch("chr[0-9]+")]
tss=sorted(set((t[2],int(t[4]) if t[3]=="+" else int(t[5])-1) for _,t in ref.iterrows()))
assert len(tss)>0
locus=[]
for chrom,center in tss:
    for wid in (1000,2000):
        locus.append(dict(chrom=chrom,start=center-wid,end=center+wid+1,gene="Slc34a2",kind="tss"+str(wid),offset=0,type="refGene"))
sentinel=peaks[peaks.gene=="Slc34a2"].copy().assign(kind="linked_locus")
t=pd.concat([prom,sentinel,pd.DataFrame(locus)],ignore_index=True)
t["start"]=t.start.astype(int)
t["end"]=t.end.astype(int)
assert (t.end>t.start).all()
t["site"]=t.chrom+":"+t.start.astype(str)+"-"+t.end.astype(str)
def overlap(fn):
    data=pd.read_csv(fn,sep="\t",header=None,usecols=[0,1,2],names=["chrom","lo","hi"])
    val=np.zeros(len(t),dtype=int)
    for c,rows in t.groupby("chrom"):
        z=data[data.chrom==c]
        val[rows.index]=(np.searchsorted(np.sort(z.lo),rows.end,side="left")-
                         np.searchsorted(np.sort(z.hi),rows.start,side="right"))
    assert (val>=0).all()
    return val
for lab,gs in {"ATAC_ctrl":[4785410,4785411],"ATAC_KO":[4785412,4785413],
               "CEBPA":[7886402,7886403,7886404],"NKX":[7886407,7886408],"NKX_after_Cebpa":[7886409,7886410]}.items():
    cols=[]
    for g in gs:
        col="calls_"+str(g)
        t[col]=overlap(named(g,"Peak",atac if lab.startswith("ATAC") else chip))
        cols.append(col)
    t[lab]=t[cols].gt(0).sum(axis=1)
print("Matched promoter sites",len(prom),"locus windows",len(t)-len(prom),flush=True)
# Integrate piecewise constant bedGraph signal at exact interval boundaries, allowing gaps.
def area(p):
    result=np.zeros(len(t));total=0.;last={};n=0
    sites={q:(z.index.to_numpy(),z.start.to_numpy(),z.end.to_numpy()) for q,z in t.groupby("chrom")}
    for block in pd.read_csv(p,sep="\t",names=["chrom","left","right","height"],chunksize=750000,
                             dtype={"chrom":"category","left":"int64","right":"int64","height":"float64"}):
        n+=len(block)
        for ch,y in block.groupby("chrom",observed=True,sort=False):
            if not re.fullmatch("chr([1-9]|1[0-9])",ch) and ch not in sites:
                continue
            left=y.left.to_numpy();right=y.right.to_numpy();h=y.height.to_numpy()
            assert left[0]>=last.get(ch,0) and np.all(left[1:]>=right[:-1]) and (right>left).all() and h.min()>=0
            last[ch]=right[-1]
            accum=np.r_[0.,np.cumsum((right-left)*h)]
            if re.fullmatch("chr([1-9]|1[0-9])",ch):
                total+=accum[-1]
            if ch in sites:
                ind,x1,x2=sites[ch]
                def prefix(x):
                    i=np.searchsorted(right,x,side="right")
                    k=np.minimum(i,len(right)-1)
                    return accum[i]+np.where(i<len(right),np.maximum(x-left[k],0)*h[k],0)
                result[ind]+=prefix(x2)-prefix(x1)
    assert total>0 and np.isfinite(result).all() and result.min()>=-1e-6
    return result.clip(0)/((t.end-t.start).values)*1e9/total,total,n
scale=[]
for g in range(4785410,4785414):
    col="signal_"+str(g)
    t[col],mass,n=area(named(g,"bedGraph",atac))
    scale.append(dict(gsm=g,autosomal_mass=mass,intervals=n))
    print(g,n,flush=True)
ctrl=t[["signal_4785410","signal_4785411"]]
ko=t[["signal_4785412","signal_4785413"]]
t["control"]=ctrl.mean(axis=1)
t["knockout"]=ko.mean(axis=1)
t["change"]=(t.knockout-t.control)/(t.control+t.knockout).replace(0,np.nan)
t["loss"]=(t.ATAC_ctrl==2)&(ko.max(axis=1)<ctrl.min(axis=1))
t["repeat_chip"]=t.NKX==2
save(pd.DataFrame(scale),"tracks")
save(t,"sites")
save(t[t.kind!="matched"],"locus")
data=t[t.kind=="matched"].copy()
assert data.gene.is_unique and data.loss.any() and (~data.loss).any()
e=links.merge(data,on="gene",validate="m:1")
rec=[]
for (target,refname),part in e.groupby(["target","reference"]):
    for spec,z in [("all",part),("repeat_chip",part[part.repeat_chip]),("open_controls",part[part.ATAC_ctrl==2])]:
        v=z[z.loss].difference
        other=z[~z.loss].difference
        zz=z.dropna(subset=["change"])
        rec.append(dict(target=target,reference=refname,subset=spec,n=len(v),comparison=len(other),
            linked=v.median(),remaining=other.median(),selectivity=v.median()-other.median(),
            rho=zz.change.corr(zz.difference,method="spearman") if len(zz)>2 else np.nan))
save(pd.DataFrame(rec),"specificity")
save(e.loc[e.reference=="TIGIT",["target","gene","control_x","difference","site","change","loss","repeat_chip"]],"genes")
print("Supported",data.loss.sum(),data.repeat_chip.sum())
