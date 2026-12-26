"""Divekar Q1-Q7. Render measured, verified tables in the Ravel/Nabhan print style."""
import json,sys
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd

root=Path('analysis/research/runs')
out=Path(sys.argv[1])
p=json.loads(Path('analysis/config/palette.json').read_text(encoding='utf8'))
blue,orange,green,gold=p['categorical'].values()
gray,sub,grid=p['muted'],p['ink_2'],p['grid']
pal=[blue,orange,green]
groups=['num1','num15']
names=['WTAP','FLG','KRT1','S100A9','SERPINB3']
def read(job,file):
    return pd.read_csv(root/f'dv26_{job}_v1'/f'{file}.tsv',sep='\t')
mpl.rcParams.update({'font.family':['Times New Roman','STIXGeneral'],'mathtext.fontset':'stix','font.size':11,
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.7,'axes.axisbelow':True,'xtick.major.size':3,
 'ytick.major.size':0,'pdf.fonttype':42,'svg.fonttype':'none','svg.hashsalt':'Di26.print','text.color':p['ink'],
 'axes.labelsize':11,'axes.labelcolor':p['ink'],'legend.frameon':False,'axes.unicode_minus':True})
book=PdfPages(out/'Di26_questions.pdf')
def page(k,title,note):
    f=plt.figure(figsize=(12,8),facecolor='white')
    f.text(.055,.942,title,fontsize=17,weight='bold')
    f.text(.95,.948,'RAVEL     /     Di26     /     '+str(k).zfill(2),ha='right',color=sub,fontsize=9.6)
    for y in (.921,.077):
        f.add_artist(Line2D([.055,.95],[y,y],transform=f.transFigure,color=p['axis'],lw=.75))
    f.text(.055,.038,note,fontsize=10,color=sub)
    return f
def end(f,k):
    for ext in ['pdf','svg','png']:f.savefig(out/f'Di26_F{k:02d}.{ext}',dpi=300,facecolor='white')
    book.savefig(f,dpi=300)
    plt.close(f)
def title(f,letter,label,x,y):
    f.text(x,y,letter,weight='bold',fontsize=14)
    f.text(x+.026,y,label,weight='bold',fontsize=12.6)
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
f=page(1,'Early proximity and CD55 screen agreement','Divekar et al.  •  Tables S1–S4, corrected extraction     |     Positive values indicate greater enrichment among CD55-positive cells with CRISPRoff.')
s=read('screen','scores');g=read('screen','groups');z=read('screen','adjustment')
title(f,'A','Editor preference by gene',.055,.853)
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

f=page(2,'Repeat RNA after inducible METTL3 loss','GSE274217  •  Expanded-potential stem cells     |     P0 includes doxycycline. Two columns per group and passage. Repeat RNA assignments can be ambiguous.')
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


f=page(3,'Host genes near expressed LTR5_Hs elements','GSE274217 and GSE275948  •  Comparisons use nearest annotated start sites. An association with the nearest gene cannot establish enhancer activity.')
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


f=page(4,'DNA methylation and accessibility during capacitation','GSE218511 and GSE218509  •  Day 10 minus day 0     |     Layers share genomic windows and stages. Preparations are summarized separately. Neither line received a METTL3 perturbation.')
w=read('joint','joint');s=read('joint','stages');s=s[(s.depth==1)&(s.minsites==1)]
lines=['HNES1','cR_H9_EOS']
fams=['LTR5_Hs','LTR7','L1HS']
legend(f,['HNES1','Chemically reset H9'],.80,.871)
title(f,'A','Methylation at the same CpGs',.055,.837)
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


f=page(5,'Cytokine responses differ between skin donors','GSE243634  •  3D skin models from two donors with atopic dermatitis     |     Lines span the two repeats. Symbols show their mean. No washout was measured.')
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

f=page(6,'Lesional and nonlesional expression during treatment','GSE130588  •  GCRMA expression units     |     Paired complete cases only. Week 16 measures skin during treatment. The sampling sites have different starting values.')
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

f=page(7,'WTAP RNA across skin cell populations','GSE158432  •  Independent single-cell skin cohort     |     Marker-defined groups. Sample composition and RNA recovery affect these proportions. No matched pretreatment observations.')
s=read('cells','source')
types=['epidermal','immune','stromal','unassigned']
labs=['Epidermal','Immune','Stromal','Unassigned']
a=s[(s.gene=='WTAP')&(s.cutoff==2)].pivot(index='sample',columns='compartment',values='share')[types]
title(f,'A','Where recovered WTAP transcripts were detected',.055,.835)
ax=axes(f,.105,.245,.385,.475,False)
bottom=np.zeros(len(a))
for c,k in zip([blue,orange,green,p['deemph']],types):
    ax.bar(np.arange(len(a)),a[k],bottom=bottom,color=c,width=.76)
    bottom+=a[k].values
