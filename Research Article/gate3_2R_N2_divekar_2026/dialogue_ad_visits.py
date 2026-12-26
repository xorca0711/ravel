"""Within-participant expression across unambiguous paired skin visits."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from dialogue_ad_sources import clinical, emit, PANEL


def rho(x,y):
    if len(x)<3 or x.nunique()<2 or y.nunique()<2:
        return np.nan
    return x.rank().corr(y.rank())


def main(out):
    meta,x=clinical()
    meta=meta.loc[meta.valid].copy()
    # Use only AD libraries to set the sensitivity reference.
    libs=x.loc[:,meta.title]
    size=libs.sum()/1e6
    pos=libs.loc[(libs>0).all(axis=1)].astype(float)
    geom=np.exp(np.log(pos).mean(axis=1))
    factors=pos.div(geom,axis=0).median()
    assert (factors>0).all()
    robust=factors/factors.median()*size.median()
    rows=[]
    for method,scale in [('CPM',size),('ratio',robust)]:
        values=np.log2(1+libs.loc[PANEL].div(scale,axis=1)).T
        for (d,v),g in meta.groupby(['donor','visit']):
            if g.site.nunique()<2:
                continue
            for gene in PANEL:
                z=g.copy()
                z['value']=values.loc[g.title,gene].to_numpy()
                r=z.pivot_table(values='value',index='anatomic_region',columns='site',aggfunc='mean').dropna()
                ls,nl=z.groupby('site').value.mean().loc[['LS','NL']]
                rows.append([method,d,v,g.day.iloc[0],g.easi.iloc[0],g.scorad.iloc[0],
                             (z.site=='LS').sum(),(z.site=='NL').sum(),gene,ls,nl,ls-nl,
                             len(r),(r.LS-r.NL).mean() if len(r) else np.nan])
    visit=pd.DataFrame(rows,columns='method donor visit date EASI SCORAD pieces_LS pieces_NL gene LS NL gap regions common_gap'.split())
    # Dates stay local to the computation. Only relative days and released IDs are exported.
    visit['day']=(visit.date-visit.groupby('donor').date.transform('min')).dt.days
    visit=visit.drop(columns='date').sort_values(['method','donor','gene','day'])
    assert not visit.duplicated(['method','donor','gene','day']).any()
    emit(visit,out/'visits.tsv')
    contrasts=[]
    for (method,d,gene),g in visit.groupby(['method','donor','gene']):
        if len(g)<2:
            continue
        for measure in ['LS','NL','gap','common_gap']:
            start,end=g.iloc[0],g.iloc[-1]
            contrasts.append([method,d,gene,measure,len(g),int(end.day),start.visit,end.visit,
                              start[measure],end[measure],end[measure]-start[measure],
                              end.EASI-start.EASI,end.SCORAD-start.SCORAD,
                              rho(g[measure].dropna(),g.loc[g[measure].notna(),'EASI']),
                              rho(g[measure].dropna(),g.loc[g[measure].notna(),'SCORAD'])])
    c=pd.DataFrame(contrasts,columns=('method donor gene measure visits days first last baseline final delta '
                                     'dEASI dSCORAD rank_EASI rank_SCORAD').split())
    emit(c,out/'changes.tsv')
    sums=[]
    for (method,gene,measure),g in c.groupby(['method','gene','measure']):
        g=g.dropna(subset=['delta'])
        for axis in ('EASI','SCORAD'):
            a=g['d'+axis]
            y=g.delta
            drop=[rho(a.drop(i),y.drop(i)) for i in g.index]
            lower=y[a<0]
            higher=y[a>0]
            incl=g.donor!='AD_13'
            sums.append([method,gene,measure,axis,len(g),len(lower),len(higher),lower.median(),higher.median(),
                         y.median(),int((y>0).sum()),rho(a,y),pd.Series(drop).min(),pd.Series(drop).max(),
                         rho(a[incl],y[incl]),g['rank_'+axis].count(),g['rank_'+axis].median()])
    emit(pd.DataFrame(sums,columns=('method gene measure severity n lower higher lower_delta higher_delta '
                                    'delta positive rho omit_low omit_high no_AD13 serial_n serial_median').split()),out/'severity.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
