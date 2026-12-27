"""Exposed sensitivity analyses using the same donors and the same tissue sections."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from matplotlib.path import Path as Polygon
from dialogue_ad_sources import sections, SETS, emit
from dialogue_location_v2 import coordinates
from dialogue_skin_traces import TRACES

R = Path('analysis/research/runs')
G = R/'dv26_granular_v1'
L = R/'dv26_location_v2'


def granular(out):
    paired = pd.read_csv(G/'paired.tsv',sep='\t')
    sites = pd.read_csv(G/'sites.tsv',sep='\t')
    support = set(paired[paired.rule=='half'].donor)
    assert support==set(paired[paired.rule=='whole'].donor)
    rows = []
    for (r, gene, state), q in paired[paired.donor.isin(support)].groupby(['rule','gene','state']):
        assert set(q.donor)==support and q.donor.is_unique
        x=q.logCPM
        rows.append([r,gene,state,len(x),x.median(),(x>0).sum(),(x<0).sum()])
    emit(pd.DataFrame(rows, columns='rule gene state n median higher lower'.split()),out/'fixed.tsv')
    x=sites[sites.rule=='full'].pivot(index=['gene','donor','site'],columns='state',values='logCPM')
    check=(x['KC 5']-x['KC 4']).groupby(['gene','site']).agg(
        n='count',median='median',higher=lambda v:(v>0).sum()).reset_index()
    emit(check,out/'markers.tsv')


def spatial(out):
    geo = pd.read_csv(L/'geometry.tsv',sep='\t',dtype={'donor':str})
    prior = pd.read_csv(L/'pairs.tsv',sep='\t',dtype={'donor':str})
    loc = dict(coordinates())
    rows=[]
    for _,title,depth,vals,nbr,pos in sections():
        if title not in TRACES:
            assert title=='AD_4_LS'
            continue
        _,d,s=title.split('_')
        old = geo[(geo.donor==d)&(geo.site==s)]
        xy=loc[title][0].reindex(pd.MultiIndex.from_arrays(pos.T)).to_numpy()
        assert np.allclose(xy,old[['x','y']]) and np.array_equal(depth>=500,old.passed)
        inside = np.logical_or.reduce([Polygon(edge+base[::-1]).contains_points(xy)
                                       for edge,base in TRACES[title]])
        # Exclude centers beyond the outer cut. Admit a narrow inner margin for expansion only.
        top = old.surface.to_numpy()
        inner = np.abs(old.interface.to_numpy())
        positive = np.where(inside,inner,-inner)
        counts = {k:vals[SET].sum(axis=1).to_numpy() for k,SET in SETS.items() if k!='immune'}
        counts.update({k:vals[k].to_numpy() for k in ['WTAP','FLG','S100A9']})
        for shift in [-.25,0.,.25]:
            base = positive+shift
            keep = (depth>=500)&(base>=0)&(inside|((inner<top)&(shift>0)))
            for region,mask in [('outer',keep&(top<base)),('inner',keep&(top>=base))]:
                for gene,y in counts.items():
                    x=np.log2(1+y[mask].sum()/depth[mask].sum()*1e6) if mask.sum()>=5 else np.nan
                    rows.append([d,s,shift,region,gene,mask.sum(),x,
                                 np.median((top+base)[mask]) if mask.any() else np.nan])
    df=pd.DataFrame(rows,columns='donor site shift region gene spots value width_proxy'.split())
    emit(df,out/'ribbon.tsv')
    pair=df.pivot(index=['shift','gene','donor','region'],columns='site',values='value')
    gap=(pair.LS-pair.NL).unstack()
    gap['outer_minus_inner']=gap.outer-gap.inner
    for region,p in [('first','0-1'),('second','1-2')]:
        ref=prior[prior.metric==p].set_index(['gene','donor']).gap
        gap[region]=[ref.loc[g,d] if pd.notna(row.outer_minus_inner) else np.nan
                     for (_,g,d),row in gap.iterrows()]
    emit(gap.reset_index(),out/'ribbon_pairs.tsv')
    summary=[]
    for (shift,gene),q in gap.groupby(level=['shift','gene']):
        for key in gap.columns:
            x=q[key].dropna()
            omit=[x.drop(index=[i]).median() for i in x.index] if len(x)>1 else [np.nan]
            summary.append([shift,gene,key,len(x),x.median(),(x>0).sum(),(x<0).sum(),min(omit),max(omit)])
    emit(pd.DataFrame(summary,columns='shift gene region n median higher lower omit_min omit_max'.split()),
         out/'ribbon_summary.tsv')


if __name__=='__main__':
    granular(Path(sys.argv[1]))
    spatial(Path(sys.argv[1]))
