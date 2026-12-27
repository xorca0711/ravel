"""Ravel D. Defaults for new figures. Select the display from the unit and estimand."""
import json
from pathlib import Path

import matplotlib as mpl
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

STYLE = json.loads((Path(__file__).resolve().parents[1] / "config" / "figure_style_v1.json").read_bytes())
COLORS, SHAPES = STYLE["series"], STYLE["markers"]
INK, GRAY = STYLE["ink"], STYLE["secondary"]
DIVERGING = LinearSegmentedColormap.from_list("ravel_signed", STYLE["diverging"], N=257)
SEQUENTIAL = LinearSegmentedColormap.from_list("ravel_magnitude", ["white", COLORS[0]])


def use_style():
    mpl.rcParams.update({
        "font.family": STYLE["font"], "font.size": 9.7, "text.color": INK,
        "figure.facecolor": STYLE["surface"], "axes.facecolor": STYLE["surface"],
        "figure.figsize": (STYLE["width_inches"], 6), "axes.labelcolor": INK,
        "axes.titlesize": 10.5, "axes.titleweight": "bold", "axes.titlepad": 12,
        "axes.titlelocation": "left", "axes.edgecolor": STYLE["axis"], "axes.linewidth": .75,
        "axes.spines.right": False, "axes.spines.top": False, "axes.grid": False,
        "axes.prop_cycle": mpl.cycler(color=COLORS), "xtick.color": GRAY, "ytick.color": GRAY,
        "xtick.labelsize": 9, "ytick.labelsize": 9, "xtick.major.size": 3, "ytick.major.size": 3,
        "legend.frameon": False, "legend.fontsize": 9, "pdf.fonttype": 42,
        "svg.fonttype": "none", "svg.hashsalt": "ravel-d-v1", "savefig.dpi": STYLE["dpi"]
    })


def group_points(ax, position, values, series, *, unit, summary="none", independent=False,
                 source_sem=None, width=.21):
    """One visible unit per value. Supply a checked source SEM or confirm independent units."""
    v = np.asarray(values, dtype=float)
    if not unit.strip() or v.ndim != 1 or not len(v) or not np.isfinite(v).all():
        raise ValueError("Provide a named unit and finite observed values")
    if summary not in ("none", "mean", "mean_sem"):
        raise ValueError("Choose none, mean or mean_sem. Plot other estimands explicitly.")
    sem = None
    if summary == "mean_sem":
        if len(v) < 2 or not (independent or source_sem is not None):
            raise ValueError("SEM requires independent units or a reproducible source summary")
        sem = v.std(ddof=1) / np.sqrt(len(v))
        if source_sem is not None and not np.isclose(sem, source_sem, rtol=1e-6, atol=1e-7):
            raise ValueError("The SEM disagrees with the source")
    elif source_sem is not None:
        raise ValueError("Source SEM supplied for a panel without error bars")
    # Spread horizontally only. Leave the centre clear for the summary.
    x = np.linspace(-width, width, len(v)) if len(v) > 1 else np.array([0.])
    if summary != "none" and len(v) > 1:
        x = np.where(x < 0, .65*x-.35*width, .65*x+.35*width)
    ax.scatter(position+x, v, s=25, marker=SHAPES[series], color=COLORS[series],
               linewidths=.4, edgecolors="white", zorder=4)
    if summary != "none":
        ax.hlines(v.mean(), position-width*.47, position+width*.47, color=INK, lw=1.7, zorder=5)
    if sem is not None:
        ax.errorbar(position, v.mean(), yerr=sem, fmt="none", color=INK, lw=1.05,
                    capsize=2.9, capthick=1.05, zorder=3)


def paired_points(ax, rows):
    """One row per matched unit, columns in display order. Missing pairs stay unconnected."""
    a = np.asarray(rows, dtype=float)
    if a.ndim != 2 or not 2 <= a.shape[1] <= len(COLORS) or np.isinf(a).any():
        raise ValueError("Supply a matched unit-by-condition matrix, with NaN for missing values")
    ax.plot(np.arange(a.shape[1]), a.T, color=STYLE["axis"], alpha=.65, lw=.8)
    for i, col in enumerate(a.T):
        ax.scatter(np.full(len(col), i), col, color=COLORS[i], marker=SHAPES[i], s=24, zorder=3)


def export(figure, folder, stem):
    """Export a matched vector pair and 300-dpi preview. Keep all labels editable."""
    for ext, date in (("pdf", "CreationDate"), ("svg", "Date"), ("png", None)):
        filename = Path(folder) / f"{stem}.{ext}"
        if filename.exists():
            raise FileExistsError(filename)
        figure.savefig(filename, dpi=STYLE["dpi"], metadata={date: None} if date else {})
        if ext == "svg":
            lines = filename.read_bytes().splitlines()
            filename.write_bytes(b"\n".join(line.rstrip() for line in lines) + b"\n")
