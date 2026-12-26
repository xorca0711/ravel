"""Figures 12-15. Read frozen tables only, keeping donors as the unit."""
import sys
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from io import BytesIO

root=Path('analysis/research/runs')
out=Path(sys.argv[1])
pal=json.loads(Path('analysis/config/palette.json').read_text(encoding='utf8'))
blue,orange,green,gold=pal['categorical'].values()
ink,sub,axis,gray=[pal[k] for k in ['ink','ink_2','axis','muted']]
genes=['WTAP','FLG','KRT1','S100A9','SERPINB3']
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9.6,'pdf.fonttype':42,
    'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.75,'axes.edgecolor':axis,
    'xtick.color':sub,'ytick.color':sub,'xtick.labelsize':9,'ytick.labelsize':9,
    'axes.labelcolor':ink,'text.color':ink,'legend.frameon':False,'legend.fontsize':8.5,
    'svg.fonttype':'none','svg.hashsalt':'Di26.skin','axes.axisbelow':True})


def read(job,table):
    return pd.read_csv(root/f'dv26_ad{job}_v1'/(table+'.tsv'),sep='\t')


def new():
    f,ar=plt.subplots(2,2,figsize=(12,7.9))
    f.subplots_adjust(left=.125,right=.965,top=.905,bottom=.124,wspace=.43,hspace=.63)
    return f,ar.flatten()


def name(a,s):
    a.set_title(s,loc='left',fontsize=10.7,fontweight='bold',pad=13)


def save(f,k,s):
    f.text(.5,.021,'Fig. '+str(k)+'   '+s,fontsize=8.85,ha='center',va='bottom')
    for a in f.axes:
        a.tick_params(width=.7,length=3,pad=4)
    f.canvas.draw()
    for text in f.findobj(mpl.text.Text):
        if text.get_visible() and text.get_text():
            box=text.get_window_extent(f.canvas.get_renderer())
            if box.width>0 and box.height>0:
                assert box.x0>=0 and box.y0>=0 and box.x1<=f.bbox.width and box.y1<=f.bbox.height,text.get_text()
    for ext in ('svg','pdf','png'):
        f.savefig(out/f'Di26_F{k}.{ext}',facecolor='white',dpi=300)
    plt.close(f)


def dots(a,labels,values,xlabel,color=blue):
    a.axvline(0,ls='--',lw=.8,c=gray,zorder=0)
    for j,series in enumerate(values):
        x=np.sort(np.array(pd.Series(series).dropna(),float))
        if len(x):
            pos=np.array([(-1)**i*(i+1) for i in range(len(x))],float)
            a.scatter(x,j+.18*pos/len(x),c=color,s=23,lw=.4,edgecolors='white',alpha=.84)
            a.plot([np.median(x)]*2,[j-.27,j+.27],lw=2,c=ink,zorder=4)
    a.set_yticks(range(len(labels)),labels)
    a.set_ylim(len(labels)-.48,-.52)
    a.set_xlabel(xlabel)
    a.margins(x=.095)


def lines(a,x,y,xt,yl):
    for i,j in zip(x,y):
        a.plot([0,1],[i,j],lw=.9,c=axis,zorder=1)
    for i,v,col in [(0,x,blue),(1,y,orange)]:
        a.scatter(np.repeat(i,len(v)),v,c=col,s=25,edgecolors='white',lw=.4,zorder=2)
        a.plot([i-.10,i+.10],[np.median(v)]*2,c=ink,lw=2,zorder=3)
    a.set(xticks=[0,1],xticklabels=xt,xlim=(-.32,1.32),ylabel=yl)


