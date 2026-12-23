"""Within-field AT2 RNA and epithelial composition contrasts, summarized by donor."""
from pathlib import Path as P
import sys
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

def save(x,path):
    x.to_csv(path,sep="\t",index=False,lineterminator="\n",na_rep="NA")

out=P(sys.argv[1])
folder=P("analysis/research/runs/nb3_xenium_extract_v1")
d=pd.read_csv(folder/"spatial.tsv.gz",sep="\t",low_memory=False)
assert d.id.is_unique and d.column.is_unique
tissue=["normal_alveoli","minimally_remodeled_alveoli","remnant_alveoli","hyperplastic_aec",
        "fibrosis","severe_fibrosis","fibroblastic_focus","remodeled_epithelium","advanced_remodeling"]
fb=["Activated Fibrotic FBs","Adventitial FBs","Alveolar FBs","Inflammatory FBs",
    "Proliferating FBs","Myofibroblasts","Subpleural FBs"]
epi=["AT1","AT2","Proliferating AT2","Transitional AT2"]
exposed=d.annotation_type.isin(tissue)&d.depth.gt(0)
d=d.loc[exposed].copy()
d["fib"]=d.final_CT.isin(fb)
d["pos"]=d.fib&d.CTHRC1.ge(1)
d["alveolar"]=d.final_CT.isin(epi)
d["at2"]=d.final_CT.eq("AT2")
d["trans"]=d.final_CT.eq("Transitional AT2")
d["prolif"]=d.final_CT.eq("Proliferating AT2")
d["aberrant"]=d.final_CT.eq("KRT5-/KRT17+")
def score(names):
    return np.log1p(d[names].div(d.depth,axis=0)*100).mean(axis=1)
d["surf"]=score(["SFTPC","SFTPD"])
d["surf_any"]=((d.SFTPC+d.SFTPD)>0).astype(float)
d["k8"]=score(["KRT8"])
d["nkx"]=score(["NKX2-1"])
d["isg2"]=score(["IFIT1","IRF7"])
d["napsa"]=score(["NAPSA"])
d["depth_log"]=np.log1p(d.depth)
d["sftpc"]=score(["SFTPC"])
d["sftpd"]=score(["SFTPD"])
d["surf_raw"]=np.log1p(d[["SFTPC","SFTPD"]]).mean(axis=1)
rng=np.random.default_rng(250346)
rows=[];inventory=[];mapdata=None;mapkey=None
cols=["surf","surf_any","k8","nkx","isg2","napsa","depth_log","sftpc","sftpd","surf_raw"]
def loc(x):
    return x[["x","y"]].to_numpy()
def dist(x,y):
    return cKDTree(loc(y)).query(loc(x),k=1)[0]
def bands(ds):
    if len(ds)<9:
        return None
    m=len(ds)//3
    order=np.argsort(ds,kind="stable")
    if ds[order[m-1]]>=ds[order[-m]]:
        return None
    return order[:m],order[m:len(ds)-m],order[-m:]

def diff(x,idx):
    i,_,j=idx
    return x[i].mean(axis=0)-x[j].mean(axis=0)

