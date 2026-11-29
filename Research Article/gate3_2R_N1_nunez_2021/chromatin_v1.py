"""Local replay of author-processed ChIP signal and per-CpG WGBS calls."""
import csv
import gzip
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pyBigWig

root = Path("raw_data/NU21")
out = Path(sys.argv[1])
colors = {"T":"#b84923", "NT":"#126d86", "WT":"#707070",
          "sgRNA-A":"#b84923", "sgRNA-B":"#805a92"}
with (out/"chip_bins.tsv").open("w") as handle:
    table = csv.writer(handle, delimiter="\t", lineterminator="\n")
    table.writerow("accession editor day guide chr start0 end0 covered_bp mean_signal".split())
    fig, axes = plt.subplots(2, 2, figsize=(10,6), layout="constrained", sharex=True, sharey=True)
    for path in sorted(root.glob("*.bw")):
        accession, _, editor, day, guide = path.stem.split("_")[:5]
        if path.stem.endswith("_Input"):
            continue
        with pyBigWig.open(str(path)) as bw:
            assert bw.chroms("chr1") == 249250621
            start, end = 149848200, 149868200
            values = np.array(bw.values("chr1", start, end, numpy=True)).reshape(-1, 100)
        bp = np.isfinite(values).sum(axis=1)
        bins = np.divide(np.nansum(values, axis=1), bp, out=np.full(len(bp), np.nan), where=bp>0)
        starts = np.arange(start, end, 100)
        for a, b, signal in zip(starts, bp, bins, strict=True):
            table.writerow([accession, editor, day, guide, "chr1", a, a+100, b, signal])
        ax = axes[["Off","Mut"].index(editor), ["Day5","Day30"].index(day)]
        ax.plot((starts+50-149858231)/1000, bins, label=guide, color=colors[guide], lw=1)
        ax.set_title(f"{editor} · {day}"); ax.axvline(0, color="0.6", lw=.6)
    for ax in axes.flat:
        ax.legend(frameon=False, fontsize=8)
    fig.supxlabel("kb from HIST2H2BE annotated 5′ gene boundary (hg19)")
    fig.supylabel("H3K9me3 · mean deposited signal per 100 bp")
    fig.savefig(out/"chip.png", dpi=180)

with (out/"wgbs_sites.tsv").open("w") as handle, (out/"wgbs_promoters.tsv").open("w") as summary:
    table = csv.writer(handle, delimiter="\t", lineterminator="\n")
    stats = csv.writer(summary, delimiter="\t", lineterminator="\n")
    table.writerow("accession locus arm replicate chr source_position strand methylated unmethylated".split())
    stats.writerow("accession locus arm replicate calls_ge5 methylated unmethylated read_weighted_fraction mean_call_fraction".split())
    fig, axes = plt.subplots(2, 3, figsize=(12,6), sharex="row", sharey=True, layout="constrained")
    panels = [("CLTA","chr9",36190856,27500), ("DYNC2LI1","chr2",43774039,5000)]
    for path in sorted(root.glob("*.call.txt.gz")):
        accession, _, locus, arm, rep = path.name.split(".")[0].split("_")
        row = [p[0] for p in panels].index(locus)
        _, chrom, tss, radius = panels[row]
        # The release has no genomic index. Stream one file at a time, retaining the declared window.
        with subprocess.Popen(["gzip","-dc",str(path)], stdout=subprocess.PIPE) as gz:
            result = subprocess.run(["awk","-v",f"c={chrom}","-v",f"l={tss-radius}","-v",f"h={tss+radius}",
                                     '$1==c && $2>=l && $2<=h',], stdin=gz.stdout,
                                    capture_output=True, text=True, check=True)
            if gz.wait():
                raise ValueError(f"Invalid compressed source: {path}")
        sites = []
        for line in result.stdout.splitlines():
            c, pos, strand, context, m, u = line.split()
            assert c == chrom and context == "CG"
            pos,m,u = int(pos),int(m),int(u)
            table.writerow([accession,locus,arm,rep,c,pos,strand,m,u])
            if m+u >= 5:
                sites.append((pos,m,u))
        assert sites, accession
        bases,m,u = np.array(sites).T
        frac = m/(m+u)
        ax = axes[row,["WT","NT","T"].index(arm)]
        ax.scatter((bases-tss)/1000,frac,s=3,alpha=.22,color=colors[arm],
                   marker="." if rep=="Rep1" else "x")
        ax.set_title(f"{locus} · {arm}"); ax.axvspan(-.75,.75,color="0.8",alpha=.18)
        within = np.abs(bases-tss)<=750
        pm,pu = m[within].sum(),u[within].sum()
        stats.writerow([accession,locus,arm,rep,within.sum(),pm,pu,
                        pm/(pm+pu),frac[within].mean()])
    fig.supxlabel("kb from annotated 5′ gene boundary (hg38)")
    fig.supylabel("Methylated fraction per deposited call · depth ≥ 5")
    fig.savefig(out/"wgbs.png", dpi=180)
