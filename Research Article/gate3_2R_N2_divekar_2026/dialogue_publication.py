"""Standalone article plates, in the style of the Nb3 publication gallery."""
from io import BytesIO
from pathlib import Path
import json
import sys

import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.transforms import Bbox
import numpy as np
import pandas as pd
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from verify_continuation import check

root = Path('analysis/research/runs')
out = Path(sys.argv[1])
out.mkdir(exist_ok=True)
p = json.loads(Path('analysis/config/palette.json').read_text(encoding='utf8'))
blue,orange,green,gold = p['categorical'].values()
gray,sub,grid,ink = p['muted'],p['ink_2'],p['grid'],p['ink']
pal = [blue,orange,green]
groups = ['num1','num15']
names = ['WTAP','FLG','KRT1','S100A9','SERPINB3']
lines = ['HNES1','cR_H9_EOS']
titles = ['HNES1','Reset H9']
mpl.rcParams.update({'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','font.size':9.7,
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.7,'axes.axisbelow':True,
 'xtick.major.size':3,'ytick.major.size':3,'pdf.fonttype':42,'svg.fonttype':'none',
 'axes.edgecolor':p['axis'],'axes.titlesize':10,'axes.labelsize':9.9,
 'axes.labelcolor':ink,'legend.frameon':False,'svg.hashsalt':'Di26.plates','text.color':ink,
 'xtick.labelsize':9,'ytick.labelsize':9,'xtick.color':sub,'ytick.color':sub,'axes.unicode_minus':True})
check()
captions = [
 'CD55 screen differences by 24 h proximity list. Positive values indicate greater CRISPRoff enrichment. Divekar et al., Tables S1–S4.',
 'Repeat RNA after METTL3 loss in expanded-potential cells. P0 includes doxycycline. P2 and P3 are subsequent passages. GSE274217.',
 'Matched genes near expressed LTR5_Hs intervals. Distance to the nearest gene does not establish enhancer activity. GSE274217 and GSE275948.',
 'Chromatin changes during normal capacitation. Assays share intervals and stages, with separate preparations. GSE218511 and GSE218509.',
 'Cytokine responses in 3D skin models. Points show donor means and lines span two repeats per condition. GSE243634.',
 'Change in skin expression from baseline to week 16 on treatment. The gap is lesional minus nonlesional expression in GCRMA units. GSE130588.',
 'WTAP RNA by marker-defined population. Ten skin samples lack matched pretreatment profiles. GSE158432.',
 'ATAC signal in methylation-gaining LTR5_Hs regions, day 10 versus day 0. Both late tracks must exceed both early tracks for a clear rise. GSE218512.',
 'H3K27ac and accessibility at methylation-gaining LTR5_Hs regions. Adjustments include starting signal, methylation gain and sequence features. GSE218512.',
 'METTL3 response versus normal development. TFAP2C knockout and WT were compared under inhibition. GSE274217, GSE275948 and GSE218512.',
 'Atopic dermatitis source availability. Each cohort addresses a separate comparison. No study measured response to a second challenge after documented healing.'
]


def read(job,name):
    v = 2 if job=='skinaudit' else 1
    return pd.read_csv(root/f'dv26_{job}_v{v}'/f'{name}.tsv',sep='\t')


def page(k):
    return plt.figure(figsize=(12,8),facecolor='white')


def end(f,k):
    for a in f.axes:
        a.grid(False)
        a.tick_params(axis='both',width=.65,length=3,pad=4)
        a.spines['bottom'].set_visible(True)
        a.spines['left'].set_visible(True)
        for sp in a.spines.values():
            sp.set_color(p['axis'])
            sp.set_linewidth(.75)
        if a.title:
            a.title.set_size(9.8)
    for element in f.texts:
        if element.get_weight()=='bold':
            element.set_fontsize(min(element.get_fontsize(),10.8))
        else:
            element.set_fontsize(min(element.get_fontsize(),9.15))
    for leg in f.legends:
        for txt in leg.get_texts():
            txt.set_fontsize(9.0)
    f.canvas.draw()
    area = f.get_tightbbox(f.canvas.get_renderer())
    cap = f.text(.50,(area.y0-.23)/8,f'Fig. {k}   '+captions[k-1],color=ink,fontsize=8.85,
                 ha='center',va='top')
    f.canvas.draw()
    area = f.get_tightbbox(f.canvas.get_renderer())
    box = Bbox.from_extents(min(area.x0-.16,.34),area.y0-.15,max(area.x1+.16,11.66),area.y1+.15)
    for ext in ['pdf','svg','png']:
        f.savefig(out/f'Di26_F{k:02d}.{ext}',dpi=300,facecolor='white',bbox_inches=box)
    plt.close(f)


def title(f,letter,label,x,y):
    f.text(x,y,letter+'   '+label,weight='bold',fontsize=10.8)


