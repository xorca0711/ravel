"""Nb3 figures 13–15. Rendering and numerical readback only, no new screen fitting."""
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


from scipy.spatial.distance import cdist
pages=PdfPages(out/"Nb3_phase3_4.pdf")
mat=lambda n:read("matching",n)
st=lambda n:read("stroma",n)
sp=lambda n:read("neighborhood",n)
d=mat("design").query("status == 'target'")
t=mat("targets")
g=st("differences")
s=st("summaries").query("side=='upper'").set_index("spec")
pl=st("plates").query("side=='upper'")
foc=["NKX21","BECN1","KEAP1","TRP53","SLC34A2"]
lab=["Nkx2-1","Becn1","Keap1","Trp53","Slc34a2"]
# Unweighted target-plate medians locate the scope of the matched comparison.
t=t.merge(d.groupby(["plate","target"]).area.median().rename("area").reset_index(),on=["plate","target"],validate="1:1")
f=page("Figure 13.   Day-14 chimeric alveolospheres (GSE307112).   Gaps compare higher with lower epithelial transition scores within the same plate repeat.")
panel(f,.055,.942,"A","Growth and transition scores by target")
ax=f.add_axes([.112,.616,.35,.265])
ax.spines["left"].set_visible(True)
for active,color,mk,desc in [(False,muted,"o","Unmatched"),(True,blue,"o","Matched")]:
    z=t[t.primary.gt(0)==active]
    ax.scatter(100*z.area,z.transition,c=color if active else "none",edgecolors=color,s=17,marker=mk,
               lw=.65,alpha=.77,label=desc)
for target,label,shift in zip(foc,lab,[(-41,-5),(15,20),(-18,-28),(34,-13),(-45,27)]):
    q=t[t.target==target].iloc[0]
    xy=(100*q.area,q.transition)
    ax.scatter(*xy,marker="D",c=orange if q.primary>0 else "white",edgecolors=orange,lw=1.1,s=37,zorder=5)
    ax.annotate(label,xy,xytext=shift,textcoords="offset points",fontsize=9.6,fontstyle="italic",
                bbox=dict(fc="white",ec="none",pad=.25),arrowprops=dict(arrowstyle="-",color=muted,lw=.55),zorder=6)
ax.set_xlim(0,75)
ax.set_ylim(min(7.4,t.transition.min()-.2),12.25)
ax.set_xlabel("Median organoid coverage (%)")
ax.set_ylabel("Median transition score")
ax.legend(frameon=False,loc="lower right",fontsize=9.8,handletextpad=.1)
panel(f,.535,.942,"B","Support for the five Phase 2 targets")
ax=f.add_axes([.631,.615,.319,.265])
v=t.set_index("target").loc[foc]
for i,q in enumerate(v.itertuples()):
    ax.barh(i,q.n,color="white",edgecolor=muted,lw=.9,height=.52)
    ax.barh(i,q.primary,color=blue,height=.52)
    ax.text(q.n+.2,i,f"{int(q.primary)} / {int(q.n)}",va="center",fontsize=10)
ax.set_yticks(range(5),lab,fontstyle="italic")
ax.set_ylim(4.58,-.58)
ax.set_xlim(0,8.5)
ax.set_xticks([0,2,4,6,8])
ax.set_xlabel("Matched wells (filled) among eligible wells")
panel(f,.055,.485,"C","Fibroblast RNA at comparable coverage")
ax=f.add_axes([.137,.166,.325,.262])
zero(ax)
genes=["CTHRC1","PLIN2","ACTA2","TAGLN"]
def mark(ax,x,y,color,shape,sz=23):
    ax.scatter(x,y,s=sz,c=color,marker=shape,edgecolors="white",lw=.5,zorder=3)
for j,gene in enumerate(genes):
    for k,plate in enumerate(["plate1","plate2","plate3","plate4"]):
        v=pl[(pl.spec=="primary")&(pl.plate==plate)][gene].iloc[0]
        mark(ax,v,j+(k-1.5)*.098,blue,"o")
    mark(ax,s.at["primary",gene],j,orange,"D",49)
