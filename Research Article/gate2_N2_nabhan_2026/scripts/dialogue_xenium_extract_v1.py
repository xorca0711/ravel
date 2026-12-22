"""Read only the corrected XDR integer-valued counts, in bounded blocks."""
import gzip
from pathlib import Path as P
import sys
import numpy as np
import pandas as pd
from dialogue_spatial_labels_v1 import v

def save(x,path):
    x.to_csv(path,sep="\t",index=False,lineterminator="\n",na_rep="NA")
from dialogue_xenium_keys_v2 import rds, header, read_names, maplabels, donor

out=P(sys.argv[1])
audit=P("analysis/research/runs/nb3_xenium_keys_v2")
with gzip.open(rds,"rb") as f:
    probes,ids=read_names(f)
assert probes==pd.read_csv(audit/"probes.tsv",sep="\t").gene.tolist()
labels=maplabels(ids)
geo=pd.read_csv(audit/"source.tsv",sep="\t")
labels["donor"]=labels["sample"].map(donor)
lines=gzip.open(v/"GSE250346_family.soft.gz","rt").read().splitlines()
# One TMA5 sample lacks a node_meta entry. Require a unique literal SOFT title and matrix sample.
plain=[ln.split(" = ")[1] for ln in lines if ln.startswith("!Sample_title = VUHD090_")]
assert len(plain)==1 and "TMA5-" in plain[0]
geo=pd.concat([geo,pd.DataFrame([dict(source="VUHD090",donor="VUHD090",title=plain[0])])],ignore_index=True)
assert geo.source.is_unique
geo["tma"]=geo.title.str.extract(r"_(TMA\d+)-")
assert set(geo.source)==set(pd.read_csv(audit/"rds_keys.tsv",sep="\t")["sample"])
labels["field"]=labels["sample"]+"|"+labels.annotation_type_instance
labels["id"]=labels.full_cell_id
labels["x"]=labels.x_centroid
labels["y"]=labels.y_centroid
merged=["VUILD104MF","VUILD48LF","VUILD105LF","VUILD104MA2","VUILD48LA1","VUILD105MA1"]
# Omit both fields per ambiguous donor to remove any dependence on historical LF/MF reassignment.
exclude=["VUILD104","VUILD48","VUILD105"]
skip=set(pd.read_csv(v/"GSE250346_remove_nuclei_VUILD105MA1.csv.gz").cell_id.astype(str))
records=[]
# A changed prefix is allowed only for a unique, complete within-donor, within-TMA match.
for (sample,p,tma),sub in labels.groupby(["sample","donor","tma"]):
    assert (sub.full_cell_id==sample+"_"+sub.cell_id.astype(str)).all()
    if p in exclude:
        continue
    eligible=geo[(geo.donor==p)&(geo.tma==tma)]
    matches=[]
    for candidate in eligible.source:
        idx=ids.get_indexer(candidate+"_"+sub.cell_id.astype(str))
        rec=dict(sample=sample,donor=p,tma=tma,candidate=candidate,rows=len(idx),
                 unique_barcodes=sub.cell_id.nunique(),matches=int((idx>=0).sum()),accepted=False)
        records.append(rec)
        if rec["matches"]==len(idx):
            matches.append((rec,idx))
    labels.loc[sub.index,"column"]=-1
    if len(matches)==1:
        rec,idx=matches[0]
        rec["accepted"]=True
        labels.loc[sub.index,"column"]=idx
cross=pd.DataFrame(records)
assert cross[cross.accepted].candidate.is_unique
save(cross,out/"crosswalk.tsv")
del ids
labels["status"]=np.select(
    [~labels.donor.isin(geo.donor),labels.donor.isin(exclude)|labels["sample"].isin(merged),
     labels.column.lt(0),labels["duplicated"],
     labels[["x","y","annotation_type_instance","final_CT"]].isna().any(axis=1)],
    ["donor_key","ambiguous_capture","missing_column","overlap","missing_annotation"],default="kept")
save(labels.groupby(["sample","donor","status"]).size().rename("rows").reset_index(),out/"inclusion.tsv")
sel=labels[labels.status.eq("kept")].copy().sort_values("column").reset_index(drop=True)
assert len(sel)>0 and sel.column.is_unique and sel.id.is_unique
assert not sel.donor.isin(exclude).any()
assert not ((sel.donor=="VUILD105")&sel.cell_id.isin(skip)).any()
del labels
gs="CTHRC1 PLIN2 ACTA2 SFTPC SFTPD NAPSA NKX2-1 KRT8 KRT17 IFIT1 IRF7".split()
assert set(gs)<=set(probes)
target=[probes.index(g) for g in gs]
indices=sel.column.to_numpy()
store=np.empty((len(sel),len(gs)+1),dtype=np.int32)
filled=0
with gzip.open(rds,"rb") as f:
    rows,n=header(f)
    for i in range(0,n,8192):
        width=min(n-i,8192)
        z=np.frombuffer(f.read(width*rows*8),dtype=">f8").reshape(width,rows)
        left,right=np.searchsorted(indices,[i,i+width])
        y=z[indices[left:right]-i]
        assert np.isfinite(y).all() and (y>=0).all() and (np.floor(y)==y).all()
        store[left:right,0]=y.sum(axis=1)
        store[left:right,1:]=y[:,target]
        filled+=right-left
assert filled==len(sel)
sel[["depth"]+gs]=store
cols=["id","donor","sample","tma","annotation_type","field","final_CT","final_lineage","x","y","column","depth"]+gs
with gzip.GzipFile(filename=str(out/"spatial.tsv.gz"),mode="wb",mtime=0) as gz:
    sel[cols].to_csv(gz,index=False,sep="\t",lineterminator="\n",chunksize=10000)
save(sel.groupby(["sample","donor","annotation_type","final_CT"]).depth.agg(["size","median","min","max"]).reset_index(),out/"field_support.tsv")
print("usable IDs",len(sel),"verified columns",filled,flush=True)
