"""Phase 10. Calibration, compartment support, relative ATAC ranks and clinical bounds."""
from pathlib import Path
import sys
import json

import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
import pandas as pd


R = Path("analysis/research/runs")
S = R / "dv26_tenskin_v2"
C = R / "dv26_tencontext_v1"
pal = json.loads(Path("analysis/config/palette.json").read_bytes())
blue, red, green, gold = pal["categorical"].values()
ink, sub, grid = pal["ink"], pal["ink_2"], pal["grid"]
mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "pdf.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .8,
    "axes.edgecolor": pal["axis"], "xtick.color": sub, "ytick.color": sub,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "axes.labelcolor": ink,
    "text.color": ink, "legend.frameon": False, "legend.fontsize": 9,
    "svg.fonttype": "none", "svg.hashsalt": "di26_ten", "axes.axisbelow": True})


def get(base, name):
    return pd.read_csv(base / (name + ".tsv"), sep="\t")


def head(ax, label):
    ax.set_title(label, loc="left", fontsize=11, fontweight="bold", pad=12)


def caption(f, n, title, lines):
    f.text(.09, .125, f"Figure {n}.  {title}", fontsize=11, fontweight="bold")
    for i, line in enumerate(lines):
        f.text(.09, .095 - .022*i, line, fontsize=9, color=sub)


def page():
    f, axes = plt.subplots(2, 2, figsize=(11.4, 8.15))
    f.subplots_adjust(left=.11, right=.964, bottom=.245, top=.935, wspace=.42, hspace=.65)
    return f, axes.flatten()


def context():
    x = get(C, "context")
    t = get(C, "tewl")
    v = get(C, "bounds")
    np.testing.assert_allclose(x.fraction, x.as_large / x.n)
    assert (v.lower == np.maximum(0, v.above_baseline - v.normalized + v.easi75 - v.n)).all()
    assert (v.upper == np.minimum(v.easi75, v.above_baseline - v.normalized)).all()
    f, (a, b, c, d) = page()
    head(a, "A   Mouse Wtap accessibility by day")
    head(b, "B   Other regions with shifts at least as large")
    head(c, "C   Skin water loss relative to two references")
    head(d, "D   Responders without recorded normalization")
    a.axhline(0, color=sub, lw=.8, ls="--")
    c.axvline(0, color=sub, lw=.8, ls="--")
    for i, color in enumerate([blue, red]):
        subtable = x.loc[x.flank == 1000*(i+1)].set_index("stratum")
        heights = subtable.loc["all", ["D6", "D30", "D180"]].to_numpy(dtype=float)
        label = f"±{i+1} kb"
        a.bar(np.arange(3) + (i-.5)*.33, heights, width=.31, color=color, label=label)
        y = np.arange(2) + (i-.5)*.32
        values = subtable.loc[["all", "decile"], "fraction"] * 100
        b.barh(y, values, color=color, label=label, height=.29)
        for pos, val in zip(y, values):
            b.text(val+.6, pos, f"{val:.1f}%", va="center", fontsize=9)
        u = t.loc[t.comparator == ["nonlesional", "healthy"][i]].set_index("week").loc[[0, 16]]
        c.hlines(y, u.lower, u.upper, color=color, lw=1.8)
        c.scatter(u.difference, y, color=color, s=32, marker=["o", "s"][i],
                  label=["Nonlesional", "Healthy"][i])
    a.set(xticks=[0, 1, 2], xticklabels=["Day 6", "Day 30", "Day 180"],
          ylabel="History − control rank (pp)", ylim=(-3.1, 6.4))
    a.legend(loc="upper center", ncol=2)
    b.set(yticks=[0, 1], yticklabels=["All other\nregions", "Same rank\ndecile"],
          xlabel="Reference regions (%)", xlim=(0, 36), ylim=(1.57, -.8))
    b.legend(loc="upper center", ncol=2)
    c.set(yticks=[0, 1], yticklabels=["Baseline", "Week 16"], xlabel="Lesional − reference TEWL (g/m²/h)",
          xlim=(-5.5, 49), ylim=(1.58, -.88))
    c.legend(loc="upper center", ncol=2)
    for j, row in enumerate(v.itertuples()):
        lo, hi = 100*row.lower_fraction, 100*row.upper_fraction
        d.hlines(j, lo, hi, color=blue, lw=2.5)
        d.scatter([lo, hi], [j, j], color=blue, s=28)
        d.text(5, j, f"{row.lower}–{row.upper} of {row.easi75}", va="center", size=9.5)
    d.set(yticks=np.arange(3), yticklabels=[f"Week {i}" for i in v.week], ylim=(2.53, -.53),
          xticks=np.arange(0, 101, 20), xlim=(0, 104), xlabel="Possible share of EASI75 responders (%)")
    caption(f, 23, "What the mouse chromatin and human barrier comparisons can establish", [
        "A–B  Naik et al. Mouse ATAC percentile points (pp). B compares absolute day 30 shifts with all other windows and those in the same rank decile.",
        "C  Phase IV dupilumab study, Fig. 2B. Lesional differences in transepidermal water loss (TEWL) with published 95% confidence intervals.",
        "D  Ferrucci et al. Bounds from reported counts for initially high TEWL without documented normalization among EASI75 responders.",
        "EASI75 denotes ≥75% improvement in Eczema Area and Severity Index. D shows logical bounds. C and D use separate cohorts without linked WTAP."])
    return f


