"""Nb3 figures 16–19. Rendering and numerical readback only, no new screen fitting."""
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



pages=PdfPages(out/"Nb3_phase5_7.pdf")
def dot(ax,x,y,c=blue,m="o",n=21):
    ax.scatter(x,y,c=c,marker=m,s=n,edgecolor="white",linewidth=.4,zorder=4)
def key(ax,labels,anchor=(.5,1.00),size=9.6):
    h=[Line2D([],[],color=c,ls="",marker=m,ms=5.1,label=l) for l,c,m in labels]
    ax.legend(handles=h,loc="lower center",bbox_to_anchor=anchor,ncol=len(h),fontsize=size,
              handlelength=1.,handletextpad=.35,columnspacing=1.25,borderaxespad=.08,frameon=False)
def axes(ax,lab):
    ax.spines["left"].set_visible(True)
    ax.set_ylabel(lab)
def tagmap(labels):
    return [{"NKX21":"Nkx2-1","BECN1":"Becn1","SLC34A2":"Slc34a2","KEAP1":"Keap1",
        "TRP53":"Trp53","ULK1":"Ulk1","ATG16L1":"Atg16l1","TFEB":"Tfeb","LAMP2":"Lamp2",
        "XBP1":"Xbp1","EIF2AK3":"Eif2ak3"}[k] for k in labels]
def cut(x):
    return str(x).replace("-","−")
def heat(ax,frame,xlabs,ylabs,lim,size=9.6):
    ax.imshow(frame,aspect="auto",interpolation="nearest",cmap=diverging,vmin=-lim,vmax=lim,alpha=.58)
    ax.set_xticks(range(len(xlabs)),xlabs)
    ax.set_yticks(range(len(ylabs)),ylabs,fontstyle="italic")
    ax.tick_params(axis="both",length=0,labelsize=10.2)
    ax.tick_params(axis="x",pad=6)
    ax.spines["bottom"].set_visible(False)
    for i,row in enumerate(frame):
        for j,v in enumerate(row):
            ax.text(j,i,cut(f"{v:.2f}"),ha="center",va="center",fontsize=size,color="black")
ctrl="TIGIT"
c=read("chromatin","locus")
chrom=read("extension_check","all_targets")
ase=read("autophagy","summary")
sel=["NKX21","BECN1","SLC34A2","KEAP1","TRP53"]
targets=["NKX21","BECN1","ULK1","ATG16L1","TFEB","LAMP2","XBP1","EIF2AK3","KEAP1","TRP53","SLC34A2"]
f=page("Figure 16.   Adult mouse AT2 chromatin and day-14 organoid RNA.   The same 86 of 349 promoter links define the lower-accessibility group in all comparisons.")
panel(f,.055,.942,"A","Accessibility at Slc34a2-linked regions")
ax=f.add_axes([.113,.618,.35,.247])
v=c.query("kind=='linked_locus'").sort_values("start")
for row in v.itertuples():
    x=(row.start+row.end)/2e6
    ax.plot([x,x],[row.control,row.knockout],color=muted,lw=.65)
    dot(ax,x,row.control,blue,"o",24)
    dot(ax,x,row.knockout,orange,"D",23)
u=c.query("kind=='tss1000'").iloc[0]
center=(u.start+u.end)/2e6
ax.axvline(center,color=muted,ls="--",lw=.7)
ax.text(center+.004,16.0,"TSS",fontsize=9.1)
ax.set_ylim(-.3,17.8)
ax.set_xticks([52.98,53.02,53.06,53.10])
ax.set_xticklabels(["52.98","53.02","53.06","53.10"])
axes(ax,"Normalized ATAC signal")
ax.set_xlabel("Chromosome 5 position (Mb)")
key(ax,[("Control",blue,"o"),("Nkx2-1 deletion",orange,"D")])
panel(f,.535,.942,"B","Pooled adult Cebpa mutant versus control")
ax=f.add_axes([.71,.618,.232,.247])
z=read("multiome","joint").query("selection=='retained'").pivot(index="feature",columns="condition",values="counts_per_10k")
feat=["Nkx2-1","Slc34a2","Sftpc","Abca3","Krt8",u.site]
labels=["Nkx2-1 RNA","Slc34a2 RNA","Sftpc RNA","Abca3 RNA","Krt8 RNA","Slc34a2 promoter ATAC"]
zero(ax)
for j,k in enumerate(feat):
    xx=np.log2(z.at[k,"mut"]/z.at[k,"cntrl"])
    col=blue if j<5 else orange
    ax.plot([0,xx],[j,j],color=col,lw=1.0)
    dot(ax,xx,j,col,"o" if j<5 else "D",29)