def rule(f,y,left=.055,right=.95,color=None):
    f.add_artist(Line2D([left,right],[y,y],transform=f.transFigure,color=color or p['axis'],lw=.55))


def axes(f,x,y,w,h,zero=True):
    a=f.add_axes([x,y,w,h])
    if zero:a.axvline(0,color=gray,ls='--',lw=.8,zorder=0)
    a.grid(axis='x',color=grid,lw=.55)
    return a
def rows(a,labels):
    a.set_yticks(np.arange(len(labels)),labels)
    a.set_ylim(len(labels)-.5,-.5)
    a.spines['left'].set_visible(False)
    a.tick_params(axis='y',pad=6)
def dot(a,x,y,c=blue,m='o',s=35):
    a.scatter(x,y,c=c,marker=m,s=s,edgecolor='white',linewidth=.5,zorder=4)
def legend(f,labels,x,y,c=pal,markers=('o','s','^','D')):
    f.legend([Line2D([],[],lw=0,marker=m,color=k,ms=6) for k,m in zip(c[:len(labels)],markers)],labels,ncol=len(labels),
             bbox_to_anchor=(x,y),loc='center',fontsize=10.6,borderaxespad=0,handletextpad=.35,columnspacing=1.5)
def stem(a,x,y,c):
    a.hlines(y,0,x,color=c,lw=2); dot(a,x,y,c)
def pair(a,tab,keys,colors=(blue,orange)):
    for j,k in enumerate(keys):dot(a,tab[k],np.arange(len(tab))+(j-.5)*.26,colors[j],['o','s'][j],40)
def rug(a,values,y,color,marker="o"):
    x=np.asarray(values);off=.16*np.sin(2.4*np.arange(len(x)))
    a.scatter(x,y+off,s=15,marker=marker,c=color,alpha=.45,linewidths=0,zorder=2)
    a.plot(np.median(x),y,'|',ms=14,mew=2,c='black',zorder=4)

# The two libraries are guide sets and the two early assays are distinct tag placements.
f=page(1)
s=read('screen','scores');g=read('screen','groups');z=read('screen','adjustment')
title(f,'A','CD55 screen enrichment by gene',.055,.853)
a=axes(f,.11,.225,.38,.56)
a.axhline(0,color=gray,lw=.7,ls='--')
for n,col in [(0,gray),(1,blue),(2,orange)]:
    u=s[s.early==n]
    a.scatter(u.dA,u.dB,s=[5,9,15][n],c=col,alpha=[.14,.4,.75][n],lw=0,rasterized=True)
a.set(xlim=(-4,4),ylim=(-4,4.4),xlabel='Library A   ·   CRISPRoff − CRISPRi (log₂)',ylabel='Library B   ·   CRISPRoff − CRISPRi (log₂)')
legend(f,['Neither list','One list','Both lists'],.294,.135,[gray,blue,orange],['o']*3)
title(f,'B','Positive differences in both libraries',.543,.853)
a=axes(f,.675,.585,.262,.21,False)
rows(a,['Neither list','One list','Both lists'])
for j,x in g.iterrows():
    stem(a,x.rate*100,j,[gray,blue,orange][j])
    a.text(41,j,f'{x.rate:.1%}  ({int(x.both):,}/{int(x.n):,})',va='center',fontsize=10)
a.axvline(z.weighted1.sum()*100,ls=':',color=blue,lw=1.2)
a.set(xticks=[0,10,20,30,40],xlim=(0,83),xlabel='Genes (%)')
f.text(.554,.487,'Dotted line  ·  one-list fraction adjusted for mean enrichment.',fontsize=9.3,color=sub)
title(f,'C','Selected writer, reader and KRAB factors',.543,.414)
a=axes(f,.675,.168,.262,.20)
idx=['WTAP','VIRMA','METTL3','YTHDC1','TRIM28','SETDB1']
rows(a,idx);pair(a,s.set_index('gene').loc[idx],['dA','dB'])
a.set(xlabel='CRISPRoff − CRISPRi (log₂)',xlim=(-1,1.8))
legend(f,['A','B'],.90,.391)
end(f,1)

f=page(2)
t=read('repeat','family');c=read('repeat','concentration');loc=read('repeat','loci')
title(f,'A','Family RNA relative to P0',.055,.843)
legend(f,['num1','num15'],.285,.785)
for k,x in enumerate([2,3]):
    a=axes(f,.148+k*.18,.23,.148,.445)
    rows(a,list(t.family) if not k else ['']*len(t))
    pair(a,t,[j+'_d'+str(x) for j in groups])
    a.set(xlim=(-1.6,4.4),xticks=[-1,0,1,2,3,4],xlabel=f'P{x} vs. P0  (log₂)')
