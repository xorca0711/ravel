"""Phase 6B-D. Histone tracks and sequence context of LTR accessibility."""
import io
import sys
import tarfile
from pathlib import Path

import numpy as np
import pandas as pd

from dialogue_tracks import D, signal
from dialogue_pbat import Reference
from dialogue_concordance import ID, LINES, RUN, emit
from dialogue_transfer import rho

MARKS = ('H3K27ac', 'H3K9me3', 'H3K4me1', 'H3K4me3', 'H3K27me3')
TRACKS = MARKS[:2]


def motif(x):
    with (D/'MA0814.3.pfm').open() as f:
        assert f.readline().strip()=='>MA0814.3 TFAP2C'
        a = np.loadtxt(f)
    assert a.shape==(4,9)
    mat = np.log2(4*(a+.5)/(a.sum(0)+2)).T
    code = np.full(256,4)
    code[list(b'ACGT')] = range(4)
    ref = Reference()
    top = np.full(len(x), np.nan)
    gc = top.copy()
    for chrom, ids in x.groupby('chrom').indices.items():
        ref.chromosome(chrom)
        for i in ids:
            z = x.iloc[i]
            bases = code[np.frombuffer(ref.get(z.lo,z.hi),dtype=np.uint8)]
            if len(bases)<len(mat) or bases.max()>3:
                continue
            gc[i] = np.isin(bases,[1,2]).mean()
            scores = []
            for strand in [bases, 3-bases[::-1]]:
                w = np.lib.stride_tricks.sliding_window_view(strand,len(mat))
                scores.append(mat[np.arange(len(mat)),w].sum(1).max())
            top[i] = max(scores)
    ref.f.close()
    return top, gc


def peaks(x, data):
    # MACS2 xls text has closed 1-based intervals, confirmed by the length field.
    df = pd.read_csv(data,sep='\t',comment='#',usecols=['chr','start','end','length'],
                     dtype={'chr':str})
    assert (df.end-df.start+1==df.length).all()
    df['chr'] = 'chr'+df.chr.str.replace('^chr','',regex=True)
    assert 'chr1' in df.chr.values
    hit = np.zeros(len(x),dtype=int)
    for k,ix in x.groupby('chrom').indices.items():
        d = df[df.chr==k]
        start = np.sort(d.start.values-1)
        end = np.sort(d.end.values)
        hit[ix] = (np.searchsorted(start,x.hi.values[ix])-
                   np.searchsorted(end,x.lo.values[ix],side='right'))>0
    return hit, len(df)


def get_chromatin(obs):
    x = obs.drop_duplicates(ID)[ID+['window']].reset_index(drop=True)
    x['tfap2c'], x['gc'] = motif(x)
    assert x.window.is_unique
    audit = []
    lookup = {f'{line}_d{day}_R{rep}_peaks_{mark}.txt': (line,day,rep,mark)
              for line in LINES for day in (0,10) for rep in (1,2) for mark in MARKS}
    profiles = {k:x.copy() for k in LINES}
    with tarfile.open(D/'GSE218510_peaks.tar.gz','r|gz') as t:
        for m in t:
            if m.name not in lookup:
                continue
            line,day,rep,mark = lookup.pop(m.name)
            values, size = peaks(x,io.BytesIO(t.extractfile(m).read()))
            key = f'{mark}_{day}_{rep}'
            profiles[line]['peak_'+key] = values
            audit.append([m.name,'called_peaks',size,int(values.sum())])
            if mark in TRACKS:
                path = D/'hmod'/f'{line}_d{day}_R{rep}.mLb.clN_{mark}.bigWig'
                y, total = signal(x,path)
                assert np.isfinite(y).all() and y.min()>=0 and total>0
                profiles[line][key] = y
                audit.append([path.name,'track_integral',total,int((y>0).sum())])
    assert not lookup
    tables = []
    for line, z in profiles.items():
        z['line'] = line
        for mark in MARKS:
            for day in (0,10):
                stub = f'{mark}_{day}_'
                z[stub+'peak'] = z['peak_'+stub+'1']+z['peak_'+stub+'2']
                if mark in TRACKS:
                    z[stub+'signal'] = np.log2(1+(z[stub+'1']+z[stub+'2'])/2)
            if mark in TRACKS:
                z[mark+'_delta'] = z[mark+'_10_signal']-z[mark+'_0_signal']
        tables.append(z)
    data = obs.merge(pd.concat(tables),on=ID+['line','window'],validate='one_to_one')
    assert len(data)==len(obs)
    return data, pd.DataFrame(audit, columns=['file','quantity','value','positive_windows'])


def main(out):
    obs = pd.read_csv(RUN/'dv26_concordance_v1/directions.tsv',sep='\t')
    data, audit = get_chromatin(obs)
    data['length'] = data.hi-data.lo
    j = pd.read_csv(RUN/'dv26_joint_v1/joint.tsv',sep='\t').set_index('window')
    data['sites'] = [j.loc[w,l+'_n1'] for w,l in zip(data.window,data.line)]
    data['deeper'] = [j.loc[w,l+'_n2'] for w,l in zip(data.window,data.line)]
    positive = data[data.gain>0].copy()
    positive['joint'] = positive.groupby('window').direction.transform(
        lambda s: s.iloc[0] if len(s)==2 and s.nunique()==1 else 'other')
    descriptives, associations, calls = [], [], []
    features = ['tfap2c']+[m+'_'+suffix for m in TRACKS for suffix in ('0_signal','10_signal','delta')]
    for line, f in positive.groupby('line',sort=False):
        for case,g in [('all',f), ('three_sites',f[f.sites>=3]), ('deeper_available',f[f.deeper>=1]),
                       ('half_map',f[f['map']>=.5]), ('shared_direction',f[f.joint.isin(['higher','lower'])])]:
            for group,h in g.groupby('direction'):
                record = dict(line=line,subset=case,direction=group,n=len(h),
                              start=h.a0.median(),gain=h.gain.median(),change=h.change.median())
                for v in features:
                    record[v] = h[v].median()
                descriptives.append(record)
                for mark in MARKS:
                    early = h[mark+'_0_peak']
                    late = h[mark+'_10_peak']
                    calls.append(dict(**{k:record[k] for k in ('line','subset','direction','n')},
                        mark=mark,early_two=(early==2).sum(), late_two=(late==2).sum(),
                        early_any=(early>=1).sum(),late_any=(late>=1).sum(),
                        both_stages=((early==2)&(late==2)).sum()))
            for v in features:
                adjust = ['m0','gain','a0','density','map','length','gc']
                if v.endswith('_delta'):
                    adjust.append(v.split('_')[0]+'_0_signal')
                records = g.dropna(subset=[v]+adjust)
                r = rho(records,v,'change')
                p = rho(records,v,'change',adjust)
                loo = []
                if case=='all':
                    loo = [rho(records[records.chrom!=c],v,'change',adjust)
                           for c in sorted(records.chrom.unique())]
                associations.append(dict(line=line,subset=case,feature=v,n=len(records),
                    raw=r,adjusted=p,loo_min=min(loo,default=np.nan),loo_max=max(loo,default=np.nan)))
    emit(audit,out/'source_checks.tsv')
    emit(data,out/'context.tsv')
    emit(pd.DataFrame(descriptives),out/'directions.tsv')
    emit(pd.DataFrame(calls),out/'peaks.tsv')
    emit(pd.DataFrame(associations),out/'associations.tsv')
    shared = positive[positive.joint.eq('higher')]
    emit(shared[ID+['line','gain','change','sites','deeper','map']+features],out/'shared_higher.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
