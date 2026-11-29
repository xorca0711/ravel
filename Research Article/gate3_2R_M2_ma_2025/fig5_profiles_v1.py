"""Display the Fig. 5A genes using public in-vitro tracks and fixed mm10 windows."""
import csv
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pyBigWig

from replay_v1 import DEPOSITS, MARKS, PAPER, metadata, write_table

out = Path(sys.argv[1])
with (PAPER / "source" / "intervals_v1.tsv").open() as source:
    bounds = {row["gene"]: row for row in csv.DictReader(source, delimiter="\t")}
genes = ("Tcf7", "Il10")
fig, axes = plt.subplots(3, 2, figsize=(10, 6), layout="constrained", sharey="row")
rows, totals = [], []
for n in range(7493071, 7493083):
    gsm = f"GSM{n}"
    meta = metadata(gsm)
    cohort, arm, mark, rep = meta["!Sample_title"].split("_")
    assert cohort == "TEX" and arm in ("sgscramble", "sgAcly")
    url = meta["!Sample_supplementary_file_1"].replace("ftp:", "https:")
    color = {"sgscramble": "#56697a", "sgAcly": "#087d81"}[arm]
    with pyBigWig.open(str(DEPOSITS / url.rsplit("/", 1)[1])) as bw:
        assert bw.isBigWig() and bw.chroms("chr1") == 195471971
        denominator = bw.header()["sumData"]
        assert denominator > 0
        for i, gene in enumerate(genes):
            row = bounds[gene]
            chrom = row["chrom"]
            start, end = int(row["start"]), int(row["end"])
            width = {"Tcf7": 250, "Il10": 50}[gene]
            x, y = [], []
            gene_sum = 0.
            for left in range(start, end, width):
                right = min(left + width, end)
                interval_total = bw.stats(chrom, left, right, type="sum", exact=True)[0]
                value = 1e9 * interval_total / (denominator * (right-left)) if interval_total is not None else None
                x.append((left + right) / 2000)
                y.append(value)
                gene_sum += interval_total or 0.0
                rows.append((gsm, arm, mark, rep, gene, chrom, left, right, denominator,
                             value, "covered" if value is not None else "no_coverage"))
            totals.append((gsm, arm, mark, rep, gene, 1e9 * gene_sum / (denominator * (end-start))))
            ax = axes[MARKS.index(mark), i]
            ax.plot(x, y, color=color, linestyle="-" if rep == "rep1" else "--",
                    label=f"{arm} {rep}", lw=1)
            ax.set_title(f"{gene} · {chrom}", loc="left")
            ax.grid(alpha=.15)
            if i == 0:
                ax.set_ylabel(mark)
for ax in axes[-1]:
    ax.set_xlabel("mm10 position (kb)", labelpad=4)
    ax.ticklabel_format(useOffset=False)
axes[0, 0].legend(frameon=False, fontsize=8, ncol=2)
fig.suptitle("In vitro exhausted CD8 cultures · GSE235005\nRelative signal per bp (10⁹ × bin mean / track sum)",
             fontweight="bold")
fig.savefig(out / "fig5_profiles.png", dpi=175)
write_table(out / "fig5_profiles.tsv", ["gsm", "arm", "mark", "replicate_label", "gene",
            "chrom", "start", "end", "sumData", "relative_signal_per_bp", "status"], rows)
write_table(out / "fig5_whole_gene.tsv", ["gsm", "arm", "mark", "replicate_label", "gene",
            "relative_signal_per_bp"], totals)