title(f,'B','LTR5_Hs RNA at individual intervals',.518,.843)
u=loc[loc.family=='LTR5_Hs']
a=axes(f,.60,.492,.33,.286)
a.axhline(0,lw=.7,c=gray,ls='--')
a.scatter(u.num1_d2,u.num15_d2,s=11,color=blue,alpha=.35,lw=0)
a.set(xlabel='num1   ·   P2 vs. P0 (log₂)',ylabel='num15   ·   P2 vs. P0 (log₂)')
title(f,'C','RNA increases in the other group',.518,.36)
a=axes(f,.68,.17,.245,.125,False)
rows(a,['Select in num1','Select in num15'])
for j,k in enumerate(groups):
    v=c[(c.family=='LTR5_Hs')&(c.stage==2)&(c.group==k)].iloc[0]
    stem(a,v.background*100,j+.12,gray)
    stem(a,100*v.other_up/v.top,j-.12,green)
    a.text(101,j-.12,f'{v.other_up:.0f}/{v.top:.0f}',va='center',fontsize=10)
a.set(xlim=(0,116),xticks=[0,25,50,75,100],xlabel='Intervals with increased RNA (%)')
legend(f,['All intervals','Largest increases in first group (top 10%)'],.716,.323,[gray,green],['o','o'])
f.text(.06,.111,'Family estimates and copy-level estimates use separate source tables.',color=sub,fontsize=10)
end(f,2)


f=page(3)
a=read('host','pairs');h=read('host','host');b=read('host','balance');e=read('host','element');e=e[e.clean]
title(f,'A','Balance after genomic matching',.05,.845)
ax=axes(f,.19,.57,.236,.186)
rows(ax,['Distance to TSS','Host RNA','Accessibility','Mappability','Repeat RNA','Length'])
v=b[b.set=='all']
for j,xx in enumerate([v.before,v.after,b[b.set=='close'].after]):
    dot(ax,xx,np.arange(6)+(j-1)*.19,pal[j],['o','s','^'][j],22)
ax.set(xlabel='Standardized mean difference',xlim=(-1.8,2.4))
legend(f,['Unmatched','Matched','Close'],.28,.793)
title(f,'B','Nearby host RNA after doxycycline withdrawal',.515,.845)
ax=axes(f,.677,.57,.25,.186)
rows(ax,[f'All matched   (n = {len(a)})',f'Closer matches   (n = {(a.distance<=1).sum()})',f'Both groups up   (n = {a.both_up.sum()})'])
for i,k in enumerate(groups):
    for j,key in enumerate(['all','close','both_up']):
        u=h[(h['set']==key)&(h.group==k)].iloc[0]
        y=j+(i-.5)*.29
        ax.hlines(y,u.low,u.high,color=pal[i],lw=1.2)
        dot(ax,u.difference,y,pal[i],['o','s'][i])
ax.set(xlim=(-.06,.86),xlabel='Mean difference in host response (log₂)')
legend(f,groups,.794,.792)
f.text(.555,.467,'Bars show the range after omitting each chromosome in turn.',color=sub,fontsize=10)
title(f,'C','Accessibility at the same LTR5_Hs intervals',.05,.397)
for j,(field,label) in enumerate([('atac_change','P2 vs. P0'),('drug_effect','WT with STM2457 vs. control'),('ko_effect','TFAP2C KO vs. WT under STM2457')]):
    ax=axes(f,.10+.301*j,.164,.235,.16)
    u=np.sort(e[field].dropna())
    ax.step(u,np.arange(1,len(u)+1)/len(u),color=pal[j],lw=1.45)
    ax.axhline(.5,color=gray,ls=':',lw=.7)
    ax.set(ylim=(0,1.06),yticks=[0,.5,1],xlabel='Change in signal (log₂)',title=label)
    if j==0:ax.set_ylabel('Cumulative fraction')
    ax.text(.97,.08,f'Median  {np.median(u):+.2f}',ha='right',transform=ax.transAxes,fontsize=10)
end(f,3)


f=page(4)
w=read('joint','joint');s=read('joint','stages');s=s[(s.depth==1)&(s.minsites==1)]
lines=['HNES1','cR_H9_EOS']
fams=['LTR5_Hs','LTR7','L1HS']
legend(f,['HNES1','Chemically reset H9'],.80,.871)
title(f,'A','Methylation at shared CpGs',.055,.837)
title(f,'B','Accessibility across those intervals',.516,.837)
for j,(left,k0,k1,xlabel) in enumerate([(.146,'m0','m10','Mean methylation (%)'),(.615,'a0','a10','Mean log₂ normalized signal plus one')]):
    ax=axes(f,left,.59,.315,.19,False)
    rows(ax,fams)
    for l,line in enumerate(lines):
        for i,kind in enumerate(fams):
            v=s[(s.line==line)&(s.family==kind)].iloc[0]
            yy=i+(l-.5)*.32
            xx,zz=v[k0],v[k1]
            ax.plot([xx,zz],[yy]*2,lw=1.45,color=pal[l])
            ax.scatter(xx,yy,s=39,facecolor='white',edgecolor=pal[l],linewidth=1.25,zorder=4)
            dot(ax,zz,yy,pal[l],'s',34)
    ax.set_xlabel(xlabel)
    ax.margins(x=.13)
