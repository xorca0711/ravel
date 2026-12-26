"""PBAT CpG dyad readback for the two capacitation stages, independent of transcription."""
from pathlib import Path
import struct,sys,re,gzip
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from dialogue_tracks import D,CHROMS,emit,fractions

class Reference:
    def __init__(self):
        self.f=(D/'hg38.2bit').open('rb')
        assert self.n()==0x1A412743 and self.n()==0
        n=self.n()
        assert self.n()==0
        self.index={}
        for _ in range(n):
            name=self.f.read(self.f.read(1)[0]).decode()
            self.index[name]=self.n()
        self.f.seek(self.index['chr1'])
        assert self.n()==248956422
    def n(self):
        return struct.unpack('<I',self.f.read(4))[0]
    def chromosome(self,c):
        self.f.seek(self.index[c])
        n=self.n()
        count=self.n()
        st=np.frombuffer(self.f.read(count*4),'<u4').astype(np.int64)
        sizes=np.frombuffer(self.f.read(count*4),'<u4')
        self.f.seek(self.n()*8,1)
        assert self.n()==0
        self.origin=self.f.tell()
        self.length=n
        self.starts=st
        self.ends=st+sizes
    def get(self,l,h):
        assert 0<=l<h<=self.length
        self.f.seek(self.origin+l//4)
        a=np.frombuffer(self.f.read((h+3)//4-l//4),dtype=np.uint8)
        codes=((a[:,None]>>np.array([6,4,2,0],dtype=np.uint8))&3).ravel()[l%4:l%4+h-l]
        for j in range(self.ends.searchsorted(l,side='right'),self.starts.searchsorted(h)):
            codes[max(0,self.starts[j]-l):min(h-l,self.ends[j]-l)]=4
        return b''.join(np.frombuffer(b'TCAGN',dtype='S1')[codes])

def windows():
    items=[]
    with gzip.open(D/'rmsk.gz','rt') as f:
        for line in f:
            if not any(z in line for z in ('\tLTR5_Hs\t','\tLTR7\t','\tL1HS\t')):continue
            a=line.split('\t')
            if a[5] in CHROMS:items.append([a[5],int(a[6]),int(a[7]),a[10],a[9]])
    r=pd.DataFrame(items,columns=['chrom','lo','hi','family','strand']).sort_values(['chrom','lo']).reset_index(drop=True)
    r['window']=r.index
    r['map']=fractions(r,'k100.umap.bed.gz')
    r['black']=fractions(r,'hg38.blacklist.bed.gz')
    ref=Reference()
    hits=[]
    for c,b in r.groupby('chrom'):
        ref.chromosome(c)
        for x in b.itertuples():
            seq=ref.get(x.lo,x.hi)
            for z in re.finditer(b'CG',seq):
                hits.append([x.window,c,x.lo+z.start()])
    return r,pd.DataFrame(hits,columns=['window','chrom','base'])

def coverage(arg):
    file,key,n=arg
    m=np.zeros(n,np.int64)
    t=np.zeros_like(m)
    last=b''
    with gzip.open(file,'rb') as src:
        for row in src:
            c,s,rest=row.split(b'\t',2)
            if last!=c:
                last=c
                lookup=key.get(c.removeprefix(b'chr'),{})
            idx=lookup.get(s)
            if idx is None:continue
            end,percent,a,b=rest.split(b'\t')
            a,b=int(a),int(b)
            assert end==s and a+b>0 and abs(float(percent)-100*a/(a+b))<.01
            m[idx]+=a
            t[idx]+=a+b
    assert t.sum()>0
    print(file.name[:10],int((t>0).sum()),flush=True)
    return np.stack([m,t])

def main(out):
    r,h=windows()
    points=h[['chrom','base']].drop_duplicates().reset_index(drop=True)
    key={}
    for b in points.itertuples():
        idx=key.setdefault(b.chrom[3:].encode(),{})
        for site in [b.base+1,b.base+2]:
            idx[str(site).encode()]=b.Index
    pp=points.reset_index().rename(columns={'index':'feature'})
    h=h.merge(pp,on=['chrom','base'],validate='many_to_one')
    records=[]
    for a in (D/'218511.soft').read_text(encoding='utf8').split('^SAMPLE = ')[1:]:
        label=re.search(r'!Sample_title = (.*)',a)[1]
        match=re.fullmatch(r'(HNES1|cR_H9_EOS)_d(0|10)_rep(\d+)',label)
        if not match:continue
        gsm=a.splitlines()[0]
        path,=D.glob(gsm+'*.cov.gz')
        assert path.name in a
        records.append((path,gsm,match[1],int(match[2]),match[3]))
    assert len(records)==15
    with ProcessPoolExecutor(2) as pool:
        calls=np.stack(list(pool.map(coverage,[(v[0],key,len(points)) for v in records])))
    m,t=calls[:,0,:],calls[:,1,:]
    meta=pd.DataFrame([v[1:] for v in records],columns=['sample','line','day','replicate'])
    meta['dyads']=(t>0).sum(axis=1)
    meta['methylated']=m.sum(axis=1)
    meta['total']=t.sum(axis=1)
    emit(meta,out/'samples.tsv')
    r['cpg']=r.window.map(h.window.value_counts()).fillna(0).astype(int)
    r['clean']=(r.black==0)&(r['map']>0)&(r.cpg>0)
    audit=[]
    w=h.window.to_numpy()
    ids=h.feature.to_numpy()
    def avg(z):
        valid=np.isfinite(z[ids])
        return np.bincount(w[valid],weights=z[ids][valid],minlength=len(r))/np.maximum(1,np.bincount(w[valid],minlength=len(r)))
    for line,b in meta.groupby('line'):
        for dep in (1,2):
            # At least two independent labels per stage at exactly the same CpG dyads.
            stages={day:q.index.to_numpy() for day,q in b.groupby('day')}
            common=np.logical_and.reduce([(t[j]>=dep).sum(axis=0)>=2 for j in stages.values()])
            count=np.bincount(w[common[ids]],minlength=len(r))
            r[f'{line}_n{dep}']=count
            for day,j in stages.items():
                use=(t[j]>=dep)&common
                valid=r.clean&(count>0)
                frac=np.divide(m[j],t[j],out=np.zeros_like(m[j],float),where=use)
                v=frac.sum(axis=0)/np.maximum(use.sum(axis=0),1)
                r[f'{line}_{day}_m{dep}']=np.where(count>0,avg(np.where(common,v,np.nan)),np.nan)
                for row,ix in enumerate(j):
                    z=avg(np.where(use[row],frac[row],np.nan))
                    found=np.bincount(w[use[row,ids]],minlength=len(r))>0
                    for fam,block in r[valid&found].groupby('family'):
                        ind=block.index.to_numpy()
                        audit.append([line,meta.loc[ix,'sample'],day,dep,fam,len(ind),np.mean(z[ind]),np.median(z[ind])])
    emit(r,out/'methylation.tsv')
    emit(pd.DataFrame(audit,columns='line sample day depth family elements mean median'.split()),out/'preparations.tsv')
    # Retain raw counts for a deterministic reference dyad per family where a common site exists.
    readback=[]
    for fam,g in r[r.clean].groupby('family'):
        good=h[h.window.isin(g.window)].sort_values(['window','base'])
        if len(good)==0:continue
        idx=good.iloc[(t[:,good.feature.values]>0).sum(axis=0).argmax()]
        for k,u in meta.iterrows():
            readback.append([fam,idx.chrom,idx.base,u['sample'],m[k,idx.feature],t[k,idx.feature]])
    emit(pd.DataFrame(readback,columns='family chrom base0 sample m t'.split()),out/'dyads.tsv')
if __name__=='__main__':main(Path(sys.argv[1]))