ax.set_yticks(range(4),genes)
ax.set_ylim(3.5,-.5)
ax.set_xlim(-.11,.61)
ax.set_xlabel("Higher − lower, log₂ expression")
ax.legend(handles=[Line2D([],[],color=c,ls="",marker=m,ms=5,label=l) for c,m,l in
    [(blue,"o","Individual plate"),(orange,"D","Plate median")]],loc="upper right",frameon=False,fontsize=9.4,handletextpad=.35)
panel(f,.535,.485,"D","Sensitivity to morphology matching")
ax=f.add_axes([.71,.166,.24,.262])
zero(ax)
keys=["primary","half","three_metrics"]
for j,k in enumerate(keys):
    for i,(gene,color,mk) in enumerate([("CTHRC1",blue,"o"),("PLIN2",orange,"s")]):
        val=s.at[k,gene]
        mark(ax,val,j+(.11 if i else -.11),color,mk,32)
        ax.text(val+.011,j+(.11 if i else -.11),f"{val:+.3f}",va="center",fontsize=9.5)
ax.set_xlim(-.01,.242)
ax.set_xticks([0,.05,.10,.15,.20])
ax.set_yticks(range(3),[label+" ("+str(int((g.spec==k).sum()))+")" for label,k in zip(["Coverage","Half caliper","Coverage, count and size"],keys)])
ax.set_ylim(2.53,-.55)
ax.set_xlabel("Median log₂ gap  (pair counts at left)",fontsize=10)
ax.legend(handles=[Line2D([],[],color=c,marker=m,ls="",ms=5,label=l) for c,m,l in
    [(blue,"o","CTHRC1"),(orange,"s","PLIN2")]],loc="lower center",bbox_to_anchor=(.5,.963),frameon=False,ncol=2,fontsize=9.5,handletextpad=.25)
finish(f,"Nb3_F13_matching")

# Compute all matched marker statistics again from archived CPM (not the extracted raw counts).
from collections import defaultdict
from statistics import median
cpm=pd.read_csv("raw_data/GSE307112/Nb3_v1/human_selected_symbol_cpm.tsv",sep="\t").set_index("gene")
checks=[]
def check(name,n,m):
    assert n>0 and np.isfinite(m) and m<1e-8,(name,n,m)
    checks.append(dict(verification=name,items=n,max_absolute_error=m))
key=d.set_index("library")
for k,qq in g.groupby("spec"):
    assert qq.upper.is_unique and qq.lower.is_unique and not set(qq.upper)&set(qq.lower)
    assert (key.loc[qq.upper,"block"].values==key.loc[qq.lower,"block"].values).all()
    for gene in genes:
        diff=np.log2(cpm.loc[gene,qq.upper].to_numpy()+.5)-np.log2(cpm.loc[gene,qq.lower].to_numpy()+.5)
        check("Archival "+gene+" "+k,len(qq),np.max(np.abs(qq[gene].values-diff)))
        by=defaultdict(list)
        for r,val in zip(qq.itertuples(),diff):
            by[(r.plate,r.upper_target)].append(val)
        vals=defaultdict(list)
        for (b,stim),v in by.items():
            vals[b].append(median(v))
        check("Hierarchy "+gene+" "+k,len(vals),abs(median([median(v) for v in vals.values()])-s.at[k,gene]))

# Independently enumerate Euclidean distances and recompute full primary summaries.
fld=sp("fields").query("variant == 'primary'").set_index("field")
assert fld.index.is_unique
x=pd.read_csv(runs/"nb3_xenium_extract_v1/spatial.tsv.gz",sep="\t",
              usecols=["x","y","depth","CTHRC1","final_CT","field","SFTPC","SFTPD"])