def cells():
    a=read('pairs','paired')
    c=read('pairs','capture')
    z=read('pairs','states')
    f,(ax,b,u,v)=new()
    kc=a.query("population=='Keratinocytes' and rule=='main'")
    w=kc[kc.gene=='WTAP']
    name(ax,'A   WTAP in keratinocytes')
    lines(ax,w.NL,w.LS,['Nonlesional','Lesional'],'WTAP, log₂(1 + CPM)')
    name(b,'B   Paired changes in keratinocyte transcripts')
    dots(b,genes,[kc[kc.gene==gene].delta for gene in genes],'Lesional − nonlesional, log₂(1 + CPM)')
    name(u,'C   Composition of captured cells')
    pops=['Epithelial','Immune','Stromal','Fibroblasts','Cornified keratinocytes']
    dots(u,['Epithelial','Immune','Stromal','Fibroblasts','Cornified KC'],
         [c[c.population==k].delta for k in pops],'Change in share of all cells (percentage points)',green)
    name(v,'D   WTAP across sampling and state definitions')
    p=a.query("population=='Keratinocytes' and gene=='WTAP'")
    state=z.query("cutoff==20 and gene=='WTAP'")
    ser=[p[p.rule==k].delta for k in ['main','pieces','location']]+[state[state.mix==k].delta for k in ['common','fixed']]
    labs=['Pooled','Equal pieces','Same region','Shared states','Fixed weights']
    dots(v,[f'{l}  ({len(x)})' for l,x in zip(labs,ser)],ser,'Lesional − nonlesional, log₂(1 + CPM)')
    save(f,12,'Paired skin, GSE204762. Each point represents one donor. Black bars mark medians. KC = keratinocytes. Panel D gives donor counts in parentheses.')


def section():
    s=read('space','sections')
    main=s[s.rule=='main']
    f,(a,b,c,d)=new()
    name(a,'A   Expression in epithelial-rich spots')
    t=main[main.neighbor=='immune'].pivot(index='donor',columns=['gene','site'],values='logCPM')
    dots(a,genes,[t[g,'LS']-t[g,'NL'] for g in genes],'Lesional − nonlesional, log₂(1 + CPM)')
    name(b,'B   WTAP and adjacent tissue markers')
    labs=[]
    sets=[]
    for key,short in [('immune','Immune'),('stroma','Stromal')]:
        for site in ['NL','LS']:
            labs.append(short+' · '+site)
            sets.append(main.query("neighbor==@key and gene=='WTAP' and site==@site").adjusted)
    dots(b,labs,sets,'Partial Spearman ρ within section',green)
    name(c,'C   Association with adjacent stromal markers')
    a1=main[main.neighbor=='stroma'].pivot(index='donor',columns=['gene','site'],values='adjusted')
    vals=[(a1[g,'LS']-a1[g,'NL']).dropna() for g in genes]
    dots(c,[f'{g} ({len(x)})' for g,x in zip(genes,vals)],vals,'Lesional − nonlesional, partial ρ',green)
    name(d,'D   S100A9 and the stromal neighborhood')
    alt=s.query("neighbor=='stroma' and gene=='S100A9'").pivot(index='donor',columns=['rule','site'],values='adjusted')
    dots(d,['Primary','Top half','≥1,000 UMIs','Outer ring'],
         [alt[g,'LS']-alt[g,'NL'] for g in ['main','half','depth','outer']],'Lesional − nonlesional, partial ρ',green)
    save(f,13,'GSE197023. Six donors with lesional (LS) and nonlesional (NL) sites. Bars mark medians. Panel C excludes undefined ranks and gives pair counts.')


def temporal():
    x=read('visits','changes')
    y=read('visits','severity')
    g=x.query("method=='CPM' and measure=='gap'")
    w=g[g.gene=='WTAP']
    f,(a,b,c,d)=new()
    name(a,'A   Clinical severity and the WTAP expression gap')
    a.axhline(0,c=axis,lw=.85)
    a.axvline(0,c=axis,lw=.85)
    a.scatter(w.dEASI,w.delta,s=33,color=blue,edgecolor='white',linewidth=.5)
    a.set_xlabel('Change in EASI score')
    a.set_ylabel('Change in WTAP gap')
    a.margins(x=.12,y=.17)
    a.text(.96,.91,f'ρ = {w.dEASI.rank().corr(w.delta.rank()):+.2f}',ha='right',transform=a.transAxes)
    name(b,'B   FLG expression gap at paired visits')
    z=g[g.gene=='FLG']
    b.axhline(0,c=gray,lw=.8,ls='--')
    lines(b,z.baseline,z.final,['First','Last'],'FLG gap, log₂(1 + CPM)')
    name(c,'C   Changes in lesional − nonlesional expression')
    dots(c,genes,[g[g.gene==gene].delta for gene in genes],'Last − first gap, log₂(1 + CPM)')
    name(d,'D   Severity scores')
    d.axvline(0,c=axis,lw=.85)
    for nm,sev,shape,col,offset in [('EASI','EASI','o',blue,-.10),('SCORAD','SCORAD','s',orange,.10)]:
        v=y.query("method=='CPM' and measure=='gap' and severity==@sev").set_index('gene').loc[genes]
        pos=np.arange(len(v))+offset
        d.hlines(pos,v.omit_low,v.omit_high,color=col,lw=1.35)
        d.scatter(v.rho,pos,s=24,color=col,marker=shape,label=nm)
    d.set(yticks=range(5),yticklabels=genes,ylim=(4.47,-.55),xlim=(-.8,.8),xlabel='Spearman ρ across donors')
    d.legend(loc='lower right',bbox_to_anchor=(1.03,1.035),ncol=2,borderpad=.2,handletextpad=.15,columnspacing=.7)
    save(f,14,'GSE193309. Twelve donors, first to last eligible visit. Gap = lesional − nonlesional. Black bars show medians. Panel D spans leave-one-donor-out estimates.')



