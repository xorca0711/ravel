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
import gzip
def metadata(path):
    with gzip.GzipFile(fileobj=gzip.open(path,"rb"),mode="rb") as f:
        tail=b""
        while chunk:=f.read(2**21):
            s=tail+chunk
            i=s.find(b"meta.data")
            if i>=0:
                return s[i:]+f.read(2**22)
            tail=s[-450:]
    raise ValueError("metadata missing")
from collections import Counter
import re,struct
s=metadata(base/'GSE247130_Aggregate7-wk.rds.gz')
ms=list(re.finditer(b'\\x00[\\x00-\\x0f]\\x00\\x09\\x00\\x00\\x00([\\x01-\\x70])',s))
strs=[(m.start(),s[m.end():m.end()+m.group(1)[0]]) for m in ms]

import subprocess,os
stop=s.find(b"data.frame")
start=s.find(b"orig.ident")
assert 0<start<stop and b"geno" in s[start:stop] and b"comp" in s[start:stop]
keys=[v.decode() for i,v in strs if start<i<stop and re.fullmatch(rb"[ACGT]{16}-[12]",v)]
conditions=[v.decode() for i,v in strs if i<start and v in (b"mut",b"cntrl")]
comps=[v.decode() for i,v in strs if i<start and re.fullmatch(rb"(mut|cntrl)_\d+",v)]
n=struct.unpack(">i",s[21:25])[0]
assert n==len(conditions)==len(keys)==len(comps)==len(set(keys))
assert all(cc.split("_")[0]==gen for cc,gen in zip(comps,conditions))
df=pd.DataFrame({"barcode":keys,"condition":conditions})
df["gem"]=df.barcode.str[-1]
assert df.groupby("gem").condition.nunique().max()==1 and df.condition.nunique()==2
save(df.groupby(["condition","gem"]).size().rename("n").reset_index(),"keys")
print("Geno and composite author labels concordant",n,flush=True)
# Pass the recovered mapping only to the HDF5 reader. No intermediate count matrix is persisted.
code=a/"scripts/dialogue_multiome_reader_v1.py"
exe=os.environ.get("RAVEL_H5_PYTHON")
if not exe:
    exe=next((q/".venv-x64/Scripts/python.exe" for q in [P.cwd(),*P.cwd().parents] if (q/".venv-x64/Scripts/python.exe").is_file()),sys.executable)
subprocess.run([str(exe),str(code),str(out)],input=df.to_csv(index=False).encode("ascii"),check=True)
