"""Check all paired GSE204762 libraries, then aggregate released UMI counts by label."""
import sys
from pathlib import Path
import tempfile
import gzip
import shutil
import re
import h5py
import numpy as np
import pandas as pd
from dialogue_ad_sources import D, PANEL, emit, soft


def field(f,key):
    obs=f['obs']
    if key in obs['__categories']:
        vals=obs['__categories/'+key].asstr()[:]
        codes=obs[key][:]
        return np.where(codes>=0,vals[codes],'Unassigned')
    return obs[key].asstr()[:]


def load_file(path,donor,site,gsm,out):
    with tempfile.TemporaryFile(dir=out) as temp:
        with gzip.open(path,'rb') as stream:
            shutil.copyfileobj(stream,temp,2**20)
        temp.seek(0)
        with h5py.File(temp,'r') as f:
            channel=path.name.split('_',1)[1].split('.')[0]
            subject=channel.split('-')[0]
            check={'subject_id':subject,'channel':channel,
                   'lesional':'Yes' if site=='LS' else 'No'}
            for key,val in check.items():
                got=set(field(f,key))
                if got!={val}:
                    raise ValueError((gsm,key,got,val))
            loc=sorted(set(str(s).strip().lower() for s in field(f,'location')))
            layer=f['layers/counts']
            assert layer.attrs['encoding-type']=='csr_matrix'
            n,m=map(int,layer.attrs['shape'])
            names=f['var/_index'].asstr()[:].tolist()
            bar=f['obs/_index'].asstr()[:]
            assert len(names)==m and len(bar)==len(set(bar))==n
            assert all(names.count(k)==1 for k in PANEL)
            keep=[names.index(k) for k in PANEL]
            ptr=layer['indptr'][:].astype(int)
            assert len(ptr)==n+1 and ptr[0]==0 and ptr[-1]==len(layer['indices'])==len(layer['data'])
            assert (np.diff(ptr)>=0).all()
            y=np.zeros((n,len(PANEL)+1),dtype=np.int64)
            lookup=np.zeros(m,dtype=int)
            lookup[keep]=np.arange(1,len(PANEL)+1)
            for start in range(0,n,500):
                end=min(n,start+500)
                sl=slice(ptr[start],ptr[end])
                ix=layer['indices'][sl]
                z=layer['data'][sl]
                assert np.isfinite(z).all() and (z>=0).all() and np.equal(z,z.round()).all()
                assert (ix>=0).all() and (ix<m).all()
                rows=np.repeat(np.arange(end-start),np.diff(ptr[start:end+1]))
                y[start:end]=np.bincount(rows*y.shape[1]+lookup[ix],weights=z,
                         minlength=(end-start)*y.shape[1]).reshape(end-start,-1)
            y[:,0]=y.sum(axis=1)
            df=pd.DataFrame(y,columns=['umis']+PANEL)
            df['cells']=1
            for name,key in [('group','Compartment'),('type','Cell type'),('state','Cell type granular v2')]:
                df[name]=field(f,key)
            df['keratinocyte']=df.type.isin(['Keratinocytes','Cornified keratinocytes'])
            for gene in PANEL:
                df['det_'+gene]=(df[gene]>0).astype(int)
            info=dict(donor=donor,site=site,gsm=gsm,region='|'.join(loc))
            qc=dict(**info,cells=n,features=m,umis=int(y[:,0].sum()),empty=int((y[:,0]==0).sum()),
                    groups='|'.join(sorted(set(df.group))))
            ag=df.loc[df.umis>0].groupby(['group','type','state','keratinocyte'],as_index=False).sum(numeric_only=True)
            assert ag.umis.sum()==qc['umis'] and ag.cells.sum()+qc['empty']==n
            return subject,qc,ag.assign(**info)


def main(out):
    selected=[]
    for gsm,title,fields,paths in soft(204762):
        m=re.search(r"Patient (\d+), atopic dermatitis, (non-lesional|lesional), sample (\d+), 3' scRNA-seq",title)
        if m:
            selected.append([gsm,'P'+m[1],'LS' if m[2]=='lesional' else 'NL',paths[0]])
    tbl=pd.DataFrame(selected,columns=['gsm','donor','site','path'])
    tbl=tbl[tbl.groupby('donor').site.transform('nunique')==2]
    assert len(tbl)==31 and tbl.donor.nunique()==10 and tbl.gsm.is_unique
    ids,checks,counts={},[],[]
    for gsm,d,site,path in tbl.values:
        subject,qc,ag=load_file(D/path,d,site,gsm,out)
        assert ids.setdefault(d,subject)==subject and len(set(ids.values()))==len(ids)
        checks.append(qc)
        counts.append(ag)
        print(gsm,'qualified',flush=True)
    emit(pd.DataFrame(checks),out/'libraries.tsv')
    emit(pd.concat(counts,ignore_index=True),out/'counts.tsv')


if __name__=='__main__':
    main(Path(sys.argv[1]))
