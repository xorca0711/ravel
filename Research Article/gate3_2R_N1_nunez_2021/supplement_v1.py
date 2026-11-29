"""Plot released RNA fits and selected CLTA regions; check common CpG coverage."""
import csv
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import openpyxl

root = Path("raw_data/NU21")
out = Path(sys.argv[1])

def write(name, header, rows):
    with (out/name).open("w") as f:
        w = csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)

def load(number):
    return openpyxl.load_workbook(root/f"NIHMS1685643-supplement-{number}.xlsx",
                                 data_only=True,read_only=True)

selected = []
for sheet in load(8):
    for rownum,row in enumerate(sheet.values,1):
        gene = row[0]
        if all(value is None for value in row[1:]):
            block = gene
        elif isinstance(row[2],float) or row[2]=="NaN":
            selected.append((sheet.title,rownum,block,gene,*row[1:7]))
write("author_rna_fits.tsv","sheet excel_row targeting gene baseMean log2FoldChange lfcSE stat p padj",selected)
dmr = []
for rownum,row in enumerate(load(9).active.values,1):
    if isinstance(row[7],(int,float)):
        assert abs(row[5]-row[6]-row[7])<1e-12
        dmr.append((rownum,*row[:11]))
write("author_clta_regions.tsv","excel_row chr start end length nCG meanMethy1 meanMethy2 diffMethy areaStat areaStat_nCG nearest_gene",dmr)

fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11,5.2),layout="constrained")
numeric=[r for r in selected if isinstance(r[5],float)]
for i,r in enumerate(numeric):
    ax1.errorbar(r[5],i,xerr=r[6],fmt="o",ms=4,color="#17647c")
ax1.set_yticks(range(len(numeric)),[f"{r[2]} / {r[3]}" for r in numeric],fontsize=7)
ax1.invert_yaxis(); ax1.axvline(0,color=".5",lw=.7)
ax1.set_xlabel("Released log₂ fold change ± reported SE")
ax1.set_title("Table S1 · selected RNA fits")
ax2.scatter([r[5] for r in dmr],[-r[8]*100 for r in dmr],s=9,alpha=.45,color="#17647c")
target = next(r for r in dmr if r[-1]=="CLTA")
ax2.scatter(target[5],-target[8]*100,s=26,color="#a94025",label="CLTA")
ax2.axhline(0,color=".5",lw=.7); ax2.legend(frameon=False)
ax2.set(xlabel="CpGs per listed region",ylabel="Methylation difference (T − NT, points)",
        title="Table S2 · author-called CLTA experiment regions")
fig.savefig(out/"author_tables.png",dpi=180)

calls = defaultdict(lambda: defaultdict(dict))
centers={"CLTA":36190856,"DYNC2LI1":43774039}
with Path("analysis/research/runs/nu21_chromatin_v1/wgbs_sites.tsv").open() as f:
    for r in csv.DictReader(f,delimiter="\t"):
        g, arm, acc = (r[k] for k in ("locus","arm","accession"))
        pos, m, u = [int(r[k]) for k in ("source_position","methylated","unmethylated")]
        if abs(pos-centers[g])<=750 and m+u>=5:
            calls[g][(arm,acc)][(pos,r["strand"])]=m/(m+u)
common_rows=[]
for g,libs in calls.items():
    common = set.intersection(*(set(v) for v in libs.values()))
    assert common and len(libs)==6
    for (arm,acc),sites in libs.items():
        common_rows.append((g,arm,acc,len(common),mean(sites[k] for k in sorted(common))))
write("wgbs_common_calls.tsv","locus arm accession common_calls mean_fraction",common_rows)
