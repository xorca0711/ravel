"""Nb3 figures 10–12. Rendering and numerical readback only, no new screen fitting."""
import sys
import json
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
from pathlib import Path as P
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D

out = P(sys.argv[1])
runs = P("analysis/research/runs")
def read(s,n):
    return pd.read_csv(runs/("nb3_"+s+"_v1")/(n+".tsv"),sep="\t")

def export(df,n):
    df.to_csv(out/n,sep="\t",index=False,na_rep="NA",lineterminator="\n")

palette = json.loads(P("analysis/config/palette.json").read_text(encoding="utf8"))
blue, orange, teal, _ = palette["categorical"].values()
ink = "black"
muted = palette["muted"]
diverging = LinearSegmentedColormap.from_list("nb3_signed", [blue, palette["surface"], orange], N=257)
mpl.rcParams.update({"font.family":["Times New Roman","STIXGeneral"],"font.size":11,
    "mathtext.fontset":"stix","axes.labelsize":10.5,"axes.linewidth":.65,"axes.spines.top":False,
    "axes.spines.right":False,"axes.spines.left":False,"xtick.labelsize":10,"ytick.labelsize":10,
    "xtick.major.size":3,"ytick.major.size":0,"pdf.fonttype":42,"svg.fonttype":"none",
    "svg.hashsalt":"Nb3-print","axes.axisbelow":True,"lines.solid_capstyle":"butt"})
def page(source):
    fig = plt.figure(figsize=(12,8),facecolor="white")
    # Keep the title in the gallery caption, following Nb3 F03 and F04.
    fig.text(.5,.040,source,fontsize=10.2,ha="center")
    return fig

def panel(f,x,y,letter,title):
    f.text(x,y,letter,fontsize=14,fontweight="bold")
    f.text(x+.026,y,title,fontsize=12.4,fontweight="bold")

def finish(f,name):
    for ext in ("png","svg","pdf"):
        f.savefig(out/(name+"."+ext),dpi=300,facecolor="white")
    pages.savefig(f)
    plt.close(f)

def zero(ax):
    ax.axvline(0,color=muted,lw=.7,ls=(0,(2,3)))

def medline(ax,names,ys):
    ax.set_yticks(range(len(names)),names)
    ax.set_ylim(len(names)-.5,-.5)
    zero(ax)
    for i,y in enumerate(ys):
        ax.plot([y.low,y.high],[i,i],c=blue,lw=1.1)
        ax.plot([y.low,y.high],[i,i],ls="",marker="|",ms=5,c=blue,mew=.95)
        ax.scatter(y["median"],i,c=blue,s=31,zorder=3)

def linelegend(color,name,mark="o"):
    return Line2D([],[],color=color,label=name,marker=mark,markerfacecolor=color,ls="",ms=5.5)

hs = read("human","subjects")
s = read("human","summary")
det = read("human","detection")
a = read("audit","human_check")
assert len(a)==16 and a.gap.max()<1e-9
assert read("audit","binding_check").max_diff.max()<1e-8
hab = read("habermann","subjects")
hqc = read("habermann","linkage")
hd = read("habermann","detection")
assert hqc.n.sum()==hqc.umi.sum()==hqc.detected.sum()==9311
assert hd.n.sum()==9309 and hd.SPRR1A.sum()==0
primary = hs[hs.comparison=="primary"].set_index("subject")
subjects = ["Donor "+str(i) for i in range(1,9)]+["IPF 1","IPF 2","IPF 3","IPF 4","SSc-ILD 1","SSc-ILD 2","HP","PM-ILD"]
primary = primary.loc[subjects]
assert int(primary.n.sum())==int(a.cells.sum())==26586
assert np.isclose(primary.rho.median(),s.query("comparison=='primary' and field=='rho'")["median"].iloc[0])
counts = det.groupby("gene").positive.sum()
assert counts.SPRR1A==0
summary = []
for study,df in [("Reyfman",hs),("Habermann",hab)]:
    for k,y in df.groupby("comparison"):
        y = y.dropna(subset=["rho"])
        if not len(y):
            continue
        for floor in (0,50):
            z = y[y.n>=floor]
            if len(z):
                summary.append(dict(study=study,comparison=k,minimum_cells=floor,subjects=len(z),cells=z.n.sum(),
                                    median=z.rho.median(),positive=(z.rho>0).sum(),excess=z.excess.median() if z.excess.notna().any() else np.nan,
                                    one_library=z[z.libraries==1].rho.median() if "libraries" in z else z.rho.median()))
