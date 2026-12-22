"""Nb3 figures 10–12. Rendering and numerical readback only, no new screen fitting."""
import sys
from pathlib import Path as P
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D

out = P(sys.argv[1])
runs = P("analysis/research/runs")
def read(s,n):
    return pd.read_csv(runs/("nb3_"+s+"_v1")/(n+".tsv"),sep="\t")

def export(df,n):
    df.to_csv(out/n,sep="\t",index=False,na_rep="NA",lineterminator="\n")

ink,gray,grid = "#162D42","#526B7E","#DCE5EB"
teal,blue,rose,gold = "#00766D","#326BA8","#B44047","#AA5D12"
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"text.color":ink,
    "axes.labelcolor":ink,"axes.labelsize":9,"axes.spines.top":False,"axes.spines.right":False,
    "axes.spines.left":False,"axes.edgecolor":grid,"xtick.color":gray,"ytick.color":gray,
    "xtick.labelsize":8.5,"ytick.labelsize":8.5,"xtick.major.size":0,"ytick.major.size":0,
    "pdf.fonttype":42,"svg.fonttype":"none","svg.hashsalt":"Nb3","axes.axisbelow":True})
def page(n,title,subtitle,source):
    fig = plt.figure(figsize=(12,7.5),facecolor="white")
    fig.text(.055,.935,f"RAVEL     /     ALVEOLAR REPAIR      •      FIGURE {n}",fontsize=9,weight="bold",color=teal)
    fig.text(.055,.878,title,fontsize=18,weight="bold")
    fig.text(.055,.833,subtitle,fontsize=10.2,color=gray)
    fig.add_artist(Line2D([.055,.955],[.808,.808],transform=fig.transFigure,color=grid,lw=1))
    fig.add_artist(Line2D([.055,.955],[.073,.073],transform=fig.transFigure,color=grid,lw=1))
    fig.text(.055,.032,source,fontsize=8.4,color=gray)
    return fig

def panel(f,x,y,letter,title):
    f.text(x,y,letter,color=teal,fontsize=12,fontweight="bold")
    f.text(x+.026,y,title,fontsize=11,fontweight="bold")

def finish(f,name):
    for ext in ("png","svg","pdf"):
        f.savefig(out/(name+"."+ext),dpi=300,facecolor="white")
    pages.savefig(f)
    plt.close(f)

def zero(ax):
    ax.grid(axis="x",color=grid,lw=.65)
    ax.axvline(0,color=gray,lw=.85)

def medline(ax,names,ys):
    ax.set_yticks(range(len(names)),names)
    ax.set_ylim(len(names)-.5,-.5)
    zero(ax)
    for i,y in enumerate(ys):
        ax.plot([y.low,y.high],[i,i],c=teal,lw=2)
        ax.scatter(y["median"],i,c=teal,s=29,zorder=3)

def linelegend(color,name,mark="o"):
    return Line2D([],[],color=color,label=name,marker=mark,ls="",ms=5)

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
f = page(10,"IFN and transition markers show weak cellular overlap",
         "Human AT2 cells  /  Within-subject correlations after adjusting for RNA depth. Each subject contributes one estimate.",
         "Reyfman  •  GSE122960      |      Habermann  •  GSE135893      |      RNA coexpression cannot determine lineage or the interferon ligand.")
panel(f,.055,.75,"A","Reyfman subjects and AT2 cell counts")
ax = f.add_axes([.198,.218,.282,.480])
zero(ax)
for i,(u,row) in enumerate(primary.iterrows()):
    ax.plot([row.low,row.high],[i,i],c="#A2B4C1",lw=2.7,solid_capstyle="round")
    ax.scatter(row.rho,i,c=teal if i<8 else blue,s=29,zorder=4,edgecolors="white",lw=.5)
