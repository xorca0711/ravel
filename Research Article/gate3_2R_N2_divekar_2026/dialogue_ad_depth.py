"""Post-result depth and shared-state sensitivity. No cell-level inference."""
from pathlib import Path
import sys
import pandas as pd
import numpy as np

ROOT=Path('analysis/research/runs')


def main(out):
    frame=pd.read_csv(ROOT/'dv26_adcells_v1/counts.tsv',sep='\t')
    main=pd.read_csv(ROOT/'dv26_adpairs_v1/paired.tsv',sep='\t')
    main=main.query("population=='Keratinocytes' and rule=='main'").set_index(['donor','gene'])
    rows=[]
    for d,f in frame[frame.keratinocyte].groupby('donor'):
        n=f.groupby(['state','site']).cells.sum().unstack().fillna(0)
        shared=n.index[(n.min(axis=1)>=20)&(n.index!='Unassigned')]
        full=f.groupby('site').sum(numeric_only=True)
        matched=f[f.state.isin(shared)].groupby('site').sum(numeric_only=True)
        for gene in ['WTAP','FLG','KRT1','S100A9','SERPINB3']:
            for rule,g in [('pooled',full),('common',matched)]:
                depth=g.umis/g.cells
                copies=g[gene]/g.cells
                pos=100*g['det_'+gene]/g.cells
                relative=np.log2(1+copies/depth*1e6)
                if rule=='pooled':
                    assert np.isclose(relative.LS-relative.NL,main.loc[(d,gene),'delta'])
                share=100*(1-matched[gene]/full[gene].replace(0,np.nan))
                new=dict(donor=d,gene=gene,rule=rule,NL_depth=depth.NL,LS_depth=depth.LS,
                         NL_umi=copies.NL,LS_umi=copies.LS,NL_positive=pos.NL,LS_positive=pos.LS,
                         depth_change=depth.LS-depth.NL,umi_change=copies.LS-copies.NL,
                         positive_change=pos.LS-pos.NL,logCPM_change=relative.LS-relative.NL,
                         excluded_LS=share.LS,excluded_NL=share.NL)
                rows.append(new)
    a=pd.DataFrame(rows)
    summary=[]
    for (gene,rule),s in a.groupby(['gene','rule']):
        for metric in ['depth','umi','positive','logCPM']:
            x=s[metric+'_change']
            summary.append([gene,rule,metric,len(x),int((x>0).sum()),int((x<0).sum()),
                            x.median(),int((x*s.logCPM_change<0).sum()),
                            s.excluded_LS.median(),s.excluded_NL.median()])
    a.to_csv(out/'depth.tsv',sep='\t',index=False,na_rep='NA',float_format='%.10g',lineterminator='\n')
    pd.DataFrame(summary,columns=('gene rule metric n higher lower median_change opposite_to_CPM '
                                 'median_excluded_LS median_excluded_NL').split()).to_csv(
        out/'sensitivity.tsv',sep='\t',index=False,na_rep='NA',float_format='%.10g',lineterminator='\n')


if __name__=='__main__':
    main(Path(sys.argv[1]))