export(pd.DataFrame(summary),"cohorts.tsv")

pages = PdfPages(out/"Nb3_phase1_2.pdf")
f = page("Figure 10.   Interferon and transition-associated RNA in human AT2 cells.   A–B, Reyfman (GSE122960).   C, Habermann (GSE135893).")
panel(f,.055,.942,"A","Within-subject coexpression (AT2 cells)")
ax = f.add_axes([.186,.216,.294,.674])
zero(ax)
for i,(u,row) in enumerate(primary.iterrows()):
    ax.plot([row.low,row.high],[i,i],c=muted,lw=1.2)
    ax.scatter(row.rho,i,marker="o" if i<8 else "s",facecolors=blue if i<8 else "white",s=30,zorder=4,edgecolors=blue if i<8 else orange,lw=1.4)
ax.axvline(primary.rho.median(),ls=(0,(6,3)),lw=1.05,c=teal)
ax.set_yticks(range(16),[f"{u}    ({int(row.n):,})" for u,row in primary.iterrows()])
ax.set_ylim(15.65,-.7)
ax.set_xlabel("Depth-adjusted Spearman ρ",labelpad=6)
f.text(.065,.104,"Lines show the central 95% of depth-matched shuffles. The long dashed line\nmarks the median across subjects. Open squares indicate fibrotic explants.",size=9.8,linespacing=1.3)
panel(f,.535,.942,"B","Sensitivity to genes and sequencing depth")
ax = f.add_axes([.683,.605,.265,.282])
labels = ["Full panel","Omit IFITM3","Omit KRT8","1,000 UMIs per cell","Hypoxia vs transition"]
ks = ["primary","omit_IFITM3","omit_KRT8","equal_UMI","hypoxia_transition"]
tab = s[s.field=="rho"].set_index("comparison")
medline(ax,labels,[tab.loc[t] for t in ks])
ax.set_xlim(-.04,.105)
ax.set_xticks([-.04,0,.04,.08])
ax.set_xlabel("Median ρ and 95% subject bootstrap interval",labelpad=5,fontsize=10.5)
panel(f,.535,.444,"C","Habermann cohort (subjects)")
ax = f.add_axes([.673,.193,.275,.199])
zero(ax)
rng = np.random.default_rng(135893)
for i,k in enumerate(["primary","omit_IFITM3","omit_KRT8"]):
    data = hab[hab.comparison==k].dropna(subset=["rho"])
    ax.scatter(data.rho,i+rng.uniform(-.23,.23,len(data)),facecolors=np.where(data.n<50,"white",blue),edgecolors=blue,s=18,lw=.75,alpha=.84)
    if len(data):
        ax.scatter(data.rho.median(),i,c=orange,s=50,marker="D",edgecolors="white",linewidth=.8,zorder=5)
    ax.text(-.022,i,["Full panel","Omit IFITM3","Omit KRT8"][i]+"  ("+str(len(data))+")",transform=ax.get_yaxis_transform(),
            ha="right",va="center",fontsize=9.8)
ax.set_yticks([])
ax.set_ylim(2.5,-.5)
ax.set_xlabel("Subject ρ   (open circles for <50 cells, diamonds for medians)",fontsize=9.8)
finish(f,"Nb3_F10_human")
mm = read("mouse","samples")
by = read("mouse","day")
mg = read("mouse","genes")
q = read("mousekeys","checks")
assert mm.usable.all() and len(mm)==25 and (mm.cells==mm.match_after_reporters).all()
assert mm.cells.sum()==123189
rec = mm.merge(q[["subject","AT2","basal","linked"]],on="subject",suffixes=("","_audit"),validate="1:1")
assert (rec.basal==rec.basal_audit).all() and (rec.at2==rec.AT2_audit).all() and (rec.cells==rec.linked).all()
assert np.allclose(mm.basal*100/mm.epi,mm.basal_pct)
mean = mg[mg.panel=="IFN"].groupby("subject").score.mean()
assert np.allclose(mean.loc[mm.subject].values,mm.IFN)
for t in by.dropna(subset=["rho"]).itertuples():
    vals = mm[mm.day==t.day]
    alt = vals[t.exposure].rank().corr(vals[t.endpoint].rank())
    assert np.isclose(alt,t.rho)
