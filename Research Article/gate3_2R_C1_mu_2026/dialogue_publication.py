"""Publication figures from archived Mu results. No reading of raw workbooks or tracks."""
import json
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd
import pymupdf

BASE = Path("analysis/research/runs")
P = json.loads(Path("analysis/config/palette.json").read_text(encoding="utf8"))
BLUE, ORANGE, GREEN, GOLD = P["categorical"].values()
INK, GRAY, MUTED = P["ink"], P["ink_2"], P["muted"]
COLORS, SHAPES = [BLUE, ORANGE], ["o", "s"]
mpl.rcParams.update({
    "font.family":"DejaVu Sans", "font.size":9.7, "axes.titlesize":10.5,
    "axes.labelsize":9.7, "axes.titleweight":"bold", "axes.labelcolor":INK,
    "axes.edgecolor":P["axis"], "axes.linewidth":.75, "text.color":INK,
    "axes.spines.top":False, "axes.spines.right":False, "axes.titlepad":12,
    "xtick.color":GRAY, "ytick.color":GRAY, "xtick.labelsize":9, "ytick.labelsize":9,
    "xtick.major.size":3, "ytick.major.size":3, "legend.frameon":False,
    "legend.fontsize":9, "pdf.fonttype":42, "svg.fonttype":"none", "svg.hashsalt":"Mu26.plates",
})
TITLES = ["Priming and recall", "Aging and blood composition", "Young recipient responses",
          "Aged HSC RNA", "Lung and endurance", "Regeneration", "Promoter agreement",
          "Marrow composition", "Recipient contrasts"]


def read(run, table):
    return pd.read_csv(BASE / (run+"_v1") / (table+".tsv"), sep="\t")


def data(key):
    return read("mu26d_"+key, "observations")


def page(h=6):
    return plt.figure(figsize=(11.6,h))


def head(ax, letter, text):
    ax.set_title(letter + "    " + text, loc="left")


def key(fig, labels=("Cre","T3"), y=.101):
    handles = [Line2D([],[],color=c,marker=m,ms=5,ls="none") for c,m in zip(COLORS,SHAPES)]
    fig.legend(handles, labels, loc="center", bbox_to_anchor=(.5,y), ncol=2,
               columnspacing=2,handletextpad=.35)


def export(fig, n, caption, out):
    fig.canvas.draw()
    box = fig.get_tightbbox(fig.canvas.get_renderer())
    cap = fig.text((box.x0+box.x1)/2/fig.get_figwidth(), (box.y0-.205)/fig.get_figheight(),
                   f"Fig. {n}    "+caption, ha="center", va="top", fontsize=9, linespacing=1.42)
    fig.canvas.draw()
    assert cap.get_window_extent().width/fig.dpi < 11.65
    for ext in ["pdf","svg","png"]:
        meta = {"pdf":{"CreationDate":None, "ModDate":None}, "svg":{"Date":None}, "png":{}}[ext]
        fig.savefig(out/f"Mu26_F{n:02}.{ext}", dpi=300, bbox_inches="tight", pad_inches=.16, metadata=meta)
    plt.close(fig)


def dots(ax, frame, pairs, labels, title, units, foot=False):
    head(ax, *title)
    for i, pair in enumerate(pairs):
        for j, (panel, group) in enumerate(pair):
            v = frame.loc[(frame.panel==panel)&(frame.group==group),"value"].to_numpy()
            assert len(v), (panel,group)
            mid = i+(j-.5)*.37
            jitter = ((np.arange(len(v))*.61803399)%1-.5)*.235
            ax.scatter(mid+jitter, v, marker=SHAPES[j], s=23, color=COLORS[j], alpha=.85,
                       linewidth=.4, edgecolor="white", zorder=2)
            ax.hlines(v.mean(), mid-.138, mid+.138, lw=1.65, color=INK, zorder=3)
    ax.set_ylabel(units, labelpad=6)
    ax.set_xticks(range(len(labels)),labels)
    ax.tick_params(pad=5)
    ax.set_xlim(-.5,len(labels)-.5)
    ax.set_ylim(0,ax.get_ylim()[1]*1.035)
    if foot:
        ax.tick_params(axis="x",labelsize=8.5)


def arms(panels):
    return [[(p,g) for g in ("Cre","T3")] for p in panels]


