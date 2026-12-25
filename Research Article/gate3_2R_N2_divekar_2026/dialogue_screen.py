"""Shared-source pooled screen and proximal-list comparison. Each retained point is a feature."""
import sys
from pathlib import Path
import pandas as pd
import numpy as np

out=Path(sys.argv[1])
base=Path('analysis/research/runs/n2_divekar_2026_supplement_v2')
s=pd.read_csv(base/'screen.tsv',sep='\t',keep_default_na=False,dtype=str)
p=pd.read_csv(base/'apex.tsv',sep='\t',keep_default_na=False)
def emit(t,n):
    t.to_csv(out/(n+'.tsv'),sep='\t',index=False,lineterminator='\n',float_format='%.9g')

parts=[]
audit=[]
for k,lib in enumerate('AB',1):
    r=s.loc[s.table.eq('S'+str(k))].copy()
    bad=r.gene.str.startswith(('LibA','LibB'))|~r.gene.str.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*')
    dup=r.gene.duplicated(keep=False)
    missing=r.crispri_log2fc.eq('')|r.crisproff_log2fc.eq('')
    # S2 has a conspicuous fixed-width boundary at 11 characters.
    long=r.gene.str.len().ge(11)
    reason=np.select([bad,dup,missing,long],['non_gene_or_control','non_unique','missing_score','width_risk'],default='eligible')
    for label,v in pd.Series(reason).value_counts().items():audit.append((lib,label,v))
    t=r.loc[reason=='eligible',['gene','crispri_log2fc','crisproff_log2fc']].copy()
    t.columns=['gene','i'+lib,'off'+lib]
    t=t.set_index('gene').astype(float)
    t['d'+lib]=t['off'+lib]-t['i'+lib]
    parts.append(t)
df=parts[0].join(parts[1],how='inner',validate='one_to_one').sort_index()
audit.append(('AB','intersection',len(df)))
for t in ['S3','S4','S5']:
    genes=set(p[p.table==t].gene)
    df[t]=df.index.isin(genes).astype(int)
    audit.extend([(t,'released',len(genes)),(t,'in_intersection',int(df[t].sum()))])
df['early']=df.S3+df.S4
df['concordant']=((df.dA>0)&(df.dB>0)).astype(int)
df['level']=df[['iA','iB','offA','offB']].mean(axis=1)
df['bin']=pd.qcut(df.level,10,labels=False,duplicates='drop')
df['delta']=(df.dA+df.dB)/2
emit(df.reset_index(),'scores')
emit(pd.DataFrame(audit,columns=['source','category','n']),'eligibility')
g=[]
for key,x in df.groupby('early'):
    n=len(x); hits=int(x.concordant.sum())
    g.append([key,n,hits,hits/n,x.dA.median(),x.dB.median(),x.delta.median(),(x.dA>0).mean(),(x.dB>0).mean(),
              (hits-1)/(n-1),hits/(n-1)])
emit(pd.DataFrame(g,columns='early n both rate medA medB median_mean rateA rateB loo_min loo_max'.split()),'groups')
# Directly standardize once-listed factors to the enrichment distribution of twice-listed factors.
z=df[df.early>0].groupby(['bin','early']).concordant.agg(['sum','size']).unstack()
z.columns=['n'+str(v) if u=='size' else 'hit'+str(v) for u,v in z.columns]
z=z.fillna(0)
z['shared']=(z.n1>0)&(z.n2>0)
z['weight']=z.n2*z.shared/(z.n2*z.shared).sum()
for i in '12':
    z['weighted'+i]=z['hit'+i]/z['n'+i].replace(0,np.nan)*z.weight
emit(z.reset_index(),'adjustment')