def depth():
    data=read('depth','depth')
    wt=data.query("rule=='pooled' and gene=='WTAP'")
    f,(a,b,c,d)=new()
    name(a,'A   Paired WTAP changes per keratinocyte')
    z0=wt.sort_values('umi_change')
    a.axhline(0,color=axis,lw=.8)
    a.vlines(np.arange(len(z0)),0,z0.umi_change,color=blue,lw=1.2)
    a.scatter(np.arange(len(z0)),z0.umi_change,c=blue,s=23)
    a.axhline(z0.umi_change.median(),ls='--',lw=.9,color=ink)
    a.set(xticks=np.arange(len(z0)),xticklabels=z0.donor,xlabel='Donor',ylabel='Change in mean WTAP UMIs per cell')
    a.margins(x=.08,y=.12)
    name(b,'B   WTAP detection and library depth')
    b.axvline(0,c=axis,lw=.8)
    b.axhline(0,c=axis,lw=.8)
    b.scatter(wt.depth_change,wt.positive_change,c=blue,s=32,lw=.5,edgecolor='white')
    b.margins(.12)
    b.set_xlabel('Change in mean total UMIs per cell')
    b.set_ylabel('Change in WTAP⁺ cells (pp)')
    name(c,'C   RNA excluded by restricting to shared states')
    y=data.query("rule=='pooled'")
    for field,col,offset,txt in [('excluded_NL',blue,-.14,'NL'),('excluded_LS',orange,.14,'LS')]:
        for j,gene in enumerate(genes):
            x=np.sort(y[y.gene==gene][field].dropna().to_numpy())
            yy=j+offset
            c.scatter(x,np.ones_like(x)*yy,c=col,s=18,edgecolors='white',lw=.4,label=txt if j==0 else None)
            c.plot([np.median(x)]*2,[yy-.13,yy+.13],color=ink,lw=1.7)
    c.set(yticks=range(5),yticklabels=genes,ylim=(4.5,-.5),xlim=(-4,104),xlabel='Fraction of captured gene UMIs excluded (%)')
    c.legend(loc='upper right',bbox_to_anchor=(1.02,1.0),ncol=2,handletextpad=.2,columnspacing=.6)
    name(d,'D   FLG depends on the states retained')
    z=read('pairs','states').query("gene=='FLG' and cutoff==20")
    dots(d,['Pooled','Shared states','Fixed weights'],
        [y[y.gene=='FLG'].logCPM_change,z[z.mix=='common'].delta,z[z.mix=='fixed'].delta],
        'Lesional − nonlesional, log₂(1 + CPM)')
    save(f,15,'GSE204762. Ten paired donors. LS = lesional, NL = nonlesional, pp = percentage points. Shared states require ≥20 cells at both sites. Black marks show medians.')



