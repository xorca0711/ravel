"""Inspect only the count matrix schema and H&E keys in the corrected Vannan release."""
from pathlib import Path as P
import gzip
import re
import struct
import sys
import numpy as np
import pandas as pd
from dialogue_spatial_labels_v1 import annotations, v

def save(x,path):
    x.to_csv(path,sep="\t",index=False,lineterminator="\n",na_rep="NA")

rds=v/"GSE250346_Seurat_GSE250346_CORRECTED_SEE_RDS_README_082024.rds"
def header(stream):
    # R XDR v3, first Seurat assay slot. Require the expected matrix tag and dimensions.
    head=stream.read(91)
    assert head.startswith(b"X\n\x00\x00\x00\x03") and b"assays" in head
    assert head[-14:-8]==b"counts" and struct.unpack(">ii",head[-8:])==(526,343*1630319)
    return 343,1630319

def read_names(stream):
    nrow,ncol=header(stream)
    stream.seek(91+nrow*ncol*8)
    assert stream.read(19).endswith(b"dim")
    assert struct.unpack(">iiii",stream.read(16))==(13,2,nrow,ncol)
    assert stream.read(24).endswith(b"dimnames")
    assert struct.unpack(">ii",stream.read(8))==(19,2)
    def strings(n):
        assert struct.unpack(">ii",stream.read(8))==(16,n)
        for _ in range(n):
            tag,length=struct.unpack(">ii",stream.read(8))
            assert tag & 255==9 and 0<length<130
            yield stream.read(length).decode("ascii")
    probes=list(strings(nrow))
    assert len(set(probes))==nrow
    names=pd.Index(np.fromiter(strings(ncol),dtype="U48",count=ncol))
    assert names.is_unique and names.str.len().max()<48
    return probes,names

def maplabels(ids):
    df=annotations()[["sample","full_cell_id","cell_id","annotation_type_instance","annotation_type",
                      "final_CT","final_lineage","x_centroid","y_centroid","tma"]].copy()
    df["column"]=ids.get_indexer(df.full_cell_id)
    # Check the direct composite key first. Never transfer a barcode across unidentified fields.
    df["duplicated"]=df.full_cell_id.duplicated(keep=False)
    return df

def donor(k):
    return re.match(r"^((?:VU|T)(?:HD|ILD)\d+)",k).group(1)

def source():
    lines=gzip.open(v/"GSE250346_family.soft.gz","rt").read().splitlines()
    rows=[]
    for ln in lines:
        if ln.startswith("^SAMPLE = "):
            gsm=ln.split(" = ")[1]
        elif ln.startswith("!Sample_title = "):
            title=ln.split(" = ")[1]
        elif ln.startswith("!Sample_supplementary_file") and "_node_meta." in ln:
            name=ln.split("/")[-1].split("_node_meta")[0].split("_",1)[1]
            assert donor(name)==donor(title)
            rows.append(dict(gsm=gsm,source=name,donor=donor(name),title=title))
    return pd.DataFrame(rows)

if __name__=="__main__":
    out=P(sys.argv[1])
    with gzip.open(rds,"rb") as stream:
        probes,ids=read_names(stream)
    save(pd.DataFrame({"gene":probes,"index":np.arange(len(probes))}),out/"probes.tsv")
    counts=ids.str.split("_",n=1).str[0].value_counts().rename_axis("sample").rename("columns").reset_index()
    counts["donor"]=counts["sample"].map(donor)
    save(counts,out/"rds_keys.tsv")
    geo=source()
    save(geo,out/"source.tsv")
    cells=maplabels(ids)
    cells["donor"]=cells["sample"].map(donor)
    cells["mapped"]=cells.column>=0
    cells["ambiguous_field"]=cells["sample"].isin(["VUILD104MF","VUILD48LF","VUILD105LF","VUILD104MA2","VUILD48LA1","VUILD105MA1"])
    skip=set(pd.read_csv(v/"GSE250346_remove_nuclei_VUILD105MA1.csv.gz").cell_id.astype(str))
    cells["listed_for_exclusion"]=cells.donor.eq("VUILD105")&(cells.cell_id.astype(str).isin(skip)|cells.full_cell_id.isin(skip))
    keys=cells.groupby(["donor","sample","tma","ambiguous_field"]).agg(
       n=("full_cell_id","size"),unique_ids=("full_cell_id","nunique"),repeated_rows=("duplicated","sum"),
       exact_matches=("mapped","sum"),excluded_list=("listed_for_exclusion","sum")).reset_index()
    keys["geo_donor"]=keys.donor.isin(geo.donor)
    save(keys,out/"linkage.tsv")
    print(len(ids),len(cells),int(cells.mapped.sum()),keys.donor.nunique(),flush=True)
