"""Phase 9 displays and internal consistency checks. All estimates have donor units."""
from pathlib import Path
import sys
import json
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.ticker import MaxNLocator
from dialogue_skin_traces import TRACES

R = Path('analysis/research/runs')
G, L, S = (R/('dv26_'+s) for s in ('granular_v1','location_v2','support_v1'))
pal=json.loads(Path('analysis/config/palette.json').read_text(encoding='utf8'))
blue,red,green,gold=pal['categorical'].values()
ink,sub,grid=pal['ink'],pal['ink_2'],pal['grid']
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,
    'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.8,'axes.edgecolor':pal['axis'],
    'xtick.color':sub,'ytick.color':sub,'xtick.labelsize':9,'ytick.labelsize':9,
    'axes.labelcolor':ink,'text.color':ink,'legend.frameon':False,'legend.fontsize':9,
    'svg.fonttype':'none','svg.hashsalt':'di26_phase9','axes.axisbelow':True})
delta='Lesional − nonlesional, log₂(1 + CPM)'
diff='KC5 − KC4 lesion contrast, log₂(1 + CPM)'


def get(root,key):
    return pd.read_csv(root/(key+'.tsv'),sep='\t')


def head(ax,letter,label):
    ax.set_title(letter+'   '+label,loc='left',fontweight='bold',fontsize=11,pad=11)


def page():
    f,ax=plt.subplots(2,2,figsize=(11.2,7.65))
    f.subplots_adjust(left=.11,right=.918,bottom=.197,top=.921,wspace=.42,hspace=.64)
    return f,ax.ravel()


def finish(f,lines):
    for i,t in enumerate(lines):
        f.text(.5,.073-i*.0235,t,fontsize=9,ha='center')
    f.canvas.draw()
    for t in f.findobj(mpl.text.Text):
        if not t.get_visible() or not t.get_text():
            continue
        b=t.get_window_extent(f.canvas.get_renderer())
        if b.width>0 and b.height>0:
            assert b.x0>=0 and b.y0>=0 and b.x1<=f.bbox.width and b.y1<=f.bbox.height,t.get_text()
    return f


def scatter(ax,values,labels,xlabel,colors,annotate=True):
    ax.axvline(0,color=pal['muted'],lw=.95,ls='--')
    ax.grid(axis='x',color=grid,lw=.55)
    vals=np.concatenate(values)
    lo,hi=min(0,np.nanmin(vals)),max(0,np.nanmax(vals))
    span=max(.01,hi-lo)
    for y,(x,c) in enumerate(zip(values,colors)):
        x=np.asarray(x)
        assert np.isfinite(x).all()
        j=np.linspace(-.19,.19,len(x))
        ax.scatter(x,y+j,color=c,s=23,edgecolor='white',lw=.5,zorder=3)
        med=np.median(x)
        ax.plot(med,y,marker='D',color=ink,ms=6,mec='white',mew=.65,zorder=4)
        if annotate:
            ax.text(1.025,y,(f'{med:+.3f}' if 'UMIs' in xlabel else f'{med:+.2f}'),va='center',ha='left',fontsize=8.4,
                    transform=ax.get_yaxis_transform(),color=sub)
    ax.set(xlim=(lo-.08*span,hi+.09*span),ylim=(len(labels)-.5,-.5),xlabel=xlabel)
    ax.set_yticks(range(len(labels)),labels)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.tick_params(axis='y',length=0,pad=5)
    ax.spines.left.set_visible(False)


def states():
    f,(a,b,c,d)=page()
    w=get(G,'paired').query('gene=="WTAP"')
    v=w.pivot(index=['donor','rule'],columns='state',values='logCPM')
    depth=v.xs('half',level=1).index
    full=v.xs('full',level=1)
    assert len(full)==6 and len(depth)==4
    assert np.allclose(full['KC 5']-full['KC 4'],full['KC5 minus KC4'])
    head(a,'A','WTAP RNA within the same six donors')
    a.axhline(0,ls='--',lw=.9,color=pal['muted'])
    for person,row in full.iterrows():
        color=blue if person in depth else pal['muted']
        a.plot([0,1],row[['KC 4','KC 5']],lw=1.2,marker='o',ms=5.5,mec='white',mew=.6,color=color)
    a.set_xticks([0,1],['KC4','KC5'])
    a.set(xlim=(-.25,1.25),ylabel=delta)
    a.yaxis.set_major_locator(MaxNLocator(nbins=5))
    head(b,'B','Donor support and depth matching')
    series=[full,full.loc[depth],v.xs('half',level=1)]
    for state,color,mk,offset in [('KC 4',blue,'o',-.055),('KC 5',red,'s',.055)]:
        u=[frame[state].median() for frame in series]
        fixed=get(S,'fixed').query('gene=="WTAP" and state==@state').set_index('rule')
        assert np.allclose(u[1:],fixed.loc[['full','half'],'median'])
        b.plot(np.arange(3)+offset,u,marker=mk,ms=6,color=color,label=state.replace(' ',''),lw=1.4)
    b.axhline(0,ls='--',lw=.9,color=pal['muted'])
    b.set_xticks([0,1,2],['All six','Same four','Same four\nmatched depth'])
    b.set(xlim=(-.35,2.35),ylim=(-.62,.59),ylabel='Median lesion contrast, log₂(1 + CPM)')
    b.legend(loc='upper right')
    head(c,'C','Relative WTAP contrast by inclusion rule')
    scatter(c,[u['KC5 minus KC4'] for u in series]+[v.xs('whole',level=1)['KC5 minus KC4']],
            ['All six','Same four','½-log bins','1-log bins'],diff,[sub,blue,blue,blue])
    head(d,'D','Captured WTAP molecules per cell')
    raw=w[w.state=='KC5 minus KC4'].pivot(index='donor',columns='rule',values='umi_cell')
    scatter(d,[raw.full,raw.loc[depth,'full'],raw.loc[depth,'half'],raw.loc[depth,'whole']],
            ['All six','Same four','½-log bins','1-log bins'],'KC5 − KC4 lesion contrast, UMIs per cell',[sub,green,green,green])
    return finish(f,['Fig. 17   WTAP in paired granular keratinocytes (GSE204762). A line joins the two state contrasts for one donor in A.',
                     'Blue lines identify donors with shared capture depth. B connects medians. In C and D, circles show people and diamonds show medians.',
                     'Matching weights each depth bin by its smallest count across both sites and states. CPM = counts per million.'])