ax.set_yticks(range(6),labels)
ax.set_ylim(5.55,-.55)
ax.set_xlim(-.83,.39)
ax.set_xlabel("Log₂ ratio of normalized counts")
panel(f,.055,.485,"C","Expression of matched target genes")
ax=f.add_axes([.147,.165,.316,.243])
v=chrom[chrom.reference==ctrl].set_index("target").loc[sel]
zero(ax)
for j,row in enumerate(v.itertuples()):
    ax.plot([row.low,row.rest],[j,j],lw=.85,color=muted)
    dot(ax,row.low,j,orange,"D",35)
    dot(ax,row.rest,j,blue,"o",34)
ax.set_xlim(-.94,.15)
ax.set_ylim(4.6,-.6)
ax.set_yticks(range(5),tagmap(sel),fontstyle="italic")
ax.set_xlabel("Median paired RNA difference (log₂)")
key(ax,[("Lower accessibility",orange,"D"),("Remaining links",blue,"o")])
panel(f,.535,.485,"D","Sensitivity to reference wells")
ax=f.add_axes([.636,.165,.306,.243])
zero(ax)
for shift,ref,col,mk in [(-.16,"TIGIT",blue,"o"),(0,"TDTOMATO",orange,"s"),(.16,"joint",teal,"D")]:
    v=chrom[chrom.reference==ref].set_index("target").loc[sel]
    dot(ax,v.delta,np.arange(5)+shift,col,mk,25)
ax.set_yticks(range(5),tagmap(sel),fontstyle="italic")
ax.set_ylim(4.6,-.6)
ax.set_xlim(-1.04,.21)
ax.set_xlabel("Lower accessibility − remaining links (log₂)")
key(ax,[("TIGIT",blue,"o"),("tdTomato",orange,"s"),("Joint",teal,"D")])
finish(f,"Nb3_F16_chromatin")

t=pd.read_csv(runs/"nb3_timecourse_v2/samples.tsv",sep="\t")
f=page("Figure 17.   Mouse lung recovery (GSE264278).   Each small point is a sample tag. Larger symbols show medians.   Days are shown at equal spacing.")
specs=[("A","AT2","Alveolar type 2 markers"),("B","transition","Transitional epithelial markers"),
       ("C","wound","Fibroblast remodeling markers"),("D","resident","Resident fibroblast markers")]
legend=[("Untreated",muted,"D"),("Bleomycin, low dose",blue,"o"),
        ("Bleomycin, high dose",orange,"s"),("LPS",teal,"^")]
