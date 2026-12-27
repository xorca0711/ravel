"""Figures 20 and 21. Clinical panels contain only aggregate results."""
import json
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
import pandas as pd

R = Path("analysis/research/runs/dv26_recall_v1")
pal = json.loads(Path("analysis/config/palette.json").read_bytes())
blue, red, green, gold = pal["categorical"].values()
ink, sub, grid = pal["ink"], pal["ink_2"], pal["grid"]
mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "pdf.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .8,
    "axes.edgecolor": pal["axis"], "xtick.color": sub, "ytick.color": sub,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "axes.labelcolor": ink,
    "text.color": ink, "legend.frameon": False, "legend.fontsize": 9,
    "svg.fonttype": "none", "svg.hashsalt": "di26_recall", "axes.axisbelow": True})


def table(stem):
    return pd.read_csv(R / (stem + ".tsv"), sep="\t")


def title(ax, letter, label):
    ax.set_title(letter + "   " + label, loc="left", fontsize=11, fontweight="bold", pad=11)


def caption(f, number, heading, lines):
    f.text(.09, .119, f"Figure {number}.  {heading}", fontsize=10.7, fontweight="bold")
    for i, line in enumerate(lines):
        f.text(.09, .09 - .022 * i, line, fontsize=9, color=sub)


def horizontal(ax, y, center, lo, hi, color, marker="o", name=None):
    ax.hlines(y, lo, hi, color=color, linewidth=1.65)
    ax.scatter(center, y, color=color, marker=marker, s=32, zorder=3, label=name)


def wound():
    x = table("response")
    z = x.loc[x.gene_name == "Wtap"].set_index("stage").loc[["W6", "W12"]]
    d = table("rna")
    d = d.loc[d.gene_name == "Wtap"].set_index("stage")
    np.testing.assert_allclose(z.interaction, d.loc[z.index].history_difference -
                               d.loc["B0", "history_difference"], atol=1e-7)
    w = table("accessibility")
    w = w.loc[w.gene_name == "Wtap"].set_index("flank")
    assert set(w.index) == {1000, 2000}
    f, ((a, b), (c, e)) = plt.subplots(2, 2, figsize=(11.4, 8.1))
    f.subplots_adjust(left=.10, bottom=.234, top=.932, right=.965, wspace=.43, hspace=.62)
    title(a, "A", "Wtap RNA response to wounding")
    title(b, "B", "History effect on the Wtap response")
    title(c, "C", "Wtap accessibility near the gene boundary")
    title(e, "D", "RNA responses in context")
    y = np.arange(2)
    for k, color, name, offset in (("control_response", blue, "Control", -.18),
                                   ("history_response", red, "Prior inflammation", .18)):
        a.bar(y + offset, z[k], width=.32, color=color, label=name)
        for j, v in enumerate(z[k]):
            a.text(j + offset, v + .021, f"{v:.2f}", ha="center", size=9)
    a.set(xticks=y, xticklabels=["6 h", "12 h"], ylabel="Wound vs day 30 (log₂)", ylim=(0, .83))
    a.legend(loc="upper center", ncol=2)
    b.axvline(0, color=sub, lw=.8, ls="--")
    horizontal(b, 1-y, z.interaction, z.low, z.high, blue, name="Primary")
    b.scatter(z.total_count, 1-y, color=red, marker="x", zorder=4, s=40, label="Total counts")
    for j, field in enumerate(["reference_1", "reference_2"]):
        b.scatter(z[field], 1-y, marker="D", edgecolors=ink, facecolors="white",
                  s=30, zorder=5, label="Baselines" if j == 0 else None)
    b.set(yticks=[1, 0], yticklabels=["6 h", "12 h"], ylim=(-.48, 1.75),
          xlim=(-.55, .33), xlabel="Prior inflammation − control response (log₂)")
    b.legend(loc="upper center", ncol=3, fontsize=8.5, columnspacing=.8, handletextpad=.3)
    c.axhline(0, color=sub, lw=.8, ls="--")
    for j, (flank, color) in enumerate([(1000, blue), (2000, red)]):
        row = w.loc[flank]
        h = np.arange(3) + (j - .5) * .23
        m, lo, hi = [row[[d + "_" + stat for d in ("D6", "D30", "D180")]].astype(float).values
                     for stat in ("delta", "range_min", "range_max")]
        c.vlines(h, lo, hi, color=color, lw=1.6)
        c.scatter(h, m, s=29, color=color, label=f"±{flank // 1000} kb")
    c.set(xticks=[0, 1, 2], xticklabels=["Day 6", "Day 30", "Day 180"],
          xlim=(-.52, 2.5), ylim=(-6, 8.5), ylabel="ATAC rank difference (pp)")
    c.legend(loc="upper center", ncol=2)
    e.axvline(0, color=sub, lw=.8, ls="--")
    genes = ["Wtap", "Mettl3", "Ythdc1", "Krt1", "Aim2", "S100a9"]
    assert set(x.loc[x.both_qualified, "gene_name"]) == set(genes)
    for j, (time, color) in enumerate([("W6", blue), ("W12", red)]):
        s = x.loc[x.stage == time].set_index("gene_name").loc[genes]
        assert s.both_qualified.all()
        e.scatter(s.interaction, np.arange(6) + (j-.5)*.30, color=color,
                  marker=("o", "s")[j], s=28, label=time[1:]+" h")
    e.set(yticks=np.arange(6), yticklabels=genes, ylim=(5.55, -.63), xlim=(-1.4, 4.6),
          xlabel="Prior inflammation − control response (log₂)")
    e.legend(loc="upper right", ncol=2)
    caption(f, 20, "Early wound responses in mouse epidermal stem cells after prior inflammation", [
        "A, B and D show changes from uninjured day 30. B compares scaling methods and two alternative baseline references (diamonds).",
        "B and C lines span library combinations. C compares post-inflammatory and control ATAC percentile ranks in percentage points (pp).",
        "Two libraries per condition and stage. D shows genes meeting the expression rule at both times and baseline. No Flg ID qualified.",
        "Source  Naik et al. (2017), GSE92967. RNA and ATAC were measured separately. Ranges describe sensitivity, without animal-level inference."])
    return f