def recall(out):
    fig = page(6.5)
    grid = fig.add_gridspec(2,2,left=.09,right=.96,bottom=.20,top=.93,hspace=.6,wspace=.26)
    src = read("mu2026_s1","observations")
    for j,(endpoint, panel, serum, lysm) in enumerate([
            ("TNF","ED1c TNF","Fig 1e serum TNF","ED1f serum TNF"),
            ("IL-6","ED1d IL-6","Fig 1f serum IL-6","ED1g serum IL-6")]):
        pairs = [[(panel,p+" "+g) for g in ("Cre","T3")] for p in ["Neither","Myeloid only","HSC only","Both"]]
        dots(fig.add_subplot(grid[0,j]),src,pairs,["None","Late only","Early only","Both"],
             ("AB"[j],endpoint+" after priming and LPS challenge"),endpoint+" (pg/mL)")
        pairs = [[(p,driver+"-"+g) for g in ("Cre","T3")] for p,driver in [(serum,"Mx1"),(lysm,"LysM")]]
        dots(fig.add_subplot(grid[1,j]),src,pairs,["Mx1","LysM"],
             ("CD"[j],"Serum "+endpoint+" by Cre driver"),endpoint+" (pg/mL)")
    key(fig,("Cre control","SIRT3 overexpression (T3)"),.082)
    export(fig,1,"Early β-glucan exposure occurred in mice and late exposure in differentiated cultures. Each driver has its own controls.\n"
           "Points show released measurements and bars show means. Mu et al., Fig. 1e,f and Extended Data Fig. 1c,d,f,g.",out)


def aging(out):
    fig = page(6.6)
    src = read("mu2026_s2","observations")
    grid = fig.add_gridspec(2,3,left=.085,right=.967,bottom=.2,top=.92,wspace=.41,hspace=.63)
    ages = list(dict.fromkeys(p for p in src.panel if p.startswith("Fig 2d")))
    dots(fig.add_subplot(grid[0,:2]),src,arms(ages),[p.split(", ")[1].split(" ")[0] for p in ages],
         ("A","Myeloid fraction by age in months"),"Myeloid cells (%)")
    dots(fig.add_subplot(grid[0,2]),src,arms(["Fig 2c marrow MPP3"]),["Marrow"],
         ("B","Myeloid-biased progenitors"),"MPP3 (%)")
    cells = ["lymphocytes","neutrophils","monocytes"]
    dots(fig.add_subplot(grid[1,0]),src,arms(["ED2e absolute "+k for k in cells]),["Lymph.","Neut.","Mono."],
         ("C","Absolute blood counts"),"Cells (10³/µL)")
    dots(fig.add_subplot(grid[1,1]),src,arms(["ED3b liver CD68 abundance"]),["Liver"],
         ("D","CD68⁺ abundance"),"Published units")
    dots(fig.add_subplot(grid[1,2]),src,arms(["ED3c liver IL-6-high among CD68+"]),["Liver"],
         ("E","IL-6-high fraction"),"IL-6-high among CD68⁺ (%)")
    key(fig,("Cre control","SIRT3 overexpression (T3)"),.085)
    export(fig,2,"Blood fractions and absolute counts come from separate cohorts. Liver measurements follow marrow transplantation.\n"
           "Points show released values and bars show means. Mu et al., Fig. 2c,d and Extended Data Figs. 2e and 3b,c.",out)


def transfers(out):
    fig = page(7.1)
    src = read("mu2026_s3","observations")
    grid = fig.add_gridspec(2,3,left=.074,right=.955,bottom=.15,top=.925,hspace=.52,wspace=.38)
    for j, (label,panels,arms_,times) in enumerate([
        ("Donor age",["4d","4f"],["Young source","Old source"],[6,2]),
        ("IL-1β blockade",["5c","5e"],["IgG","Anti-IL-1β"],[2,1]),
        ("Marrow source",["6d","6e"],["Cre transfer","T3 transfer"],[4,4])]):
        for i in range(2):
            p = next(x for x in src.panel if x.startswith("Fig "+panels[i]+" "))
            pair = [(p,x+(" after" if panels[i]=="4f" else "")) for x in arms_]
            names = [["Young","Old"],["IgG","Anti-IL-1β"],["Cre","T3"]][j]
            ax = fig.add_subplot(grid[i,j])
            dots(ax,src,[pair],[""],("ABCDEF"[i*3+j],label+f" at week {times[i]}"),
                 ["IL-6-high among CD68⁺ (%)","Time to exhaustion (min)"][i])
            ax.set_xticks([-.185,.185],names)
    export(fig,3,"Young recipients after splenocyte transfer. Each column represents a different comparison. Antibody treatment began before transfer.\n"
           "Dots show individual values and bars show group means. Mu et al., Figs. 4d,f, 5c,e and 6d,e.",out)