x=x[x.field.isin(fld.index)&x.depth.gt(0)]
fb=["Activated Fibrotic FBs","Adventitial FBs","Alveolar FBs","Inflammatory FBs","Proliferating FBs","Myofibroblasts","Subpleural FBs"]
by=defaultdict(list);errors=[];dist_err=[]
for name,reg in x.groupby("field"):
    row=fld.loc[name]
    a=reg[reg.final_CT.eq("AT2")]
    b=reg[reg.final_CT.isin(fb)&reg.CTHRC1.gt(0)]
    assert len(a)==row.n and len(b)==row.sources
    rr=cdist(a[["x","y"]],b[["x","y"]]).min(axis=1)
    order=sorted(range(len(a)),key=rr.__getitem__)
    m=len(a)//3
    i,j=order[:m],order[-m:]
    dist_err.extend([abs(median(rr[i])-row.near_dist),abs(median(rr[j])-row.far_dist)])
    vals=(np.log(1+100*a.SFTPC/a.depth)+np.log(1+100*a.SFTPD/a.depth)).to_numpy()/2
    delta=(sum(vals[i])-sum(vals[j]))/m
    errors.append(abs(delta-row.surf))
    by[(row.cohort,row.donor,row["sample"])].append(delta)
assert len(errors)==len(fld)
check("Euclidean tail medians",len(dist_err),max(dist_err))
check("SFTPC and SFTPD differences",len(errors),max(errors))
subjects=defaultdict(list)
for (co,person,core),ys in by.items():
    subjects[(co,person)].append(median(ys))
summary=sp("summary")
pop=summary[(summary.variant=="primary")&(summary.outcome=="surf")]
for row in pop.itertuples():
    vs=[median(v) for (co,person),v in subjects.items() if co==row.cohort]
    assert len(vs)==row.subjects
    check("Core to donor "+row.cohort,len(vs),abs(median(vs)-row.median))
export(pd.DataFrame(checks),"verification.tsv")

# The example field was selected by AT2 count before first exporting the spatial results.
don=sp("donors")
def lookup(variant,metric,cohort="ILD"):
    z=don[(don.variant==variant)&(don.cohort==cohort)][metric].dropna()
    assert len(z)
    return z.to_numpy()

def strip(ax,rows,xlim,xlab,show_n=True):
    zero(ax)
    labels=[]
    for j,(lab,spec,outcome,co) in enumerate(rows):
        z=lookup(spec,outcome,co)
        labels.append(lab+("  ("+str(len(z))+")" if show_n else ""))
        clr=blue if co=="ILD" else teal
        # Offset close points vertically in a stable order without changing the measured value.
        rank=np.argsort(z,kind="stable")
        offsets=np.zeros_like(z)
        cand=[0]+[s*i*.092 for i in range(1,4) for s in (-1,1)]
        for h,ix in enumerate(rank):
            near=[ix2 for ix2 in rank[:h] if abs(z[ix2]-z[ix])<.027*(xlim[1]-xlim[0])]
            offsets[ix]=min(cand,key=lambda q:sum(abs(q-offsets[ii])<.085 for ii in near))
        ax.scatter(z,j+offsets,s=14,facecolor=clr,alpha=.80,edgecolor="white",lw=.3)
        mark(ax,np.median(z),j,orange,"D",42)
    ax.set_xlim(*xlim)
    ax.set_yticks(range(len(rows)),labels)
    ax.set_ylim(len(rows)-.45,-.55)
    ax.set_xlabel(xlab)

f=page("Figure 14.   Human lung tissue (GSE250346).   Distances are measured within each pathology annotation.   Points in C and D represent donors and diamonds show medians.")
ex=sp("example")
panel(f,.055,.942,"A","AT2 positions in an area of advanced remodeling")
ax=f.add_axes([.067,.575,.242,.315])
assert ex.field.nunique()==1 and ex.field.iloc[0]=="VUILD102MF|advanced_remodeling_1"
ax.scatter(ex.x,ex.y,s=.52,c="#d6dadd",edgecolors="none",rasterized=True)
for idx,clr,sz in [(ex.pos,orange,2.0),(ex.band.eq("middle"),muted,1.9),
                   (ex.band.eq("far"),teal,3.0),(ex.band.eq("near"),blue,3.0)]:
    ax.scatter(ex.loc[idx,"x"],ex.loc[idx,"y"],s=sz,c=clr,edgecolors="none",rasterized=True)
ax.set_aspect("equal")
ax.invert_yaxis()
ax.set_axis_off()
for i,(label,c) in enumerate([("CTHRC1+ fibroblast",orange),("AT2, nearest third",blue),
                              ("AT2, middle third",muted),("AT2, farthest third",teal)]):
    y=.838-.047*i
    f.add_artist(Line2D([.322],[y],transform=f.transFigure,marker="o",ms=5,color=c,ls=""))
    f.text(.334,y,label,va="center",fontsize=10.4)
