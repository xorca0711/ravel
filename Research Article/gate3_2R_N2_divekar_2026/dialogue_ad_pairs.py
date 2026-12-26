"""Donor-level differences in paired AD skin. Cell-state weights refer to captured RNA."""
from pathlib import Path
import sys
import pandas as pd
import numpy as np

ROOT=Path('analysis/research/runs/dv26_adcells_v1')
PANEL=['WTAP','FLG','KRT1','S100A9','SERPINB3']


def write(a,p):
    a.to_csv(p,sep='\t',index=False,na_rep='NA',lineterminator='\n',float_format='%.10g')


def summarize(a,groups):
    out=[]
    for key,f in a.groupby(groups):
        v=f.delta
        loo=[v.drop(i).median() for i in v.index] if len(v)>1 else [np.nan]
        out.append([*key,len(v),v.median(),v.min(),v.max(),int((v>0).sum()),
                    int((v==0).sum()),min(loo),max(loo)])
    return pd.DataFrame(out,columns=groups+'n median low high positive ties omit_low omit_high'.split())


def main(out):
    data=pd.read_csv(ROOT/'counts.tsv',sep='\t')
    lib=pd.read_csv(ROOT/'libraries.tsv',sep='\t')
    assert len(lib)==31 and lib.donor.nunique()==10
    sizes=data.groupby('gsm').cells.sum()
    assert (sizes==lib.set_index('gsm').eval('cells - empty').sort_index()).all()
    pairs=[]
    comp=[]
    weights=[]
    for d,g in data.groupby('donor'):
        full=g.groupby('site').cells.sum()
        assert set(full.index)=={'LS','NL'}
        common=set(g.loc[g.site=='LS','region'])&set(g.loc[g.site=='NL','region'])
        common={k for k in common if k not in ['unknown','nan','unassigned','none','na','other'] and '|' not in k}
        groups={'All':g, 'Keratinocytes':g[g.keratinocyte]}
        groups.update({k:g[g.group==k] for k in ['Epithelial','Immune','Stromal']})
        groups.update({k:g[g.type==k] for k in ['Cornified keratinocytes','Fibroblasts','T/NK']})
        groups['Other KC']=g[g.type=='Keratinocytes']
        for label,w in groups.items():
            n=w.groupby('site').cells.sum().reindex(['LS','NL'],fill_value=0)
            part=100*n/full
            comp.append([d,label,n.LS,n.NL,part.LS,part.NL,part.LS-part.NL])
            for rule,threshold in [('main',20),('min100',100),('pieces',20),('location',20)]:
                v=w.loc[w.region.isin(common)] if rule=='location' else w
                r=v.groupby('site').sum(numeric_only=True)
                if set(r.index)!={'LS','NL'} or r.cells.min()<threshold:
                    continue
                for gene in PANEL:
                    y=np.log2(1+1e6*r[gene]/r.umis)
                    if rule=='pieces':
                        a=v.groupby(['site','gsm']).sum(numeric_only=True)
                        y=np.log2(1+1e6*a[gene]/a.umis).groupby('site').mean()
                    pairs.append([d,label,rule,gene,y.LS,y.NL,y.LS-y.NL,
                                  r.loc['LS','det_'+gene],r.loc['NL','det_'+gene]])
        kc=groups['Keratinocytes']
        for cutoff in [20,100]:
            states=kc[kc.state!='Unassigned'].groupby(['state','site']).sum(numeric_only=True)
            tab=states.cells.unstack().fillna(0)
            use=tab[tab.min(axis=1)>=cutoff].index
            if not len(use):
                continue
            vals={k:states.xs(k,level='site').loc[use] for k in ['LS','NL']}
            mix=sum(r.umis/r.umis.sum() for r in vals.values())/2
            for gene in PANEL:
                for method in ('common','fixed'):
                    z={}
                    for k,r in vals.items():
                        wt=mix if method=='fixed' else r.umis/r.umis.sum()
                        z[k]=np.log2(1+1e6*(wt*r[gene]/r.umis).sum())
                    weights.append([d,gene,method,cutoff,len(use),z['LS'],z['NL'],z['LS']-z['NL'],
                                    *(vals[k].cells.sum()/kc[kc.site==k].cells.sum() for k in ['LS','NL'])])
    p=pd.DataFrame(pairs,columns='donor population rule gene LS NL delta detected_LS detected_NL'.split())
    c=pd.DataFrame(comp,columns='donor population cells_LS cells_NL share_LS share_NL delta'.split())
    w=pd.DataFrame(weights,columns='donor gene mix cutoff states LS NL delta coverage_LS coverage_NL'.split())
    write(p,out/'paired.tsv')
    write(c,out/'capture.tsv')
    write(w,out/'states.tsv')
    write(summarize(p,['rule','population','gene']),out/'transcripts.tsv')
    write(summarize(c,['population']),out/'composition.tsv')
    write(summarize(w,['mix','cutoff','gene']),out/'standardization.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
