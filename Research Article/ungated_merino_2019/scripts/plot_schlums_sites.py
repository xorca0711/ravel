"""Display the frozen Merino and Schlums contrasts on a common percentage-point scale."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


RUN = Path("analysis/research/runs/merino19_schlums_subset_v2")


def read_table(name):
    with (RUN / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    sites = read_table("site_comparison.tsv")
    donor_values = read_table("paired_beta.tsv")
    fig, axes = plt.subplots(1, 3, figsize=(13, 5.5), sharex=True)
    fig.subplots_adjust(left=0.09, right=0.99, top=0.78, bottom=0.20, wspace=0.46)
    fig.text(0.02, 0.96, "Methylation at shared NK-cell promoter CpGs", fontsize=17, weight="bold")
    for ax, gene in zip(axes, ("PDCD1", "LAG3", "TIGIT")):
        rows = [r for r in sites if r["gene"] == gene and r["coverage"] == "shared"]
        matches = sum(r["direction"] == "same" for r in rows)
        ax.set_title(f"{gene}   {matches}/{len(rows)} same direction", loc="left", fontsize=11)
        ax.axvline(0, color="#6e7882", ls=":", lw=1)
        for y, row in enumerate(rows):
            a, b = float(row["merino_pp"]), float(row["schlums_pp"])
            ax.plot([a, b], [y, y], color="#bac1c8", lw=1.2, zorder=1)
            points = [float(r["delta_pp"]) for r in donor_values if r["probe"] == row["probe"]]
            ax.scatter(points, [y-0.11, y, y+0.11], color="#939faa", s=16, zorder=2)
            ax.scatter(a, y, marker="s", color="#12675d", s=27, zorder=3)
            ax.scatter(b, y, marker="D", edgecolors="#a64617", facecolors="none", s=55, lw=1.5, zorder=4)
        ax.set_yticks(range(len(rows)), [r["probe"] for r in rows], fontsize=8)
        ax.set_ylim(len(rows)-0.5, -0.5)
        ax.tick_params(axis="y", length=0)
        ax.spines[["left","right","top"]].set_visible(False)
    handles = [Line2D([], [], ls="none", marker=m, color=c, markerfacecolor=fill, label=label)
               for m, c, fill, label in [("s","#12675d","#12675d","Merino · anti-NKG2C − isotype (7-donor median)"),
                                         ("D","#a64617","none","Schlums · adaptive − canonical (3-donor median)"),
                                         ("o","#939faa","#939faa","Individual Schlums donors")]]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.014,0.935), ncol=3, frameon=False, fontsize=9)
    fig.text(0.54, 0.072, "Within-donor methylation difference (percentage points)", ha="center", fontsize=11)
    fig.savefig(output / "subset_comparison.png", dpi=180, bbox_inches="tight", pad_inches=0.16)
    plt.close(fig)


if __name__ == "__main__":
    main()
