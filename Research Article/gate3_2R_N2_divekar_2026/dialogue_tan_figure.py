"""Study-specific displays of frozen WTAP estimates. No cross-study effect pooling."""
from pathlib import Path
import sys
import json
import pandas as pd
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt

OUT=Path(sys.argv[1])
root=Path('analysis/research/runs/dv26_tan_v1')
palette=json.loads(Path('analysis/config/palette.json').read_text(encoding='utf8'))
blue,orange,green,gold=palette['categorical'].values()
ink,axis,sub=palette['ink'],palette['axis'],palette['ink_2']
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9.8,'pdf.fonttype':42,
    'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.75,'axes.edgecolor':axis,
    'xtick.color':sub,'ytick.color':sub,'xtick.labelsize':9,'ytick.labelsize':9,
    'axes.labelcolor':ink,'text.color':ink,'legend.frameon':False,'legend.fontsize':8.5,
    'svg.fonttype':'none','svg.hashsalt':'Di26.Tan','axes.axisbelow':True})


def data(table):
    return pd.read_csv(root/(table+'.tsv'),sep='\t').query("gene=='WTAP'")


def validate():
    donors=data('donors')
    for r in data('bulk').dropna(subset=['donors']).itertuples():
        v=donors[(donors.scale==r.scale)&(donors.scope==r.scope)]
        assert len(v)==v.donor.nunique()==r.donors
        assert (v.delta>0).sum()==r.higher and np.isclose(v.delta.median(),r.delta)
    he=data('he_samples')
    for row in data('he_contrasts').itertuples():
        v=he[he.marker_min==row.marker_min]
        for site,n in [('LS',4),('NL',5)]:
            t=v[v.site==site]
            assert t.gsm.nunique()==len(t)==n
            w=t.selected if row.weighting=='cells' else np.ones(n)
            assert np.isclose(getattr(row,site),np.dot(t[row.metric],w)/w.sum())
    p=pd.read_csv(root.parent/'dv26_adpairs_v1/paired.tsv',sep='\t')
    c=pd.read_csv(root.parent/'dv26_adpairs_v1/capture.tsv',sep='\t')
    k=p.query("rule=='main' and gene=='WTAP' and population=='Keratinocytes'").merge(
        c.query("population=='Keratinocytes'"),on='donor',validate='one_to_one')
    t=data('atlas').query("population=='KC' and metric=='detected_pp'")
    for site in ('LS','NL'):
        y=k['detected_'+site]
        n=k['cells_'+site]
        assert np.isclose(t.loc[t.weighting=='cells',site].item(),100*y.sum()/n.sum())
        assert np.isclose(t.loc[t.weighting=='donor',site].item(),100*(y/n).mean())
    print('Paired medians, group sizes, marker-based weights and detection denominators verified.')


def rows(a,title,labels,xlab):
    a.axvline(0,c=axis,lw=.95,ls='--',zorder=0)
    a.set(yticks=np.arange(len(labels)),yticklabels=labels,ylim=(len(labels)-.48,-.52),xlabel=xlab)
    a.set_title(title,loc='left',weight='bold',fontsize=10.6,pad=13)
    a.tick_params(length=3,width=.7,pad=4)
    a.margins(x=.10)


def main():
    validate()
    f,axs=plt.subplots(2,2,figsize=(12,8))
    f.subplots_adjust(left=.145,right=.96,top=.91,bottom=.139,wspace=.53,hspace=.64)
    a,b,c,d=axs.flatten()
    t=data('bulk')
    rows(a,'A   Bulk skin · GSE193309',['All samples','Paired donors','First pair','Same region'],
         'WTAP difference, log₂(1 + normalized count)')
    for scale,off,col in [('TMM',-.105,blue),('CPM',.105,orange)]:
        q=t[t.scale==scale].set_index('scope').loc[['all_biopsies','matched_visits','first_pair','region_pairs']]
        a.scatter(q.delta,np.arange(len(q))+off,s=34,c=col,label=scale)
    a.legend(loc='lower right',bbox_to_anchor=(1.03,1.035),ncol=2,handletextpad=.1,columnspacing=.6)
    rows(b,'B   Cells · GSE147424',['All cells','≥1 marker','≥2 markers'],
         'WTAP detection difference (percentage points)')
    x=data('he_contrasts').query("metric=='detected_pp'")
    for key,off,col,label in [('cells',-.09,green,'Pooled'),('library',.09,orange,'Library')]:
        q=x[x.weighting==key].sort_values('marker_min')
        b.hlines(q.marker_min+off,q.omit_min,q.omit_max,lw=1.2,color=col)
        b.scatter(q.gap,q.marker_min+off,s=32,c=col,label=label)
    b.set(xticks=[-2,0,2,4,6,8,10],xlim=(-3,10.25))
    b.legend(loc='lower right',bbox_to_anchor=(1.03,1.035),ncol=2,handletextpad=.1,columnspacing=.6)
    rows(c,'C   Keratinocytes · GSE204762',['Pooled cells','Equal libraries','Equal donors'],
         'WTAP detection difference (percentage points)')
    z=data('atlas').query("population=='KC' and metric=='detected_pp'").set_index('weighting')
    y=z.loc[['cells','library','donor']].mean_gap
    c.hlines([0,1,2],0,y,lw=1.4,color=[green,orange,blue])
    c.scatter(y,[0,1,2],s=34,c=[green,orange,blue])
    for j,u in enumerate(y):
        c.annotate(f'{u:+.2f}',(u,j),xytext=(7 if u>=0 else -7,0),textcoords='offset points',
                   va='center',ha='left' if u>=0 else 'right',fontsize=9)
    c.set(xticks=[-6,-4,-2,0,2,4],xlim=(-7.5,4))
    q=data('atlas').query("metric=='logCPM' and weighting=='donor'").set_index('population')
    q=q.loc[['KC','KC 1','KC cycling','KC 2','KC 3','KC 4','KC 5','HF']]
    labs=['All KC','KC 1','Cycling','KC 2','KC 3','KC 4','KC 5','HF']
    rows(d,'D   Paired WTAP by state · GSE204762',
         [f'{k}  ({n})' for k,n in zip(labs,q.n_LS)],'Median WTAP difference, log₂(1 + CPM)')
    d.hlines(np.arange(len(q)),0,q.median_paired,lw=1.25,color=blue)
    d.scatter(q.median_paired,np.arange(len(q)),c=blue,s=26)
    f.text(.5,.052,'Fig. 16   Lesional minus nonlesional skin. A shows median contrasts. B spans leave-one-library-out estimates using KRT1, KRT5 and KRT15.',
           ha='center',fontsize=8.9)
    f.text(.5,.029,'C compares detection under three weighting rules. D shows donor counts for each state. KC = keratinocyte. HF = hair follicle.',
           ha='center',fontsize=8.9)
    f.canvas.draw()
    for text in f.findobj(mpl.text.Text):
        if text.get_visible() and text.get_text():
            box=text.get_window_extent(f.canvas.get_renderer())
            if box.width>0 and box.height>0:
                assert box.x0>=0 and box.y0>=0 and box.x1<=f.bbox.width and box.y1<=f.bbox.height,text.get_text()
    for ext in ['png','svg','pdf']:
        f.savefig(OUT/('Di26_F16.'+ext),dpi=300,bbox_inches='tight',pad_inches=.16)
    plt.close(f)


if __name__=='__main__':
    main()