def skin():
    cal = get(S, "calibration")
    con = get(S, "contrasts")
    comp = get(S, "compartments")
    atlas = cal.loc[(cal.cohort == "atlas") & cal.group.isin(["neither", "both"])].copy()
    assert len(atlas) == 24 and ((atlas.KC4 + atlas.KC5) <= atlas.cells).all()
    f, (a, b, c, d) = page()
    head(a, "A   Which cells carry the marker pattern?")
    head(b, "B   Marker-group coverage in treated skin")
    head(c, "C   Detection in the relevant compartment")
    head(d, "D   Samples with enough cells to compare")
    for i, (k, mark, color) in enumerate([("KC4", "o", blue), ("KC5", "s", red)]):
        for j, (group, site) in enumerate([("neither", "NL"), ("neither", "LS"),
                                          ("both", "NL"), ("both", "LS")]):
            v = atlas.loc[(atlas.group == group) & (atlas.site == site)]
            prop = (100*v[k] / v.cells.replace(0, np.nan)).dropna()
            pos = j + (i-.5)*.32
            a.scatter(pos + np.linspace(-.07,.07,len(prop)), prop, marker=mark, s=19,
                      facecolor="white", edgecolor=color, label=k if j == 0 else None)
            if len(prop):
                a.hlines(np.median(prop), pos-.13, pos+.13, lw=2, color=color)
    a.set(xticks=range(4), xticklabels=["Neither\nNL", "Neither\nLS", "Both\nNL", "Both\nLS"],
          xlim=(-.55, 3.55), ylim=(-4, 121), yticks=range(0,101,25), ylabel="Cells with atlas label (%)")
    a.legend(loc="upper center", ncol=2)
    periods = ["Dupilumab (16 weeks)", "Dupilumab (1 year)"]
    sm = con.loc[(con.cohort == "skin") & con.site.isin(periods) & (con.gene == "WTAP")].copy()
    assert len(sm) == 18
    b.axvline(20, color=sub, lw=.85, ls="--")
    for tick, (mode, color, label, mark) in enumerate([("all", blue, "Unmatched", "o"),
                                                       ("matched", red, "Depth matched", "s")]):
        for idx, period in enumerate(periods):
            part = sm.loc[(sm.site == period) & (sm["mode"] == mode)]
            support = part[["neither_n", "both_n"]].min(axis=1)
            assert (part.difference.notna() == (support >= 20)).all()
            b.scatter(support, idx + (tick-.5)*.32 + np.linspace(-.09, .09, len(support)),
                      marker=mark, color=color, s=22, label=label if idx == 0 else None)
    b.set(xlim=(-2, max(25, 1.07*sm[["neither_n", "both_n"]].min(axis=1).max())),
          yticks=[0, 1], yticklabels=["16 weeks", "1 year"], ylim=(1.54, -.87),
          xlabel="Cells in the smaller marker group")
    b.legend(ncol=2, loc="upper center", columnspacing=.65, handletextpad=.3)
    factors = ["WTAP", "CCL27", "S100A9", "IL13", "CCL17", "CCL22", "POSTN"]
    samples = comp.loc[comp.exposure.isin(periods) & (comp.cutoff == 2)].copy()
    for j, period in enumerate(periods):
        z = samples.loc[samples.exposure == period]
        out = []
        for gene in factors:
            valid = z.loc[(z.gene == gene) & (z.cells >= 20)]
            out.append((int((valid.detected > 0).sum()), len(valid)))
        for idx, (n, den) in enumerate(out):
            c.text(idx, j, f"{n}/{den}" if den else "—", ha="center", va="center",
                   color=ink if n else sub, fontsize=10, fontweight="bold" if n else "normal")
    c.set(xticks=range(7), xticklabels=factors, xlim=(-.5, 6.5), yticks=[0,1],
          yticklabels=["16 weeks","1 year"], ylim=(1.62,-.85))
    c.tick_params(axis="x", rotation=40, labelsize=8.5)
    c.axvline(2.5, color=grid, lw=1)
    c.axvline(5.5, color=grid, lw=1)
    for pos, name in [(1, "Epidermal"), (4, "Immune"), (6, "Stromal")]:
        c.text(pos, -.58, name, ha="center", fontsize=8, color=sub)
    for j, level in enumerate((2, 3)):
        counts = []
        data = comp.loc[comp.exposure.isin(periods) & (comp.cutoff == level)]
        for cohort in (["epidermal"], ["epidermal", "immune"], ["epidermal", "stromal"]):
            sizes = data.loc[data.compartment.isin(cohort)].groupby("sample").cells.min()
            counts.append((sizes >= 20).sum())
        d.barh(np.arange(3)+(j-.5)*.32, counts, height=.28,
               color=[blue, red][j], label=f"≥{level} markers")
    d.set(yticks=range(3), yticklabels=["Epidermal", "+ immune", "+ stromal"],
          xticks=range(0,10), xlim=(0, 9.5), ylim=(2.58,-1.13), xlabel="Treated specimens (of 9)")
    d.legend(loc="upper center", ncol=2)
    caption(f, 22, "Can treated skin samples resolve the WTAP question?", [
        "A  Each point is a donor. Bars show medians. Both and neither refer to CNFN and KLK7 detection. NL, nonlesional. LS, lesional.",
        "B  Within-sample support before and after matching RNA depth. The dashed line marks 20 cells per group. These are different samples.",
        "C  Samples detecting RNA / samples with ≥20 cells of that class under the two-marker rule. D uses ≥20 cells per required compartment.",
        "Sources  GSE204762 (A) and GSE158432 (B–D). Marker patterns are proxies. The treated samples lack matched prior and uninvolved tissue."])
    return f


if __name__ == "__main__":
    out = Path(sys.argv[1])
    with PdfPages(out / "Di26_phase10.pdf", metadata={"CreationDate": None}) as pdf:
        for number, build in enumerate((skin, context), start=22):
            fig = build()
            pdf.savefig(fig)
            fig.savefig(out / f"Di26_F{number}.svg", metadata={"Date": None})
            fig.savefig(out / f"Di26_F{number}.png", dpi=300)
            plt.close(fig)
