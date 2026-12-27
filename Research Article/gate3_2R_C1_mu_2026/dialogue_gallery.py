"""Mu dialogue figures. Only use the registered summaries, observations and prior PDFs."""
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd
import pymupdf

RUNS = Path("analysis/research/runs")
INK, DULL, GRID = "#142E40", "#496173", "#dce5e8"
BLUE, ORANGE, GREEN = "#29649B", "#C74925", "#11796F"
COLORS = [BLUE, ORANGE]
mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.labelsize": 10, "axes.titlesize": 11,
    "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": "#91a4b0", "axes.linewidth": .7,
    "axes.spines.top": False, "axes.spines.right": False, "xtick.color": DULL, "ytick.color": DULL,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "xtick.major.size": 0, "ytick.major.size": 0,
    "pdf.fonttype": 42, "axes.titlepad": 12, "axes.titleweight": "bold", "figure.facecolor": "white"
})


def read(folder, name):
    return pd.read_csv(RUNS / folder / (name + ".tsv"), sep="\t", keep_default_na=False, na_values=["NA"])


def new(key, name):
    return read("mu26d_" + key + "_v1", name)


def sheet(n, title, subtitle, height=5.2, key=False):
    fig = plt.figure(figsize=(11.2, height))
    def top(y):
        return 1 - y/height
    fig.text(.043, top(.25), f"MU ET AL.    /    AGING & TRAINED IMMUNITY                                      FIGURE  {n:02}",
             weight="bold", color=GREEN, fontsize=9)
    fig.text(.043, top(.60), title, size=17, weight="bold")
    fig.text(.043, top(.86), subtitle, size=10, color=DULL)
    if key:
        for x, lab, c in zip([.825, .90], ["Cre", "T3"], COLORS):
            fig.text(x, top(.25), "●  " + lab, color=c, weight="bold")
    fig.add_artist(Line2D([.043, .96], [top(1.03)]*2, transform=fig.transFigure, color=GRID))
    return fig


def finish(fig, out, name, note):
    fig.text(.043, .18/fig.get_figheight(), note, fontsize=9, color=DULL, va="bottom")
    fig.savefig(out / (name+".pdf"), metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(out / (name+".png"), dpi=165)
    plt.close(fig)


def sub(ax, title):
    ax.set_title(title, loc="left")
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID, linewidth=.65)


def dots(ax, frame, groups, labels, title, ylab):
    sub(ax, title)
    for i, pairs in enumerate(groups):
        for j, (panel, arm) in enumerate(pairs):
            val = frame.loc[(frame.panel == panel) & (frame.group == arm), "value"].to_numpy()
            assert len(val)
            x = i + (j-.5)*.34
            offsets = ((np.arange(len(val))*.61803399) % 1 - .5)*.22
            ax.scatter(x+offsets, val, s=23, color=COLORS[j], alpha=.74, linewidth=.4, edgecolor="white")
            ax.hlines(val.mean(), x-.13, x+.13, linewidth=2.1, color=INK, zorder=4)
    ax.set_xlim(-.5, len(labels)-.5)
    ax.set_ylim(0, ax.get_ylim()[1]*1.03)
    ax.set_xticks(range(len(labels)), labels)
    ax.tick_params(pad=6)
    ax.set_ylabel(ylab)


def by_group(panels):
    return [[(p, lab) for lab in ("Cre", "T3")] for p in panels]


def lung(out):
    fig = sheet(5, "Airspace size and endurance after lineage transfer",
                "Young recipients received enriched myeloid cells or T cells. The source mice had aged with Cre or T3 donor marrow.", key=True)
    a, b, c = fig.subplots(1, 3)
    fig.subplots_adjust(left=.085, right=.963, top=.69, bottom=.225, wspace=.39)
    dots(a, new("lung", "observations"), by_group(["7f myeloid", "7f T cell"]),
         ["Myeloid", "T cells"], "A   Lung at 2 weeks", "Relative alveolar size")
    s3 = read("mu2026_s3_v1", "observations")
    pairs = [[("Fig 7b time to exhaustion", s + " " + p) for s in ("Cre", "T3")] for p in ("myeloid", "T")]
    dots(b, s3, pairs, ["Myeloid", "T cells"], "B   Treadmill at 2 weeks", "Time to exhaustion (min)")
    dots(c, new("context", "observations"), by_group(["3j marrow", "6j mixed"]),
         ["Marrow\n21 months", "Mixed cells\n4 weeks"], "C   Other lung cohorts", "Relative alveolar size")
    finish(fig, out, "lung", "Dots show released values and bars show means. Each lung comparison uses its own controls. Panels A and B have no pairing key.")