def rna(out):
    fig = page(4.4)
    axes = fig.subplots(1,4)
    fig.subplots_adjust(left=.075,right=.965,top=.85,bottom=.26,wspace=.48)
    df = read("mu2026_s4_rna","hsc_counts")
    cols = [x for x in df if x.startswith("Mx1") and x.endswith("_normalized")]
    for j,(ax,(_,row)) in enumerate(zip(axes,df.iterrows())):
        head(ax,"ABCD"[j],row.released_gene_label)
        for i, k in enumerate(cols):
            g = int("T3" in k)
            ax.scatter(i,row[k],s=34,marker=SHAPES[g],color=COLORS[g])
        ax.set_xticks(range(4),[k.split("_")[1] for k in cols])
        ax.set_xlabel("Library suffix")
        ax.set_ylim(0,ax.get_ylim()[1]*1.05)
        ax.set_xlim(-.55,3.55)
    axes[0].set_ylabel("Normalized RNA count")
    key(fig, y=.075)
    export(fig,4,"Four respiratory transcripts in aged HSCs. Each point represents one library. Suffixes follow the deposited labels.\n"
           "The axes use independent count scales. GSE307126, median-ratio normalization.",out)


def lung(out):
    fig = page(4.65)
    a, b, c = fig.subplots(1,3)
    fig.subplots_adjust(left=.082, right=.966, top=.866, bottom=.275, wspace=.385)
    dots(a,data("lung"),arms(["7f myeloid","7f T cell"]),["Myeloid","T cells"],
         ("A","Alveolar size after lineage transfer"),"Relative alveolar size")
    src = read("mu2026_s3","observations")
    pairs = [[("Fig 7b time to exhaustion",s+" "+p) for s in ("Cre","T3")] for p in ("myeloid","T")]
    dots(b,src,pairs,["Myeloid","T cells"],("B","Endurance after lineage transfer"),"Time to exhaustion (min)")
    dots(c,data("context"),arms(["3j marrow","6j mixed"]),["Marrow\n21 months","Mixed cells\n4 weeks"],
         ("C","Other transfer cohorts"),"Relative alveolar size")
    key(fig,("Cre source","T3 source"),.078)
    export(fig,5,"A and B show young recipients two weeks after transfer. Each dot is a released value. Bars show means. C uses separate cohorts.\n"
           "Relative sizes are compared within each transfer setting. Mu et al., Figs. 3j, 6j and 7b,f.",out)


def blood(out):
    fig = page(7)
    a,b,c,d = fig.subplots(2,2,gridspec_kw={"width_ratios":[1.1,1]}).ravel()
    fig.subplots_adjust(left=.085,right=.96,top=.93,bottom=.21,wspace=.28,hspace=.6)
    src = data("blood")
    dots(a,src,arms([f"ED2a week {w}" for w in (4,8,12,16)]),["4 wk","8 wk","12 wk","16 wk"],
         ("A","Competitive transplantation"),"Donor-derived cells (%)")
    dots(b,src,arms(["ED2b primary","ED2b secondary"]),["Primary","Secondary"],
         ("B","Serial transplantation"),"Donor-derived cells (%)")
    dots(c,src,arms(["ED2c 7-AAD"]),["HSCs under transplant stress"],("C","HSC viability marker"),"7-AAD positive (%)")
    head(d,"D","Effect of early priming on recall")
    src = read("mu2026_s1","contrasts")
    for i, lab in enumerate(["Cre","T3"]):
        y = src[src.contrast.str.startswith("Initial priming effect in " + lab + ",")].estimate.to_numpy()
        assert len(y)==4
        d.bar(np.arange(4)+(i-.5)*.36,y,width=.32,color=COLORS[i])
    d.set_xticks(range(4),["TNF\n−","TNF\n+","IL-6\n−","IL-6\n+"])
    d.set_ylabel("Increment (pg/mL)")
    key(fig, y=.078)
    export(fig,6,"A–C show released measurements and means. D shows the early priming contrast with late priming absent (−) or present (+).\n"
           "Recall and reconstitution were assessed in separate systems. Mu et al., Extended Data Figs. 1c,d and 2a–c.",out)


