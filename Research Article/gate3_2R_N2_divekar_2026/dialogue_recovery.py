"""GSE130588 changes in lesional versus nonlesional contrasts on complete sets."""
from pathlib import Path
import csv, gzip, sys
import pandas as pd
import numpy as np

out=Path(sys.argv[1])
d=Path('raw_data/dv26')
def emit(df,stem):
    df.to_csv(out/(stem+'.tsv'),index=False,sep='\t',lineterminator='\n',float_format='%.10g')

genes=['WTAP','FLG','KRT1','S100A9','SERPINB3']
ann={}
with gzip.open(d/'GPL570.annot.gz','rt',errors='replace') as fp:
    for r in csv.reader(fp,delimiter='\t',quoting=csv.QUOTE_NONE):
        if len(r)>2 and r[2] in genes:ann[r[0]]=r[2]
assert set(ann.values())==set(genes)
meta={}; data={}
with gzip.open(d/'GSE130588_series_matrix.txt.gz','rt',errors='replace') as fp:
    rows=csv.reader(fp,delimiter='\t')
    for r in rows:
        if not r:continue
        if r[0]=='!Sample_geo_accession': gsm=r[1:]
        if r[0]=='!Sample_characteristics_ch1':
            field=r[1].split(': ')[0]
            if field in ('time','subject id','treatment','tissue'):
                meta[field]=[x.removeprefix(field+': ') for x in r[1:]]
        if r[0]=='ID_REF':
            assert r[1:]==gsm and len(set(gsm))==len(gsm)
            break
    for r in rows:
        if r and r[0] in ann:
            assert r[0] not in data
            data[r[0]]=list(map(float,r[1:]))
assert set(ann)==set(data)
m=pd.DataFrame(meta).rename(columns={'subject id':'id','treatment':'arm'})
m['visit']=m.time.str.replace('Week','')+m.tissue
x=pd.concat([m,pd.DataFrame(data)],axis=1)
x=x[x.arm.isin(['Dupilumab','Placebo'])].copy()
assert x.groupby('id').arm.nunique().eq(1).all()
assert not x.duplicated(['id','visit']).any()
# Public subject IDs are unnecessary in the result tables.
x['key']=pd.factorize(x.id,sort=True)[0]+1
x=x.set_index(['arm','key','visit'])
w=['0LS','0NL','16LS','16NL']
count=x.reset_index().groupby(['arm','key','visit']).size().unstack(fill_value=0)
count['paired']=count[w].min(axis=1)
count['wk4_pair']=count[['0LS','4LS']].min(axis=1)
count['baseline_pair']=count[['0LS','0NL']].min(axis=1)
emit(count.groupby(level='arm').sum().assign(patients=count.groupby(level='arm').size()).reset_index(),'availability')
v=x[list(ann)]
assert np.isfinite(v.values).all()
values=[]
for probe,g in ann.items():
    values.append((probe,g,v[probe]))
for g in genes:
    sel=[p for p in ann if ann[p]==g]
    strict=[p for p in sel if not p.endswith(('_x_at','_s_at','_a_at'))]
    values.append(('summary',g,v[strict or sel].median(axis=1)))
all_rows=[]
for probe,g,b in values:
    a=b.unstack()
    a['base']=a['0LS']-a['0NL']
    a['late']=a['16LS']-a['16NL']
    a['delta']=a.late-a.base
    a['earlyLS']=a['4LS']-a['0LS']
    a['changeLS']=a['16LS']-a['0LS']
    a['changeNL']=a['16NL']-a['0NL']
    a['gene']=g
    a['probe']=probe
    all_rows.append(a.reset_index())
a=pd.concat(all_rows,ignore_index=True)
emit(a,'patient')
stats=[]
for (arm,g,probe),k in a.groupby(['arm','gene','probe']):
    ok=k[k.delta.notna()]
    miss=k[k.delta.isna()]
    stat=dict(arm=arm,gene=g,probe=probe,n=len(ok),excluded=len(miss),n4=k.earlyLS.count(),earlyLS=k.earlyLS.mean(),
              missing_base=miss.base.mean(),n_missing_base=miss.base.count(),median_change=ok.delta.median(),
              min_loo=(ok.delta.sum()-ok.delta.max())/(len(ok)-1),max_loo=(ok.delta.sum()-ok.delta.min())/(len(ok)-1))
    for col in w+['base','late','delta','changeLS','changeNL']:stat[col]=ok[col].mean()
    stats.append(stat)
stats=pd.DataFrame(stats)
emit(stats,'estimates')
dd=stats[stats.probe=='summary'].set_index(['arm','gene'])
a=dd.loc['Dupilumab'];b=dd.loc['Placebo']
emit(pd.DataFrame({'treated':a.delta,'control':b.delta,'difference':a.delta-b.delta,
                   'median_difference':a.median_change-b.median_change,
                   'loo_low':np.minimum(a.min_loo-b.delta,a.delta-b.max_loo),
                   'loo_high':np.maximum(a.max_loo-b.delta,a.delta-b.min_loo)}).reset_index(),'between')