days=[0,3,7,14,28,42,63]
for j,(letter,metric,title) in enumerate(specs):
    xx=[.055,.535][j%2];top=[.942,.485][j//2]
    panel(f,xx,top,letter,title)
    ax=f.add_axes([xx+.064,top-.328,.345,.244])
    for (lab,col,mk),tr,off in zip(legend,["UT","BLM1.25mg","BLM3mg","LPS"],[0,-.19,.0,.19]):
        sl=t[(t.spec=="primary")&(t.arm==tr)]
        xs=[];ys=[]
        for day,y in sl.groupby("day"):
            vals=y[metric].dropna().to_numpy()
            x=days.index(day)+off
            ax.scatter(x+np.linspace(-.060,.060,len(vals)),vals,c=col,s=13,marker=mk,
                       lw=.24,edgecolors="white",alpha=.7,zorder=2)
            xs.append(x);ys.append(np.median(vals))
        ax.plot(xs,ys,color=col,lw=1.1,marker=mk,markersize=5.6,markeredgecolor="white",markeredgewidth=.45,zorder=3)
    ax.set_xlim(-.33,6.33)
    ax.set_xticks(range(7),days)
    ax.set_xlabel("Day of collection")
    axes(ax,"Mean marker score")
    ax.margins(y=.12)
    if j==0:
        key(ax,legend[:2])
    if j==1:
        key(ax,legend[2:])
finish(f,"Nb3_F17_time")

f=page("Figure 18.   Spatial RNA in mouse lung (GSE234198).   Maps show one section at day 28. The other panels include all six sections retained by the source study.")
spots=read("recovery","spots")
est=read("recovery","estimates")
ind=spots.groupby("section").eligible.sum().idxmax()
assert ind=="OldD28a"
ex=spots[spots.section==ind]
for j,(name,title,col) in enumerate([("exposure","Adjacent Cthrc1 RNA",orange),("AT2","AT2 marker score",blue)]):
    x0=.055+.48*j
    panel(f,x0,.942,"AB"[j],title+" in OldD28a")
    ax=f.add_axes([x0+.04,.565,.27,.319])
    ax.scatter(ex.xpix,ex.ypix,c="#d4d5d6",marker="h",s=4,lw=0)
    hit=ex[ex.eligible]
    cm=LinearSegmentedColormap.from_list(name,["#f2f2f2",col])
    top=np.ceil(hit[name].max()*10)/10
    z=ax.scatter(hit.xpix,hit.ypix,c=hit[name],marker="h",s=7.0,lw=0,cmap=cm,vmin=0,vmax=top)
    ax.invert_yaxis();ax.set_aspect("equal");ax.set_axis_off()
    bx=f.add_axes([x0+.332,.611,.011,.204])
    cb=f.colorbar(z,cax=bx)
    cb.outline.set_visible(False)
    cb.set_ticks(np.linspace(0,top,4))
    cb.set_ticklabels([f"{i:.2f}" for i in np.linspace(0,top,4)])
    cb.set_label("Mean log RNA" if j==0 else "Mean marker score",labelpad=7)
sections=["YoungD14","YoungD28","OldD14a","OldD14b","OldD28a","OldD28b"]
sub=est[(est.ring==1)&(est.source=="Cthrc1")]
for j,(title,k) in enumerate([("AT2 RNA and nearby Cthrc1","AT2"),("Transition RNA and nearby Cthrc1","transition")]):
    xx=.055+.48*j
    panel(f,xx,.485,"CD"[j],title)
    ax=f.add_axes([xx+.105,.16,.299,.246])
    zero(ax)
    for offs,method,color,mk in [(-.2,"raw",muted,"o"),(0,"tissue",blue,"s"),(.20,"injury",orange,"D")]:
        ser=sub[(sub.model==method)&(sub.program==k)].set_index("section").loc[sections]
        dot(ax,ser.rho,np.arange(6)+offs,color,mk,22)
    ax.set_xlim(-.248,.195)
    ax.set_xticks([-.2,-.1,0,.1])
    ax.set_yticks(range(6),sections)
    ax.set_ylim(5.54,-.54)
    ax.set_xlabel("Within-section rank correlation")
    key(ax,[("Raw",muted,"o"),("Tissue",blue,"s"),("Tissue and injury",orange,"D")])
finish(f,"Nb3_F18_sections")

f=page("Figure 19.   Epithelial perturbations in GSE307112.   All primary differences use same-plate TIGIT wells as reference.   Heat maps show log₂ changes.")
panel(f,.055,.942,"A","Gastric RNA after epithelial perturbation")
ax=f.add_axes([.147,.58,.317,.296])
zero(ax)
z=ase[ase.reference==ctrl].set_index("target").loc[targets]
omit=read("autophagy","omissions")
for j,lab in enumerate(targets):
    row=omit[(omit.target==lab)&(omit.type=="target")]
    col=orange if lab=="BECN1" else blue
    ax.plot([row.gastric.min(),row.gastric.max()],[j,j],color=col,lw=1.25)
    dot(ax,z.at[lab,"gastric"],j,col,"D",24)
ax.set_ylim(10.55,-.55)
ax.set_xlim(-1.5,7.45)
ax.set_xticks([-1,0,1,2,3,4,5,6,7])
ax.set_yticks(range(11),tagmap(targets),fontstyle="italic")
ax.set_xlabel("Median log₂ change and target-well omission range")
panel(f,.535,.942,"B","Individual gastric genes")
ax=f.add_axes([.635,.58,.31,.296])
marks=read("autophagy","markers").query("reference=='TIGIT'").pivot(index="target",columns="gene",values="logFC")
gn=["Hnf4a","Onecut2","Vsig1","Tff1"]
heat(ax,marks.loc[targets,gn].to_numpy(),gn,tagmap(targets),3)
panel(f,.055,.483,"C","Stress and epithelial marker panels")
ax=f.add_axes([.145,.134,.32,.293])
heat(ax,z[["ER","oxidative","AT2","transition"]].to_numpy(),["ER","Oxidative","AT2","Transition"],tagmap(targets),1)
panel(f,.535,.483,"D","Effect of promoter accessibility group")
ax=f.add_axes([.635,.134,.31,.293])
zero(ax)
for j,k in enumerate(targets):
    v=chrom[chrom.target==k]
    col=orange if k=="BECN1" else blue
    ax.plot([v.delta.min(),v.delta.max()],[j,j],color=col,lw=1.25)
    dot(ax,v[v.reference==ctrl].delta.iloc[0],j,col,"D",24)
ax.set_ylim(10.55,-.55)
ax.set_xlim(-.87,.22)
ax.set_yticks(range(11),tagmap(targets),fontstyle="italic")
ax.set_xlabel("Lower accessibility − remaining links (log₂)")
finish(f,"Nb3_F19_autophagy")
pages.close()
