"""Render the frozen ATAC profiles and motif positions with a shared figure legend."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


RUN = Path("analysis/research/runs/merino19_ruckert_atac_v1")


def read(name):
    with (RUN/name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    bins = read("track_bins.tsv")
    windows = read("window_counts.tsv")
    hits = read("motif_matches.tsv")
    colors = {"PQS":"#6d7883","LFL":"#047967","NFATC2":"#a64519","FOS::JUN":"#684c9a"}
    fig, axes = plt.subplots(3, 1, figsize=(10,8))
    fig.subplots_adjust(left=0.085,right=0.98,top=0.82,bottom=0.08,hspace=0.65)
    fig.suptitle("ATAC insertion profiles around the shared CpGs", fontsize=17, y=0.985)
    handles = [Line2D([],[],color=colors["PQS"],label="Control peptide (PQS)"),
               Line2D([],[],color=colors["LFL"],label="Activating peptide (LFL)"),
               Line2D([],[],color="#b9c1c9",marker="|",ls="none",label="CpG"),
               Line2D([],[],color=colors["NFATC2"],marker="v",ls="none",label="NFATC2 motif"),
               Line2D([],[],color=colors["FOS::JUN"],marker="^",ls="none",label="FOS::JUN motif")]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.51,0.947), ncol=5,
               columnspacing=1.25, frameon=False, fontsize=8.6)
    for ax,gene in zip(axes,("PDCD1","LAG3","TIGIT")):
        region = [r for r in bins if r["gene"] == gene]
        low = min(int(r["start0"]) for r in region)
        high = max(int(r["end0"]) for r in region)
        chrom = region[0]["chrom"]
        for p in {int(r["hg38_pos1"])-1 for r in windows if r["gene"] == gene}:
            ax.axvline(p-low, color="#c1cad2", lw=1, alpha=0.75,zorder=0)
        for peptide in ("PQS","LFL"):
            by_bin = defaultdict(list)
            for r in region:
                if r["peptide"] == peptide:
                    mid = (int(r["start0"])+int(r["end0"]))/2 - low
                    by_bin[mid].append(float(r["cpm"]))
            if any(len(values) != 2 for values in by_bin.values()):
                raise ValueError("Expected the two donor CPM values per bin")
            x = sorted(by_bin)
            ax.plot(x,[mean(by_bin[i]) for i in x],lw=1.7,color=colors[peptide])
        ax.margins(y=0.12)
        for label,marker in (("NFATC2","v"),("FOS::JUN","^")):
            x = sorted({int(r["start0"])+3-low for r in hits if r["gene"]==gene and r["motif"]==label})
            ax.scatter(x,[1.035]*len(x),transform=ax.get_xaxis_transform(),clip_on=False,
                       marker=marker,s=23,color=colors[label],zorder=3)
        ax.set_xlim(0,high-low); ax.set_ylabel("Cuts / million")
        ax.set_title(f"{gene}     {chrom}:{low:,}–{high:,} (hg38)",loc="left",fontsize=10,pad=12)
        ax.spines[["top","right"]].set_visible(False)
    axes[-1].set_xlabel("Base pairs from the left edge of the plotted interval")
    fig.savefig(output/"motif_tracks.png",dpi=170,bbox_inches="tight",pad_inches=0.15)
    plt.close(fig)


if __name__ == "__main__":
    main()
