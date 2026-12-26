from pathlib import Path
import sys
import gzip
import io
import re
import tarfile
import numpy as np
import pandas as pd
from scipy import sparse
from dialogue_skin_audit_v2 import soft, D
from dialogue_concordance import emit

PANEL = ['WTAP','FLG','KRT1','S100A9','SERPINB3']
SETS = {'epi':['KRT5','KRT14','KRT10','DSG1','KRT2'],
        'immune':['PTPRC','CD3D','CD3E','LST1','TYROBP'],
        'stroma':['COL1A1','COL1A2','COL3A1','DCN','LUM']}
STEPS = [(0,2),(0,-2),(1,1),(1,-1),(-1,1),(-1,-1)]


def sections():
    import h5py
    files = {names[0]:(gsm,title) for gsm,title,_,names in soft(197023)
             if names[0].endswith('.tar.gz')}
    assert len(files)==19
    seen=set()
    with tarfile.open(D/'GSE197023_RAW.tar','r|') as tar:
        for m in tar:
            gsm,title=files[m.name]
            assert title not in seen
            seen.add(title)
            if not title.startswith('AD_'):
                continue
            meta={}
            with tarfile.open(fileobj=tar.extractfile(m),mode='r|gz') as sub:
                for child in sub:
                    key=Path(child.name).name
                    if key in ('filtered_feature_bc_matrix.h5','tissue_positions_list.csv'):
                        meta[key]=sub.extractfile(child).read()
            with h5py.File(io.BytesIO(meta['filtered_feature_bc_matrix.h5']),'r') as f:
                g=f['matrix']
                names=g['features/name'].asstr()[:].tolist()
                bars=g['barcodes'].asstr()[:].tolist()
                assert len(set(bars))==len(bars)
                x=sparse.csc_matrix((g['data'][:].astype(float),g['indices'][:],g['indptr'][:]),shape=tuple(g['shape'][:])).T
                assert x.shape==(len(bars),len(names))
                assert (x.data>=0).all() and np.equal(x.data,np.floor(x.data)).all()
                total=np.asarray(x.sum(axis=1)).ravel()
                idx={}
                for gene in PANEL+sum(SETS.values(),[]):
                    assert names.count(gene)==1,(title,gene,names.count(gene))
                    idx[gene]=names.index(gene)
                vals=pd.DataFrame(x[:,list(idx.values())].toarray(),columns=list(idx))
            coords=pd.read_csv(io.BytesIO(meta['tissue_positions_list.csv']),header=None,index_col=0)
            assert coords.index.is_unique and set(bars)<=set(coords.index)
            c=coords.loc[bars]
            assert c[1].eq(1).all()
            pos=list(zip(c[2],c[3]))
            nodes={v:i for i,v in enumerate(pos)}
            assert len(nodes)==len(pos)
            nbr=[[nodes[(r+a,s+b)] for a,b in STEPS if (r+a,s+b) in nodes] for r,s in pos]
            yield gsm,title,total,vals,nbr,np.array(pos)
    assert seen=={v[1] for v in files.values()}


def clinical():
    dat=pd.DataFrame([dict(gsm=gsm,title=title,**fields) for gsm,title,fields,_ in soft(193309)])
    matrix=pd.read_csv(D/'GSE193309_count_matrix.csv.gz',index_col=0)
    assert dat.title.is_unique and set(dat.title)==set(matrix.columns) and len(dat)==339
    for g in PANEL:
        assert (matrix.index==g).sum()==1
    x=matrix.to_numpy()
    assert np.isfinite(x).all() and (x>=0).all() and np.array_equal(x,np.floor(x))
    assert (x.sum(axis=0)>0).all()
    ad=dat[dat.subject_id.str.startswith('AD')].copy()
    ad['day']=pd.to_datetime(ad.visit_date,format='%d.%m.%Y')
    for f in ['easi','scorad']:
        ad[f]=pd.to_numeric(ad[f],errors='coerce')
    keys=['subject_id','visit_id']
    checks=ad.groupby(keys)[['day','scorad','easi']].transform(lambda v:v.nunique(dropna=False))
    ad['valid']=checks.eq(1).all(axis=1)&ad[['day','scorad','easi']].notna().all(axis=1)
    assert set(ad['skin type'])=={'NL','LS'}
    return ad.rename(columns={'skin type':'site','subject_id':'donor','visit_id':'visit'}),matrix


def main(out):
    q=[]
    for gsm,title,total,vals,nbr,pos in sections():
        degree=np.array(list(map(len,nbr)))
        eligible=(degree>=2)&(total>=500)
        q.append([gsm,title,len(total),int(eligible.sum()),int((degree==0).sum()),
                  int(np.median(total)),int(np.median(degree)),int((total==0).sum())])
    emit(pd.DataFrame(q,columns='gsm section spots eligible isolated depth_median degree_median zero_depth'.split()),out/'spatial_checks.tsv')
    df,mat=clinical()
    vs=[]
    for (d,v),g in df.groupby(['donor','visit']):
        vs.append([d,v,len(g),sum(g.site=='LS'),sum(g.site=='NL'),g.day.nunique(),
                   g.easi.nunique(),g.scorad.nunique(),g.valid.all(),
                   len(set(g[g.site=='LS'].anatomic_region)&set(g[g.site=='NL'].anatomic_region))])
    emit(pd.DataFrame(vs,columns='donor visit biopsies LS NL dates easi_values scorad_values valid common_regions'.split()),out/'visit_checks.tsv')
    print(len(q),'AD sections,',len(vs),'visits,',len(df),'AD biopsies,',mat.shape,'matrix')


if __name__=='__main__':
    main(Path(sys.argv[1]))