ax.axvline(primary.rho.median(),ls="--",lw=1,c=rose)
ax.set_yticks(range(16),[f"{u}    ({int(row.n):,})" for u,row in primary.iterrows()])
ax.set_ylim(15.65,-.7)
ax.set_xlabel("Residual Spearman ρ",labelpad=6)
f.text(.055,.108,"Gray bars show the central 95% of depth-matched shuffles.\nThe dashed line marks the median observed correlation.",size=8.3,color=gray,linespacing=1.4)
panel(f,.535,.75,"B","Sensitivity to genes and sequencing depth")
ax = f.add_axes([.698,.498,.247,.187])
labels = ["Full panel","Omit IFITM3","Omit KRT8","1,000 UMIs per cell","Hypoxia vs transition"]
ks = ["primary","omit_IFITM3","omit_KRT8","equal_UMI","hypoxia_transition"]
tab = s[s.field=="rho"].set_index("comparison")
medline(ax,labels,[tab.loc[t] for t in ks])
ax.set_xlim(-.04,.1)
ax.set_xticks([-.04,0,.04,.08])
ax.set_xlabel("Median ρ and 95% subject bootstrap interval",labelpad=5,fontsize=8.5)
panel(f,.535,.378,"C","Same panels in a second cohort")
ax = f.add_axes([.675,.176,.27,.151])
zero(ax)
rng = np.random.default_rng(135893)
for i,k in enumerate(["primary","omit_IFITM3","omit_KRT8"]):
    data = hab[hab.comparison==k].dropna(subset=["rho"])
    ax.scatter(data.rho,i+rng.uniform(-.16,.16,len(data)),c=np.where(data.n<50,"#98A6B6",blue),s=16,alpha=.79,lw=0)
    if len(data):
        ax.scatter(data.rho.median(),i,c=ink,s=46,marker="D",edgecolors="white",linewidth=.5,zorder=5)
    ax.text(-.022,i,["Full panel","Omit IFITM3","Omit KRT8"][i]+"  ("+str(len(data))+")",transform=ax.get_yaxis_transform(),
            ha="right",va="center",fontsize=8.5)
ax.set_yticks([])
ax.set_ylim(2.5,-.5)
ax.set_xlabel("Subject ρ   /   gray <50 cells   /   diamond marks median",fontsize=8.5)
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
f = page(11,"Basal-like cells and the AT2 interferon response after injury",
    "Mouse lung  /  Each dot represents one labelled capture. Sampling days are shown separately to avoid conflating recovery time with association.",
    "Niethamer  •  GSE262927      |      25 labelled samples      |      Dissociated cells cannot establish pod location, signalling direction or ligand source.")
panel(f,.055,.75,"A","AT2 interferon RNA by sampling day")
panel(f,.535,.75,"B","Krt5-labelled cells among epithelial cells")
for i,(variable,color,lab) in enumerate([("IFN",teal,"Mean log-normalized RNA"),("basal_pct",blue,"Epithelial cells (%)")]):
    ax = f.add_axes([.115+.48*i,.493,.346,.207])
    ax.grid(axis="y",color=grid,lw=.7)
    for j,d in enumerate(days):
        v = mm.loc[mm.day==d,variable]
        p = j+np.linspace(-.16,.16,len(v))
        ax.scatter(p,v,c=color,s=24,zorder=3,alpha=.8,lw=.4,edgecolor="white")
        ax.plot([j-.23,j+.23],[v.median()]*2,c=ink,lw=1.4,zorder=4)
    ax.set_ylabel(lab)
    ax.set_xticks(range(len(days)),[str(x) if x else "Base" for x in days])
    ax.set_xlabel("Day after injury   /   bars indicate median")
    ax.set_ylim(bottom=-.035*mm[variable].max(),top=mm[variable].max()*1.07)
panel(f,.055,.378,"C","Day 42 samples")
ax = f.add_axes([.115,.155,.346,.17])
z = mm[mm.day==42]
ax.grid(color=grid,lw=.7)
ax.scatter(z.basal_pct,z.IFN,s=39,c=teal,zorder=3,edgecolors="white",lw=.5)
for t in z.itertuples():
    ax.annotate(t.subject.split("-")[-1],(t.basal_pct,t.IFN),xytext=(5,(-6 if t.subject.endswith("127") else 2)),textcoords="offset points",fontsize=7.7)
