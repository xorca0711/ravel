"""Compare repeat trajectories in the two matrix-defined hEPSC groups."""
import sys,csv,gzip
from pathlib import Path
import pandas as pd
import numpy as np

d=Path('raw_data/dv26')
out=Path(sys.argv[1])
def save(x,n):
    x.to_csv(out/(n+'.tsv'),index=False,sep='\t',lineterminator='\n',float_format='%.9g')
def path(k):return d/('GSE274217_'+k+'.csv.gz')
keys=['num1','num15']
samples=[f'EPSC_{k}_P{t}_{j}' for k in keys for t in [0,2,3] for j in [1,2]]
families=['LTR5_Hs','HERVK-int','LTR7','HERVH-int','L1HS']
def matrix(name):
    df=pd.read_csv(path(name),index_col=0,keep_default_na=False)
    assert df.shape[1]==32 and set(samples)<=set(df)
    return df[samples].astype(float)
genes=matrix('gene_name')
genes=genes[~genes.index.duplicated(keep=False)&(genes.index!='')]
ref=genes[(genes>0).all(axis=1)]
sf=ref.div(np.exp(np.log(ref).mean(axis=1)),axis=0).median()
sf/=np.exp(np.log(sf).mean())
family=matrix('repName')
family.index=family.index.str.split(':').str[0]
family=family.loc[families]
assert len(family)==5
save(pd.DataFrame(dict(sample=samples,factor=sf.values,ref_genes=len(ref),gene_sum=genes.sum().values)),'samples')
def stage(x):
    z=x.div(sf,axis=1)
    tab=pd.DataFrame(index=x.index)
    for k in keys:
        for t in [0,2,3]:
            tab[f'{k}_{t}']=z[[f'EPSC_{k}_P{t}_{j}' for j in [1,2]]].mean(axis=1)
        for t in [2,3]:
            tab[f'{k}_d{t}']=np.log2((tab[f'{k}_{t}']+1)/(tab[f'{k}_0']+1))
    return tab
save(stage(genes).rename_axis('gene').reset_index(),'gene')
save(stage(family).rename_axis('family').reset_index(),'family')
keep=[]
with gzip.open(path('repLocus'),'rt') as h:
    reader=csv.reader(h)
    header=next(reader)
    idx=[header.index(n) for n in samples]
    for a in reader:
        chrom,lo,hi,anno,_,sign=a[0].split('|')
        fam=anno.split(':')[0]
        if fam in families or anno.endswith(':LTR'):
            keep.append([a[0],chrom,int(lo),int(hi),fam,sign]+[float(a[i]) for i in idx])
df=pd.DataFrame(keep,columns=['id','chrom','lo','hi','family','sign']+samples)
df['dupe']=df.duplicated(['chrom','lo','hi','family','sign'],keep=False)
df=pd.concat([df.iloc[:,:6],df[['dupe']],stage(df[samples])],axis=1)
recs=[];checks=[]
for f in families:
    a=df[df.family==f].copy()
    # Do not equate the two quantification levels.
    for k,other in [keys,keys[::-1]]:
        for t in [0,2,3]:
            u=f'{k}_{t}'
            checks.append([f,k,t,len(a),int(a.dupe.sum()),a[u].sum(),family.loc[f].div(sf)[[f'EPSC_{k}_P{t}_{j}' for j in [1,2]]].mean()])
        for t in [2,3]:
            b=a[~a.dupe].copy()
            x=b[f'{k}_{t}']-b[k+'_0']
            y=b[f'{other}_{t}']-b[other+'_0']
            idx=x.abs().idxmax()
            top=x.nlargest(max(1,int(np.ceil(.1*len(b))))).index
            top=top[x[top]>0]
            rankcorr=x.rank().corr(y.rank()) if len(x)>1 else np.nan
            recs.append([f,k,t,len(x),sum(x>0),x.sum(),x.abs().max()/x.abs().sum(),x.sum()-x.loc[idx],
                         len(top),int((y.loc[top]>0).sum()),float(y.loc[top].median()),(y>0).mean(),rankcorr,
                         b.loc[idx,'id']])
save(pd.DataFrame(recs,columns='family group stage n up net maxshare omitted top other_up other_median background correlation influential'.split()),'concentration')
save(pd.DataFrame(checks,columns='family group stage n duplicates locus_sum family_value'.split()),'reconcile')
save(df[df.family.isin(families)],'loci')
# Other expressed LTRs in the same assay provide the eligible control pool for the next step.
other=df[(df.num1_0>0)&(df.num15_0>0)&~df.dupe&~df.family.isin(families)]
save(other[['chrom','lo','hi','family','sign','num1_0','num15_0','num1_d2','num15_d2']],'background')