f.text(.5,.469,'Open circles indicate day 0. Filled squares indicate day 10. Each eligible interval receives equal weight.',ha='center',color=sub,fontsize=10.4)
for i,line in enumerate(lines):
    l=.107+.467*i
    y=w[(w.family=='LTR5_Hs')&w[line+'_0_m1'].notna()&w[line+'_10_m1'].notna()].copy()
    title(f,'CD'[i],('HNES1' if i==0 else 'Chemically reset H9')+f'  ·  {len(y)} LTR5_Hs intervals',l-.052,.407)
    ax=axes(f,l,.171,.34,.19)
    x=100*(y[line+'_10_m1']-y[line+'_0_m1'])
    z=np.log2((y[line+'_a10']+1)/(y[line+'_a0']+1))
    ax.axhline(0,color=gray,ls='--',lw=.7)
    ax.scatter(x,z,s=11,color=pal[i],lw=0,alpha=.48)
    ax.set(xlabel='Methylation change (percentage points)',ylabel='Accessibility change (log₂)',xlim=(-105,105))
    ax.text(.5,1.055,f'Methylation gain with lower accessibility   {int(((x>0)&(z<0)).sum())}/{len(y)}',ha='center',transform=ax.transAxes,fontsize=10,color=sub)
end(f,4)


f=page(5)
a=read('acute','acute')
legend(f,['Donor 1','Donor 2'],.51,.859)
for i,(arm,label) in enumerate([('IL4','IL-4'),('IL13','IL-13'),('IL4_IL13','IL-4 and IL-13')]):
    title(f,'ABC'[i],label,.101+i*.291,.778)
    ax=axes(f,.134+i*.284,.237,.222,.475)
    rows(ax,names if i==0 else ['']*5)
    for y,gene in enumerate(names):
        for j,v in enumerate(['donor 1','donor 2']):
            u=a[(a.gene==gene)&(a.arm==arm)&(a.donor==v)].iloc[0]
            yy=y+(j-.5)*.30
            ax.hlines(yy,u.minimum,u.maximum,color=pal[j],lw=1.35)
            dot(ax,u.change,yy,pal[j],['o','s'][j],49)
    ax.set(xlim=(-4.5,3.4),xticks=[-4,-2,0,2],xlabel='Change from control (log₂)')
    ax.axhline(.5,c=grid,lw=.8)
    ax.axhline(2.5,c=grid,lw=.8)
f.text(.5,.134,'Each comparison uses the corresponding untreated model from the same donor. Counts were normalized by median ratios.',ha='center',color=sub)
end(f,5)

f=page(6)
s=read('recovery','estimates')
s=s[s.probe=='summary']
v=read('recovery','availability')
w=read('recovery','patient');w=w[w.probe=='summary']
arms=['Dupilumab','Placebo']
title(f,'A','Complete biopsy sets',.055,.847)
ax=axes(f,.166,.59,.245,.19,False)
rows(ax,['Enrolled in series','Both at baseline','Both visits paired'])
for j,arm in enumerate(arms):
    h=v[v.arm==arm].iloc[0]
    for y,key in enumerate(['patients','baseline_pair','paired']):
        yy=y+(j-.5)*.29
        stem(ax,h[key],yy,pal[j])
        ax.text(h[key]+1.3,yy,str(int(h[key])),va='center',fontsize=10)
ax.set(xlim=(0,31),xticks=[0,10,20,30],xlabel='Patients')
title(f,'B','Change by biopsy site',.48,.847)
for j,arm in enumerate(arms):
    ax=axes(f,.59+.196*j,.59,.158,.19)
    tab=s[s.arm==arm].set_index('gene').loc[names]
    rows(ax,names if not j else ['']*5)
    for k,row in enumerate(tab.itertuples()):
        ax.plot([row.changeLS,row.changeNL],[k,k],color=gray,lw=1)
        dot(ax,row.changeLS,k,pal[j],'o')
        ax.scatter(row.changeNL,k,s=26,marker='s',edgecolor=pal[j],facecolor='white',lw=1,zorder=5)
    ax.set(xlabel='Week 16 − baseline',title=arm,xlim=(-3.38,.77),xticks=[-3,-2,-1,0])
