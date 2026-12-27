"""Mu publication variant with source-checked SEMs and separate omission diagnostics."""
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import openpyxl
import pandas as pd
import pymupdf

import dialogue_publication as source
from dialogue_publication import read, data, page, head, arms, export, key, INK, GRAY, MUTED, SHAPES

# Local style trial. The repository palette and all previous plates remain unchanged.
# Tol Fig. 2, https://sronpersonalpages.nl/~pault/
# Okabe and Ito, https://www.nature.com/articles/nmeth.1618
RAVEL = tuple(source.COLORS)
OKABE_ITO = ("#0072B2", "#D55E00")
TOL = ("#004488", "#BB5566")
COLORS = TOL
BLUE, ORANGE = TOL
LOOKUP = {}
SHOWN = {}
ROOT = Path("raw_data/mu26d")


def load_summaries():
    for run in ["mu2026_s1", "mu2026_s2", "mu2026_s3"]:
        obs = read(run, "observations")
        for row in read(run, "summaries").itertuples():
            file = obs.loc[obs.panel == row.panel, "MOESM"].unique()
            assert len(file) == 1
            LOOKUP[row.panel, row.group] = (row.n_values, row.cached_mean, row.cached_sem,
                                           int(file[0]), row.sem_cell)
    books = {n: openpyxl.load_workbook(ROOT/f"MOESM{n}.xlsx", data_only=True)["Feuil1"]
             for n in (5,8,9,11)}
    for tag in ["lung","context","blood"]:
        for row in read("mu26d_"+tag, "summaries").itertuples():
            num = {"3j":5, "6j":8, "7f":9}.get(row.panel.split()[0],11)
            cell = books[num][row.address].offset(row=1)
            LOOKUP[row.panel, row.group] = (row.n, row.published, cell.value, num, cell.coordinate)


def verified(panel, group, values):
    n, pub_mean, pub_sem, book, cell = LOOKUP[panel,group]
    assert len(values) == n and n >= 2 and np.isfinite(values).all()
    mu, se = values.mean(), values.std(ddof=1) / np.sqrt(n)
    ok = (isinstance(pub_sem,(float,int)) and np.isclose(se,pub_sem,rtol=1e-6,atol=1e-7)
          and np.isclose(mu,pub_mean,rtol=1e-6,atol=1e-7))
    SHOWN[panel,group] = dict(panel=panel,group=group,n_values=n,mean=mu,calculated_sem=se,
                              workbook=f"MOESM{book}",sem_cell=cell,reported_mean=pub_mean,
                              reported_sem=pub_sem,show_whiskers=bool(ok))
    return mu, se if ok else None


def dots(ax, frame, pairs, labels, title, units, foot=False, *, palette=TOL, whiskers=True):
    head(ax, *title)
    for i, pair in enumerate(pairs):
        for j, (panel, group) in enumerate(pair):
            vals = frame.loc[(frame.panel==panel)&(frame.group==group),"value"].to_numpy()
            mu, se = verified(panel,group,vals)
            x = i+(j-.5)*.37
            # The gap in the middle keeps individual points clear of the vertical whisker.
            offset = ((np.arange(len(vals))*.618033989)%1-.5)*.18
            offset += np.where(offset < 0,-.043,.043)
            ax.scatter(x+offset,vals,s=25,marker=SHAPES[j],color=palette[j],
                       edgecolor="white",linewidth=.45,zorder=2)
            if whiskers and se is not None:
                ax.errorbar(x,mu,yerr=se,fmt="none",ecolor=INK,elinewidth=1.05,
                            capsize=2.9,capthick=1.05,zorder=3)
            ax.hlines(mu,x-.116,x+.116,lw=1.65,color=INK,zorder=4)
    ax.set_ylabel(units,labelpad=6)
    ax.set_xticks(range(len(labels)),labels)
    ax.tick_params(pad=5)
    ax.set_xlim(-.5,len(labels)-.5)
    lo,hi = ax.get_ylim()
    ax.set_ylim(min(0,lo) if ax.dataLim.ymin < 0 else 0,hi*1.045)
    if foot:
        ax.tick_params(axis="x",labelsize=8.5)


