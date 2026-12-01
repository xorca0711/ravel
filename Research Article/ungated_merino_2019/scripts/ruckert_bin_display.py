"""Rebin frozen 50-bp intervals to 150 bp without smoothing or pooling donors."""
import argparse
from collections import defaultdict
import csv
from pathlib import Path
from statistics import median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch


SOURCE = Path("analysis/research/runs/merino19_ruckert_atac_v1")
GENES = ("PDCD1", "LAG3", "TIGIT")


def read(name):
    with (SOURCE / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def save(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def rebin(rows, libs):
    groups = defaultdict(list)
    for row in rows:
        if row["background"] != "IL15":
            raise ValueError("Expected IL-15 alone for the locus track")
        groups[row["gene"], int(row["donor"]), row["peptide"]].append(row)
    out = []
    for (gene,donor,arm), parts in groups.items():
        parts.sort(key=lambda r:int(r["start0"]))
        for a,b in zip(parts, parts[1:]):
            if int(a["end0"]) != int(b["start0"]) or int(a["end0"])-int(a["start0"]) != 50:
                raise ValueError("Discontinuous fine-bin coverage")
        series = []
        for i in range(0,len(parts),3):
            block = parts[i:i+3]
            left,right = int(block[0]["start0"]),int(block[-1]["end0"])
            raw = sum(int(r["insertions"]) for r in block)
            cp100 = raw * 1e8 / (libs[donor,arm] * (right-left))
            series.append(dict(gene=gene,chrom=parts[0]["chrom"],start0=left,end0=right,
                               width_bp=right-left,donor=donor,peptide=arm,insertions=raw,
                               autosomal_insertions=libs[donor,arm],cpm_per_100bp=cp100))
        if sum(r["insertions"] for r in series) != sum(int(r["insertions"]) for r in parts):
            raise ValueError("Insertion total changed during rebinning")
        out.extend(series)
    if len(groups) != 12:
        raise ValueError("Expected three genes, two donors and two arms")
    return out


def show(path, coarse, windows, motifs):
    fig, axes = plt.subplots(3,2,figsize=(11,7.7),sharey="row")
    fig.subplots_adjust(left=0.105,right=0.99,top=0.79,bottom=0.105,hspace=0.72,wspace=0.13)
    fig.text(0.065,0.965,"NK-cell accessibility after 12 hours of NKG2C stimulation",fontsize=17,weight="bold")
    fig.text(0.066,0.929,"IL-15 alone   ·   150-bp bins   ·   one donor per column",fontsize=10,color="#405363")
    legend=[Patch(color="#aebbc5",label="Control peptide (PQS)"),
            Line2D([],[],color="#087565",lw=2,label="Activating peptide (LFL)"),
            Line2D([],[],marker="|",ls="none",color="#546575",label="CpG"),
            Line2D([],[],marker="v",ls="none",color="#a84c1e",label="NFATC2 motif"),
            Line2D([],[],marker="^",ls="none",color="#6c50a2",label="FOS::JUN motif")]
    fig.legend(handles=legend,loc="upper left",bbox_to_anchor=(0.057,0.911),ncol=5,frameon=False,fontsize=9)
    for row,gene in enumerate(GENES):
        gene_rows=[r for r in coarse if r["gene"]==gene]
        low=min(r["start0"] for r in gene_rows);high=max(r["end0"] for r in gene_rows)
        chrom=gene_rows[0]["chrom"]
        ymax=max(r["cpm_per_100bp"] for r in gene_rows)*1.12 or 1
        for col,donor in enumerate((1,2)):
            ax=axes[row,col]
            ax.set_title(f"{gene}   ·   Donor {donor}",loc="left",fontsize=11,weight="bold",pad=12)
            for arm in ("PQS","LFL"):
                series=sorted((r for r in gene_rows if r["donor"]==donor and r["peptide"]==arm),
                              key=lambda r:r["start0"])
                edges=np.array([r["start0"]-low for r in series]+[high-low])/1000
                ax.stairs([r["cpm_per_100bp"] for r in series],edges,fill=arm=="PQS",
                          color="#aebbc5" if arm=="PQS" else "#087565",lw=1 if arm=="PQS" else 1.9,
                          baseline=0 if arm=="PQS" else None)
            for x in {int(r["hg38_pos1"])-1 for r in windows if r["gene"]==gene}:
                ax.scatter((x-low)/1000,1.015,marker="|",s=40,color="#546575",transform=ax.get_xaxis_transform(),clip_on=False)
            for name,marker,c in (("NFATC2","v","#a84c1e"),("FOS::JUN","^","#6c50a2")):
                xs={(int(r["start0"])+3-low)/1000 for r in motifs if r["gene"]==gene and r["motif"]==name}
                ax.scatter(sorted(xs),[1.065]*len(xs),marker=marker,s=19,color=c,transform=ax.get_xaxis_transform(),clip_on=False)
            ax.set(xlim=(0,(high-low)/1000),ylim=(0,ymax))
            ax.spines[["top","right"]].set_visible(False)
            ax.tick_params(labelsize=8)
            ax.set_xlabel(f"kb from {chrom}:{low:,} (hg38)",fontsize=8)
    fig.text(0.026,0.47,"ATAC insertions per million autosomal insertions per 100 bp",
             rotation=90,ha="center",va="center",fontsize=10)
    fig.savefig(path,dpi=170,bbox_inches="tight",pad_inches=0.2);plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    out=parser.parse_args().output
    fine=read("track_bins.tsv")
    libs={(int(r["donor"]),r["peptide"]):int(r["autosomal_insertions"])
          for r in read("donor_coverage.tsv") if r["background"]=="IL15"}
    coarse=rebin(fine,libs)
    save(out/"bins_150bp.tsv",coarse)
    stats=[]
    for width,records in ((50,fine),(150,coarse)):
        for gene in ("all",*GENES):
            counts=[int(r["insertions"]) for r in records if (gene=="all" or r["gene"]==gene)
                    and int(r["end0"])-int(r["start0"])==width]
            stats.append(dict(bin_bp=width,gene=gene,full_bin_observations=len(counts),
                              zero=sum(x==0 for x in counts),median=median(counts),maximum=max(counts)))
    save(out/"bin_support.tsv",stats)
    show(out/"donor_tracks.png",coarse,read("window_counts.tsv"),read("motif_matches.tsv"))


if __name__ == "__main__":
    main()