f.text(.723,.483,'Filled circles  ·  lesional       Open squares  ·  nonlesional',ha='center',color=sub,fontsize=10)
title(f,'C','Individual changes in the lesional minus nonlesional gap',.055,.408)
legend(f,arms,.77,.412)
for j,gn in enumerate(names):
    ax=axes(f,.085+j*.179,.18,.147,.155)
    rows(ax,['',''])
    for k,arm in enumerate(arms):
        vals=w[(w.gene==gn)&(w.arm==arm)].delta.dropna().to_numpy()
        rug(ax,vals,k,pal[k],["o","s"][k])
    if j in [0,1,2]:ax.set_xlim(-1.85,1.85)
    else:ax.set_xlim(-6.3,7.4)
    lo,hi=ax.get_xlim()
    data=w[w.gene==gn].delta.dropna()
    ax.set_xlim(min(lo,data.min()-.25),max(hi,data.max()+.25))
    ax.set_title(gn,fontsize=11.8)
    ax.set_xlabel('Change in gap')
f.text(.5,.105,'One point per patient. Black marks show medians. Axis limits vary by marker.',ha='center',color=sub)
end(f,6)

f=page(7)
s=read('cells','source')
types=['epidermal','immune','stromal','unassigned']
labs=['Epidermal','Immune','Stromal','Unassigned']
a=s[(s.gene=='WTAP')&(s.cutoff==2)].pivot(index='sample',columns='compartment',values='share')[types]
title(f,'A','WTAP counts by cell group',.055,.835)
ax=axes(f,.105,.245,.385,.475,False)
bottom=np.zeros(len(a))
for c,k in zip([blue,orange,green,p['deemph']],types):
    ax.bar(np.arange(len(a)),a[k],bottom=bottom,color=c,width=.76)
    bottom+=a[k].values
ax.set(xlabel='Individual samples in GEO order',ylabel='Share of WTAP counts',ylim=(0,1.01),xticks=range(len(a)),xticklabels=range(1,len(a)+1))
ax.grid(False)
legend(f,labs,.287,.773,[blue,orange,green,p['deemph']],['s']*4)
title(f,'B','WTAP abundance within each group',.544,.835)
ax=axes(f,.66,.551,.275,.188,False)
rows(ax,labs)
for j,k in enumerate(types):
    h=s[(s.compartment==k)&(s.gene=='WTAP')&(s.cutoff==2)&(s.n>=20)]
    rug(ax,h.cpm,j,[blue,orange,green,gray][j])
ax.set_xlabel('Counts per million UMIs')
title(f,'C','Marker-rule sensitivity',.544,.397)
ax=axes(f,.66,.181,.275,.145,False)
rows(ax,labs)
for j,k in enumerate(types):
    for i,num in enumerate([2,3]):
        h=s[(s.compartment==k)&(s.gene=='WTAP')&(s.cutoff==num)&(s.n>=20)]
        dot(ax,h.cpm.median(),j+(i-.5)*.24,[sub,green][i],['o','s'][i])
ax.set_xlabel('Median counts per million UMIs')
legend(f,['≥2 markers','≥3 markers'],.781,.353,[sub,green])
f.text(.075,.119,'Each sample contributes once per group with ≥20 cells in B and C. Black marks in B show medians.',fontsize=10,color=sub)
end(f,7)


panel = title


def ax(f,x,y,w,h):
    a = f.add_axes([x,y,w,h])
    a.grid(axis='x',color=grid,lw=.55)
    a.spines['left'].set_visible(False)
    return a


def legend(f,labels,x,y,colors,markers):
    f.legend([Line2D([],[],lw=0,marker=m,color=k,ms=6) for k,m in zip(colors,markers)],labels,
             ncol=len(labels),bbox_to_anchor=(x,y),loc='center',fontsize=10.3,
             borderaxespad=0,handletextpad=.35,columnspacing=1.4)


def matrix(f,x,y,w,h,table,cols,rows,shaded=False):
    rule(f,y+.032,x,x+w)
    rule(f,y-.018,x,x+w)
    for i,lab in enumerate(cols):
        f.text(x+w*(i+1.5)/(len(cols)+1),y,lab,ha='center',fontsize=10.4,weight='bold')
    for j,row in enumerate(table):
        yy = y-.018-h*(j+.5)
        f.text(x+.004,yy,rows[j],va='center',fontsize=10.7)
        for i,val in enumerate(row):
            xx = x+w*(i+1.5)/(len(cols)+1)
            if shaded and i==j:
                f.add_artist(plt.Rectangle((xx-w/(len(cols)+1)/2,yy-h/2),w/(len(cols)+1),h,
                             transform=f.transFigure,color=p['deemph'],alpha=.32,lw=0))
            f.text(xx,yy,str(val),ha='center',va='center',fontsize=11.4)
        rule(f,yy-h/2,x,x+w,grid)