def palette_comparison(out):
    fig, axes = plt.subplots(2,2,figsize=(9.3,7.25), sharex=True, sharey=True)
    fig.subplots_adjust(left=.092,right=.97,bottom=.15,top=.91,wspace=.18,hspace=.37)
    for i,(name,colors) in enumerate([("Ravel · means only",RAVEL),("Ravel · mean ± SEM",RAVEL),
                                     ("Okabe–Ito · mean ± SEM",OKABE_ITO),("Tol · mean ± SEM",TOL)]):
        ax = axes.flat[i]
        dots(ax,data("lung"),arms(["7f myeloid","7f T cell"]),["Myeloid","T cells"],
             ("ABCD"[i],name),"Relative alveolar size" if i%2==0 else "",palette=colors,whiskers=(i>0))
        ax.set_ylim(0,1.41)
        ax.set_yticks(np.arange(0,1.31,.3))
        ax.tick_params(labelbottom=True)
        handles = [Line2D([],[],color=c,marker=m,ms=5.4,ls="none") for c,m in zip(colors,SHAPES)]
        ax.legend(handles,["Cre","T3"],ncol=2,loc="upper right",handletextpad=.35,columnspacing=1.2,
                  borderaxespad=.22)
    fig.text(.5,.048,"Mu et al., Fig. 7f    Same 24 lung measurements in each panel. Six values per group.",
             ha="center",fontsize=10)
    fig.text(.5,.018,"Black lines show means. Capped whiskers reproduce ±1 SEM across released values.",
             ha="center",fontsize=9.4,color=GRAY)
    for ext in ("png","pdf"):
        fig.savefig(out/("palette_comparison."+ext),dpi=210,bbox_inches="tight",pad_inches=.19)
    plt.close(fig)


def supplemental(out):
    fig = page(5)
    a,b=fig.subplots(1,2)
    fig.subplots_adjust(left=.16,right=.97,top=.88,bottom=.23,wspace=.56)
    lon = read("mu26d_lung","contrasts")
    ctx = read("mu26d_context","contrasts")
    r = pd.concat([lon[lon.comparison=="T3/Cre"],ctx[ctx.comparison=="T3/Cre"]],ignore_index=True)
    blood = read("mu26d_blood","contrasts").iloc[:6]
    for ax,table,ref,labels,xt,title in [
            (a,r,1,["Myeloid · 2 wk","T cells · 2 wk","Marrow · 21 mo","Mixed cells · 4 wk"],
             "T3 / Cre relative alveolar size",("A","Relative alveolar size by transfer")),
            (b,blood,0,["4 weeks","8 weeks","12 weeks","16 weeks","Primary","Secondary"],
             "T3 − Cre (percentage points)",("B","Donor contribution in blood"))]:
        head(ax,*title)
        ax.axvline(ref,ls=":",lw=1,color=MUTED)
        y=np.arange(len(table))[::-1]
        ax.hlines(y,table.omit_min,table.omit_max,color=BLUE,lw=1.6)
        ax.scatter(table.estimate,y,s=32,color=BLUE,zorder=3)
        ax.set_yticks(y,labels)
        ax.set_ylim(-.65,len(table)-.35)
        ax.set_xlabel(xt,labelpad=7)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y",length=0,pad=7)
    a.set_xlim(.375,1.095)
    b.set_xlim(-1.2,23.5)
    fig.text(.5,.055,"S1    Dots show the full contrast. Lines span the estimates after omitting one released value at a time.",
             fontsize=9.5,ha="center")
    fig.text(.5,.013,"Dotted lines mark equality. The ranges describe sensitivity to individual values and have no confidence level.",
             fontsize=9.2,ha="center")
    extra(fig,"S1",out)

    fig=page(6.65)
    axes=fig.subplots(1,3,sharey=True)
    fig.subplots_adjust(left=.116,right=.975,bottom=.178,top=.92,wspace=.22)
    df=read("mu26d_promoters","panel").sort_values("gene")
    y=np.arange(len(df))[::-1]
    for ax,q,name in zip(axes,"ABC",["ATAC","H3K18la","H3K4me3"]):
        head(ax,q,name)
        ax.axvline(0,color=MUTED,ls=":",lw=1)
        for yi,(_,row) in zip(y,df.iterrows()):
            color = BLUE if row[name]<0 else ORANGE
            ax.hlines(yi,row[name+"_min"],row[name+"_max"],lw=1.25,color=color)
            ax.scatter(row[name],yi,s=25,marker="o",edgecolors=color,
                       facecolors=color if row[name+"_stable"] else "white",zorder=3)
        ax.set_yticks(y,df.gene,fontstyle="italic")
        ax.tick_params(axis="y",length=0)
        ax.set_xlabel("T3 − control (percentile points)",labelpad=7)
        ax.spines["left"].set_visible(False)
    fig.text(.5,.059,"S2    Lines span estimates after omitting one library at a time. Filled points retain direction under every omission.",
             fontsize=9.4,ha="center")
    fig.text(.5,.021,"Axes differ by assay. The ranges measure sensitivity of relative ranks, without estimating uncertainty across animals.",
             fontsize=9.2,ha="center")
    extra(fig,"S2",out)


