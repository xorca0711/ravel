"""Within-donor acute responses in 3D skin models from GEO."""
from pathlib import Path
import sys,gzip,re
import numpy as np
import pandas as pd

out=Path(sys.argv[1])
d=Path('raw_data/dv26')
genes=['WTAP','FLG','KRT1','S100A9','SERPINB3']
mapping=set()
with gzip.open(d/'attr47.gz','rt') as f:
    for line in f:
        i,g=line.split('\t')[:2]
        if g in genes:mapping.add((i.split('.')[0],g))
ids=dict(mapping)
assert len(mapping)==len(ids)==len(set(ids.values()))==5
s=[]
for a in (d/'243634.soft').read_text(encoding='utf8').split('^SAMPLE = ')[1:]:
    vals=re.findall(r'^!Sample_characteristics_ch1 = (.+)$',a,re.M)
    meta=dict(x.split(': ',1) for x in vals)
    title=re.search(r'^!Sample_title = (.+)$',a,re.M)[1]
    s.append([a.splitlines()[0],title,meta['patient'],meta['replicate'],meta.get('treatment',meta['condition'])])
meta=pd.DataFrame(s,columns='gsm sample donor repeat arm'.split()).set_index('sample')
cnt=pd.read_csv(d/'GSE243634_counts.csv.gz',sep='\t',index_col=0)
assert cnt.index.is_unique and meta.index.is_unique and set(cnt)==set(meta.index)
assert np.isfinite(cnt.values).all() and (cnt.values>=0).all()
assert meta.groupby(['donor','repeat','arm']).size().eq(1).all() and len(meta)==16
assert set(meta.arm)=={'Ctrl','IL4','IL13','IL4_IL13'}
meta['depth']=cnt.sum()
keep=cnt.loc[(cnt>0).all(axis=1)]
sf=keep.div(np.exp(np.log(keep).mean(axis=1)),axis=0).median()
sf=sf/np.exp(np.log(sf).mean())
meta['factor']=sf
meta['reference_n']=len(keep)
def save(t,n):t.to_csv(out/(n+'.tsv'),sep='\t',index=False,float_format='%.10g',lineterminator='\n')
save(meta.reset_index(),'samples')
records=[]
for gid,gene in ids.items():
    q=meta.copy()
    q['value']=cnt.loc[gid]
    q['gene']=gene
    q['id']=gid
    q['logexpr']=np.log2(q.value/q.factor+1)
    q['logcpm']=np.log2(q.value/q.depth*1e6+1)
    for field in ('logexpr','logcpm'):
        ref=q[q.arm=='Ctrl'].set_index(['donor','repeat'])[field]
        q[field+'_change']=q[field]-[ref.loc[r.donor,r.repeat] for r in q.itertuples()]
    records.append(q.reset_index())
t=pd.concat(records)
save(t,'counts')
a=t[t.arm!='Ctrl'].groupby(['gene','arm','donor']).agg(change=('logexpr_change','mean'),cpm_change=('logcpm_change','mean'),n=('repeat','size'),minimum=('logexpr_change','min'),maximum=('logexpr_change','max')).reset_index()
assert a.n.eq(2).all() and len(a)==30
save(a,'acute')