def separation():
    b = read('concordance','coverage')
    b = b[b.subset=='all']
    f = page(8)
    panel(f,'A','Direction of accessibility change during capacitation',.055,.823)
    a = ax(f,.183,.61,.725,.15)
    a.set_xlim(0,100)
    a.set_ylim(-.55,1.55)
    a.set_yticks([1,0],['HNES1 (446)','Reset H9 (267)'])
    a.set_xticks([0,25,50,75,100],['0','25','50','75','100%'])
    for i,line in enumerate(lines):
        row = b[(b.line==line)&(b.depth==1)&(b.sites==1)].iloc[0]
        x = 0
        for key,c in zip(['lower','overlap','higher'],[blue,p['deemph'],orange]):
            w = row[key]/row.gains*100
            a.barh(1-i,w,left=x,height=.65,color=c,alpha=.82)
            a.text(x+w/2,1-i,str(int(row[key])),va='center',ha='center',weight='bold',fontsize=11)
            x += w

    a.tick_params(axis='y',pad=31)
    legend(f,['Lower in both late tracks','Overlapping track ranges','Higher in both late tracks'],.53,.786,
           [blue,p['deemph'],orange],['s']*3)
    panel(f,'B','Agreement across cell lines',.055,.493)
    panel(f,'C','Coverage sensitivity',.535,.493)
    z = read('concordance','agreement').pivot(index='direction_HN',columns='direction_H9',values='n')
    order = ['lower','overlap','higher']
    vals = z.reindex(index=order,columns=order).fillna(0).astype(int).values
    f.text(.055,.45,'Rows are HNES1. Columns are reset H9.',color=sub)
    f.text(.535,.45,'Intervals with higher ATAC / all methylation gainers',color=sub)
    labs = ['Lower','Overlap','Higher']
    matrix(f,.055,.383,.415,.057,vals,labs,labs,True)
    table = []
    for dep,s in [(1,1),(1,3),(2,1),(2,3)]:
        g = b[(b.depth==dep)&(b.sites==s)].set_index('line')
        table.append([f'{int(g.at[l,"higher"])} / {int(g.at[l,"gains"])}' for l in lines])
    matrix(f,.535,.383,.415,.047,table,titles,['1 read, 1 site','1 read, 3 sites','2 reads, 1 site','2 reads, 3 sites'])
    f.text(.055,.144,f'Of {vals.sum()} shared gains, {vals[-1,-1]} showed a clear rise in both lines.',fontsize=11.4,weight='bold')
    f.text(.535,.126,'The deepest reset H9 subset contains only three intervals.',color=sub,fontsize=10.7)
    end(f,8)


def chromatin():
    d = read('chromatin','context')
    s = read('chromatin','associations')
    s = s[s.subset=='all']
    f = page(9)
    for i,l in enumerate(lines):
        h = d[(d.line==l)&(d.gain>0)]
        panel(f,'AB'[i],f'{titles[i]}  ·  {len(h)} intervals',.055+i*.465,.82)
        a = ax(f,.112+.464*i,.545,.36,.237)
        a.spines['left'].set_visible(True)
        a.axhline(0,color=gray,lw=.65,zorder=0)
        a.axvline(0,color=gray,lw=.65,zorder=0)
        for tag,col in zip(['overlap','lower','higher'],[gray,blue,orange]):
            b = h[h.direction==tag]
            a.scatter(b.change,b.H3K27ac_delta,s=13,c=col,alpha=.64,linewidths=0,rasterized=False)
        a.set_xlabel('Change in ATAC signal (log₂)')
        a.set_ylabel('Change in H3K27ac (log₂)')
        a.tick_params(axis='y',length=3)
        if i==0:
            left = a
        else:
            for getter,setter in [('get_xlim','set_xlim'),('get_ylim','set_ylim')]:
                limits = [getattr(t,getter)() for t in (left,a)]
                for t in (left,a):
                    getattr(t,setter)(min(r[0] for r in limits),max(r[1] for r in limits))
    legend(f,['Lower ATAC','Overlap','Higher ATAC'],.5,.443,[blue,gray,orange],['o']*3)
    panel(f,'C','Association with ATAC change',.055,.384)
    panel(f,'D','Median H3K27ac change (log₂)',.58,.384)
    a = ax(f,.215,.164,.305,.171)
    a.set_xlim(-.3,.7)
    a.axvline(0,color=gray,lw=.7)
    a.set_yticks([2,1,0],['H3K27ac change','H3K9me3 change','TFAP2C motif'])
    a.set_ylim(-.5,2.5)
    a.set_xlabel('Adjusted rank correlation')
    for i,l in enumerate(lines):
        y = np.array([2,1,0])+.12-.24*i
        v = s[s.line==l].set_index('feature').loc[['H3K27ac_delta','H3K9me3_delta','tfap2c']]
        a.scatter(v.adjusted,y,c=ink if i==0 else 'white',edgecolor=ink,marker='os'[i],s=30,zorder=3)
    h = read('chromatin','directions')
    h = h[h.subset=='all']
    rows = [[f'{h[(h.line==l)&(h.direction==tag)].H3K27ac_delta.iloc[0]:+.2f}' for l in lines]
            for tag in ['lower','overlap','higher']]
    matrix(f,.58,.304,.37,.042,rows,titles,['Lower','Overlap','Higher'])
    f.text(.58,.113,'Median change was negative in every group.',color=sub,fontsize=10.6)
    f.text(.055,.095,'Filled circle = HNES1      Open square = reset H9',color=sub,fontsize=10.1)
    end(f,9)


