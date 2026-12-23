"""Inventory adult NKX2-1 promoter-proximal occupancy and launch the TMM/voom comparison."""
import hashlib
import json
import sys
import subprocess
from pathlib import Path as P

import openpyxl
import pandas as pd

out = P(sys.argv[1])
a = P("Research Article/gate2_N2_nabhan_2026")
raw = P("raw_data/GSE307112/Nb3_v1")
ref = a/"runs/R2_v1"
targets = ["NKX21","BECN1","KEAP1","TRP53","SLC34A2"]
sha = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(raw/"mouse_counts.bin") == json.loads((ref/"extraction_record.json").read_text())["species"]["mouse"]["matrix_sha256"]
for t in targets:
    n = f"DE/mouse/{t}.tsv.gz"
    assert sha(raw/n) == json.loads((ref/"DE_manifest.json").read_text())["files"][n]
w = openpyxl.load_workbook(P("raw_data/Little2021/41467_2021_22817_MOESM4_ESM.xlsx"), read_only=True, data_only=True)
rows = w.worksheets[0].iter_rows(min_row=2,max_col=7,values_only=True)
header = next(rows)
assert header[2]=="GNAME" and header[6]=="distance_to_tss" and "b = AT2" in header[0]
data = pd.DataFrame(rows,columns=["class","order","symbol","chr","start","end","distance"])
data["distance"] = pd.to_numeric(data.distance,errors="coerce")
# Do not split multiple assignments into pseudo-independent hits.
data = data[data["class"].isin(list("abcd")) & data.symbol.astype(str).str.fullmatch("[A-Za-z0-9_.-]+")].copy()
for window in (1000,2000):
    near = data[data.distance.abs()<=window]
    print(window,near.groupby("class").symbol.nunique().to_dict(),flush=True)
g = data.groupby("symbol")
tab = pd.DataFrame({"all_classes":g["class"].agg(lambda v: "".join(sorted(set(v)))),
                    "closest":g.distance.agg(lambda v: v.abs().min())})
for win in (1000,2000):
    tab["near"+str(win)] = data[data.distance.abs()<=win].groupby("symbol")["class"].agg(lambda v: "".join(sorted(set(v))))
tab.fillna({"near1000":"distal","near2000":"distal"}).to_csv(out/"peak_links.tsv",sep="\t",lineterminator="\n")
subprocess.run(["Rscript","--vanilla",str(a/"scripts/dialogue_fit_v1.R"),str(out)],check=True)
