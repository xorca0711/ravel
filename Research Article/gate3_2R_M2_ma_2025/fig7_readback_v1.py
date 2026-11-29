"""Replot manually recorded Fig. 7 group-mean pixel heights, as panel readback."""
import csv
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from replay_v1 import PAPER, write_table

out = Path(sys.argv[1])
with (PAPER / "source/fig7_pixel_readback_v1.tsv").open() as handle:
    rows = list(csv.DictReader(handle, delimiter="\t"))
for row in rows:
    y, zero, ref, value = (float(row[key]) for key in
                           ("y_pixel", "baseline_y", "reference_y", "reference_value"))
    row["estimate"] = (zero-y)*value/(zero-ref)
write_table(out / "fig7_panel_readback.tsv",
            ("panel", "model", "endpoint", "arm", "approximate_group_mean"),
            [(row["panel"], row["model"], row["endpoint"], row["arm"], row["estimate"]) for row in rows])
fig, axes = plt.subplots(2, 3, figsize=(13, 6.4), layout="constrained")
panels = ("7A", "7C", "", "7E", "7F", "7G")
for ax, panel in zip(axes.flat, panels, strict=True):
    if not panel:
        ax.axis("off")
        continue
    values = [row for row in rows if row["panel"] == panel]
    y = list(range(len(values)))
    ax.barh(y, [row["estimate"] for row in values], color=["#56697a","#087d81","#9b7565","#404e83","#a29bb6"][:len(y)])
    ax.set_yticks(y, [row["arm"] for row in values], fontsize=8)
    ax.invert_yaxis()
    ax.set_title(f"{panel} · {values[0]['model']}", loc="left", fontweight="bold")
    ax.set_xlabel(values[0]["endpoint"])
    ax.grid(axis="x", alpha=.2)
fig.suptitle("Ma et al. Fig. 7 · approximate published group means", fontweight="bold")
fig.savefig(out / "fig7_readback.png", dpi=175)
