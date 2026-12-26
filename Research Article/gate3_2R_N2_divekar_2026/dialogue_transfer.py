"""Do LTR5_Hs responses to loss of METTL3 rank normal developmental changes?"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from dialogue_concordance import RUN, LINES, ID, emit, windows, per_line


def rho(d, x, y, adj=()):
    # Partial rank correlation gives a descriptive sensitivity to starting conditions.
    z = d[[x, y]+list(adj)].dropna().rank().to_numpy()
    if len(z) < len(adj)+4 or np.any(np.ptp(z[:, :2], axis=0)==0):
        return np.nan
    design = np.c_[np.ones(len(z)), z[:, 2:]]
    res = z[:, :2]-design @ np.linalg.lstsq(design, z[:, :2], rcond=None)[0]
    if (res.std(0)<1e-7).any():
        return np.nan
    return np.corrcoef(res.T)[0, 1]


def main(out):
    x = pd.read_csv(RUN/'dv26_host_v1/element.tsv', sep='\t').rename(columns={'sign':'strand'})
    assert x.family.eq('LTR5_Hs').all() and not x.duplicated(ID).any() and len(x)==558
    for k in ['num1', 'num15']:
        delta = x[k+'_2']-x[k+'_0']
        x[k+'_top'] = delta.rank(method='first', ascending=False).le(np.ceil(len(x)*.1))
        x[k+'_linear'] = delta
        assert np.allclose(np.log2((x[k+'_2']+1)/(x[k+'_0']+1)), x[k+'_d2'], atol=1e-6)
    j = windows()
    markers = ['num1_d2', 'num15_d2', 'atac_change', 'drug_effect', 'ko_effect']
    base = ['num1_0', 'num15_0', 'ATAC0', 'control', 'drug']
    cols = ID+markers+base+['num1_top','num15_top','num1_linear','num15_linear','active','RNA_both_up','clean','map']
    t = j.merge(x[cols], on=ID, how='inner', suffixes=('', '_eps'), validate='one_to_one')
    assert np.allclose(t['map'], t.map_eps) and t.clean_eps.all()
    assert (t[markers+base].notna()).all().all()
    flow = [dict(step='author',n=len(x)),dict(step='clean_EPSC',n=x.clean.sum()),
            dict(step='clean_development',n=len(j)), dict(step='exact',n=len(t))]
    groups, summary, combined = [], [], []
    for line in LINES:
        for case, dep, sites in [('all',1,1), ('three_CpG',1,3), ('depth_two',2,1),
                                 ('unique_half',1,1), ('active',1,1), ('common_lines',1,1)]:
            d = per_line(t, line, dep, sites)
            if case=='unique_half':
                d = d[d['map']>=.5]
            if case=='active':
                d = d[d.active]
            if case=='common_lines':
                d = d[d[LINES[0]+'_n1'].gt(0)&d[LINES[1]+'_n1'].gt(0)]
            d = d.copy()
            d['length'] = d.hi-d.lo
            if case=='all':
                combined.append(d[cols+['line','window','m0','gain','a0','change','direction']])
            for var, start in zip(markers, base):
                for y in ('gain','change'):
                    adj = ['map','density','length','m0','a0',start]
                    r = rho(d, var, y)
                    loo = []
                    if case=='all':
                        loo = [rho(d[d.chrom!=c],var,y) for c in sorted(d.chrom.unique())]
                    summary.append(dict(line=line,subset=case,feature=var,outcome=y,n=len(d),
                        rho=r,adjusted=rho(d,var,y,adj),loo_min=min(loo,default=np.nan),
                        loo_max=max(loo,default=np.nan)))
            for key in ['num1_top','num15_top','RNA_both_up']:
                for flag, g in d.groupby(key):
                    groups.append(dict(line=line,subset=case,feature=key,selected=flag,n=len(g),
                        gain=g.gain.median(), change=g.change.median(), m0=g.m0.median(),
                        a0=g.a0.median(),gain_lower=int(((g.gain>0)&(g.change<0)).sum()),
                        gain_higher=int(((g.gain>0)&(g.direction=='higher')).sum())))
    emit(pd.DataFrame(flow), out/'flow.tsv')
    emit(pd.concat(combined), out/'links.tsv')
    emit(pd.DataFrame(summary), out/'ranks.tsv')
    emit(pd.DataFrame(groups), out/'groups.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
