"""Follow-up to Divekar Q1-Q7. Print panels derived exclusively from stored results."""
from io import BytesIO
import json
import sys
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.backends.backend_pdf import PdfPages
from verify_continuation import check
import pandas as pd
import numpy as np
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit

root = Path('analysis/research/runs')
out = Path(sys.argv[1])
out.mkdir(exist_ok=True)
p = json.loads(Path('analysis/config/palette.json').read_text(encoding='utf8'))
blue,orange,green,gold = p['categorical'].values()
gray,sub,grid,ink = p['muted'],p['ink_2'],p['grid'],p['ink']
lines = ['HNES1','cR_H9_EOS']
titles = ['HNES1','Reset H9']
mpl.rcParams.update({'font.family':['Times New Roman','STIXGeneral'],'mathtext.fontset':'stix','font.size':11,
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.7,'axes.axisbelow':True,'xtick.major.size':3,
 'ytick.major.size':0,'pdf.fonttype':42,'svg.fonttype':'none','svg.hashsalt':'Di26.chromatin','text.color':ink,
 'axes.labelsize':11,'axes.labelcolor':ink,'legend.frameon':False,'axes.unicode_minus':True})
check()
book = PdfPages(out/'Di26_followup_figures.pdf')


def read(job, name):
    version = 2 if job=='skinaudit' else 1
    return pd.read_csv(root/f'dv26_{job}_v{version}'/f'{name}.tsv',sep='\t')


def rule(f, y, left=.055, right=.95, color=None):
    f.add_artist(Line2D([left,right],[y,y],transform=f.transFigure,color=color or p['axis'],lw=.75))


def page(k, title, subhead, note):
    f = plt.figure(figsize=(12,8),facecolor='white')
    f.text(.055,.942,title,fontsize=17,weight='bold')
    f.text(.95,.948,f'RAVEL     /     Di26     /     {k:02d}',ha='right',color=sub,fontsize=9.6)
    for y in (.921,.077):
        rule(f,y)
    f.text(.055,.882,subhead,fontsize=11.3,color=sub)
    f.text(.055,.038,note,fontsize=10,color=sub)
    return f


def end(f,k):
    for ext in ['pdf','svg','png']:
        f.savefig(out/f'Di26_F{k:02d}.{ext}',dpi=300,facecolor='white')
    book.savefig(f,dpi=300)
    plt.close(f)


def panel(f,letter,label,x,y):
    f.text(x,y,letter,weight='bold',fontsize=14)
    f.text(x+.026,y,label,weight='bold',fontsize=12.6)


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
    f = page(8,'Accessibility across methylation-gaining LTR5_Hs intervals',
        'Normal capacitation, day 0 to day 10. The two ATAC tracks at each stage are compared without assuming sample pairs.',
        'GSE218509 and GSE218511   /   Counts refer to genomic intervals. Overlapping ranges leave the direction unresolved. No all-zero cases entered panel A.')
    panel(f,'A','Direction of accessibility change across all four track comparisons',.055,.823)
    a = ax(f,.183,.61,.725,.15)
    a.set_xlim(0,100)
    a.set_ylim(-.55,1.55)
    a.set_yticks([1,0],titles)
    a.set_xticks([0,25,50,75,100],['0','25','50','75','100%'])
    for i,line in enumerate(lines):
        row = b[(b.line==line)&(b.depth==1)&(b.sites==1)].iloc[0]
        x = 0
        for key,c in zip(['lower','overlap','higher'],[blue,p['deemph'],orange]):
            w = row[key]/row.gains*100
            a.barh(1-i,w,left=x,height=.65,color=c,alpha=.82)
            a.text(x+w/2,1-i,str(int(row[key])),va='center',ha='center',weight='bold',fontsize=11)
            x += w
        a.text(-.012,1-i,f'{int(row.gains)}',transform=a.get_yaxis_transform(),ha='right',va='center',color=sub)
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
    f = page(9,'Histone changes at LTR5_Hs during capacitation',
          'Each point is one methylation-gaining interval. Histone and ATAC measurements come from separate assays in the same cell line.',
          'GSE218510   /   Adjusted rank correlations account for starting conditions and sequence features. Motif scores measure sequence potential only.')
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
    f = page(10,'Repeat responses across two stem-cell settings',
             f'{flow.exact} exact hg38 matches before methylation coverage checks. The same expanded-potential cell data are compared with each developmental line.',
             'GSE274217, GSE275948 and GSE218512   /   TFAP2C knockout versus WT under METTL3 inhibition. Both drug comparisons share treated WT cells.')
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
    panel(f,'C','Do the largest RNA increases identify regions with greater methylation gain?',.055,.329)
    for j,line in enumerate(lines):
        tab = []
        for feat in ('num1_top','num15_top'):
            z = g[(g.line==line)&(g.subset=='all')&(g.feature==feat)].set_index('selected')
            tab.append([f'{z.at[True,"n"]} / 56',f'{z.at[True,"gain"]:.1f}',f'{z.at[False,"gain"]:.1f}'])
        matrix(f,.055+.457*j,.251,.428,.043,tab,['Retained','Top set','Others'],
               [titles[j]+'  1',titles[j]+'  15'])
    f.text(.055,.103,'Median gain in percentage points. Sets 1 and 15 were selected by linear RNA increase in each group before genomic matching.',fontsize=10.4,color=sub)
    end(f,10)