def clinical():
    cases = table("clinical").set_index("outcome").loc[["Relapsing", "Nonrelapsing"]]
    events = table("followup").set_index("period").participants
    scores = table("comparisons")
    overlap = table("overlap")
    assert events.sum() == 24 and events.iloc[:3].sum() == cases.n.iloc[0]
    assert events.no_relapse == cases.n.iloc[1]
    assert (overlap.Relapsing * overlap.Nonrelapsing).sum() == scores.loc[
        scores.group == "therapy_sex", "comparisons"].iloc[0]
    np.testing.assert_allclose(scores.fraction, (scores.higher + scores.ties / 2) / scores.comparisons)
    f = plt.figure(figsize=(11.4, 8.1))
    g = f.add_gridspec(2, 2, left=.165, bottom=.229, right=.953, top=.93,
                       wspace=.61, hspace=.68, height_ratios=[1, 1.10])
    a, b, c = f.add_subplot(g[0, 0]), f.add_subplot(g[0, 1]), f.add_subplot(g[1, :])
    title(a, "A", "Local relapse within eight weeks")
    title(b, "B", "Clinical group composition")
    title(c, "C", "How often did the participant who later relapsed have a higher overall severity score?")
    a.barh(np.arange(4), events.iloc[:4], height=.58, color=[red, red, red, blue])
    for i, v in enumerate(events.iloc[:4]):
        a.text(v + .22, i, str(v), va="center", size=9)
    a.set(yticks=np.arange(4), yticklabels=["Days 1–7", "Days 8–14", "Days 15–56", "No relapse"],
          xlim=(0, 10.3), xlabel="Participants")
    a.invert_yaxis()
    for j, (label, color) in enumerate([("Relapse", red), ("No relapse", blue)]):
        row = cases.iloc[j]
        counts = row[["female", "topical", "cubital"]].to_numpy(dtype=float)
        b.scatter(counts * 100 / row.n, np.arange(3) + (j-.5)*.28, marker=("o", "s")[j],
                  s=34, label=f"{label} (n = {int(row.n)})", color=color)
    b.set(yticks=np.arange(3), yticklabels=["Female", "Topical steroid", "Cubital fossa"],
          xlim=(0, 100), xlabel="Within-group proportion (%)", ylim=(2.5, -1.02))
    b.legend(loc="upper center", ncol=2, fontsize=8.5, columnspacing=.6, handletextpad=.3)
    c.axvline(.5, color=sub, lw=.85, ls="--")
    groups = ["all", "therapy_sex", "cubital"]
    labels = ["All participants", "Same treatment and sex", "Same treatment and sex,\ncubital fossa only"]
    for j, (score, color) in enumerate([("easi", blue), ("scorad", red)]):
        s = scores.loc[scores.score == score].set_index("group").loc[groups]
        y = np.arange(3) + (j-.5)*.31
        horizontal(c, y, s.fraction, s.deletion_min, s.deletion_max, color,
                   ("o", "s")[j], score.upper())
        for at, v in enumerate(s.itertuples()):
            c.text(v.deletion_max + .012, y[at], f"{v.fraction:.2f}", va="center", size=9)
    for i, v in enumerate(s.itertuples()):
        c.text(.775, i, f"{v.relapsers} / {v.nonrelapsers} people", va="center", size=9)
        c.text(.89, i, f"{v.comparisons} pairs", va="center", size=9)
    c.text(.775, -.66, "Relapse / no relapse", size=8.5, fontweight="bold")
    c.set(xlim=(.19, .98), ylim=(2.47, -1.02), xticks=np.arange(.2, .76, .1), yticks=np.arange(3),
          yticklabels=labels, xlabel="Fraction of comparisons with higher score in the relapse group")
    c.legend(loc="upper left", ncol=2)
    caption(f, 21, "Clinical overlap at sampling of previously affected, clinically clear skin", [
        "Of 24 participants, 22 had evaluable follow-up. A shows counts by interval of first reported local relapse, not rates.",
        "C compares EASI and SCORAD at sampling. Ties count half. The dashed line marks 0.50. Lines show the range after omitting one person.",
        "The same person can enter several comparisons. Restrictions change who is represented. Neither score measures local WTAP.",
        "Source  Subclinical inflammation precedes atopic dermatitis relapses (J Allergy Clin Immunol, 2025), Table I and Fig. 1."])
    return f


if __name__ == "__main__":
    out = Path(sys.argv[1])
    with PdfPages(out / "Di26_recall.pdf", metadata={"CreationDate": None}) as pdf:
        for number, build in enumerate((wound, clinical), start=20):
            fig = build()
            pdf.savefig(fig)
            fig.savefig(out / f"Di26_F{number}.svg", metadata={"Date": None})
            fig.savefig(out / f"Di26_F{number}.png", dpi=300)
            plt.close(fig)
