"""Study metadata only. No distance or expression outcomes."""
from pathlib import Path as P
import gzip
import hashlib
import json
import sys
import tarfile
import pandas as pd

a=P("Research Article/gate2_N2_nabhan_2026")
d=P("raw_data/GSE307128")
v=P("raw_data/GSE250346")
out=P(sys.argv[1]) if __name__=="__main__" else None
def save(x,name):
    x.to_csv(out/name,sep="\t",index=False,lineterminator="\n")

def parse(s):
    return gzip.open(d/(s+"_family.soft.gz"),"rt",encoding="utf8").read().splitlines()

def annotations():
    with tarfile.open(v/"GSE250346_HE_annotations.tar.gz","r|gz") as stream:
        for m in stream:
            if m.name.endswith("/cells_partitioned_by_annotation.csv"):
                return pd.read_csv(stream.extractfile(m),low_memory=False)
    raise ValueError("Missing H&E cell map")

if __name__=="__main__":
    obj=json.loads((a/"runs/R5_v1/GSE307128_metadata.json").read_text(encoding="utf8"))
    digest=hashlib.sha256((d/"GSE307128_family.soft.gz").read_bytes()).hexdigest()
    assert obj["sha256"]==digest
    audit=[]
    for x in obj["samples"]:
        props=dict(y.split(": ",1) for y in x["characteristics_ch1"])
        audit.append(dict(gsm=x["gsm"],title=x["title"][0],**props,
                          bins8um="8um" in str(x["data_processing"]),
                          animal_key="animal_id" in props or "mouse_id" in props))
    save(pd.DataFrame(audit),"blocks.tsv")
    files=[]
    for k in ["GSE307112","GSE307128","GSE307351"]:
        for line in parse(k):
            if line.startswith(("!Series_supplementary_file","!Sample_supplementary_file")):
                url=line.split(" = ",1)[-1].strip()
                if url!="NONE":
                    files.append([k,url.rsplit("/",1)[-1]])
    save(pd.DataFrame(files,columns=["series","file"]).drop_duplicates(),"files.tsv")
    df=annotations()
    df["one"]=1
    g=df.groupby(["sample","tma"],dropna=False)
    cover=g.agg(rows=("one","sum"),ids=("full_cell_id","nunique"),fields=("annotation_type_instance","nunique"),
                classes=("final_CT","nunique"),x_present=("x_centroid","count"),y_present=("y_centroid","count")).reset_index()
    save(cover,"cores.tsv")
    save(df.groupby(["annotation_type","final_lineage","final_CT"],dropna=False).full_cell_id.nunique().rename("cells").reset_index(),"labels.tsv")
    save(df.groupby(["sample","annotation_type_instance","annotation_type"],dropna=False).full_cell_id.nunique().rename("n").reset_index(),"fields.tsv")
    print("rows, ids",len(df),df.full_cell_id.nunique())
