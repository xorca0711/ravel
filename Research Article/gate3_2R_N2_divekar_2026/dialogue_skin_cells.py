"""Conservative source description for GSE158432. No cross-sectional treatment test."""
from pathlib import Path
import sys,gzip,tarfile,re
import numpy as np
import pandas as pd
from scipy.io import mmread

d=Path('raw_data/dv26')
out=Path(sys.argv[1])
targets=['FLG','KRT1','WTAP','S100A9','SERPINB3']
marks={'epidermal':['KRT5','KRT14','KRT10','KRT15','DSG1','IVL','KRTDAP','LOR'],
       'immune':['PTPRC','CD3D','CD3E','CD79A','LST1','TYROBP','NKG7','FCER1G'],
       'stromal':['COL1A1','COL1A2','DCN','LUM','COL3A1','PDGFRA','COL6A1','COL6A2']}
samples={}
for rec in (d/'158432.soft').read_text(encoding='utf8').split('^SAMPLE = ')[1:]:
    treatment=re.search('ch1 = treatment: (.+)',rec)[1]
    samples[rec.splitlines()[0]]=treatment
assert len(samples)==10
rows=[];quality=[]
with tarfile.open(d/'GSE158432_RAW.tar') as a:
    for gsm,trt in samples.items():
        def part(s):
            filename,=[i for i in a.getnames() if i.startswith(gsm+'_') and i.endswith(s+'.gz')]
            return gzip.open(a.extractfile(filename),'rb')
        with part('features.tsv') as f:
            genes=[l.decode().split('\t')[1] for l in f]
        with part('barcodes.tsv') as f:
            ids=[l.strip() for l in f]
        with part('matrix.mtx') as f:
            x=mmread(f).tocsr()
        assert x.shape==(len(genes),len(ids)) and len(set(ids))==len(ids)
        assert all(genes.count(g)==1 for g in targets+sum(marks.values(),[]))
        ix=lambda gs:[genes.index(g) for g in gs]
        depth=np.asarray(x.sum(axis=0)).ravel()
        detected=np.diff(x.tocsc().indptr)
        mt=np.asarray(x[[i for i,g in enumerate(genes) if g.startswith('MT-')]].sum(axis=0)).ravel()/np.maximum(depth,1)
        qc=(detected>=200)&(mt<=.2)
        quality.append([gsm,trt,len(ids),int(qc.sum()),int((detected<200).sum()),int((mt>.2).sum())])
        score=np.stack([np.asarray((x[ix(v)]>0).sum(axis=0)).ravel() for v in marks.values()])
        for threshold in (2,3):
            calls=score>=threshold
            single=calls.sum(axis=0)==1
            groups={k:single&calls[j] for j,k in enumerate(marks)}
            groups['unassigned']=~single
            for gene in targets:
                ct=x[genes.index(gene)].toarray().ravel()
                for key,sel in groups.items():
                    ind=qc&sel
                    total=depth[ind].sum()
                    rows.append([gsm,trt,threshold,key,gene,int(ind.sum()),int((ct[ind]>0).sum()),int(total),int(ct[ind].sum()),
                                 1e6*ct[ind].sum()/total if total else np.nan,ct[ind].sum()/ct[qc].sum() if ct[qc].sum() else np.nan])
def save(tab,name):
    tab.to_csv(out/name,sep='\t',index=False,float_format='%.9g',lineterminator='\n',na_rep='NA')
save(pd.DataFrame(quality,columns='sample exposure listed retained low_features high_mt'.split()),'qc.tsv')
a=pd.DataFrame(rows,columns='sample exposure cutoff compartment gene n detected library count cpm share'.split())
save(a,'source.tsv')
assert a.groupby(['sample','cutoff','gene']).n.sum().reset_index().groupby('sample').n.nunique().max()==1
# Summaries across qualifying samples count each patient once. No between-treatment contrasts.
u=a[a.n>=20].groupby(['cutoff','compartment','gene']).agg(samples=('sample','size'),median_cpm=('cpm','median'),
      median_share=('share','median'),minimum=('cpm','min'),maximum=('cpm','max')).reset_index()
save(u,'summary.tsv')