for name,y in d.groupby("field",sort=True):
    person=y.donor.iloc[0]
    assert y.donor.nunique()==1 and y["sample"].nunique()==1 and y.annotation_type.nunique()==1
    typ="ILD" if "ILD" in person else "HD"
    meta=dict(donor=person,cohort=typ,sample=y["sample"].iloc[0],tma=y.tma.iloc[0],
              field=name,pathology=y.annotation_type.iloc[0])
    st=y[y.fib]; pos=st[st.pos]; rc=y[y.at2]; line=y[y.alveolar]
    inv=dict(**meta,n=len(y),sources=len(pos),fib=len(st),AT2=len(rc),alveolar=len(line),
             CTHRC1_in_AT2=int((rc.CTHRC1>0).sum()),aberrant=int(y.aberrant.sum()))
    inventory.append(inv)
    if len(pos)<2 or len(st)-len(pos)<2:
        continue
    if len(line)>=9:
        offset=dist(line,pos)
        split=bands(offset)
        if split is not None:
            i,mid,j=split
            comp=line[["at2","trans","prolif"]].to_numpy(float)*100
            rows.append(dict(**meta,variant="composition",n=len(line),per_tail=len(i),
                  near_dist=np.median(offset[i]),far_dist=np.median(offset[j]),
                  **dict(zip(["at2_pp","trans_pp","prolif_pp"],diff(comp,split)))))
    if len(rc)<9:
        continue
    for variant,src in [("primary",pos),("two_counts",pos[pos.CTHRC1>=2]),
                        ("activated_label",st[st.final_CT.eq("Activated Fibrotic FBs")]),
                        ("trim10",pos),("fixed60",pos),("all_fibroblasts",st)]:
        if len(src)<2:
            continue
        offset=dist(rc,src)
        z=rc
        if variant=="trim10":
            z=rc.iloc[np.where(offset>=10)[0]]
            offset=offset[offset>=10]
        if variant=="fixed60":
            i=np.where(offset<=60)[0];j=np.where(offset>60)[0]
            if min(len(i),len(j))<3:
                continue
            split=(i,[],j)
        else:
            split=bands(offset)
            if split is None:
                continue
        i,mid,j=split
        dat=z[cols].to_numpy(float)
        rec=dict(**meta,variant=variant,n=len(z),per_tail=len(i),n_far=len(j),sources=len(src),
                 near_dist=np.median(offset[i]),far_dist=np.median(offset[j]),
                 near_mean=dat[i,0].mean(),mid_mean=dat[mid,0].mean() if len(mid) else np.nan,
                 far_mean=dat[j,0].mean(),**dict(zip(cols,diff(dat,split))))
        if variant=="primary":
            # Shuffle positive identity among fibroblasts inside the same pathology instance.
            coords=loc(st);spots=loc(rc)
            null=[]
            for _ in range(99):
                sample=rng.choice(len(st),len(pos),replace=False)
                rr=cKDTree(coords[sample]).query(spots)[0]
                zz=bands(rr)
                if zz is not None:
                    null.append(diff(dat[:,0],zz))
            rec["null_mean"]=np.mean(null) if null else np.nan
            rec["excess"]=rec["surf"]-rec["null_mean"]
            rec["null_n"]=len(null)
            if typ=="ILD" and (mapkey is None or len(z)>mapkey):
                mapkey=len(z)
                mapdata=y.rename(columns={"annotation_type":"pathology"})[["sample","field","pathology","id","x","y","at2","fib","pos","surf"]].copy()
                mapdata["band"]="other"
                for label,kk in zip(["near","middle","far"],split):
                    mapdata.loc[z.iloc[kk].index,"band"]=label
        rows.append(rec)

save(pd.DataFrame(inventory),out/"support.tsv")
t=pd.DataFrame(rows)
if t.empty or mapdata is None:
    raise RuntimeError("No eligible within-field comparison")
save(t,out/"fields.tsv")
save(mapdata,out/"example.tsv")

metrics=cols+["at2_pp","trans_pp","prolif_pp","near_dist","far_dist","near_mean","mid_mean","far_mean","null_mean","excess"]
# Every donor has equal final weight. Also omit TMA5 and use only fibrosis-annotated instances.
primary=t[t.variant=="primary"]
t=pd.concat([t,primary[primary.tma!="TMA5"].assign(variant="no_TMA5"),
             primary[primary.pathology.eq("fibrosis")].assign(variant="fibrosis_only")],ignore_index=True)
keys=["variant","cohort","donor","sample"]
per=t.groupby(keys)[metrics].median().reset_index()
save(per,out/"core.tsv")
don=per.groupby(keys[:3])[metrics].median().reset_index()
save(don,out/"donors.tsv")
reports=[]
for (spec,cohort),grp in don.groupby(["variant","cohort"]):
    for key in metrics:
        val=grp[key].dropna().to_numpy()
        if len(val)==0:
            continue
        omit=np.array([np.median(np.delete(val,i)) for i in range(len(val))]) if len(val)>=2 else np.array([np.nan])
        reports.append(dict(variant=spec,cohort=cohort,outcome=key,subjects=len(val),positive=sum(val>0),
                      negative=sum(val<0),median=np.median(val),minimum=min(val),maximum=max(val),
                      omit_low=omit.min(),omit_high=omit.max()))
save(pd.DataFrame(reports),out/"summary.tsv")
print("Primary instances",len(primary),"ILD donors",primary.loc[primary.cohort=="ILD","donor"].nunique())