def overview(skin):
    buffer=BytesIO()
    c=canvas.Canvas(buffer,pagesize=(792,612))
    c.setTitle('Skin expression and inflammatory history' if skin else 'RNA modification, chromatin and skin expression')
    def label(x,y,s,size=11,font='Helvetica',color=ink):
        c.setFillColor(HexColor(color))
        c.setFont(font,size)
        assert c.stringWidth(s,font,size)<792-x-32,s
        c.drawString(x,y,s)
    def paragraph(y,text):
        for line in simpleSplit(text,'Helvetica',11,673):
            label(52,y,line)
            y-=15
        return y
    label(52,566,'RAVEL     /     Di26-P01                                      EXPLORATORY REANALYSIS     /     26 DEC 2026',9,'Helvetica-Bold',sub)
    label(52,523,'Does WTAP RNA track skin inflammation?' if skin else 'RNA modification, chromatin and skin expression',22,'Helvetica-Bold')
    if skin:
        intro='S100A9 and SERPINB3 were higher in most lesions, while WTAP RNA was lower in most paired keratinocyte samples. These measurements describe active disease and leave the question of a lasting change after healing open.'
        entries=[
          ('8A    Paired keratinocytes     /     Figs. 12 and 15','Ten donors supplied 31 tissue pieces with 85,785 keratinocytes. WTAP made up a smaller fraction of RNA in eight lesions. Counts per captured cell and detection agreed in all ten pairs. Restricting to shared states excluded about two thirds of FLG molecules at the median, despite retaining most cells. The FLG result depends strongly on state selection.'),
          ('8B    Spatial context     /     Fig. 13',
           'Six pairs of skin sections had mapped counts. S100A9 and SERPINB3 were higher in all six lesions within epithelial-rich regions. WTAP was lower in five. WTAP showed weak associations with adjacent immune and stromal marker RNA. The S100A9 association with stromal markers extended beyond immediate neighbors, consistent with broad tissue organization.'),
          ('8C    Repeat visits     /     Fig. 14',
           'In 12 donors, the change in the lesional minus nonlesional WTAP gap correlated weakly with change in EASI severity (rank correlation -0.32) and SCORAD (-0.15). The FLG gap shifted downward in ten donors, even as clinical scores changed in different directions. These are biopsies from different sites. The cohort overlaps the data in Tan et al., Fig. 5a.')]
    else:
        intro='The original preprint links RNA modification factors to the establishment of new DNA methylation. These analyses ask how that finding varies across genes and cell states, then examine a separate skin question motivated by inflammatory memory.'
        entries=[
          ('Screening and repeat regulation     /     Figs. 1-4',
           'WTAP and VIRMA showed a stronger CRISPRoff phenotype in both guide libraries. At HERV-K-associated elements, large RNA increases recurred in a subset. Many intervals gained methylation as accessibility fell, with exceptions. The observations cannot identify the RNA source that directs DNA methylation.'),
          ('Chromatin context and transfer     /     Figs. 8-10',
           'Among intervals gaining DNA methylation, H3K27ac and accessibility changes tracked each other in two cell lines (adjusted rank correlations 0.56 and 0.57). Only seven intervals showed clear accessibility increases in both lines and methylation coverage was sparse. RNA responses to METTL3 loss in another system were poor indicators of the size of the methylation gain.'),
          ('Atopic dermatitis     /     Figs. 5-7 and 11-15',
           'In eight of ten donors, lesional keratinocytes showed lower relative WTAP RNA, even as S100A9 and SERPINB3 generally rose. In six spatial pairs, neighborhood RNA had little consistent relationship with local WTAP. In twelve donors followed over time, changes in the WTAP expression gap tracked clinical severity weakly. The data do not measure WTAP activity or memory after healing.')]
    assert paragraph(491,intro)>425
    for y,(h,s) in zip([408,298,188],entries):
        label(52,y,h,12,'Helvetica-Bold')
        assert paragraph(y-20,s)>y-108
    label(52,60,'Open question',10.4,'Helvetica-Bold')
    label(52,43,'Does prior inflammation alter barrier recovery after a later challenge? None of these cohorts measures that sequence.',10.4)
    c.showPage()
    c.save()
    return PdfReader(BytesIO(buffer.getvalue())).pages[0]


def assemble():
    labels=['Screening','Repeat RNA','Nearby genes','Chromatin accessibility','Cytokine exposure',
            'Trial biopsies','Captured populations','Track agreement','Histone context','Cross-study transfer',
            'Initial source audit','Paired cell populations','Regional expression','Repeated visits','RNA capture and state selection']
    for name,start,front in [('figures',1,False),('integrated_report',1,True),('skin',12,True)]:
        w=PdfWriter()
        if front:
            w.add_page(overview(start==12))
            w.add_outline_item('Findings',0)
        for k in range(start,16):
            folder=out if k>=12 else root/'dv26_publication_v1'
            pg=PdfReader(folder/f'Di26_F{k:02d}.pdf').pages[0]
            w.add_page(pg)
            w.add_outline_item(f'{k}   {labels[k-1]}',len(w.pages)-1)
        w.add_metadata({'/Title':'Divekar extension | '+name.replace('_',' ')})
        w.write(out/f'Divekar_{name}.pdf')


if __name__=='__main__':
    from verify_ad_skin import verify
    verify()
    cells()
    section()
    temporal()
    depth()
    assemble()
