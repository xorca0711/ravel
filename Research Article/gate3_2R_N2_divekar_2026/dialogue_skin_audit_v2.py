"""Phase 8. Recover design keys and assay availability without estimating expression."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import gzip
import io
import json
import re
import shutil
import sys
import tarfile
import tempfile

import h5py
import numpy as np
import pandas as pd
from dialogue_concordance import emit

D = Path('raw_data/dv26')
TARGET = set('WTAP FLG KRT1 S100A9 SERPINB3'.split())


def soft(g):
    with gzip.open(D/(str(g)+'.soft.gz'),'rt',encoding='utf8') as f:
        rows = f.read().split('^SAMPLE = ')[1:]
    for row in rows:
        lines = row.splitlines()
        fields = [x.partition(' = ')[2] for x in lines if x.startswith('!Sample_characteristics_ch1 =')]
        yield (lines[0],next(x.partition(' = ')[2] for x in lines if x.startswith('!Sample_title =')),
               dict(x.split(': ',1) for x in fields if ': ' in x),
               [x.split('/')[-1] for x in lines if x.startswith('!Sample_supplementary_file')])


def cat(f, field):
    v = f['obs/'+field][:]
    if field in f['obs/__categories']:
        labels = f['obs/__categories/'+field].asstr()[:]
        return set(labels[i] for i in set(v) if i>=0)
    return set(f['obs/'+field].asstr()[:])


def identifiers(var):
    if '__categories' in var and 'gene_name' in var['__categories']:
        names = var['__categories/gene_name'].asstr()[:]
        return {names[i] for i in var['gene_name'][:] if i>=0}
    return set(var['_index'].asstr()[:])


def missing(names):
    return ','.join(sorted(TARGET-set(names))) or 'none'


def main(out):
    sources = []
    files = []
    index = json.loads((D/'admeta.json').read_bytes())['result']
    ids = json.loads((D/'adsearch.json').read_bytes())['esearchresult']['idlist']
    assert set(ids)==set(index['uids'])
    for i in ids:
        x = index[i]
        sources.append([x['accession'], x['title'].replace('\n',' ').replace('\t',' ')])
    emit(pd.DataFrame(sources,columns=['accession','title']),out/'screened_titles.tsv')
    series = []
    for path in sorted(D.glob('*.soft.gz')):
        if path.stem.split('.')[0]=='218510':
            continue
        g = path.name.split('.')[0]
        if not g.isdigit():
            continue
        s = list(soft(g))
        series.append(['GSE'+g,len(s),sum(any('NONE' not in v for v in r[3]) for r in s)])
    emit(pd.DataFrame(series,columns=['series','gsm','with_sample_files']),out/'series.tsv')

    # Counts of available donors. Repeated pieces or libraries do not add donors.
    ledger = []
    ad = defaultdict(list)
    panel = []
    for gsm, title, fields, paths in soft(204762):
        key = re.search(r"Patient (\d+), atopic dermatitis, (non-lesional|lesional), sample (\d+), 3' scRNA-seq",title)
        if not key:
            continue
        patient, site, piece = key.groups()
        assert len(paths)==1 and paths[0].endswith('.h5ad.gz')
        ad[patient].append(site)
        p = D/paths[0]
        check = 'metadata'
        if patient in ('3','11'):
            with tempfile.TemporaryFile(dir=out) as tmp:
                with gzip.open(p,'rb') as g:
                    shutil.copyfileobj(g,tmp,2**20)
                tmp.seek(0)
                with h5py.File(tmp,'r') as f:
                    layer = f['layers/counts']
                    n, m = layer.attrs['shape']
                    assert n==len(f['obs/_index']) and m==len(f['var/_index'])
                    genes = identifiers(f['var'])
                    assert layer['indptr'][-1]==len(layer['data'])==len(layer['indices'])
                    integral = True
                    for start in range(0,len(layer['data']),1000000):
                        a = layer['data'][start:start+1000000]
                        integral &= bool(np.all((a>=0)&np.isfinite(a)&(a==a.round())))
                    comp = cat(f,'Compartment')
                    check = 'counts' if integral else 'noninteger_layer'
                    files.append([gsm,n,m,missing(genes),check,','.join(sorted(comp))])
        panel.append([gsm,patient,site,piece,check])
    emit(pd.DataFrame(panel,columns=['gsm','patient_index','site','sample','checked']),out/'cell_keys.tsv')
    ledger.append(['GSE204762','skin single cell',len(panel),len(ad),
                   sum(len(set(v))==2 for v in ad.values()),'lesional and nonlesional by patient'])

    spatial = defaultdict(set)
    byfile = {}
    absent = []
    for gsm,title,fields,paths in soft(197023):
        if len(paths)==1 and paths[0].endswith(' = NONE'):
            absent.append([gsm,title,'GEO sample lists no supplementary file'])
        else:
            assert len(paths)==1 and paths[0].endswith('.tar.gz')
            byfile[paths[0]] = (gsm,title)
    assert len(byfile)+len(absent)==20
    emit(pd.DataFrame(absent,columns=['id','title','reason']),out/'missing.tsv')
    seen = set()
    with tarfile.open(D/'GSE197023_RAW.tar','r|') as archive:
        for m in archive:
            assert m.name in byfile and m.name not in seen
            seen.add(m.name)
            gsm, title = byfile[m.name]
            z = re.fullmatch(r'AD_(\d+)_(LS|NL)',title)
            if z:
                spatial[z[1]].add(z[2])
            meta = {}
            with tarfile.open(fileobj=archive.extractfile(m),mode='r|gz') as sub:
                for child in sub:
                    name = Path(child.name).name
                    if name in ('barcodes.tsv.gz','features.tsv.gz','matrix.mtx.gz','tissue_positions_list.csv'):
                        meta[name] = sub.extractfile(child).read()
            annot = gzip.decompress(meta['features.tsv.gz']).decode().splitlines()
            bars = gzip.decompress(meta['barcodes.tsv.gz']).decode().splitlines()
            header = gzip.decompress(meta['matrix.mtx.gz']).decode().splitlines()
            shape = next(x for x in header if not x.startswith('%')).split()
            assert list(map(int,shape[:2]))==[len(annot),len(bars)]
            coords = {x.split(',')[0] for x in meta['tissue_positions_list.csv'].decode().splitlines()}
            overlap = len(set(bars)&coords)
            files.append([gsm,len(bars),len(annot),missing(x.split('\t')[1] for x in annot),
                          'spatial',str(overlap)+' mapped positions'])
    assert seen==set(byfile)
    ledger.append(['GSE197023','spatial',sum(map(len,spatial.values())),len(spatial),
                   sum(len(v)==2 for v in spatial.values()),'lesional and nonlesional by patient'])

    visits = defaultdict(lambda:defaultdict(set))
    keys = {}
    for gsm,title,fields,paths in soft(193309):
        assert title not in keys
        keys[title] = gsm
        if fields['subject_id'].startswith('AD'):
            visits[fields['subject_id']][fields['visit_id']].add(fields['skin type'])
    with gzip.open(D/'GSE193309_count_matrix.csv.gz','rt') as f:
        rows = csv.reader(f)
        names = next(rows)[1:]
        assert len(names)==len(keys) and set(names)==set(keys)
        genes = {row[0] for row in rows}
    files.append(['GSE193309',len(names),len(genes),missing(genes),'bulk','all GSM titles reconciled'])
    visit_rows = []
    for visit in ('01','02','03','04','05'):
        at = [v[visit] for v in visits.values() if visit in v]
        visit_rows.append([visit,len(at),sum('LS' in row and 'NL' in row for row in at)])
    emit(pd.DataFrame(visit_rows,columns=['visit','ad_subjects','both_sites']),out/'visits.tsv')
    ledger.append(['GSE193309','whole skin',sum('_AD_' in z for z in names),len(visits),
                   sum(len(v)>=2 for v in visits.values()),'at least two visits'])
    ledger.append(['GSE193309','whole skin',sum('_AD_' in z for z in names),len(visits),
                   sum(sum(s.issuperset({'LS','NL'}) for s in v.values())>=2 for v in visits.values()),
                   'both sites at least twice'])

    people = defaultdict(set)
    groups = []
    for i in range(5):
        name = f'GSE184509_Gex{i}_clean_taged.h5ad.gz'
        with gzip.open(D/name,'rb') as raw, h5py.File(io.BytesIO(raw.read()),'r') as f:
            n,m = f['X'].attrs['shape']
            labels = cat(f,'sample')
            for label in sorted(labels):
                p,arm,*_ = label.split('_')
                people[p].add(arm)
                groups.append((i,p,arm))
            files.append(['Gex'+str(i),n,m,missing(identifiers(f['var'])),'challenge',
                          str(len(labels))+' sample tags'])
    ledger.append(['GSE184509','whole-skin GEX',len(groups),len(people),
                   sum(s.issuperset({'C','H'}) for s in people.values()),'control and challenge tags'])
    other = Counter(fields.get('disease','unknown') for _,_,fields,_ in soft(328048))
    for group, n in sorted(other.items()):
        ledger.append(['GSE328048',group,n,None,None,'GSM only, unverified individual key'])
    emit(pd.DataFrame(files,columns=['id','observations','features','missing_targets','kind','detail']),out/'assays.tsv')
    emit(pd.DataFrame(ledger,columns=['series','material','records','ad_people','paired','rule']),out/'availability.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