def chromatin(out):
    fig = page(7.1)
    a = fig.add_axes([.125,.105,.374,.77])
    b = fig.add_axes([.626,.584,.31,.282])
    c = fig.add_axes([.626,.105,.31,.282])
    panel = read("mu26d_promoters","panel").sort_values("gene").reset_index(drop=True)
    stats = read("mu26d_gallery","agreement")
    cols = ["ATAC","H3K18la","H3K4me3"]
    arr = panel[cols].to_numpy()
    lim = max(abs(arr).max(),1)
    cmap = LinearSegmentedColormap.from_list("signed",[BLUE,"#ffffff",ORANGE])
    a.imshow(arr,cmap=cmap,aspect="auto",vmin=-lim,vmax=lim)
    a.set_title("A    T3 − control percentile rank at inflammatory promoters",loc="left",pad=33,fontsize=10)
    a.set_xticks(range(3),cols)
    a.xaxis.tick_top()
    a.set_yticks(range(len(panel)),panel.gene,fontstyle="italic")
    a.tick_params(pad=7,length=0)
    for i, row in panel.iterrows():
        for j, k in enumerate(cols):
            v = row[k]
            a.text(j,i,f"{v:+.1f}",ha="center",va="center",fontsize=9.4)
            if row[k+"_stable"]:
                a.scatter(j+.29,i,s=13,marker="D",color=INK)
        if not row.complete:
            a.text(2.565,i,"×",ha="center",va="center",color=INK)
    for sp in a.spines.values():
        sp.set_visible(False)
    for ax, rule, label in [(b,"eligible",("B","Agreement between histone marks")),
                             (c,"complete",("C","Agreement with full coverage"))]:
        g = stats[stats.coverage==rule].reset_index(drop=True)
        head(ax,*label)
        for j,(k,lab,col,shape) in enumerate([("same","Rank",BLUE,"o"),("scaled","Scaled",ORANGE,"s"),
                                               ("stable_pair","Stable rank",INK,"D")]):
            ax.scatter(np.arange(3)+(j-1)*.15,100*g[k]/g.n,s=32,color=col,label=lab,marker=shape)
        ax.set_xlim(-.48,2.48)
        ax.set_ylim(0,103)
        ax.set_yticks([0,25,50,75,100])
        ax.set_ylabel("Agreement (%)")
        ax.set_xticks(range(3), [f"{x}\n{int(n):,}" for x,n in zip(["All","Panel","Matched"],g.n)])
        ax.tick_params(pad=5)
    b.legend(loc="lower center",bbox_to_anchor=(.48,1.20),ncol=3,fontsize=9,
             borderaxespad=0,handlelength=1.1,columnspacing=1.1)
    export(fig,7,"A shows relative promoter signal. Diamonds in A flag directions stable to omitting any one library. × indicates incomplete coverage.\n"
           "B and C compare sign agreement for both marks. Matched sets contain five reference promoters per panel gene. GSE307123, GSE307432 and GSE335257.",out)