def transfer():
    r = read('transfer','ranks')
    g = read('transfer','groups')
    flow = read('transfer','flow').set_index('step').n
    f = page(10)
    features = ['num1_d2','num15_d2','atac_change','drug_effect','ko_effect']
    labs = ['RNA, num1','RNA, num15','ATAC, passage 2','ATAC, inhibitor','ATAC, TFAP2C KO']
    for i,(target,title) in enumerate([('gain','Methylation gain'),('change','Accessibility change')]):
        panel(f,'AB'[i],title+' during capacitation',.055+i*.456,.82)
        a = ax(f,.193+.454*i,.503,.286,.273)
        a.axvline(0,color=gray,ls='--',lw=.9)
        a.set_xlim(-.4,.4)
        a.set_ylim(4.5,-.5)
        a.set_yticks(range(5),labs)
        a.set_xlabel('Rank correlation')
        for j,l in enumerate(lines):
            z = r[(r.subset=='all')&(r.outcome==target)&(r.line==l)].set_index('feature').loc[features]
            y = np.arange(5)+(j-.5)*.29
            col = (blue,orange)[j]
            a.hlines(y,z.rho,z.adjusted,color=col,lw=1.35)
            a.scatter(z.rho,y,s=34,facecolors='white',edgecolor=col,marker='o',zorder=5)
            a.scatter(z.adjusted,y,s=24,color=col,marker='s',zorder=6)
    legend(f,['HNES1 (464)','Reset H9 (304)'],.236,.398,[blue,orange],['s','s'])
    f.text(.49,.392,'Open circle = unadjusted      Filled square = adjusted',color=sub,fontsize=10.8)
    panel(f,'C','Methylation gain in the top 10% of RNA increases and other intervals',.055,.329)
    for j,line in enumerate(lines):
        tab = []
        for feat in ('num1_top','num15_top'):
            z = g[(g.line==line)&(g.subset=='all')&(g.feature==feat)].set_index('selected')
            tab.append([f'{z.at[True,"n"]} / 56',f'{z.at[True,"gain"]:.1f}',f'{z.at[False,"gain"]:.1f}'])
        matrix(f,.055+.457*j,.251,.428,.043,tab,['Retained','Top set','Others'],
               [titles[j]+'  num1',titles[j]+'  num15'])
    f.text(.055,.103,'Median gain in percentage points. Top sets for num1 and num15 were selected by linear RNA increase in each group before genomic matching.',fontsize=10.4,color=sub)
    end(f,10)


def skin():
    t = read('skinaudit','availability')
    v = read('skinaudit','visits')
    f = page(11)
    panel(f,'A','Atopic dermatitis cohorts and comparisons',.055,.816)
    cols = [.055,.235,.447,.665]
    for x,name in zip(cols,['Source','Patient coverage','Available comparison','Missing for a memory test']):
        f.text(x,.762,name,weight='bold',fontsize=11.8)
    rule(f,.747)
    for i,(acc,what,desc,need) in enumerate([
        ('GSE204762','Single-cell skin','Lesion and nonlesional skin','Matched cell populations after recovery'),
        ('GSE197023','Spatial skin','Paired spatial profiles','A prior lesion with documented healing'),
        ('GSE193309','Whole skin','Repeated biopsy visits','Cell identity and lesion history'),
        ('GSE184509','Tagged skin cells','Control and challenge tags','Recovered site and repeat exposure')]):
        row = t[t.series==acc].iloc[0]
        yy = .701-i*.084
        n = int(row.paired)
        info = [acc, f'{n} with repeated visits' if i==2 else f'{n} with both conditions',desc,need]
        for x,lab in zip(cols,info):
            f.text(x,yy,lab,fontsize=10.85)
        f.text(.055,yy-.025,what,fontsize=9.7,color=sub)
        rule(f,yy-.038,color=grid)
    panel(f,'B','Availability across whole-skin visits',.055,.352)
    a = ax(f,.113,.133,.36,.17)
    a.spines['left'].set_visible(True)
    a.grid(axis='x',visible=False)
    a.grid(axis='y',color=grid,lw=.6)
    for i,(key,c) in enumerate([('ad_subjects',blue),('both_sites',green)]):
        z = a.bar(v.visit+(i-.5)*.34,v[key],width=.31,color=c,alpha=.85)
        a.bar_label(z,padding=2,fontsize=9.5)
    a.set_ylabel('AD participants')
    a.set_xticks(v.visit,['Visit 1','Visit 2','Visit 3','Visit 4','Visit 5'])
    a.set_ylim(0,v.ad_subjects.max()*1.27)
    legend(f,['Any biopsy','Both site types'],.31,.318,[blue,green],['s','s'])
    panel(f,'C','File checks and sampling limits',.534,.352)
    assays = read('skinaudit','assays')
    keys = read('skinaudit','cell_keys')
    checked = keys.loc[keys.checked.eq('counts'),'patient_index'].nunique()
    controls = int(t.loc[t.series.eq('GSE193309'),'paired'].iloc[1])
    details = [
        ('Single cell', f'{checked} pairs checked for count layers and gene identifiers'),
        ('Spatial', f'{(assays.kind=="spatial").sum()} of 20 files available. AD_4_NL is missing.'),
        ('Whole skin', f'{controls} patients with both sites at two or more visits'),
        ('Challenge', 'One exposure, prior site history unavailable')]
    for i,(label,info) in enumerate(details):
        yy = .28-.048*i
        f.text(.534,yy,label,weight='bold',fontsize=9)
        f.text(.632,yy,info,fontsize=8.6)
    end(f,11)