def extra(fig,letter,out):
    for ext in ["pdf","svg","png"]:
        fig.savefig(out/f"Mu26_{letter}.{ext}",dpi=300,bbox_inches="tight",pad_inches=.16)
    plt.close(fig)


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
           "A–B are culture values. C–D are serum values. Black bars show mean ± SEM. Mu et al., Fig. 1e,f and Extended Data Fig. 1c,d,f,g.",out)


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
           "Black bars show mean ± SEM across released values. Mu et al., Fig. 2c,d and Extended Data Figs. 2e and 3b,c.",out)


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
           "Points show released values. Black bars show mean ± SEM within each group. Mu et al., Figs. 4d,f, 5c,e and 6d,e.",out)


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
    export(fig,5,"A and B show young recipients two weeks after transfer. Black bars show mean ± SEM across released values. C uses separate cohorts.\n"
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
    export(fig,6,"A–C show values and mean ± SEM. D shows early priming contrasts with late priming absent (−) or present (+).\n"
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
    cmap = LinearSegmentedColormap.from_list("signed",["#95bada","#ffffff","#df9ea9"])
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




def main(out):
    mpl.rcParams.update({"svg.hashsalt":"Mu26.sem", "axes.linewidth":.8,
                         "axes.edgecolor":GRAY, "xtick.color":INK, "ytick.color":INK})
    source.COLORS = COLORS
    source.BLUE, source.ORANGE = COLORS
    load_summaries()
    palette_comparison(out)
    functions = [recall,aging,transfers,source.rna,lung,blood,chromatin,source.marrow,source.recipients]
    for draw in functions:
        draw(out)
    audit = pd.DataFrame(SHOWN.values()).sort_values(["panel","group"])
    audit.to_csv(out/"sem_audit.tsv",sep="\t",index=False,lineterminator="\n")
    supplemental(out)
    for svg in out.glob("*.svg"):
        # Normalize path whitespace before archiving. Preserve all SVG text content.
        lines = svg.read_text(encoding="utf8").splitlines()
        svg.write_bytes(("\n".join(line.rstrip() for line in lines)+"\n").encode())
    with pymupdf.open() as doc:
        ids = [f"F{i:02}" for i in range(1,10)] + ["S1","S2"]
        titles = source.TITLES+["Sensitivity to single values","Sensitivity to single libraries"]
        for k in ids:
            with pymupdf.open(out/("Mu26_"+k+".pdf")) as part:
                assert len(part)==1
                doc.insert_pdf(part)
        doc.set_toc([[1,f"{k}. {name}",i] for i,(k,name) in enumerate(zip(ids,titles),1)])
        doc.set_metadata({"title":"Mu et al. (2026) • Mean ± SEM and omission sensitivity | Ravel"})
        doc.save(out/"Mu_2026_gallery.pdf", garbage=3,deflate=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