def skin():
    t = read('skinaudit','availability')
    v = read('skinaudit','visits')
    f = page(11,'Which atopic dermatitis comparisons are available?',
             'Source qualification only. Each row represents a separate cohort or assay. No treatment effects or expression differences were estimated.',
             'GEO metadata and file checks   /   Site pairs do not establish a history of resolution. The patch test is a single acute exposure, without a prior-site history.')
    panel(f,'A','Patient keys and observed comparisons',.055,.816)
    cols = [.055,.235,.447,.665]
    for x,name in zip(cols,['Source','Patient coverage','Available comparison','Missing for a memory test']):
        f.text(x,.762,name,weight='bold',fontsize=11.8)
    rule(f,.747)
    for i,(acc,what,desc,need) in enumerate([
        ('GSE204762','Single-cell skin','Lesion and nonlesional skin','Within-cell change over recovery'),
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
    panel(f,'C','What can proceed?',.534,.352)
    f.text(.534,.295,'Cell-source analysis',weight='bold',fontsize=11.5)
    f.text(.534,.259,'Start with same-person skin sites. Combine repeated pieces',fontsize=10.6)
    f.text(.534,.233,'within donor and site before comparing compartments.',fontsize=10.6)
    f.text(.534,.179,'Recovery and recall',weight='bold',fontsize=11.5)
    f.text(.534,.143,'Longitudinal biopsies and acute challenge address different',fontsize=10.6)
    f.text(.534,.117,'questions. Neither records recall after documented healing.',fontsize=10.6)
    end(f,11)


def summary():
    buf = BytesIO()
    c = canvas.Canvas(buf,pagesize=(864,576))
    def label(x,y,s,size=11,font='Times-Roman',colour=ink):
        c.setFont(font,size)
        c.setFillColor(HexColor(colour))
        c.drawString(x,y,s)
    def text(x,y,s,width=752,size=12,leading=15):
        for line in simpleSplit(s,'Times-Roman',size,width):
            label(x,y,line,size)
            y-=leading
        return y
    def rule(y):
        c.setStrokeColor(HexColor(p['axis']))
        c.setLineWidth(.65)
        c.line(46,y,818,y)
    label(46,543,'RAVEL    /    Di26      +      RNA METHYLATION AND EPIGENETIC MEMORY',10,'Times-Bold',sub)
    label(703,543,'26 DECEMBER 2026',10,'Times-Roman',sub)
    rule(529)
    label(46,492,'How does accessibility change during remethylation?',23,'Times-Bold')
    text(46,462,'Changes in the histone mark H3K27ac tracked accessibility in both stem-cell lines. RNA responses to METTL3 loss in a different cell state gave little indication of which repeat regions would gain methylation during normal development.',753,14,18)
    rule(416)
    items = [
        ('06','Track agreement and chromatin context','Figures 8 and 9',
         'Of 250 LTR5_Hs regions gaining DNA methylation in both lines, seven had higher accessibility in every day-10 versus day-0 track comparison in both lines. Methylation coverage was thin at those seven regions. Across the full set of gainers in each line, adjusted rank correlations between H3K27ac and accessibility changes were 0.56 and 0.57. Even in the group with higher accessibility, the median H3K27ac signal declined.'),
        ('07','Matching the same genomic regions across studies','Figure 10',
         'Of 558 RNA intervals, 519 matched a filtered hg38 interval exactly before line-specific coverage checks. Across 464 HNES1 and 304 reset H9 intervals, the four correlations of RNA change with developmental methylation gain ranged from -0.08 to +0.04. The comparison links genomic positions across experiments, without following the same cells.'),
        ('08','Which skin comparisons can proceed?','Figure 11',
         'Single-cell sample records identify ten people with paired lesional and nonlesional sites. Both pairs selected for file checks passed. Six processed spatial pairs are available. Repeated biopsies and an acute allergen challenge provide separate comparisons. No audited study links a documented prior lesion, recovery and rechallenge to epithelial WTAP activity.')]
    for y,(key,title,fig,s) in zip((389,277,171),items):
        label(46,y,key,14,'Times-Bold',sub)
        label(88,y,title,15,'Times-Bold')
        label(728,y,fig,10,'Times-Italic',sub)
        end_y = text(88,y-22,s,719,12,15)
        assert end_y>y-106
    rule(76)
    label(46,54,'Reading guide',11,'Times-Bold')
    label(125,54,'Figures 8-11 cover the follow-up. The full edition appends the earlier review and Figures 1-7.',11)
    label(46,27,'Exploratory comparisons of published data     /     The article dossier contains the sources, checks, selection rules and limitations.',10,'Times-Italic',sub)
    c.showPage()
    c.save()
    return buf.getvalue()


def assemble():
    front = summary()
    names = ['Track agreement','Histone context','Comparing stem-cell systems','Skin source qualification']
    for combined in [False,True]:
        w = PdfWriter()
        w.add_page(PdfReader(BytesIO(front)).pages[0])
        w.add_outline_item('Results of Phases 6 to 8',0)
        for i,pg in enumerate(PdfReader(out/'Di26_followup_figures.pdf').pages,1):
            w.add_page(pg)
            w.add_outline_item(str(i+7)+'   '+names[i-1],i)
        if combined:
            prior = root/'dv26_gallery_v2/Divekar_extension_report.pdf'
            assert len(PdfReader(prior).pages)==8
            w.append(str(prior),outline_item='Earlier analysis, Phases 0 to 5',import_outline=True)
        w.add_metadata({'/Title':'Chromatin dynamics and inflammatory memory | Divekar questions','/Author':'Ravel'})
        filename = 'Divekar_integrated_report.pdf' if combined else 'Divekar_followup.pdf'
        with (out/filename).open('wb') as fp:
            w.write(fp)


separation()
chromatin()
transfer()
skin()
book.close()
assemble()
