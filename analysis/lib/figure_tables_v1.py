"""Replot Pestal and Divekar TSVs from the original galleries, with Ravel D styling."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np
import pandas as pd

from figure_style_v1 import (COLORS, SHAPES, INK, GRAY, STYLE, DIVERGING, SEQUENTIAL,
                             group_points, export)

R = Path("analysis/research/runs")
NAVY, ROSE, GREEN, GOLD = COLORS
AM = "Car4 Perp Cpne5 Fcgr2b Klf2 Pparg Epcam Cebpb Klf4".split()


def table(run, stem, index=None):
    return pd.read_csv(R/run/(stem+".tsv"), sep="\t", index_col=index)


def pe(run, stem, index=None):
    return table("pestal_dialogue_"+run, stem, index)


def frame(number, caption, height=6.2, width=11.6):
    fig = plt.figure(figsize=(width, height))
    fig.text(.06, .29/height, f"Fig. {number}    "+caption, fontsize=9, va="bottom", linespacing=1.45)
    return fig


def panel(fig, box, name):
    ax = fig.add_axes(box)
    ax.set_title(name)
    return ax


def categories(ax, labels, genes=False):
    ax.set_yticks(range(len(labels)), labels, fontstyle="italic" if genes else "normal")
    ax.set_ylim(len(labels)-.5, -.5)
    ax.tick_params(axis="y", length=0, pad=6)


def key(ax, columns=2):
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.005), ncol=columns,
              handletextpad=.35, columnspacing=1.2, fontsize=8.5)


def zero(ax, vertical=True):
    (ax.axvline if vertical else ax.axhline)(0, color=STYLE["axis"], lw=.75, zorder=0)


def heat(ax, data, labels, limit=3, *, genes=True, flags=None, signed=True):
    a = data.to_numpy(dtype=float)
    scale = (DIVERGING if signed else SEQUENTIAL).with_extremes(bad=STYLE["guide"])
    ax.pcolormesh(a, cmap=scale, vmin=-limit if signed else 0, vmax=limit,
                  edgecolors="white", linewidth=.55)
    ax.set_ylim(len(a), 0)
    ax.set_yticks(np.arange(len(a))+.5, data.index, fontstyle="italic" if genes else "normal")
    ax.set_xticks(np.arange(len(labels))+.5, labels, fontsize=8.7)
    ax.tick_params(length=0, pad=7)
    ax.spines[:].set_visible(False)
    for (i, j), v in np.ndenumerate(a):
        text = "—" if np.isnan(v) else format(v, "+.2f" if signed else ".2f")
        if flags:
            text += flags.get((i, j), "")
        ax.text(j+.5, i+.5, text.replace("-", "−"), ha="center", va="center", fontsize=8.6,
                color="white" if v < -.64*limit or v > (.87 if signed else .64)*limit else INK)


def record(fig, out, stem):
    export(fig, out, stem)
    plt.close(fig)
    return stem


def clearance():
    df = pe("phase1_v1", "contrasts", "gene")
    genes = "Timd4 Marco Olr1 Socs3 Dusp1 Ptpn6 Tlr9".split()
    cols = ["withdrawal1_log2_difference", "withdrawal2_log2_difference", "WT_KO_day0",
            "WT_KO_day7", "WT_KO_day7_without_GSM8763472", "KLF2_EV", "GATA6_EV"]
    fig = frame(1, "Each value is a log₂ RNA contrast. Navy denotes a decrease and rose an increase in the first condition. Colour saturates at ±3.\n"
                "The culture and transfer comparisons use different preparations. These measurements do not establish uptake.", 7.4)
    a = panel(fig, [.125,.535,.83,.37], "A    Clearance receptors and inflammatory regulators")
    heat(a, df.loc[genes, cols], ["Culture − fresh\nRoberts 1", "Culture − fresh\nRoberts 2",
         "WT − KO\nInput", "WT − KO\nDay 7", "WT − KO\nOmit day 7 WT3", "KLF2 − vector", "GATA6 − vector"])
    for x in (2,5):
        a.axvline(x, color="white", lw=4)
    a = panel(fig, [.125,.2,.83,.14], "B    Retinoid and cavity identity genes after induction")
    context = "Gata6 Rara Rarb Rarg Rxra".split()
    df = df.loc[context, cols[-2:]].T
    df.index = ["KLF2 − vector", "GATA6 − vector"]
    heat(a, df, context, genes=False)
    return fig


def lung():
    x = pe("phase2_v2", "recovered", "gene")
    joint = pe("phase2_v2", "origin_reference").dropna(subset=["Klf4_loss"])
    fig = frame(2, "A shows four RNA libraries. Vertical offsets separate the libraries. B shows genes from a separate origin reference matched to the Klf4 contrast.\n"
                "Highlighted genes have stable origin differences of at least one log₂ unit in magnitude. Expression similarity cannot determine cell origin.")
    a = panel(fig, [.1,.235,.32,.57], "")
    b = panel(fig, [.55,.235,.4,.57], "")
    fig.text(.1,.925,"A    Alveolar macrophage libraries",weight="bold",fontsize=10.5)
    fig.text(.55,.925,"B    Origin and knockout contrasts",weight="bold",fontsize=10.5)
    genes = "Klf2 Car4 Perp Epcam Cpne5 Fcgr2b Cebpb Pparg".split()
    for k, col in enumerate(["WTAM1", "WTAM2", "KOAM1", "KOAM2"]):
        a.scatter(np.log2(x.loc[genes,col]+1), np.arange(len(genes))+(k-1.5)*.15, s=27,
                  edgecolors=COLORS[k//2], marker=SHAPES[k//2], label=col,
                  facecolors=COLORS[k//2] if k%2 else "none")
    categories(a, genes, True)
    a.set_xlabel("log₂(TPM + 1)")
    key(a, 4)
    b.scatter(joint.origin, joint.Klf4_loss, color="#999999", alpha=.3, s=4, lw=0, rasterized=True)
    for k, g in enumerate(["TRAM", "MoAM"]):
        z = joint[joint.selected & (joint.direction == g)]
        b.scatter(z.origin,z.Klf4_loss, color=COLORS[k], marker=SHAPES[k], s=12, lw=0,
                  alpha=.7, label=f"{g} higher ({len(z):,})")
    zero(b)
    zero(b, False)
    key(b)
    b.set_xlabel("MoAM − TRAM, log₂(normalized count + 1)")
    b.set_ylabel("Klf4 KO − WT, log₂(TPM + 1)")
    return fig


def overlap():
    x = pe("phase3_v1", "overlap")
    fig = frame(3, "Each row shows paired KLF2 and nonpeak windows within H3K4me2-marked chromatin. Counts refer to matched pairs.\n"
                "The difference in percentage points (pp) uses the matched windows. Distance and acetylation strata reuse pairs.", 5.4)
    a = panel(fig, [.22,.25,.625,.51], "")
    fig.text(.22,.91,"PU.1 overlap in matched 200 bp windows",fontsize=11,weight="bold")
    for i,r in x.iterrows():
        a.plot([100*r.control_rate,100*r.rate],[i,i],color=STYLE["axis"],lw=1.4)
        for j,(col,lab) in enumerate([("control_rate","Matched window"),("rate","KLF2 peak"),
                                     ("mean_pool_rate","Control pool mean")]):
            a.scatter(100*r[col],i,s=65,color=[NAVY,ROSE,INK][j],marker=["o","s","|"][j],
                      label=None if i else lab,zorder=4)
        a.text(1.025,i,f"{r.delta_pp:+.1f} pp",va="center",transform=a.get_yaxis_transform())
    categories(a,[f"{r.group}   ({r.n:,})" for r in x.itertuples()])
    key(a,3)
    a.set_xlim(0,100)
    a.set_xlabel("Windows overlapping a called PU.1 peak (%)")
    return fig


def loci():
    x = pe("detail_v1","locus_summary")
    fig = frame(4, "Bars count intervals in the same set of KLF2 calls. Full peaks and central windows use different overlap rules.\n"
                "The KLF2 and PU.1 data come from separate samples. Overlap alone cannot establish target regulation.")
    a = panel(fig,[.14,.21,.78,.58],"")
    fig.text(.14,.915,"KLF2 intervals and PU.1 overlap at selected loci",fontsize=11,weight="bold")
    for j,(col,label) in enumerate([("mapped","Reciprocal KLF2 intervals"),("full","Full peak overlap"),
                                    ("central","Central window overlap")]):
        a.barh(np.arange(len(x))+(j-1)*.25,x[col],height=.215,color=["#bdbdbd",NAVY,ROSE][j],label=label)
    for i,r in x.iterrows():
        if not r.mapped:
            a.text(.1,i,"Placement failed" if r.peaks else "No KLF2 interval called",va="center",color=GRAY,fontsize=8.7)
    categories(a,x.gene,True)
    a.xaxis.set_major_locator(MaxNLocator(integer=True))
    a.set_xlabel("Intervals")
    key(a,3)
    return fig


def convergence():
    x = pe("verify_v2","joined","gene")
    r = pe("verify_v2","concordance")
    fig = frame(5, f"Each point represents one gene. Rose squares identify {int(x.panel.sum())} prespecified markers and regulators among {len(x):,} genes.\n"
                "Both Cebpb comparisons share four WT libraries and the same Klf4 reference. The rank correlations describe concordance across genes.")
    limit = x[["low","high","Klf4_loss"]].abs().max().max()*1.12
    for j,col in enumerate(["low","high"]):
        rho = r[(r.stratum==col) & (r.universe=="eligible") & (r.response=="all")].rho.item()
        a = panel(fig,[.087+.47*j,.22,.405,.655],f"{'AB'[j]}    CD11b-{col}      Spearman ρ = {rho:.2f}")
        zero(a)
        zero(a,False)
        for k in range(2):
            y = x[x.panel==bool(k)]
            a.scatter(y[col],y.Klf4_loss,s=[5,20][k],alpha=[.17,.82][k],lw=0,marker=SHAPES[k],
                      color=COLORS[k],rasterized=not k)
        for g in ["Pparg","Car4","Cebpb","Klf2"]:
            if g in x.index:
                a.annotate(g,(x.at[g,col],x.at[g,"Klf4_loss"]),xytext=(4,4),textcoords="offset points",
                           fontsize=8,fontstyle="italic")
        a.set(xlim=(-limit,limit),ylim=(-limit,limit),xlabel="Cebpb KO − WT, log₂(CPM + 1)")
        if not j:
            a.set_ylabel("Klf4 KO − WT, log₂(TPM + 1)")
    return fig


def markers():
    df = pe("detail_v1","markers","gene")
    fig = frame(6, "Klf4 and Cebpb columns report knockout minus WT in log₂(TPM + 1) and log₂(CPM + 1), respectively. Colour saturates at ±5.\n"
                "Both CD11b strata share controls. Compare direction across studies. The two panels continue the same marker list.",7.1)
    for j,ids in enumerate(np.array_split(np.arange(len(df)),2)):
        box = [.113+.47*j,.875-.64*len(ids)/14,.345,.64*len(ids)/14]
        a = panel(fig,box,"AB"[j]+"    Alveolar macrophage markers"+(" (continued)" if j else ""))
        heat(a,df.iloc[ids],["Klf4","Cebpb\nCD11b-low","Cebpb\nCD11b-high"],5)
    return fig


def retention(tracks=False):
    r = pe("phase5b_v1","sensitivity") if tracks else pe("phase5_v1","retention")
    info = ("Pairs retained by the accessibility ratio in both individual tracks." if tracks else
            "Pairs retained by the specified ATAC peak filters.")
    fig = frame(8 if tracks else 7, info+" Numbers at right count pairs.\n"
                "Points show KLF2 minus matched nonpeak overlap. Each line spans the range after omitting one chromosome at a time.",5.1)
    for j,label in enumerate(["Proximal","Distal"]):
        t = r[r.stratum==label].set_index("subset")
        t = t.iloc[:5] if tracks else t.loc[["Original","Reciprocal","Both in union","Both runs","Balanced"]]
        a = panel(fig,[.148+.46*j,.26,.29,.57],["A    Under 2 kb from TSS","B    At least 2 kb from TSS"][j])
        zero(a)
        for y,v in enumerate(t.itertuples()):
            a.plot([v.min_omit,v.max_omit],[y,y],color=COLORS[j],lw=1.6)
            a.scatter(v.difference,y,s=32,c=COLORS[j],marker=SHAPES[j],zorder=3)
            a.text(1.05,y,f"{v.n:,}",va="center",transform=a.get_yaxis_transform(),fontsize=9)
        a.margins(x=.1)
        categories(a,t.index)
        a.set_xlabel("PU.1 overlap difference (percentage points)")
    return fig


def origin():
    libs = pe("phase6_v1","libraries")
    comp = pe("phase6_v1","comparison").set_index(["group","subset"])
    fig = frame(9, "A connects libraries with the same SC label. Early gates differ by Siglec-F. B compares the origin and Klf4 contrasts in independent datasets.\n"
                "Ranges omit one SC label at a time. The time filter removes shared large temporal shifts. Lines show sensitivity to omission.",5.7)
    a = panel(fig,[.17,.245,.32,.53],"")
    b = panel(fig,[.595,.245,.345,.53],"")
    fig.text(.17,.91,"A    Klf2 in alveolar macrophages",weight="bold",fontsize=10.5)
    fig.text(.595,.91,"B    Origin and Klf4 loss",weight="bold",fontsize=10.5)
    labels = ["Bleomycin, day 21","Bleomycin, day 60","Influenza, day 4","Influenza, day 60"]
    for i,g in enumerate(["B21","B60","F4","F60"]):
        block = libs[libs.group==g].pivot(index="block",columns="arm",values="Klf2_CPM")
        pairs = np.log2(1+block[["R","D"]]).to_numpy()
        y = i+np.linspace(-.21,.21,len(block))
        for (u,v),pos in zip(pairs,y):
            a.plot([u,v],[pos,pos],lw=.7,color=STYLE["axis"])
        for j,sub in enumerate(["common","remove_time"]):
            a.scatter(pairs[:,j],y,c=COLORS[j],s=24,marker=SHAPES[j],zorder=3,
                      label=None if i else ["Resident","Donor"][j])
            row = comp.loc[(g,sub)]
            y0 = i+(j-.5)*.27
            b.plot([row.min_omit,row.max_omit],[y0,y0],color=COLORS[j],lw=1.5)
            b.scatter(row.rho,y0,color=COLORS[j],s=31,marker=SHAPES[j],zorder=3,
                      label=None if i else ["Shared genes","Time filter"][j])
    for ax in [a,b]:
        key(ax)
        categories(ax,labels if ax==a else [""]*4)
    zero(b)
    a.set_xlabel("Klf2 per library, log₂(CPM + 1)")
    b.set_xlabel("Spearman ρ")
    return fig


def cavity():
    df = pe("phase7_v2","contrasts","gene")
    cols = ["Rosas","Okabe","RA","OM","RA_OM","interaction","withdrawal","ATRA","stroma","BMS","separation"]
    flags = {}
    for i,(_,row) in enumerate(df.iterrows()):
        for j,col in enumerate(cols[:6]):
            if pd.isna(row[col]):
                continue
            if j and row[("Okabe" if j==1 else "RA")+"_supported"] == 0:
                flags[i,j] = "†"
            elif row[col+"_discordant"]:
                flags[i,j] = "·"
    fig = frame(10,"Within-study log₂ expression differences. The colour scale saturates at ±3. A dash indicates a missing value.\n"
                "A dot flags mixed probe signs and † indicates limited Illumina detection. The contrasts use different sources and preparations.",7.25)
    a = panel(fig,[.105,.195,.86,.695],"Cavity macrophage responses to Gata6 loss and environmental signals")
    heat(a,df[cols],["KO\nRosas","KO\nOkabe","RA","Omentum","Both","Interaction","Culture","ATRA","Stroma","BMS493","Transwell"],flags=flags)
    for k in (2,6):
        a.axvline(k,color="white",lw=4)
    return fig


def development():
    z = pe("phase8_v2","stage","gene").loc[AM]
    df = z[["E18","low","high","Klf4_loss"]].copy()
    df.loc[~z.detected,"E18"] = np.nan
    fig = frame(11,"Knockout minus control in log₂(CPM + 1) for Cebpb and log₂(TPM + 1) for Klf4. Colour saturates at ±4. Dashes mark missing or low E18 signal.\n"
                "Both adult CD11b strata share WT libraries. The prenatal samples measure Cebpb loss only.",6.1)
    a = panel(fig,[.135,.22,.79,.64],"Alveolar macrophage gene expression across developmental stages")
    heat(a,df,["Cebpb loss\nE18 pre-AM","Cebpb loss\nAdult CD11b-low","Cebpb loss\nAdult CD11b-high","Klf4 loss\nAdult AM"],4)
    a.axvline(3,color="white",lw=4)
    return fig


def chromatin():
    z = pe("phase8_v2","stage","gene").loc[AM]
    fig = frame(12,"A filled circle indicates a called C/EBPβ peak, an open circle indicates no call and a dash indicates missing data.\n"
                "B aggregates overlapping ATAC peaks. Genes may share a window or peak. These data cannot establish KLF4 occupancy.")
    a = panel(fig,[.125,.22,.255,.645],"A    C/EBPβ binding")
    b = panel(fig,[.53,.22,.36,.645],"B    Local ATAC signal")
    for i,(_,row) in enumerate(z.iterrows()):
        for j,col in enumerate(["ip1","ip2"]):
            if pd.isna(row[col]):
                a.text(j,i,"—",va="center",ha="center")
            else:
                a.scatter(j,i,s=60,edgecolors=NAVY,facecolors=NAVY if row[col]>0 else "white")
        if pd.isna(row.ATAC):
            b.text(.03,i,"No mapped ATAC peak",transform=b.get_yaxis_transform(),va="center",color=GRAY,fontsize=8.5)
        else:
            b.barh(i,row.ATAC,color=ROSE if row.ATAC>0 else NAVY,height=.5)
            b.text(1.04,i,f"{row.ATAC:+.2f}",transform=b.get_yaxis_transform(),va="center",fontsize=9)
    a.set_xticks([0,1],["WT ChIP 1","WT ChIP 2"])
    a.set_xlim(-.55,1.55)
    categories(a,AM,True)
    categories(b,AM,True)
    zero(b)
    b.set_xlabel("Cebpb KO − WT, log₂(CPM + 1)")
    return fig


def counts(which, number):
    values = table("pestal_gallery_counts_v1","plot_values")
    meta = table("pestal_gallery_counts_v1","libraries")
    df = values[values.experiment==which].merge(meta[meta.experiment==which],on="accession",validate="many_to_one")
    rows = 3 if which=="cavity" else 4
    fig = frame(number,"Each symbol represents one RNA library. Black ticks mark means of the displayed log₂(CPM + 1) values within groups.\n"
                "Library independence at the animal level is unknown. No SEM is shown.",height=2*rows+1.65)
    labels = ["Input WT","Input KO","Day 7 WT","Day 7 KO"] if rows==3 else ["WT","KO"]
    fig.text(.09,.935,("Cavity macrophages during transfer" if rows==3 else "Alveolar macrophages after Klf4 loss"),
             fontsize=11,weight="bold")
    axes = fig.subplots(rows,3,sharey=True)
    fig.subplots_adjust(left=.09,right=.97,bottom=.16 if rows==3 else .135,top=.855 if rows==3 else .865,hspace=.85,wspace=.26)
    for a,(gene,x) in zip(axes.flat,df.groupby("gene",sort=False),strict=True):
        for k,g in enumerate(labels):
            group_points(a,k,x.loc[x.group==g,"log2_cpm_plus1"],k%2,unit="RNA library",summary="mean")
        a.set_xticks(range(len(labels)),labels,fontsize=8)
        a.set_xlim(-.47,len(labels)-.53)
        a.set_title(gene,fontstyle="italic",pad=7)
    fig.supylabel("log₂(CPM + 1)",x=.025,fontsize=10)
    return fig


def libraries(stage, name, number):
    run = "pestal_"+stage+"_v1"
    labels = table(run,"libraries")["sample"]
    tpm = table(run,"markers","gene")[labels]
    fig = frame(number,"Columns are RNA libraries. Colour represents log₂(gene TPM + 1) within this experiment. Grey denotes missing values.\n"
                "The transfer, overexpression and lung experiments use separate libraries and colour scales.",7.45)
    a = panel(fig,[.13,.31,.70,.58],name)
    grid = a.pcolormesh(np.log2(1+tpm),cmap=SEQUENTIAL.with_extremes(bad=STYLE["guide"]),
                        vmin=0,edgecolors="white",linewidth=.55)
    a.set_yticks(np.arange(len(tpm))+.5,tpm.index,fontstyle="italic")
    a.set_xticks(np.arange(len(labels))+.5,labels,ha="right",rotation=32,fontsize=8.7)
    a.invert_yaxis()
    a.tick_params(length=0,pad=6)
    a.spines[:].set_visible(False)
    fig.colorbar(grid,cax=fig.add_axes([.875,.31,.018,.58]),label="log₂(gene TPM + 1)")
    return fig


def native():
    df = table("pestal_regulatory_v1","markers","gene")
    fig = frame("S3","A shows published log₂ fold changes. Colour saturates at ±17. Dashes mark missing values.\n"
                "B counts native KLF2 peak overlaps in the combined BED file. An overlap cannot establish regulation.")
    a = panel(fig,[.11,.225,.475,.64],"A    Transfer and overexpression")
    heat(a,df[["S2_author_lfc","S3_author_lfc","S4_author_lfc"]],["Transfer day 7\nWT − KO","KLF2 OE\n− empty","GATA6 OE\n− empty"],17)
    b = panel(fig,[.70,.225,.24,.64],"B    KLF2 peak overlap")
    b.barh(range(len(df)),df.overlap,color=NAVY,height=.58)
    categories(b,[""]*len(df))
    b.set_xlabel("Combined BED overlaps")
    b.xaxis.set_major_locator(MaxNLocator(integer=True))
    return fig


def pestal(out):
    pages = []
    for n, draw in enumerate((clearance,lung,overlap,loci,convergence,markers,retention,
                              lambda: retention(True),origin,cavity,development,chromatin),1):
        pages.append(record(draw(),out,f"Pe25_F{n:02}"))
    for n,draw in enumerate((lambda: counts("cavity","S1"),
                             lambda: libraries("transfer","Cavity macrophage RNA by transfer library","S2"),
                             native,lambda: libraries("regulatory","Macrophage RNA after overexpression","S4"),
                             lambda: counts("lung","S5"),
                             lambda: libraries("lung","Alveolar macrophage RNA by library","S6")),1):
        pages.append(record(draw(),out,f"Pe25_S{n:02}"))
    return pages


FACTORS = ("WTAP VIRMA ZC3H13 METTL3 METTL14 YTHDC1 YTHDC2 YTHDF1 YTHDF2 YTHDF3 "
           "FTO ALKBH5 SETDB1 TRIM28 ZNF10 DNMT1 DNMT3A DNMT3B DNMT3L").split()
APEX = FACTORS + "RBM15 RBM15B UHRF1 SIN3A HDAC2 KDM1A CBX5".split()
LABELS = ["S3    24 h, N-terminal","S4    24 h, C-terminal","S5    48 h, N-terminal*"]
SUP = "n2_divekar_2026_supplement_v2"


def screen():
    x = table(SUP,"screen").dropna(subset=["crispri_log2fc","crisproff_log2fc"])
    fig = frame("S1","Each point is a released CD55 screen score. No-site controls and selected factors are highlighted. The dashed line marks equal scores.\n"
                "Humagne A and B are distinct libraries. Many rows share the same screen.",6.2)
    axes = fig.subplots(1,2,sharex=True,sharey=True)
    fig.subplots_adjust(left=.09,right=.97,top=.86,bottom=.22,wspace=.15)
    for j,a in enumerate(axes):
        df = x[x.table==f"S{j+1}"]
        a.scatter(df.crispri_log2fc,df.crisproff_log2fc,c=NAVY,s=4,lw=0,alpha=.24,
                  rasterized=True,label="All scored rows")
        for group,c,shape,label in [(df.gene.str.contains("NO_SITE",na=False),GREEN,"^","No-site control"),
                                    (df.gene.isin(FACTORS),ROSE,"s","Selected factors")]:
            d = df[group]
            if len(d):
                a.scatter(d.crispri_log2fc,d.crisproff_log2fc,s=16,alpha=.8,marker=shape,color=c,lw=0,label=label)
        a.axline((0,0),slope=1,ls="--",lw=.85,color=GRAY)
        a.set_xlabel("CRISPRi log₂ enrichment")
        a.set_title(f"{'AB'[j]}    Humagne {'AB'[j]}   ({len(df):,} scored)")
        a.legend(loc="lower right",fontsize=8.3)
    axes[0].set_ylabel("CRISPRoff log₂ enrichment")
    return fig


def screen_factors():
    x = table(SUP,"screen_factors")
    fig = frame("S2","Points show the published library scores after subtracting CRISPRi from CRISPRoff.\n"
                "A missing score stays blank. These comparisons use the same screens as S1.",7.3,9)
    a = panel(fig,[.19,.19,.73,.63],"")
    fig.text(.19,.918,"CD55 screen contrasts for selected factors",weight="bold",fontsize=11)
    zero(a)
    for j,t in enumerate(["S1","S2"]):
        y = x[x.table==t].drop_duplicates("gene",keep="last").set_index("gene").reindex(FACTORS)
        a.scatter(y.off_minus_i,np.arange(len(y))+(j-.5)*.28,c=COLORS[j],marker=SHAPES[j],
                  label=f"Humagne {'AB'[j]} (table {t})",s=25)
    categories(a,FACTORS,True)
    a.set_xlabel("CRISPRoff − CRISPRi, log₂ enrichment")
    key(a)
    return fig


def apex_panels(out):
    df = table(SUP,"apex")
    hits = df.drop_duplicates(["gene","table"],keep="last").pivot(index="gene",columns="table",values="log2fc")
    hits = hits.loc[[g for g in APEX if g in hits.index],["S3","S4","S5"]]
    foot = "*The S5 source header and caption disagree. The PDF title and Fig. 3C support the 48 h label."
    fig = frame("S3","APEX2 log₂ fold change relative to dCas9 alone. Grey dashes mark absence from positive-hit tables.\n"+foot,
                max(5.2,2.5+.30*len(hits)),9)
    a = panel(fig,[.18,.22,.76,.64],"Selected proteins in APEX2 hit lists")
    heat(a,hits,LABELS,limit=hits.max().max(),genes=False,signed=False)
    pages = [record(fig,out,"Di26_S03")]
    fig = frame("S4","Each circle shows one released hit. Rose squares mark factors in the selected panel. Ranks are specific to each list.\n"+foot,5.2)
    axes = fig.subplots(1,3,sharey=True)
    fig.subplots_adjust(left=.09,right=.97,top=.835,bottom=.255,wspace=.15)
    for j,a in enumerate(axes):
        x = df[df.table==f"S{j+3}"].sort_values("log2fc",ascending=False,kind="stable")
        ranks = np.arange(len(x))+1
        mark = x.gene.isin(APEX)
        a.scatter(ranks,x.log2fc,c=NAVY,s=8,lw=0,alpha=.72)
        a.scatter(ranks[mark],x.log2fc[mark],c=ROSE,s=21,lw=.35,edgecolors="white",marker="s")
        a.set_title("ABC"[j]+"    "+LABELS[j])
        a.set_xlabel("Rank among released hits")
    axes[0].set_ylabel("APEX2 log₂ fold change")
    return pages+[record(fig,out,"Di26_S04")]


def divekar(out):
    return [record(screen(),out,"Di26_S01"),record(screen_factors(),out,"Di26_S02")]+apex_panels(out)
