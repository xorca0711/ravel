"""Utilities for exploratory, source-separated Pe25-P01 follow-ups."""
from dialogue_common import *
import gzip
import re
from scipy.stats import spearmanr

EXT=RAW/'extensions'
META=RAW/'review20261226'
CAVITY='Timd4 Marco Olr1 Socs3 Dusp1 Ptpn6 Tlr9 Gata6 Rara Rarb Rarg Rxra Icam2'.split()
AM='Car4 Perp Cpne5 Fcgr2b Klf2 Pparg Epcam Cebpb Klf4'.split()


def geo(n):
    fields=(META/f'GSE{n}.txt').read_text(encoding='utf8').split('^SAMPLE = ')[1:]
    return {x.splitlines()[0]:re.search('Sample_title = (.*)',x)[1] for x in fields}


def symbols():
    """Require a unique symbol and a unique release 90 gene ID."""
    data=[]
    with gzip.open(RAW/'GRCm38.gtf.gz','rt') as h:
        for s in h:
            if '\tgene\t' not in s:continue
            f=s.split('\t')
            a=dict(re.findall(r'(\w+) "([^"]+)"',f[8]))
            if 'gene_name' in a:
                data.append([a['gene_id'],a['gene_name'],'chr'+f[0],
                             int(f[3])-1 if f[6]=='+' else int(f[4])-1])
    a=pd.DataFrame(data,columns=['id','gene','chrom','tss'])
    return a[~a.id.duplicated(False)&~a.gene.duplicated(False)].set_index('gene')


def indexed(x):
    tab=symbols().reset_index().set_index('id').gene
    a=x.copy()
    a.index=a.index.to_series().str.split('.').str[0].map(tab)
    a.index.name='gene'
    return unique_symbols(a)


def cpm(x):
    assert x.notna().all().all() and x.ge(0).all().all() and (x.sum()>0).all()
    return x.div(x.sum())*1e6


def delta(x,t,c):
    return x[t].mean(axis=1)-x[c].mean(axis=1)


def corr(x,y):
    a=pd.concat([x,y],axis=1,join="inner").dropna()
    return spearmanr(a.iloc[:,0],a.iloc[:,1]).statistic if len(a)>2 else np.nan


def verify(rows):
    """Save numerical readback checks. No independent biological replication."""
    df=pd.DataFrame(rows,columns=['check','n','max_error'])
    assert df.n.gt(0).all() and (df.max_error < 1e-7).all(),df
    save(df,'checks')