ax.set(xlabel='Individual samples in GEO order',ylabel='Share of recovered WTAP counts',ylim=(0,1.01),xticks=range(len(a)),xticklabels=range(1,len(a)+1))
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
book.close()

# Portable single-page summary bound to the same figure revision.
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pypdf import PdfReader,PdfWriter

buf=BytesIO()
c=canvas.Canvas(buf,pagesize=(864,576))
def label(x,y,s,size=12,font='Times-Roman',color=p['ink']):
    c.setFillColor(HexColor(color));c.setFont(font,size);c.drawString(x,y,s)
def paragraph(x,y,content,width,fs=12.5,leading=15):
    for line in simpleSplit(content,'Times-Roman',fs,width):
        label(x,y,line,fs)
        y-=leading
    return y
def rule(y):
    c.setStrokeColor(HexColor(p['axis']));c.setLineWidth(.6);c.line(45,y,819,y)
label(46,535,'RAVEL    /    Di26-P01                                         HUMAN EPIGENETIC MEMORY',10,'Helvetica-Bold',sub)
label(692,535,'25 DECEMBER 2026',10,'Helvetica',sub)
rule(520)
label(45,478,'RNA methylation, gene silencing and inflammatory memory',28,'Times-Bold')
lead=('The strongest repeat RNA increases recurred in a second stem-cell group. In a separate developmental study, '
      'gain of DNA methylation often coincided with lower accessibility at LTR5_Hs. Whether the way a cell acquired '
      'a silent state changes its response to a later challenge remains open.')
paragraph(46,447,lead,755,15,19)
rule(384)
blocks=[
(46,352,'01    /    Screen agreement',
'Of 223 factors on both early proximity lists, 82 favored CRISPRoff in both CD55 screens (36.8%). Among factors on one list, 254 of 876 did (29.0%). Detection and enrichment differ across proteins. This comparison cannot identify a physical interaction.'),
(449,352,'02–03    /    Repeat RNA and host genes',
'Of 56 LTR5_Hs intervals selected for large RNA increases, 53 increased in the other group. Reversing selection gave 50 of 56. Nearby genes showed larger changes than controls. Restricting the comparison to 103 close matches reduced the differences to +0.10 and +0.24 log2 units.'),
(46,226,'04    /    Methylation and accessibility',
'Among intervals gaining methylation, 310 of 446 in HNES1 and 219 of 267 in reset H9 lost accessibility. Mean LTR7 accessibility increased despite methylation gain. Two stages cannot establish when transcription slowed or whether methylation caused it.'),
(449,226,'05–07    /    Skin responses and recovery',
'The two skin donors differed in their filaggrin RNA response. Only 21 of 52 trial participants had both biopsy types at both visits. A separate skin cohort showed WTAP RNA in several cell groups. These data cannot attribute a lasting change to epidermal WTAP.')]
for x,y,h,content in blocks:
    label(x,y,h,15,'Times-Bold')
    bottom=paragraph(x,y-22,content,352,12.15,14.7)
    assert bottom>y-120
rule(108)
label(46,87,'What remains untested',12.5,'Times-Bold')
paragraph(46,69,'The available T-cell figure reports group averages. No source supplied the two writer fusions at the same starting level before a shared challenge. A direct skin-memory comparison would need within-person exposure histories and recovery after cytokine withdrawal.',767,11.5,14)
label(46,21,'Exploratory reanalysis of published data    /    Divekar et al., bioRxiv v1 and independent GEO studies    /    See DIALOGUE_RESULTS.md for sources and sensitivity checks.',9.6,'Times-Italic',sub)
c.showPage();c.save()
w=PdfWriter()
w.add_page(PdfReader(BytesIO(buf.getvalue())).pages[0])
w.add_outline_item('Results and evidence limits',0)
titles=['CD55 screens','Repeat RNA','Host genes','Capacitation','Skin models','Biopsy follow-up','Cellular sources']
for i,pg in enumerate(PdfReader(out/'Di26_questions.pdf').pages,1):
    w.add_page(pg);w.add_outline_item(str(i)+'   '+titles[i-1],i)
w.add_metadata({'/Title':'RNA methylation, gene silencing and inflammatory memory','/Author':'Ravel'})
with (out/'Divekar_extension_report.pdf').open('wb') as handle:w.write(handle)