ax.set_xlim(-1,65)
ax.set_ylim(z.IFN.min()-.006,z.IFN.max()+.008)
ax.set_ylabel("AT2 IFN score")
ax.set_xlabel("Krt5-labelled epithelial cells (%)")
panel(f,.535,.378,"D","Within-day association depends on aggregation")
ax = f.add_axes([.687,.155,.26,.17])
zero(ax)
sel = by[(by.n>=4)&(by.exposure=="basal_pct")].sort_values(["day","endpoint"])
for i,t in enumerate(sel.itertuples()):
    ax.plot([t.loo_min,t.loo_max],[i,i],color=gray,lw=2)
    ax.scatter(t.rho,i,s=35,color=blue if i%2 else teal,zorder=4)
ax.set_yticks(range(len(sel)),[f"Day {t.day}  ·  "+("pseudobulk" if t.endpoint=="IFN_bulk" else "cell mean") for t in sel.itertuples()])
ax.set_ylim(len(sel)-.5,-.5)
ax.set_xlim(-1.03,1.03)
ax.set_xlabel("Spearman ρ   /   bars show omission range",fontsize=8.5)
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
f = page(12,"Gastric markers and NKX2-1–linked RNA can diverge",
    "Mouse alveolospheres  /  Day 14. The AT2 comparison pairs 349 promoter-linked genes with expression-matched reference genes.",
    "Nabhan  •  GSE307112      |      Little et al.  •  Supplementary Data 1      |      RNA contrasts in technical wells cannot establish NKX2-1 activity or feedback.")
panel(f,.055,.75,"A","AT2-linked genes relative to matched genes")
ax = f.add_axes([.134,.465,.34,.226])
zero(ax)
for i,t in enumerate(tgs):
    ax.plot(bounds.loc[t].values,[i,i],lw=2.4,c="#99AFB9")
    for k,c,shift,mark in [("TIGIT",teal,0,"o"),("TDTOMATO",gold,-.21,"^"),("joint",blue,.21,"s")]:
        ax.scatter(mu.loc[t,k],i+shift,c=c,s=30,zorder=3,marker=mark,edgecolors="white",lw=.45)
ax.set_yticks(range(5),show,fontstyle="italic")
ax.set_xlim(-.38,.12)
ax.set_ylim(4.6,-.6)
ax.set_xlabel("Median paired difference in log₂ fold change",fontsize=9)
ax.legend(handles=[linelegend(teal,"TIGIT"),linelegend(gold,"tdTomato","^"),linelegend(blue,"Joint","s")],
          loc="lower center",bbox_to_anchor=(.5,.994),frameon=False,ncol=3,handletextpad=.2,columnspacing=1.3,fontsize=8)
panel(f,.532,.75,"B","Specificity across promoter classes")
cmap = LinearSegmentedColormap.from_list("div",["#245B97","#E7EFF8","#F8F9FA","#FAE8D9","#B4402B"])
def heat(ax,tab,cols,lim,fmt):
    ax.imshow(tab.to_numpy(),aspect="auto",cmap=cmap,vmin=-lim,vmax=lim)
    for i,v in enumerate(tab.to_numpy()):
        for j,x in enumerate(v):
            ax.text(j,i,format(x,fmt),fontsize=8.6,ha="center",va="center",color="white" if abs(x)>.78*lim else ink)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks(range(len(cols)),cols)
    ax.set_yticks(range(5),show,fontstyle="italic")
aa = f.add_axes([.615,.465,.33,.226])
heat(aa,cs[["b","a","c","d"]],["AT2","AT1","Lineage","Housekeeping"],.30,"+.3f")
aa.set_xlabel("Median paired difference  /  TIGIT reference",fontsize=8.5,labelpad=6)
panel(f,.055,.343,"C","Marker expression in the same contrasts")
ax = f.add_axes([.134,.143,.501,.162])
heat(ax,pan[["AT2_figure3","AT1_maintext","transition_figure3","gastric_maintext","hypoxia_figure3","stress"]],
     ["AT2","AT1","Transition","Gastric","Hypoxia","Stress"],3,"+.2f")
f.text(.68,.295,"How to read the panels",fontsize=10.5,weight="bold")
f.text(.68,.137,"A   Bars show the range after omitting one\n      well from the TIGIT comparison.\nB   Each class uses its own matched genes.\nC   Median marker log₂ fold change vs TIGIT.\n      Color saturates at ±3. Values are rounded\n      to two decimal places.",color=gray,fontsize=8.8,linespacing=1.36)
finish(f,"Nb3_F12_binding")
pages.close()