days = sorted(mm.day.unique())
f = page("Figure 11.   Basal-like cells and AT2 interferon RNA after influenza injury.   A–B, bars indicate medians.   Niethamer (GSE262927), 25 samples.")
panel(f,.055,.942,"A","Interferon-associated RNA in AT2 cells")
panel(f,.535,.942,"B","Krt5-labelled cells among epithelial cells")
for i,(variable,color,lab) in enumerate([("IFN",blue,"Mean log-normalized RNA"),("basal_pct",orange,"Epithelial cells (%)")]):
    ax = f.add_axes([.115+.48*i,.613,.35,.275])
    ax.spines["left"].set_visible(True)
    for j,d in enumerate(days):
        v = mm.loc[mm.day==d,variable]
        p = j+np.linspace(-.16,.16,len(v))
        ax.scatter(p,v,facecolors=color,s=32,zorder=3,lw=.55,edgecolor="white",alpha=.9)
        ax.plot([j-.23,j+.23],[v.median()]*2,c=ink,lw=1.15,zorder=4)
    ax.set_ylabel(lab)
    ax.set_xticks(range(len(days)),[str(x) if x else "Base" for x in days])
    ax.set_xlabel("Day after injury")
    ax.set_ylim(bottom=-.035*mm[variable].max(),top=mm[variable].max()*1.07)
panel(f,.055,.485,"C","Day 42 samples (n = 8)")
ax = f.add_axes([.115,.167,.35,.261])
z = mm[mm.day==42]
ax.spines["left"].set_visible(True)
ax.scatter(z.basal_pct,z.IFN,s=41,c=blue,zorder=3,edgecolors="white",lw=.5)
for t in z.itertuples():
    ax.annotate(t.subject.split("-")[-1],(t.basal_pct,t.IFN),xytext=(5,(-6 if t.subject.endswith("127") else 2)),textcoords="offset points",fontsize=9.1)
ax.set_xlim(-1,65)
ax.set_ylim(z.IFN.min()-.006,z.IFN.max()+.008)
ax.set_ylabel("Mean AT2 interferon score")
ax.set_xlabel("Krt5-labelled epithelial cells (%)")
panel(f,.535,.485,"D","Within-day association by aggregation method")
ax = f.add_axes([.702,.167,.247,.261])
zero(ax)
sel = by[(by.n>=4)&(by.exposure=="basal_pct")].sort_values(["day","endpoint"])
for i,t in enumerate(sel.itertuples()):
    color = orange if i%2 else blue
    ax.plot([t.loo_min,t.loo_max],[i,i],color=color,lw=1.15)
    ax.plot([t.loo_min,t.loo_max],[i,i],ls="",marker="|",ms=6,c=color)
    ax.scatter(t.rho,i,s=32,marker="s" if i%2 else "o",edgecolors=color,facecolors="white" if i%2 else color,zorder=4,lw=1.3)