def blood(out):
    fig = sheet(6, "Donor contribution across time and transplant stages",
                "Competitive and serial transplantation measure blood production. The recall assay uses a separate set of cultures.", 7.7, True)
    a, b, c, d = fig.subplots(2, 2, gridspec_kw={"width_ratios":[1.15, 1]}).ravel()
    fig.subplots_adjust(left=.09, right=.957, top=.79, bottom=.145, wspace=.27, hspace=.69)
    data = new("blood", "observations")
    dots(a, data, by_group([f"ED2a week {w}" for w in (4,8,12,16)]),
         ["4 wk", "8 wk", "12 wk", "16 wk"], "A   Competitive transplant", "Donor-derived cells (%)")
    dots(b, data, by_group(["ED2b primary", "ED2b secondary"]),
         ["Primary", "Secondary"], "B   Serial transplant", "Donor-derived cells (%)")
    dots(c, data, by_group(["ED2c 7-AAD"]), ["HSCs under transplant stress"],
         "C   HSC viability marker", "7-AAD positive (%)")
    sub(d, "D   Effect of early priming on recall")
    x = read("mu2026_s1_v1", "contrasts")
    for i, lab in enumerate(["Cre", "T3"]):
        y = x[x.contrast.str.startswith("Initial priming effect in " + lab + ",")].estimate.to_numpy()
        assert len(y) == 4
        d.bar(np.arange(4)+(i-.5)*.36, y, width=.32, color=COLORS[i])
    d.set_xticks(range(4), ["TNF\n−", "TNF\n+", "IL-6\n−", "IL-6\n+"])
    d.set_ylabel("Increment (pg/mL)")
    d.tick_params(pad=5)
    finish(fig, out, "blood", "A–C show individual values and group means. D shows the early priming contrast with later myeloid priming absent (−) or present (+).")


def recipient(out):
    src = read("mu2026_s3_v1", "summaries")
    effects = read("mu2026_s3_v1", "contrasts")
    rows = []
    experiments = [
        ("Old vs young", ["4c","4d","4f"], ["Young source","Old source"], 6, 2),
        ("Anti-IL-1β vs IgG", ["5b","5c","5e"], ["IgG","Anti-IL-1β"], 2, 1),
        ("T3 vs Cre", ["6c","6d","6e"], ["Cre transfer","T3 transfer"], 4, 4)]
    fig = sheet(9, "Inflammation and endurance in young recipients",
                "Each row compares two groups within one transfer experiment. The antibody was given before transfer of old splenocytes.", 5.7)
    axes = fig.subplots(1, 3)
    fig.subplots_adjust(left=.207, right=.968, top=.695, bottom=.235, wspace=.30)
    for j, (ax, title, unit) in enumerate(zip(axes,
            ["A   CD68⁺ abundance", "B   IL-6-high CD68⁺", "C   Endurance"],
            ["Published units", "Percentage points", "Minutes"])):
        ax.set_title(title, loc="left")
        ax.axvline(0, color=DULL, lw=.8)
        ax.spines["left"].set_visible(False)
        ax.set_yticks([2,1,0], [k[0] for k in experiments] if j == 0 else [""]*3)
        ax.tick_params(pad=7)
        ax.set_xlabel(unit, labelpad=8)
        ax.set_ylim(-.55,2.55)
        lim = [65, 27, 32][j]
        ax.set_xlim(-lim,lim)
        for i, (name, panels, arms, tissue, time) in enumerate(experiments):
            p = "Fig " + panels[j] + " "
            g = src[src.panel.str.startswith(p)]
            post = p == "Fig 4f "
            a, b = [g[g.group == k+(" after" if post else "")].iloc[0] for k in arms]
            x = effects[effects.panel.str.startswith(p)]
            val = x.loc[x.contrast == ("old minus young, after" if post else "second minus first"),"estimate"].item()
            assert abs(b["mean"]-a["mean"]-val) < 1e-6
            week = time if j == 2 else tissue
            rows.append(dict(comparison=name, recipient="young WT", weeks=week, panel=a.panel,
                             reference=a.group, n_ref=a.n_values, mean_ref=a["mean"],
                             contrast_arm=b.group, n_arm=b.n_values, mean_arm=b["mean"], difference=val, unit=unit))
            color = ORANGE if val > 0 else BLUE
            y = 2-i
            ax.hlines(y,0,val,lw=3,color=color)
            ax.scatter(val,y,s=50,color=color)
            ax.text(val,y+.18,f"{val:+.1f}",ha="center",fontsize=10,color=color,weight="bold")
            ax.text(val,y-.26,f"wk {week}",ha="center",fontsize=9,color=DULL)
    pd.DataFrame(rows).to_csv(out/"recipient.tsv", sep="\t", index=False, lineterminator="\n")
    finish(fig, out, "recipient", "Points show first group minus second. The endpoint times differ. These separate comparisons cannot establish mediation by IL-1β.")