def regions():
    f,(a,b,c,d)=page()
    x=get(L,'pairs')
    t=get(S,'ribbon_pairs').query('shift==0')
    def series(gene,metric):
        if metric in ('outer','inner'):
            return t[t.gene==gene].set_index('donor')[metric].sort_index()
        return x[(x.gene==gene)&(x.metric==metric)].set_index('donor').gap.sort_index()
    for ax,p,gene in zip([a,b,c],'ABC',['FLG','WTAP','S100A9']):
        head(ax,p,gene+' across tissue regions')
        values=[series(gene,key) for key in ['0-1','1-2','2-4','outer','inner']]
        assert all(len(v)==6 for v in values)
        scatter(ax,values,['0–1 pitch','1–2','2–4','Outer half','Inner half'],delta,[blue]*3+[red]*2)
        ax.axhline(2.5,color=grid,lw=.8)
    head(d,'D','S100A9 and adjacent stromal RNA')
    key=['8B','position','far','near_given_far','near_minus_far']
    vals=[series('S100A9',k) for k in key]
    assert np.allclose(series('S100A9','near')-vals[2],vals[4])
    scatter(d,vals,['8B','+ position','Outer ring','Near | outer','Near − outer'],
            'Lesional − nonlesional, partial rank correlation',[sub,green,green,green,green])
    return finish(f,['Fig. 18   Six paired skin samples (GSE197023). Circles denote donor contrasts. Black diamonds and labels give medians.',
           'Blue bands use distance from the surface in spot spacings. Orange halves use relative position within hand-traced epidermal boundaries.',
           'D adds position to the Phase 8B adjustment. Near | outer includes the outer ring as a covariate. These spots contain multiple cells.'])


def maps():
    df=get(L,'geometry')
    f,axes=plt.subplots(3,4,figsize=(11.2,8.15))
    f.subplots_adjust(left=.04,right=.96,bottom=.16,top=.94,wspace=.17,hspace=.31)
    for ax,((d,s),t) in zip(axes.flat,df.groupby(['donor','site'])):
        assert len(t)>0
        ax.scatter(t.x,t.y,s=3,c=np.where(t.passed,pal['muted'],grid),lw=0)
        for surface,base in TRACES[f'AD_{d}_{s}']:
            for line,color in [(surface,blue),(base,red)]:
                ax.plot(*zip(*line),color=color,lw=1.15)
        ax.set_aspect('equal',adjustable='box')
        ax.invert_yaxis()
        ax.margins(x=.06,y=.11)
        ax.set_title(f'{d}  ·  '+('Lesional' if s=='LS' else 'Nonlesional'),fontsize=9.8,fontweight='bold')
        ax.axis('off')
        span=np.ptp(ax.get_xlim())
        ax.plot([.05,.05+5*t.pitch.iloc[0]/span],[-.01,-.01],transform=ax.transAxes,
                color=ink,lw=1.7,clip_on=False)
    f.legend(handles=[Line2D([],[],lw=2,color=color,label=label)
                      for color,label in [(blue,'Surface'),(red,'Approximate inner boundary'),(ink,'Five spot spacings')]],
             ncol=3,loc='lower center',bbox_to_anchor=(.5,.081))
    return finish(f,['Fig. 19   Traces and tissue spot centers for all six paired donors in GSE197023. Panels are scaled individually.',
                     'Pale spots fall below 500 UMIs. The lines are approximate annotations of low-resolution stained images. They do not resolve cellular layers.'])


def main(out):
    with PdfPages(out/'Di26_Phase9.pdf') as bundle:
        for i,fn in enumerate((states,regions,maps),17):
            f=fn()
            for ext in ['png','svg','pdf']:
                f.savefig(out/f'Di26_F{i}.{ext}',dpi=300)
            bundle.savefig(f)
            plt.close(f)


if __name__=='__main__':
    main(Path(sys.argv[1]))