ax.set_yticks(range(len(sel)),[f"Day {t.day}  ·  "+("pseudobulk" if t.endpoint=="IFN_bulk" else "cell mean") for t in sel.itertuples()])
ax.set_ylim(len(sel)-.5,-.5)
ax.set_xlim(-1.04,1.04)
ax.set_xlabel("Spearman ρ and leave-one-sample-out range",fontsize=9.8)
finish(f,"Nb3_F11_mouse")
ef = read("binding","effects")
markers = read("binding","markers")
om = read("binding","omit")
ar = read("binding","archive")
assert ar.max_abs_difference.max()<1e-8
assert om.manual_gap.max()<1e-8
selected = ef[(ef.group=="b")&(ef.window==1000)]
genes = selected[selected.reference=="TIGIT"]
assert np.allclose(genes.difference,genes.logFC-genes.control_fc)
tgs = ["NKX21","BECN1","KEAP1","TRP53","SLC34A2"]
show = ["Nkx2-1","Becn1","Keap1","Trp53","Slc34a2"]
mu = selected.groupby(["target","reference"]).difference.median().unstack().loc[tgs]
bounds = om.groupby("contrast").omitted.agg(["min","max"]).loc[tgs]
assert np.allclose(mu.TIGIT,om.groupby("contrast").estimate.first().loc[tgs])
assert genes.groupby("target").gene.nunique().eq(349).all()
pan = markers[markers.reference=="TIGIT"].groupby(["target","program"]).logFC.median().unstack().loc[tgs]
cs = ef[(ef.reference=="TIGIT")&(ef.window==1000)].groupby(["target","group"]).difference.median().unstack().loc[tgs]
extra = ef[(ef.reference=="TIGIT")&(ef.window==2000)&(ef.group=="b")].groupby("target").difference.median()
table = mu.join(bounds).join(cs).join(extra.rename("at2_2kb")).join(pan)
export(table.reset_index(),"targets.tsv")
f = page("Figure 12.   Day-14 epithelial RNA in technical wells (GSE307112).   Promoter classes from Little et al., Supplementary Data 1.   A, 349 AT2-linked genes.")
panel(f,.055,.942,"A","AT2-linked genes relative to matched genes")
ax = f.add_axes([.135,.560,.324,.291])
zero(ax)
for i,t in enumerate(tgs):
    ax.plot(bounds.loc[t].values,[i,i],lw=1.3,c=muted)
    for k,c,shift,mark in [("TIGIT",blue,0,"o"),("TDTOMATO",orange,-.21,"^"),("joint",teal,.21,"s")]:
        ax.scatter(mu.loc[t,k],i+shift,facecolors=c,s=34,zorder=3,marker=mark,edgecolors="white",lw=.5)
ax.set_yticks(range(5),show,fontstyle="italic")
ax.set_xlim(-.38,.12)
ax.set_ylim(4.6,-.6)
ax.set_xlabel("Median paired difference in log₂ fold change",fontsize=10.5)
ax.legend(handles=[linelegend(blue,"TIGIT"),linelegend(orange,"tdTomato","^"),linelegend(teal,"Joint","s")],
          loc="lower center",bbox_to_anchor=(.5,.994),frameon=False,ncol=3,handletextpad=.2,columnspacing=1.3,fontsize=10)
panel(f,.532,.942,"B","Specificity across promoter classes")
def heat(ax,tab,cols,lim,fmt):
    # Preserve signed values and black lettering over a restrained blue–orange scale.
    arr = tab.to_numpy()
    ax.axis("off")
    ax.set_xlim(-1.40,len(cols)-.50)
    ax.set_ylim(5.22,-.98)
    ax.text(-1.32,-.5,"Target",fontsize=10,weight="bold",va="center")
    for j,label in enumerate(cols):
        ax.text(j,-.5,label,fontsize=9.6,ha="center",va="center",weight="bold")
    for y,lw in [(-.96,.8),(.03,.5),(5.15,.8)]:
        ax.axhline(y,color="black",lw=lw)
    for i,row in enumerate(arr):
        ax.text(-1.32,i+.58,show[i],fontsize=10.5,fontstyle="italic",va="center")
        for j,v in enumerate(row):
            color = diverging(.5 + .41 * np.clip(v/lim,-1,1))
            ax.add_patch(Rectangle((j-.49,i+.09),.98,.98,facecolor=color,edgecolor="none",zorder=0))
            ax.text(j,i+.58,format(v,fmt).replace("-","−"),fontsize=10.5,ha="center",va="center",weight="normal")
aa = f.add_axes([.528,.554,.435,.326])
heat(aa,cs[["b","a","c","d"]],["AT2","AT1","Lineage","Housekeeping"],.30,"+.3f")
f.text(.753,.516,"Median paired difference relative to TIGIT",ha="center",fontsize=10.5)
panel(f,.055,.403,"C","Marker expression in the same contrasts")
ax = f.add_axes([.058,.122,.561,.233])
heat(ax,pan[["AT2_figure3","AT1_maintext","transition_figure3","gastric_maintext","hypoxia_figure3","stress"]],
     ["AT2","AT1","Transition","Gastric","Hypoxia","Stress"],3,"+.2f")
f.text(.664,.335,"Comparisons",fontsize=11.6,weight="bold")
f.text(.664,.136,"A   Lines show single-well omission ranges.\nB   Each class has its own matched controls.\nC   Median marker log₂ fold change vs TIGIT.\n\nBlue indicates decreases and orange increases.\nShading saturates at ±0.30 in B and ±3 in C.",fontsize=10.3,linespacing=1.4)
finish(f,"Nb3_F12_binding")
pages.close()