def chromatin(out):
    fig = sheet(7, "Do both histone marks shift at the same promoters?",
                "Aged HSCs under continued SIRT3 expression. Values show T3 minus control in within-library percentile rank.", 8.0)
    a = fig.add_axes([.143,.161,.36,.603])
    b = fig.add_axes([.63,.546,.32,.23])
    c = fig.add_axes([.63,.16,.32,.23])
    panel = new("promoters", "panel").sort_values("gene").reset_index(drop=True)
    summary = new("promoters", "summary")
    cols = ["ATAC","H3K18la","H3K4me3"]
    arr = panel[cols].to_numpy()
    lim = max(abs(arr).max(),1)
    cmap = LinearSegmentedColormap.from_list("signed", [BLUE,"#f6f8f8",ORANGE])
    a.imshow(arr, cmap=cmap, aspect="auto", vmin=-lim, vmax=lim)
    a.set_title("A   Inflammatory promoter panel", loc="left", pad=31)
    a.set_xticks(range(3), cols)
    a.xaxis.tick_top()
    a.set_yticks(range(len(panel)), panel.gene, fontstyle="italic")
    a.tick_params(pad=7)
    for i, row in panel.iterrows():
        for j, k in enumerate(cols):
            v = row[k]
            mark = "·" if row[k+"_stable"] else ""
            a.text(j, i, f"{v:+.1f}"+mark, ha="center", va="center", fontsize=9,
                   color="white" if abs(v)>.63*lim else INK)
        if not row.complete:
            a.text(2.55, i, "×", ha="left", va="center", color=DULL)
    for sp in a.spines.values():
        sp.set_visible(False)
    # Include the omission check even for matched references. The controls are slots, not new units.
    evidence = []
    full = new("promoters","promoters")
    matches = new("promoters","matches")
    for rule in ["eligible", "complete"]:
        good = full[full[rule]].set_index("gene")
        pairs = matches[matches.universe == rule]
        for lab, g in [("All",good), ("Panel",good.loc[pairs.target.unique()]),
                       ("Reference",good.loc[pairs.control])]:
            assert len(g) == summary.loc[(summary.universe == rule) & (summary.population == {
                "All":"all", "Panel":"matched panel", "Reference":"matched reference"}[lab]),"n"].item()
            marks = g.H3K18la_stable & g.H3K4me3_stable & g.marks_agree
            aligned = (g.all_down | g.all_up) & g.all_stable
            evidence.append(dict(coverage=rule, group=lab, n=len(g), distinct=g.index.nunique(),
                                 same=int(g.marks_agree.sum()), scaled=int(g.marks_agree_scaled.sum()),
                                 stable_pair=int(marks.sum()), stable_three=int(aligned.sum()),
                                 three_up=int(g.all_up.sum()), three_down=int(g.all_down.sum())))
    stats = pd.DataFrame(evidence)
    stats.to_csv(out/"agreement.tsv",sep="\t",index=False,lineterminator="\n")
    for ax, rule, title in [(b,"eligible","B   Agreement between histone marks"),
                             (c,"complete","C   With signal in every library")]:
        g = stats[stats.coverage == rule].reset_index(drop=True)
        ax.set_title(title, loc="left", fontsize=10.5)
        for j,(k,lab,col) in enumerate([("same","Rank",GREEN),("scaled","Scaled","#92a9b8"),
                                        ("stable_pair","Stable rank","#8d5a9f")]):
            ax.bar(np.arange(3)+(j-1)*.255, 100*g[k]/g.n, width=.23, color=col, label=lab)
        ax.set_ylim(0,104)
        ax.set_yticks([0,25,50,75,100])
        ax.set_axisbelow(True)
        ax.grid(axis="y",color=GRID,lw=.6)
        ax.set_ylabel("Agreement (%)")
        labels = ["All", "Panel", "Reference"]
        ax.set_xticks(range(3), [f"{x}\n{int(n):,}" for x,n in zip(labels,g.n)])
        ax.tick_params(pad=5, labelsize=8)
    b.legend(loc="lower left",bbox_to_anchor=(-.025,1.20),ncol=3,frameon=False,fontsize=8.5,
             borderaxespad=0,handlelength=1.1,columnspacing=1.2)
    finish(fig,out,"promoters",
           "Dots indicate signs stable to omitting any one library. × marks incomplete coverage. Stable agreement requires two stable marks.\n"
           "B requires signal in each group and assay. C requires all libraries. Each panel gene has five matched reference slots.")

