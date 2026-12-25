"""Small-memory helpers for hg38 intervals. All coordinates here are zero-based half-open."""
from pathlib import Path
import numpy as np
import pandas as pd
import gzip, collections
import pybigtools

D=Path('raw_data/dv26')
CHROMS=['chr'+str(x) for x in list(range(1,23))+['X','Y']]
def emit(df,path):
    df.to_csv(path,sep='\t',index=False,na_rep='NA',float_format='%.9g',lineterminator='\n')

def blocks(name):
    items=collections.defaultdict(list)
    with gzip.open(D/name,'rt') as f:
        for line in f:
            if not line.startswith('chr'):continue
            c,l,h=line.split()[:3]
            if c in CHROMS:items[c].append((int(l),int(h)))
    result={}
    for c,ranges in items.items():
        merged=[]
        for x,y in sorted(ranges):
            if merged and x<=merged[-1][1]:merged[-1][1]=max(y,merged[-1][1])
            else:merged.append([x,y])
        s,e=np.array(merged).T
        result[c]=(s,e,np.r_[0,np.cumsum(e-s)])
    return result

def fractions(df,name):
    b=blocks(name)
    a=np.zeros(len(df))
    for c,ix in df.groupby('chrom').indices.items():
        if c not in b:continue
        s,e,total=b[c]
        def covered(p):
            j=np.searchsorted(e,p,side='right')
            return total[j]+np.maximum(0,p-s[np.minimum(j,len(s)-1)])*(j<len(s))
        l,h=df.lo.values[ix],df.hi.values[ix]
        a[ix]=(covered(h)-covered(l))/(h-l)
    assert a.min()>=0 and a.max()<=1+1e-8
    return a

def signal(df,path,scale=True):
    f=pybigtools.open(str(path))
    sizes=f.chroms()
    pref='chr1' in sizes
    assert sizes['chr1' if pref else '1']==248956422
    total=f.info()['summary']['sum']
    # Normalize integrated signal to one billion over all bases for comparison of depth.
    norm=1e9/total if scale else 1.
    answers=[]
    for row in df[['chrom','lo','hi']].itertuples(index=False):
        c=row.chrom if pref else row.chrom[3:]
        if c not in sizes:answers.append(np.nan);continue
        # Only sum explicitly covered widths, count uncovered bases in the denominator.
        x=f.values(c,int(row.lo),int(row.hi),exact=True,fillna=0)
        value=np.mean(x)*norm
        if len(answers) in (0,len(df)//2,len(df)-1):
            raw=sum((min(h,row.hi)-max(l,row.lo))*v for l,h,v in f.records(c,int(row.lo),int(row.hi)))
            assert np.isclose(raw/(row.hi-row.lo)*norm,value,rtol=1e-5,atol=1e-6)
        answers.append(value)
    f.close()
    return np.array(answers),total
