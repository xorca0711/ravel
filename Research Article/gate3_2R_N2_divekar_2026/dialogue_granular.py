"""Compare two granular labels in the same people using common cell-depth weights."""
import gzip
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryFile

import h5py
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from dialogue_ad_cells import field
from dialogue_concordance import emit

OLD = Path('analysis/research/runs/dv26_adcells_v1')
RAW = Path('raw_data/dv26')
STATES = ['KC 4', 'KC 5']
GENES = ['WTAP', 'KRT1', 'FLG', 'KRT2', 'DSC1', 'CNFN', 'KLK7']


def extract(out, label, donor, site, gsm, expected):
    with TemporaryFile(dir=out) as tmp:
        with gzip.open(label, 'rb') as stream:
            shutil.copyfileobj(stream, tmp, 2**20)
        tmp.seek(0)
        with h5py.File(tmp, 'r') as f:
            ch = label.name.split('_', 1)[1].split('.')[0]
            assert set(field(f, 'channel')) == {ch}
            assert set(field(f, 'lesional')) == {'Yes' if site == 'LS' else 'No'}
            states = field(f, 'Cell type granular v2')
            mask = np.isin(states, STATES)
            names = f['var/_index'].asstr()[:].tolist()
            assert all(names.count(g) == 1 for g in GENES)
            raw = f['layers/counts']
            assert raw.attrs['encoding-type'] == 'csr_matrix'
            x = csr_matrix((raw['data'][:], raw['indices'][:], raw['indptr'][:]),
                           shape=tuple(raw.attrs['shape']))[mask]
            counts = x[:, [names.index(g) for g in GENES]].toarray()
            frame = pd.DataFrame(counts, columns=GENES)
            frame['depth'] = np.asarray(x.sum(1)).ravel().astype('int64')
            frame['state'] = states[mask]
            for s in STATES:
                v = frame[frame.state == s]
                ref = expected[(expected.gsm == gsm) & (expected.state == s)]
                assert len(v) == ref.cells.sum() and v.depth.sum() == ref.umis.sum()
                for gene in GENES[:3]:
                    assert v[gene].sum() == ref[gene].sum()
            assert (frame.depth > 0).all()
            return frame.assign(site=site, donor=donor)


def values(g, w, gene):
    y = g[gene].to_numpy()
    n = sum(w)
    avg = np.average(y, weights=w)
    depth = np.average(g.depth, weights=w)
    return [n, depth, np.log2(1 + avg / depth * 1e6), avg, 100*np.average(y > 0, weights=w)]


def main(out):
    old = pd.read_csv(OLD/'counts.tsv', sep='\t')
    kc = old[old.keratinocyte]
    sub = kc[kc.state.isin(STATES)]
    n = sub.groupby(['donor', 'site', 'state']).cells.sum().unstack(['site', 'state']).fillna(0)
    n.columns = [i+'_'+j.replace(' ', '') for i, j in n.columns]
    elig = n[n.min(axis=1) >= 20].index
    n['eligible'] = n.index.isin(elig)
    libs = kc[kc.donor.isin(elig)][['donor','site','gsm']].drop_duplicates()
    assert libs.gsm.is_unique
    frames = []
    for d, site, gsm in libs.itertuples(index=False):
        label, = RAW.glob(gsm + '_*.h5ad.gz')
        frames.append(extract(out, label, d, site, gsm, sub))
        print('Validated', gsm, flush=True)
    combined = pd.concat(frames, ignore_index=True)
    rows = []
    for d, group in combined.groupby('donor'):
        for site, v in kc[kc.donor == d].groupby('site'):
            for gene in GENES[:3]:
                c, u, y = v.cells.sum(), v.umis.sum(), v[gene].sum()
                rows.append([d, 'reference', 'All', site, gene, c, u/c,
                             np.log2(1 + y/u*1e6), y/c, 100*v['det_'+gene].sum()/c])
        for rule, bins in [('full', 0), ('half', 2), ('whole', 1)]:
            view = group.copy()
            if bins:
                view['bin'] = np.floor(bins*np.log2(view.depth)).astype(int)
                counts = view.groupby(['state','site','bin']).size().unstack(['state','site'], fill_value=0)
                assert counts.shape[1] == 4
                common = counts.min(axis=1)
                n.loc[d, 'matched_'+rule] = common.sum()
                if common.sum() < 20:
                    continue
                view['weight'] = view.bin.map(common)/view.groupby(['state','site','bin']).depth.transform('size')
            else:
                view['weight'] = 1.0
            for (s, site), v in view.groupby(['state','site']):
                if bins:
                    assert np.allclose(v.groupby('bin').weight.sum().reindex(common.index,fill_value=0), common)
                for gene in GENES:
                    rows.append([d,rule,s,site,gene,*values(v,v.weight, gene)])
    metrics = ['logCPM','umi_cell','detected_pp','depth']
    table = pd.DataFrame(rows,columns=['donor','rule','state','site','gene','cells','depth',*metrics[:3]])
    keys = ['donor','rule','gene','state']
    paired = table.set_index(keys+['site'])[metrics].unstack('site')
    gap = paired.xs('LS',level=1,axis=1)-paired.xs('NL',level=1,axis=1)
    assert gap.notna().all().all()
    diff = gap.xs('KC 5',level='state') - gap.xs('KC 4',level='state')
    both = pd.concat([gap.reset_index(),diff.reset_index().assign(state='KC5 minus KC4')],ignore_index=True)
    summary = []
    for (rule, gene, state), g in both.groupby(['rule','gene','state']):
        for m in metrics:
            x = g[m]
            omit = [x.drop(i).median() for i in x.index] if len(x)>1 else [np.nan]
            summary.append([rule,gene,state,m,len(x),x.median(),(x>0).sum(),(x<0).sum(),min(omit),max(omit)])
    emit(n.reset_index(),out/'eligibility.tsv')
    emit(table,out/'sites.tsv')
    emit(both,out/'paired.tsv')
    emit(pd.DataFrame(summary,columns='rule gene state metric donors median higher lower omit_min omit_max'.split()),
         out/'summary.tsv')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
