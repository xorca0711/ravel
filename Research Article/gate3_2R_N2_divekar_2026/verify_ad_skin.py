"""Independent arithmetic checks on frozen Phase 8 result tables."""
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.stats import spearmanr


def verify():
    def read(job,table):
        return pd.read_csv(Path('analysis/research/runs')/f'dv26_ad{job}_v1'/(table+'.tsv'),sep='\t')

    def eq(x,y):
        np.testing.assert_allclose(x,y,rtol=1e-6,atol=1e-7,equal_nan=True)

    # Re-pool the raw library totals for each primary keratinocyte comparison.
    a=read('cells','counts')
    lib=read('cells','libraries').set_index('gsm')
    counts=a.groupby('gsm')[['cells','umis']].sum()
    eq(counts.cells,(lib.cells-lib['empty']).reindex(counts.index))
    eq(counts.umis,lib.umis.reindex(counts.index))
    k=a[a.type.isin(['Cornified keratinocytes','Keratinocytes'])]
    primary=read('pairs','paired').query("rule=='main' and population=='Keratinocytes'")
    assert not primary.duplicated(['donor','gene']).any()
    for row in primary.itertuples():
        d=k[k.donor==row.donor]
        ls,nl=[d[d.site==s] for s in ['LS','NL']]
        assert min(ls.cells.sum(),nl.cells.sum())>=20
        eq(row.delta,np.log2((1+1e6*ls[row.gene].sum()/ls.umis.sum())/(1+1e6*nl[row.gene].sum()/nl.umis.sum())))
    # Reconstruct the fixed mixture from state totals and normalized within-site weights.
    for row in read('pairs','states').query("gene=='WTAP' and mix=='fixed'").itertuples():
        d=k[(k.donor==row.donor)&(k.state!='Unassigned')]
        frame=d.groupby(['site','state'])[['cells','umis','WTAP']].sum().unstack('site').dropna()
        shared=frame[frame.cells.min(axis=1)>=row.cutoff]
        assert len(shared)==row.states
        w=shared.umis.div(shared.umis.sum(axis=0)).mean(axis=1)
        levels=(shared.WTAP/shared.umis).mul(w,axis=0).sum(axis=0)
        eq(row.delta,np.log2((1+1e6*levels.LS)/(1+1e6*levels.NL)))
    # Confirm complete pair denominators and median paired differences, including sparse genes.
    s=read('space','sections')
    for row in read('space','spatial').itertuples():
        d=s[(s.gene==row.gene)&(s.rule==row.rule)&(s.neighbor==row.neighbor)]
        v=d.pivot(index='donor',columns='site',values=row.metric).dropna()
        assert len(v)==row.pairs
        eq((v.LS-v.NL).median(),row.delta)
    # Verify clinical endpoint order, within-visit gaps and rank coefficients.
    visits=read('visits','visits')
    chk=read('check','visit_checks')
    good=set(map(tuple,chk[chk.valid&(chk.LS>0)&(chk.NL>0)][['donor','visit']].values))
    assert set(map(tuple,visits[['donor','visit']].values))==good
    eq(visits.LS-visits.NL,visits.gap)
    changes=read('visits','changes')
    for row in changes.query("measure=='gap'").itertuples():
        v=visits[(visits.donor==row.donor)&(visits.gene==row.gene)&(visits.method==row.method)]
        end=v.loc[v.day.idxmax()]
        start=v.loc[v.day.idxmin()]
        eq([end.gap-start.gap,end.EASI-start.EASI,end.SCORAD-start.SCORAD],[row.delta,row.dEASI,row.dSCORAD])
    for row in read('visits','severity').itertuples():
        d=changes[(changes.method==row.method)&(changes.measure==row.measure)&(changes.gene==row.gene)].dropna(subset=['delta'])
        assert len(d)==row.n
        eq(spearmanr(d.delta,d['d'+row.severity]).statistic,row.rho)
    for row in read('depth','depth').query("rule=='pooled'").itertuples():
        t=k[k.donor==row.donor].groupby('site').sum(numeric_only=True)
        for key,vec in [('depth',t.umis),('positive',100*t['det_'+row.gene]),('umi',t[row.gene])]:
            eq(getattr(row,key+'_change'),vec.LS/t.cells.LS-vec.NL/t.cells.NL)
        a1=k[k.donor==row.donor].groupby(['state','site'])[['cells',row.gene]].sum().unstack('site')
        usable=a1.cells.fillna(0).min(axis=1).ge(20)&(a1.index!='Unassigned')
        for site in ['LS','NL']:
            total=t.loc[site,row.gene]
            if total>0:
                eq(getattr(row,'excluded_'+site),100*a1.loc[~usable,(row.gene,site)].sum()/total)
    print('Verified paired pooling, depth, common states, spatial pairs, clinical order and severity ranks.')
