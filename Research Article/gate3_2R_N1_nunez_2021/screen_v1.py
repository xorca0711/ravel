"""Replot published phenotype scores and calculate descriptive threshold counts."""
import csv
import math
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import openpyxl

out = Path(sys.argv[1])
source = Path("raw_data/NU21/NIHMS1685643-supplement-10.xlsx")
book = openpyxl.load_workbook(source, read_only=True, data_only=True)
sheet = book["Phenotype scores"]
lines = sheet.iter_rows(values_only=True)
for _ in range(3):
    next(lines)
header = next(lines)
assert header[2:13] == ("CRISPRoff-Rep1","CRISPRoff Rep2","CRISPRoff mut Rep1",
                          "CRISPRoff mut Rep2","gene","source_A","CRISPRoff_average",
                          "mutant_average","CpG","hit_and_run_hit","mutant_hit")
counts = Counter()
named = {"CALD1","CLTA","DYNC2LI1","LAMP2","MYL6","VPS25"}
plot = {True:([],[]), False:([],[])}
with (out/"phenotypes.tsv").open("w") as f:
    w = csv.writer(f,delimiter="\t",lineterminator="\n")
    w.writerow(["excel_row","gene","source_A","off_rep1","off_rep2","mut_rep1","mut_rep2",
                "off_mean","mut_mean","annotated_CGI","off_hit_author","mut_hit_author","class_at_minus_0.2"])
    for i,row in enumerate(lines,5):
        _,_,a,b,c,d,gene,design,off,mut,cgi,oh,mh = row
        if gene is None:
            continue
        if design == "negative_control" or not all(isinstance(v,(int,float)) and math.isfinite(v) for v in (off,mut)) or type(cgi) is not bool:
            counts[("excluded","control or incomplete")] += 1
            continue
        assert math.isclose((a+b)/2,off,abs_tol=1e-12)
        assert math.isclose((c+d)/2,mut,abs_tol=1e-12)
        cls = ("both" if mut<=-.2 else "off only") if off<=-.2 else ("mutant only" if mut<=-.2 else "neither")
        counts[(str(cgi),cls)] += 1
        w.writerow([i,gene,design,a,b,c,d,off,mut,cgi,oh,mh,cls])
        plot[cgi][0].append(mut); plot[cgi][1].append(off)
        if gene in named:
            print(gene,i,cgi,off,mut,cls)
with (out/"threshold_counts.tsv").open("w") as f:
    w = csv.writer(f,delimiter="\t",lineterminator="\n")
    w.writerow(["annotated_CGI","class_at_minus_0.2","rows"])
    w.writerows((cgi,cls,n) for (cgi,cls),n in sorted(counts.items()))
fig,ax = plt.subplots(figsize=(6,5),layout="constrained")
for flag,color,label in [(True,"#66849a","Annotated CGI"),(False,"#bd4e30","No annotated CGI")]:
    ax.scatter(*plot[flag],s=4,alpha=.28,color=color,label=label)
ax.axhline(-.2,color=".55",lw=.75)
ax.axvline(-.2,color=".55",lw=.75)
ax.set(xlabel="Mutant mean γ",ylabel="CRISPRoff mean γ",
       title="Growth-screen depletion · author-processed scores")
ax.legend(frameon=False)
fig.savefig(out/"growth_screen.png",dpi=180)
