"""Line- and stage-resolved aggregate accessibility versus PBAT. No invented sample pairs."""
import sys
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.spatial import cKDTree
from dialogue_tracks import D,emit,signal
out=Path(sys.argv[1])
root=Path('analysis/research/runs/dv26_pbat_v1')
df=pd.read_csv(root/'methylation.tsv',sep='\t')
t=df.loc[df.clean].copy()
t['density']=t.cpg/(t.hi-t.lo)
records=[]; audit=[]; pairs=[]; prep=[]
for line in ('HNES1','cR_H9_EOS'):
    for day in (0,10):
        cols=[]
        for rep in (1,2):
            col=f'{line}_{day}_R{rep}'
            cols.append(col)
            f,=D.glob(f'GSE218509_{line}_d{day}_R{rep}.*bigWig')
            t[col],total=signal(t,f)
            audit.append([line,day,rep,f.name,total,t[col].notna().sum()])
        t[f'{line}_a{day}']=t[cols].mean(axis=1,skipna=False)
    for dep in (1,2):
        for fam,g in t.groupby('family'):
            k=g.dropna(subset=[f'{line}_{day}_m{dep}' for day in (0,10)]+[line+'_a0',line+'_a10']).copy()
            for n in (1,3):
                b=k[k[f'{line}_n{dep}']>=n].copy()
                if b.empty:continue
                b['initial']=b[f'{line}_0_m{dep}']
                b['gain']=100*(b[f'{line}_10_m{dep}']-b.initial)
                b['a0']=np.log2(1+b[line+'_a0'])
                b['a10']=np.log2(1+b[line+'_a10'])
                b['shift']=b.a10-b.a0
                b['lower']=b['shift']<0
                b['positive']=b.gain>0
                records.append([line,dep,n,fam,len(g),len(b),100*b.initial.mean(),100*b[f'{line}_10_m{dep}'].mean(),
                                b.gain.mean(),b.gain.median(),b.a0.mean(),b.a10.mean(),b['shift'].mean(),
                                int((b.positive&b.lower).sum()),int((b.positive&~b.lower).sum()),int((~b.positive&b.lower).sum()),
                                int((~b.positive&~b.lower).sum()),int((b['shift']==0).sum()),b.gain.rank().corr(b['shift'].rank())])
                if dep!=1 or n!=1:continue
                for day in (0,10):
                    for rep in (1,2):
                        prep.append([line,fam,day,rep,len(b),np.log2(1+b[f'{line}_{day}_R{rep}']).mean()])
                # Within each family compare above-median gains to the lower half.
                z=b[['initial','density','map','a0']]
                z=(z-z.mean())/z.std().replace(0,1)
                hi=b.index[b.gain>b.gain.median()]
                lo=b.index[b.gain<=b.gain.median()]
                if len(hi)==0 or len(lo)==0:continue
                dist,index=cKDTree(z.loc[lo]).query(z.loc[hi])
                for h,l,rad in zip(hi,lo[index],dist):
                    pairs.append([line,fam,int(b.loc[h,'window']),int(b.loc[l,'window']),rad,b.loc[h,'gain'],b.loc[l,'gain'],
                                  b.loc[h,'shift'],b.loc[l,'shift'],b.loc[h,'shift']-b.loc[l,'shift']])
emit(t,out/'joint.tsv')
emit(pd.DataFrame(records,columns='line depth minsites family clean n m0 m10 change median_change a0 a10 access gain_lower gain_other other_lower other_other flat rho'.split()),out/'stages.tsv')
emit(pd.DataFrame(audit,columns='line day replicate file integral measured'.split()),out/'track_audit.tsv')
emit(pd.DataFrame(prep,columns='line family day replicate n average'.split()),out/'atac_preparations.tsv')
p=pd.DataFrame(pairs,columns='line family high low distance gain_high gain_low access_high access_low difference'.split())
emit(p,out/'comparators.tsv')
if len(p):
    z=p[p.distance<=1].groupby(['line','family']).agg(pairs=('high','size'),controls=('low','nunique'),high=('access_high','mean'),low=('access_low','mean'),difference=('difference','mean'),median=('difference','median')).reset_index()
else:z=pd.DataFrame(columns=['line','family','pairs','controls','high','low','difference','median'])
emit(z,out/'matched.tsv')
