"""Measure donor-paired NK accessibility and annotate prespecified reference motifs."""
import argparse
from bisect import bisect_left
from collections import Counter, defaultdict
import csv
import gzip
from itertools import product
import json
import math
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from ruckert_regions import RAW, regions

GENES = ("PDCD1", "LAG3", "TIGIT")
PEPTIDES = ("PQS", "LFL")
DONORS = (1, 2)
CONTEXTS = ("IL15", "IL15+IL12+IL18")
AUTOSOMES = {f"chr{i}".encode() for i in range(1, 23)}
PROFILES = ("MA0152.1", "MA0099.2")


def write_table(path, rows, fields=None):
    with path.open("w", encoding="utf-8", newline="") as h:
        out = csv.DictWriter(h, fields or list(rows[0]), delimiter="\t", lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def sample_groups():
    with gzip.open(RAW / "hashtags.csv.gz", "rt") as h:
        records = list(csv.DictReader(h))
    hashtags = {r[""]: r["x"] for r in records}
    if len(hashtags) != len(records):
        raise ValueError("Duplicate hashtag barcode")
    with gzip.open(RAW / "final_barcodes.csv.gz", "rt") as h:
        final = [r["x"] for r in csv.DictReader(h)]
    if len(final) != 9543 or len(set(final)) != len(final):
        raise ValueError("Unexpected final barcode inventory")
    groups = {}
    for barcode in final:
        m = re.fullmatch(r"(LFL|PQS)(_12-18)?CMVneg([12])", hashtags[barcode])
        if not m:
            raise ValueError("Unresolved donor or treatment")
        groups[barcode.encode()] = (int(m[3]), CONTEXTS[bool(m[2])], m[1])
    if len(set(groups.values())) != 8:
        raise ValueError("Incomplete donor-by-condition grid")
    return groups


def count_cuts(groups, loci):
    # Keep only the three compact promoter spans in memory.
    spans = {}
    for gene in GENES:
        points = [(chrom, pos) for g, chrom, _, pos in loci.values() if g == gene]
        chrom, positions = points[0][0], [pt[1] for pt in points]
        spans[chrom.encode()] = (min(positions)-250, max(positions)+251)
    totals, at = Counter(), defaultdict(Counter)
    seen = set()
    with gzip.open(RAW / "aggr_fragments.tsv.gz", "rb") as h:
        for line in h:
            if line.startswith(b"#"):
                continue
            chrom, left, right, barcode, _ = line.split(b"\t", 4)
            if chrom not in AUTOSOMES or barcode not in groups:
                continue
            group = groups[barcode]
            seen.add(barcode)
            totals[group] += 2
            if chrom in spans:
                low, high = spans[chrom]
                a, b = int(left), int(right)-1
                for cut in (a, b):
                    if low <= cut < high:
                        at[(chrom.decode(), group)][cut] += 1
    if seen != groups.keys() or min(totals.values()) <= 0:
        raise ValueError("Final barcodes lack usable autosomal fragments")
    return totals, at


def motif_catalog(name):
    obj = json.loads((RAW / (name+".json")).read_text())
    matrix = np.array([obj["pfm"][base] for base in "ACGT"], dtype=float).T + 0.5
    pwm = np.log2(4 * matrix / matrix.sum(axis=1, keepdims=True))
    width = len(pwm)
    if width != 7 or obj["matrix_id"] != name:
        raise ValueError("Unexpected motif definition")
    scores = {}
    for seq in product(range(4), repeat=width):
        word = "".join("ACGT"[i] for i in seq)
        scores[word] = round(sum(pwm[j,base] for j,base in enumerate(seq)), 9)
    sorted_scores = sorted(scores.values())
    return {word for word,score in scores.items()
            if (len(scores)-bisect_left(sorted_scores,score))/len(scores) <= 0.001}


def reference_motifs(loci):
    names = {"MA0152.1":"NFATC2", "MA0099.2":"FOS::JUN"}
    catalogs = {name:motif_catalog(name) for name in PROFILES}
    reverse = str.maketrans("ACGT","TGCA")
    hits, refs = [], {}
    for gene in GENES:
        chrom = next(c for g,c,_,_ in loci.values() if g == gene)
        header, seq = (RAW / (chrom+".fa")).read_text().splitlines()
        m = re.fullmatch(r">hg38:(chr\d+):(\d+)-(\d+)",header)
        if not m or m[1] != chrom or len(seq) != int(m[3])-int(m[2]):
            raise ValueError("Incorrect reference span")
        start = int(m[2])
        centers = [p for g,_,_,p in loci.values() if g == gene]
        if start != min(centers)-250 or start+len(seq) != max(centers)+251:
            raise ValueError("Unexpected promoter sequence limits")
        refs[gene] = (chrom,start,start+len(seq))
        for i in range(len(seq)-6):
            left = start+i
            probes = [p for p,(g,_,_,center) in loci.items()
                      if g == gene and center-250 <= left and left+7 <= center+251]
            if not probes:
                continue
            word = seq[i:i+7]
            for matrix, catalog in catalogs.items():
                for strand, oriented in (("+",word),("-",word.translate(reverse)[::-1])):
                    if oriented in catalog:
                        hits.append(dict(gene=gene,chrom=chrom,start0=left,end0=left+7,strand=strand,
                                         matrix=matrix,motif=names[matrix],word=oriented,probes=",".join(probes)))
    return hits, refs


def summarize(loci, totals, cuts):
    measures, effects = [], []
    for probe,(gene,chrom,old,pos) in loci.items():
        levels = {}
        for group, denominator in sorted(totals.items()):
            donor, ctx, peptide = group
            count = sum(n for x,n in cuts[(chrom,group)].items() if pos-250 <= x < pos+251)
            cpm = count * 1e6 / denominator
            levels[group] = cpm
            measures.append(dict(gene=gene,probe=probe,chrom=chrom,hg19_pos1=old+1,hg38_pos1=pos+1,
                                 start0=pos-250,end0=pos+251,donor=donor,background=ctx,peptide=peptide,
                                 insertions=count,autosomal_insertions=denominator,cpm=cpm))
        for ctx in CONTEXTS:
            for donor in DONORS:
                control, exposed = (levels[donor,ctx,arm] for arm in PEPTIDES)
                effects.append(dict(gene=gene,probe=probe,donor=donor,background=ctx,
                                    control_cpm=control,stimulated_cpm=exposed,difference_cpm=exposed-control))
    return measures, effects


def plot_windows(path, loci, effects):
    keys = [p for g in GENES for p,r in loci.items() if r[0]==g]
    lookup = {(r["probe"],r["background"],r["donor"]):r for r in effects}
    arrays = [np.array([[lookup[p,c,d][metric] for c in CONTEXTS for d in DONORS] for p in keys])
              for metric in ("control_cpm","difference_cpm")]
    fig, axes = plt.subplots(1,2,figsize=(9.0,7.5),layout="constrained")
    for i,(ax,values,title,cmap) in enumerate(zip(axes,arrays,("Control accessibility","Activating − control peptide"),("YlGnBu","RdBu_r"))):
        upper = max(0.001, np.max(np.abs(values)))
        im = ax.imshow(values,aspect="auto",cmap=cmap,vmin=-upper if i else 0,vmax=upper)
        ax.set_title(title,fontsize=12)
        ax.set_xticks(range(4),["D1","D2","D1","D2"])
        ax.set_xlabel("IL-15                 + IL-12/18")
        ax.set_yticks(range(len(keys)),[f"{loci[p][0]}   {p}" for p in keys] if not i else [])
        for boundary in (5.5,13.5):
            ax.axhline(boundary,color="gray",lw=0.7)
        ax.axvline(1.5,color="gray",lw=0.7)
        fig.colorbar(im,ax=ax,orientation="horizontal",shrink=0.88,label="Insertions per million autosomal insertions")
    fig.suptitle("12-hour NK-cell accessibility at the 18 shared CpG windows")
    fig.savefig(path,dpi=165,bbox_inches="tight"); plt.close(fig)


def plot_tracks(path, refs, loci, hits, totals, cuts):
    fig, axes = plt.subplots(3,1,figsize=(10,8),layout="constrained")
    bins_out = []
    for ax,gene in zip(axes,GENES):
        chrom,low,high = refs[gene]
        for peptide,color in zip(PEPTIDES,("#7b838c","#087969")):
            points,counts = [],[]
            for a in range(low,high,50):
                b = min(a+50,high)
                donor_levels = []
                for donor in DONORS:
                    grp=(donor,CONTEXTS[0],peptide)
                    n=sum(cuts[(chrom,grp)].get(x,0) for x in range(a,b))
                    level=1e6*n/totals[grp]
                    donor_levels.append(level)
                    bins_out.append(dict(gene=gene,chrom=chrom,start0=a,end0=b,donor=donor,
                                         background=CONTEXTS[0],peptide=peptide,insertions=n,cpm=level))
                points.append((a+b)/2-low);counts.append(np.mean(donor_levels))
            ax.plot(points,counts,color=color,lw=1.5,label=peptide)
        ax.set_title(f"{gene}   ·   {chrom}:{low:,}–{high:,} (hg38)",loc="left",fontsize=10)
        ax.set_ylabel("Cuts / million")
        for gene_name,_,_,pos in loci.values():
            if gene_name==gene: ax.axvline(pos-low,color="#8c9aab",alpha=0.28,lw=1)
        for label,style,color in (("NFATC2","v","#a14317"),("FOS::JUN","^","#5f49a0")):
            xs=sorted({r["start0"]+3-low for r in hits if r["gene"]==gene and r["motif"]==label})
            ax.scatter(xs,[0.96 if label=="NFATC2" else 0.88]*len(xs),transform=ax.get_xaxis_transform(),
                       marker=style,c=color,s=26,label=label+" sequence match")
        ax.set_xlim(0,high-low);ax.spines[["top","right"]].set_visible(False)
    axes[0].legend(fontsize=8,ncol=2,loc="upper right",framealpha=0.85)
    axes[-1].set_xlabel("Base pairs from the left edge of each plotted interval")
    fig.suptitle("NK ATAC insertion profiles in IL-15\nTwo-donor mean per 50-bp bin · vertical lines mark CpGs")
    fig.savefig(path,dpi=165,bbox_inches="tight");plt.close(fig)
    return bins_out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    output=parser.parse_args().output
    loci=regions();groups=sample_groups()
    totals,cuts=count_cuts(groups,loci)
    hits,refs=reference_motifs(loci)
    measures,effects=summarize(loci,totals,cuts)
    write_table(output/"window_counts.tsv",measures)
    write_table(output/"paired_accessibility.tsv",effects)
    write_table(output/"motif_matches.tsv",hits, ["gene","chrom","start0","end0","strand","matrix","motif","word","probes"])
    cell_counts=Counter(groups.values())
    write_table(output/"donor_coverage.tsv",[dict(donor=d,background=c,peptide=p,cells=cell_counts[d,c,p],
                autosomal_insertions=n) for (d,c,p),n in sorted(totals.items())])
    plot_windows(output/"atac_windows.png",loci,effects)
    bins=plot_tracks(output/"motif_tracks.png",refs,loci,hits,totals,cuts)
    write_table(output/"track_bins.tsv",bins)


if __name__ == "__main__":
    main()