def marrow(out):
    fig = sheet(8,"Marrow accessibility after balancing cell mixtures",
                "One lineage-negative marrow file per genotype. Marker groups describe accessibility patterns and do not identify clones.",6.1)
    a = fig.add_axes([.14,.238,.30,.49])
    b = fig.add_axes([.648,.238,.309,.49])
    groups = ["primitive","myeloid","lymphoid","erythroid","unassigned"]
    data = new("fragments","composition")
    base = data[(data.annotation == "markers1000") & (data.balance == "state")]
    a.set_title("A   Share of retained barcodes",loc="left")
    for i, lab in enumerate(["control","T3"]):
        y = np.arange(4,-1,-1)+(.5-i)*.325
        vec = base.loc[base.file==lab].set_index("state").share.reindex(groups).fillna(0)*100
        a.barh(y,vec,height=.30,color=COLORS[i],label=["Cre","T3"][i])
        for s, v in zip(y,vec):
            a.text(v+.75,s,f"{v:.1f}",va="center",fontsize=8.5)
    a.set_yticks(range(4,-1,-1),[x.capitalize() for x in groups])
    a.set_xlabel("Barcodes (%)",labelpad=8)
    a.set_xlim(0,base.share.max()*118+2)
    a.legend(ncol=2,frameon=False,loc="lower left",bbox_to_anchor=(0,1.15),fontsize=9)
    a.set_axisbelow(True)
    a.grid(axis="x",color=GRID,linewidth=.65)
    std = new("fragments","standardized")
    subdata = std[std.file=="T3"].set_index(["annotation","balance"])
    b.set_title("B   Difference in panel accessibility",loc="left")
    b.axvline(0, color=DULL, lw=.8)
    b.spines["left"].set_visible(False)
    xx = []
    for i, k in enumerate(["markers1000","fragments1000","markers4000"]):
        st = subdata.loc[(k,"state")]
        dp = subdata.loc[(k,"state + depth")]
        v = [st.observed_T3_minus_control, st.standardized_T3_minus_control, dp.standardized_T3_minus_control]
        xx.extend(v)
        for j,(mark,col) in enumerate(zip(["o","s","D"],[DULL,"#ab6b10",GREEN])):
            b.scatter(v[j],2-i+(.5-j*.5)*.37,marker=mark,s=42,color=col,
                      label=["Raw","Group","Group + depth"][j] if i==0 else None)
        b.plot(v,2-i+np.array([.185,0,-.185]),lw=1,color=GRID,zorder=0)
    ext = max(abs(np.array(xx)))*1.18 or 1
    b.set_xlim(min(-.10*ext,min(xx)*1.18),max(.10*ext,max(xx)*1.18))
    b.set_ylim(-.6,2.55)
    b.set_yticks([2,1,0],["Distinct genes\n≥1k fragments","Marker hits\n≥1k fragments","Distinct genes\n≥4k fragments"])
    b.tick_params(pad=6)
    b.legend(ncol=3,frameon=False,fontsize=8,loc="lower left",bbox_to_anchor=(-.05,1.15),columnspacing=.7,handletextpad=.3)
    b.set_xlabel("T3 − Cre per 10,000 fragments",labelpad=8)
    finish(fig,out,"marrow",
           "A uses distinct marker genes and ≥1,000 autosomal fragments. Ambiguous barcodes remain unassigned. B compares mean signal at\n"
           "16 separate inflammatory promoters before and after equalizing group shares, then group and depth shares on common support.")


def main(out):
    lung(out)
    blood(out)
    chromatin(out)
    marrow(out)
    recipient(out)
    pages = [(RUNS / f"mu2026_s{i}_v1/source_values.pdf", title) for i, title in enumerate(
        ["Priming and recall", "Aging and blood composition", "Transfer and physiology"],1)]
    pages.append((RUNS / "mu2026_s4_rna_figure_v1/hsc_library_counts.pdf", "Aged HSC RNA"))
    pages.extend((out/(k+".pdf"), title) for k,title in zip(
        ["lung","blood","promoters","marrow","recipient"],
        ["Lung and endurance","Regeneration","Promoter agreement","Marrow composition","Recipient response"]))
    with pymupdf.open() as doc:
        toc = []
        for i,(path,title) in enumerate(pages,1):
            with pymupdf.open(path) as page:
                assert len(page) == 1
                doc.insert_pdf(page)
            toc.append([1,f"{i}. {title}",i])
        doc.set_toc(toc)
        doc.set_metadata({"title":"Mu et al. • HSC aging and trained immunity | Ravel figures 1–9"})
        doc.save(out/"Mu_2026_gallery.pdf", garbage=3, deflate=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
