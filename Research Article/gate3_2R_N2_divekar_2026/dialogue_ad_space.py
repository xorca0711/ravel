"""Regional co-expression summaries. A section supplies one estimate per donor-site."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from dialogue_ad_sources import PANEL, SETS, sections, emit


def residual_rho(y, x, adjust):
    a=pd.DataFrame([y,x,*adjust]).T.rank().to_numpy(float)
    a=(a-a.mean(0))/len(a)
    b=a[:,:2]
    if adjust:
        z=a[:,2:]
        b=b-z@np.linalg.lstsq(z,b,rcond=None)[0]
    if min(b.std(0))<1e-9:
        return np.nan
    return np.corrcoef(b.T)[0,1]


def score(depth,vals,nbr,cutoff,quantile,ring):
    valid=depth>=cutoff
    adjacent=[{j for j in group if valid[j]} for group in nbr]
    if ring==2:
        adjacent=[set().union(*(adjacent[j] for j in group))-group-{i}
                  for i,group in enumerate(adjacent)]
    degree=np.array(list(map(len,adjacent)))
    include=valid&(degree>=2)
    own={k:vals[genes].sum(axis=1).to_numpy()/depth*1e6 for k,genes in SETS.items()}
    if not include.any():
        return
    good=include&(own['epi']>0)&(own['epi']>=np.quantile(own['epi'][include],quantile))
    indices=np.flatnonzero(good)
    if len(indices)<15:
        return
    for axis in ('immune','stroma'):
        neigh=[np.mean(own[axis][sorted(adjacent[i])]) for i in indices]
        cov=[depth[good],degree[good],*(a[good] for a in own.values())]
        for gene in PANEL:
            v=vals[gene].to_numpy()[good]
            y=v/depth[good]*1e6
            yield [axis,gene,int(include.sum()),len(indices),int((v>0).sum()),
                   np.log2(1+v.sum()/depth[good].sum()*1e6),
                   residual_rho(y,neigh,[]),residual_rho(y,neigh,cov)]


def main(out):
    rows=[]
    for gsm,title,depth,vals,nbr,_ in sections():
        _,d,site=title.split('_')
        if d=='4':
            continue
        for rule,cut,frac,ring in [('main',500,2/3,1),('half',500,.5,1),
                                   ('depth',1000,2/3,1),('outer',500,2/3,2)]:
            rows.extend([[d,site,rule]+x for x in score(depth,vals,nbr,cut,frac,ring)])
    s=pd.DataFrame(rows,columns='donor site rule neighbor gene eligible selected detected logCPM raw adjusted'.split())
    assert not s.duplicated(['donor','site','rule','neighbor','gene']).any()
    emit(s,out/'sections.tsv')
    # Complete pairs separately for each endpoint, since low detection may preclude a rank.
    fields=['donor','rule','neighbor','gene']
    paired=s[s.site=='LS'].merge(s[s.site=='NL'],on=fields,suffixes=('_LS','_NL'),validate='one_to_one')
    summary=[]
    for (rule,nb,gene),a in paired.groupby(fields[1:]):
        for key in ['adjusted','raw','logCPM']:
            b=a[[key+'_LS',key+'_NL']].dropna()
            u,v=b.iloc[:,0],b.iloc[:,1]
            diff=u-v
            loo=[diff.drop(i).median() for i in diff.index] if len(diff)>1 else [np.nan]
            summary.append([rule,nb,gene,key,len(b),u.median(),v.median(),diff.median(),
                            (u>0).sum(),(v>0).sum(),(diff>0).sum(),min(loo),max(loo)])
    emit(pd.DataFrame(summary,columns=('rule neighbor gene metric pairs LS NL delta positive_LS positive_NL '
                                      'positive_delta omit_low omit_high').split()),out/'spatial.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