f.canvas.draw()
scale=ax.transData.transform((500,0))[0]-ax.transData.transform((0,0))[0]
f.add_artist(Line2D([.317,.317+scale/f.bbox.width],[.632,.632],transform=f.transFigure,lw=1.7,color=ink))
f.text(.361,.632,"500 µm",va="center",fontsize=10)
f.text(.317,.594,"VUILD102MA",fontsize=9.6)
panel(f,.535,.942,"B","Surfactant RNA across distance thirds in ILD")
ax=f.add_axes([.63,.615,.305,.26])
ax.spines["left"].set_visible(True)
y=don.query("cohort=='ILD' and variant=='primary'")[["near_mean","mid_mean","far_mean"]].to_numpy()
ax.plot(range(3),y.T,color=blue,alpha=.46,lw=.76,marker="o",ms=2.4)
ax.plot(range(3),np.median(y,axis=0),color=orange,lw=1.8,marker="D",ms=5.1)
ax.set_xlim(-.18,2.18)
ax.set_xticks([0,1,2],["Near","Middle","Far"])
ax.set_ylabel("Mean SFTPC and SFTPD score")
ax.set_xlabel("Distance to a CTHRC1+ fibroblast")
panel(f,.055,.485,"C","Surfactant RNA within AT2 cells")
ax=f.add_axes([.167,.166,.297,.259])
strip(ax,[("ILD","primary","surf","ILD"),("Control","primary","surf","HD")],(-.72,.37),"Near − far, surfactant score")
panel(f,.535,.485,"D","Alveolar cell composition in ILD")
ax=f.add_axes([.692,.166,.258,.259])
strip(ax,[(name,"composition",key,"ILD") for name,key in
   [("AT2","at2_pp"),("Transitional AT2","trans_pp"),("Proliferating AT2","prolif_pp")]],(-19,20),"Near − far, percentage points",False)
ax.set_xticks([-15,-10,-5,0,5,10,15])
finish(f,"Nb3_F14_spatial")

f=page("Figure 15.   Near − far contrasts within AT2 labels in ILD.   Circles represent individual donors, diamonds show medians and parentheses give donor counts.")
panel(f,.055,.942,"A","Individual genes and detection depth")
ax=f.add_axes([.158,.593,.305,.301])
strip(ax,[(label,"primary",key,"ILD") for label,key in
          [("SFTPC","sftpc"),("SFTPD","sftpd"),("NAPSA","napsa"),("NKX2-1","nkx"),
           ("KRT8","k8"),("Panel depth","depth_log")]],(-1.03,.73),"Difference in log-transformed measurements",False)
panel(f,.535,.942,"B","Definition of the fibroblast neighborhood")
ax=f.add_axes([.714,.593,.237,.301])
strip(ax,[(label,key,"surf","ILD") for label,key in
          [("CTHRC1 detected","primary"),("At least two counts","two_counts"),
           ("Activated fibroblasts","activated_label"),("All fibroblasts","all_fibroblasts")]],
           (-.83,.53),"Difference in surfactant score")
panel(f,.055,.485,"C","Distance and tissue selection")
ax=f.add_axes([.226,.145,.237,.283])
strip(ax,[(label,key,"surf","ILD") for label,key in
          [("Distance thirds","primary"),("Exclude <10 µm","trim10"),("Fixed 60 µm split","fixed60"),
           ("Omit TMA5","no_TMA5"),("Fibrosis only","fibrosis_only")]],(-.83,.53),"Difference in surfactant score")
panel(f,.535,.485,"D","Shuffling CTHRC1 labels within each field")
ax=f.add_axes([.714,.145,.237,.283])
strip(ax,[(label,"primary",key,"ILD") for label,key in
          [("Observed","surf"),("Mean of 99 shuffles","null_mean"),("Observed − shuffled","excess")]],
          (-.83,.53),"Difference in surfactant score")
finish(f,"Nb3_F15_sensitivity")
pages.close()