def marrow(out):
    fig = page(5.35)
    a = fig.add_axes([.13,.163,.32,.645])
    b = fig.add_axes([.65,.163,.317,.645])
    groups = ["primitive","myeloid","lymphoid","erythroid","unassigned"]
    df = read("mu26d_fragments","composition")
    base = df[(df.annotation=="markers1000") & (df.balance=="state")]
    head(a,"A","Marker groups in lineage-negative marrow")
    for i, lab in enumerate(["control","T3"]):
        y = np.arange(4,-1,-1)+(.5-i)*.34
        vec = base.loc[base.file==lab].set_index("state").share.reindex(groups).fillna(0)*100
        a.barh(y,vec,height=.28,color=COLORS[i],label=["Cre","T3"][i])
        for s, v in zip(y,vec):
            a.text(v+.75,s,f"{v:.1f}",va="center",fontsize=8.7)
    a.set_yticks(range(4,-1,-1),[x.capitalize() for x in groups])
    a.set_xlabel("Retained barcodes (%)",labelpad=8)
    a.set_xlim(0,base.share.max()*118+2)
    a.legend(ncol=2,loc="lower center",bbox_to_anchor=(.5,1.13),fontsize=9)
    std = read("mu26d_fragments","standardized")
    relevant = std[std.file=="T3"].set_index(["annotation","balance"])
    head(b,"B","Difference in inflammatory promoter signal")
    b.axvline(0,color=MUTED,lw=.8,ls=":")
    b.spines["left"].set_visible(False)
    for i,k in enumerate(["markers1000","fragments1000","markers4000"]):
        st = relevant.loc[(k,"state")]
        dp = relevant.loc[(k,"state + depth")]
        v = [st.observed_T3_minus_control, st.standardized_T3_minus_control, dp.standardized_T3_minus_control]
        for j,(mark,col) in enumerate(zip(["o","s","D"],[INK,BLUE,ORANGE])):
            yy = 2-i+(.5-j*.5)*.39
            b.scatter(v[j],yy,marker=mark,s=39,color=col,
                      label=["Raw","Group","Group + depth"][j] if i==0 else None)
            b.text(v[j]+(-.083 if j==1 else .07),yy,f"{v[j]:.3f}",ha="center",va="center",fontsize=8.8)
    b.set_xlim(-.69,.045)
    b.set_ylim(-.53,2.55)
    b.set_yticks([2,1,0],["Distinct genes\n≥1k fragments","Marker hits\n≥1k fragments","Distinct genes\n≥4k fragments"])
    b.tick_params(pad=6)
    b.legend(ncol=3,fontsize=9,loc="lower center",bbox_to_anchor=(.49,1.13),columnspacing=.75,handletextpad=.30)
    b.set_xlabel("T3 − Cre per 10,000 fragments",labelpad=8)
    export(fig,8,"A assigns broad marker groups using distinct genes and ≥1,000 autosomal fragments. B balances group shares, then group and depth together.\n"
           "The panel uses 16 separate inflammatory promoters. One deposited file per genotype limits interpretation to these samples. GSE307908.",out)


def recipients(out):
    df = read("mu26d_gallery","recipient")
    fig = page(4.5)
    axes = fig.subplots(1,3)
    fig.subplots_adjust(left=.19,right=.956,top=.855,bottom=.20,wspace=.29)
    for j,(ax,title,unit) in enumerate(zip(axes,["CD68⁺ abundance","IL-6-high CD68⁺","Time to exhaustion"],
                                         ["Published units","Percentage points","Minutes"])):
        head(ax,"ABC"[j],title)
        ax.axvline(0,color=MUTED,lw=.9,ls=":")
        ax.spines["left"].set_visible(False)
        tab = df[df.unit==unit].reset_index(drop=True)
        ax.set_yticks([2,1,0],tab.comparison.tolist() if j==0 else [""]*3)
        ax.tick_params(pad=6)
        ax.set_xlabel(unit,labelpad=8)
        ax.set_ylim(-.55,2.55)
        lim = [67,27,32][j]
        ax.set_xlim(-lim,lim)
        for i,r in tab.iterrows():
            v = r.difference
            y = 2-i
            col = ORANGE if v>0 else BLUE
            ax.hlines(y,0,v,lw=2,color=col)
            ax.scatter(v,y,s=35,color=col)
            ax.text(v,y+.17,f"{v:+.1f}",ha="center",fontsize=9.4)
            ax.text(v,y-.26,f"wk {int(r.weeks)}",ha="center",fontsize=8.8,color=GRAY)
    export(fig,9,"Each point shows the first group minus the second. Tissue and treadmill measurements were collected at different times in Figs. 4 and 5.\n"
           "The antibody and T3 comparisons used separate cohorts. Mu et al., Figs. 4c,d,f, 5b,c,e and 6c–e.",out)


def main(out):
    functions = [recall,aging,transfers,rna,lung,blood,chromatin,marrow,recipients]
    with pymupdf.open() as doc:
        for i, draw in enumerate(functions,1):
            draw(out)
            with pymupdf.open(out/f"Mu26_F{i:02}.pdf") as page:
                assert len(page)==1
                doc.insert_pdf(page)
        doc.set_toc([[1,f"{i}. {title}",i] for i,title in enumerate(TITLES,1)])
        doc.set_metadata({"title":"Mu et al. (2026) • HSC aging and trained immunity | Ravel figures 1–9"})
        doc.save(out/"Mu_2026_gallery.pdf", garbage=3,deflate=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
