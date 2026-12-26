"""Cross-check stored tables using direct keys, pairwise inequalities and rank projection."""
from pathlib import Path
from itertools import product
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

root = Path('analysis/research/runs')


def read(job, name):
    return pd.read_csv(root/('dv26_'+job+'_v1')/(name+'.tsv'),sep='\t')


def check():
    dev = read('joint','joint')
    old = read('joint','stages')
    cov = read('concordance','coverage')
    linked = read('transfer','links')
    epi = read('chromatin','context')
    a = read('chromatin','associations')
    r = read('transfer','ranks')
    hosts = read('host','element')
    keys = ['chrom','lo','hi','family']
    shared = []
    for line in ('HNES1','cR_H9_EOS'):
        d = dev[(dev.family=='LTR5_Hs') & (dev[line+'_n1']>0)].copy()
        gain = d[line+'_10_m1']>d[line+'_0_m1']
        up = np.logical_and.reduce([d[f'{line}_10_R{b}']>d[f'{line}_0_R{c}']
                                    for b,c in product([1,2],repeat=2)])
        down = np.logical_and.reduce([d[f'{line}_10_R{b}']<d[f'{line}_0_R{c}']
                                      for b,c in product([1,2],repeat=2)])
        t = cov.query('line==@line and subset=="all" and sites==1 and depth==1').iloc[0]
        original = old.query('line==@line and family=="LTR5_Hs" and depth==1 and minsites==1').iloc[0]
        assert t.nondecline==original.gain_other and t.gains==gain.sum()
        assert (t.higher,t.lower)==((up&gain).sum(),(down&gain).sum())
        shared.append(set(d.loc[up&gain,'window']))
        h = hosts.merge(d,on=keys,validate='one_to_one')
        assert (h.sign==h.strand).all()
        assert set(h.window)==set(linked[linked.line==line].window)
        for k in ['num1','num15']:
            predictor = np.log2((1+h[k+'_2'])/(1+h[k+'_0']))
            for target,y in [('gain',h[line+'_10_m1']-h[line+'_0_m1']),
                             ('change',np.log2((h[line+'_a10']+1)/(h[line+'_a0']+1)))]:
                v = r[(r.line==line)&(r.subset=='all')&(r.feature==k+'_d2')&(r.outcome==target)]
                assert abs(spearmanr(predictor,y).statistic-v.rho.item())<.001
        obs = epi[(epi.line==line)&(epi.gain>0)]
        for mark in ['H3K27ac','H3K9me3']:
            feat = mark+'_delta'
            x = obs[feat]
            y = obs.change
            row = a[(a.line==line)&(a.subset=='all')&(a.feature==feat)].iloc[0]
            assert abs(spearmanr(x,y).statistic-row.raw)<1e-6
            covariates = ['m0','gain','a0','density','map','length','gc',mark+'_0_signal']
            k = obs[[feat,'change']+covariates].rank().corr().to_numpy()
            precision = np.linalg.inv(k)
            partial = -precision[0,1]/np.sqrt(precision[0,0]*precision[1,1])
            assert abs(row.adjusted-partial)<1e-6
    same = read('chromatin','shared_higher')
    assert set(same.lo)==set(dev[dev.window.isin(shared[0]&shared[1])].lo)
    assert len(same)==2*len(shared[0]&shared[1])
    sources = read('chromatin','source_checks')
    assert len(sources)==56 and not sources.file.duplicated().any()
    print('ATAC track pairs, original denominators, locus keys, raw ranks and partial ranks passed.')


if __name__=='__main__':
    check()