def summary():
    buf = BytesIO()
    c = canvas.Canvas(buf,pagesize=(828,558))

    def label(x,y,s,size=11,font='Helvetica',colour=ink):
        c.setFont(font,size)
        c.setFillColor(HexColor(colour))
        c.drawString(x,y,s)

    def paragraph(y,s,size=11,leading=15):
        for line in simpleSplit(s,'Helvetica',size,727):
            label(48,y,line,size)
            y-=leading
        return y

    label(48,508,'RNA methylation, chromatin accessibility and inflammatory memory',19,'Helvetica-Bold')
    label(48,483,'Divekar et al. (2026)   /   Exploratory reanalysis of published data   /   26 December 2026',10,'Helvetica',sub)
    paragraph(446,'At HERV-K-associated repeat regions, changes in the histone mark H3K27ac tracked changes in accessibility across two stem-cell lines. The RNA response to METTL3 loss in a different cell state gave little indication of which regions would gain the most DNA methylation during development.',12.2,17)
    items = [
        ('Which regions gained accessibility during remethylation?    Figures 8 and 9',
         'Of 250 LTR5_Hs regions gaining DNA methylation in both lines, seven had higher accessibility in every day-10 versus day-0 track comparison in both lines. Coverage at those seven regions was sparse. Across all eligible gainers in each line, adjusted rank correlations between H3K27ac and accessibility changes were 0.56 and 0.57. Even in the higher-accessibility group, the median H3K27ac change was negative.'),
        ('Do the strongest RNA responses transfer across cell states?    Figure 10',
         'Of 558 RNA intervals, 519 matched a filtered hg38 interval before coverage checks. Across 464 HNES1 and 304 reset H9 regions, the four correlations of RNA change with developmental methylation gain ranged from -0.08 to +0.04. The studies share genomic positions, while their cell states and perturbations differ.'),
        ('Which skin comparisons are feasible?    Figure 11',
         'Single-cell records identify ten donors with lesional and nonlesional sites. The two pairs sampled for file checks passed. Six processed spatial pairs are available. Repeated biopsies and an acute allergen challenge provide separate comparisons. None of the audited designs follows a healed lesion through a second challenge with epithelial WTAP activity measured.')]
    for y,(head,s) in zip((370,258,162),items):
        label(48,y,head,12,'Helvetica-Bold')
        assert paragraph(y-20,s)>y-104
    label(48,56,'Figures 1-7 cover the earlier work in the full edition. The follow-up edition contains Figures 8-11 only.',10,'Helvetica',sub)
    label(48,38,'See DIALOGUE_FOLLOWUP.md and DIALOGUE_AUDIT.md for full methods, data, sources and limits.',10,'Helvetica',sub)
    c.showPage()
    c.save()
    return buf.getvalue()


def assemble():
    front = summary()
    labels = ['CD55 screens','Repeat RNA','Host genes','Capacitation','Skin models','Biopsy follow-up',
              'Cellular sources','Track agreement','Histone context','Comparing stem-cell systems','Skin source qualification']
    for filename,first,include_summary in [('Divekar_figures',1,False),('Divekar_followup',8,True),
                                          ('Divekar_integrated_report',1,True)]:
        w = PdfWriter()
        if include_summary:
            w.add_page(PdfReader(BytesIO(front)).pages[0])
            w.add_outline_item('Findings and limitations',0)
        for k in range(first,12):
            w.add_page(PdfReader(out/f'Di26_F{k:02d}.pdf').pages[0])
            w.add_outline_item(f'{k}    '+labels[k-1],len(w.pages)-1)
        w.add_metadata({'/Title':'RNA methylation and chromatin dynamics | Divekar questions','/Author':'Ravel'})
        with (out/(filename+'.pdf')).open('wb') as fp:
            w.write(fp)


separation()
chromatin()
transfer()
skin()
assemble()
