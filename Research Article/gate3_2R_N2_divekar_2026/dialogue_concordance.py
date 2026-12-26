"""Assess how well the direction of ATAC change survives track and depth checks."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd

RUN = Path('analysis/research/runs')
LINES = ('HNES1', 'cR_H9_EOS')
ID = ['chrom', 'lo', 'hi', 'family', 'strand']


def emit(t, path):
    t.to_csv(path, sep='\t', na_rep='NA', index=False, float_format='%.10g', lineterminator='\n')


def windows():
    j = pd.read_csv(RUN/'dv26_joint_v1/joint.tsv', sep='\t')
    j = j[j.family.eq('LTR5_Hs')].copy()
    assert j.clean.all() and not j.duplicated(ID).any()
    return j


def per_line(j, line, depth=1, sites=1):
    p = line+'_'
    df = j[j[p+'n'+str(depth)] >= sites].copy()
    df['line'] = line
    df['m0'] = 100*df[p+'0_m'+str(depth)]
    df['gain'] = 100*df[p+'10_m'+str(depth)]-df.m0
    df['a0'] = np.log2(1+df[p+'a0'])
    df['change'] = np.log2(1+df[p+'a10'])-df.a0
    assert df[['a0', 'change', 'gain']].notna().all().all()
    d0 = df[[p+'0_R1', p+'0_R2']].to_numpy()
    d10 = df[[p+'10_R1', p+'10_R2']].to_numpy()
    df['direction'] = np.select(
        [d10.min(1)>d0.max(1), d10.max(1)<d0.min(1), (d0.max(1)==0)&(d10.max(1)==0)],
        ['higher', 'lower', 'no_signal'], default='overlap')
    df['baseline'] = d0.min(1)>0
    return df


def main(out):
    j = windows()
    sensitivity, intervals = [], []
    for line in LINES:
        for dep, sites in [(1, 1), (1, 3), (2, 1), (2, 3)]:
            d = per_line(j, line, dep, sites)
            if (dep, sites) == (1, 1):
                intervals.append(d[ID+['line', 'window', 'map', 'density', 'baseline',
                                       'm0', 'gain', 'a0', 'change', 'direction']])
            for filt in ('all', 'start_detected', 'unique_half'):
                b = d if filt=='all' else d[d.baseline if filt=='start_detected' else d['map']>=.5]
                h = b[b.gain>0]
                high = h.direction.eq('higher')
                low = h.direction.eq('lower')
                assert (h.loc[high,'change']>0).all() and (h.loc[low,'change']<0).all()
                sensitivity.append(dict(line=line, depth=dep, sites=sites, subset=filt,
                    eligible=len(b), gains=len(h), nondecline=int(h.change.ge(0).sum()),
                    higher=int(high.sum()), lower=int(low.sum()), both=int((high & h.baseline).sum()),
                    overlap=int(h.direction.eq('overlap').sum()), flat=int(h.direction.eq('no_signal').sum()),
                    middle_gain_high=h.loc[high,'gain'].median(), middle_gain_low=h.loc[low,'gain'].median()))
    obs = pd.concat(intervals, ignore_index=True)
    a, b = [obs.loc[obs.line.eq(x)&obs.gain.gt(0)] for x in LINES]
    cross = a.merge(b, on=ID, suffixes=('_HN','_H9'), validate='one_to_one')
    table = cross.groupby(['direction_HN','direction_H9']).size().rename('n').reset_index()
    emit(obs, out/'directions.tsv')
    emit(pd.DataFrame(sensitivity), out/'coverage.tsv')
    emit(cross, out/'shared.tsv')
    emit(table, out/'agreement.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
