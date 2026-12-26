"""Post hoc sensitivity to using exact-window ATAC tracks instead of a union peak set."""
from dialogue_extension import *
from collections import defaultdict
from struct import unpack_from
from mmap import mmap,ACCESS_READ
import zlib


def blocks(buf):
    """Read the full resolution, compressed BigWig records in the two bound files."""
    header=unpack_from('<IHHQQQHHQQIQ',buf)
    magic,_,_,tree,_,idx=header[:6]
    assert magic==0x888ffc26 and header[10]>0
    sig,_,key,size,num,_=unpack_from('<IIIIQQ',buf,tree)
    assert sig==0x78ca8c91 and size==8
    leaf,_,n=unpack_from('<BBH',buf,tree+32)
    assert leaf==1 and n==num
    names={}
    for k in range(n):
        pos=tree+36+(key+8)*k
        ix,length=unpack_from('<II',buf,pos+key)
        names[ix]=buf[pos:pos+key].rstrip(b'\0').decode()
    assert len(names)==num
    sig,_,num=unpack_from('<IIQ',buf,idx)
    assert sig==0x2468ace0

    def walk(pos):
        leaf,_,n=unpack_from('<BBH',buf,pos)
        for j in range(n):
            p=pos+4+j*(32 if leaf else 24)
            if leaf:yield unpack_from('<QQ',buf,p+16)
            else:yield from walk(unpack_from('<Q',buf,p+16)[0])
    chunks=sorted(set(walk(idx+48)))
    assert len(chunks)==num
    target=unpack_from('<Qdddd',buf,header[9])
    by_chr=defaultdict(list)
    for off,size in chunks:
        data=zlib.decompress(buf[off:off+size])
        chrom,start,end,step,span,kind,_,n=unpack_from('<IIIIIBBH',data)
        assert kind in (1,2,3)
        fields={1:'<u4,<u4,<f4',2:'<u4,<f4',3:'<f4'}
        tab=np.frombuffer(data,offset=24,dtype=fields[kind])
        assert len(tab)==n
        if kind==1:l,r,v=tab['f0'],tab['f1'],tab['f2']
        elif kind==2:l,r,v=tab['f0'],tab['f0']+span,tab['f1']
        else:
            l=start+np.arange(n)*step
            r,v=l+span,tab
        by_chr[names[chrom]].append((l,r,v))
    return by_chr,target


def read_track(f,d,checks):
    with f.open('rb') as h, mmap(h.fileno(),0,access=ACCESS_READ) as buf:
        arrays,target=blocks(buf)
    bp,total=0,0.
    z=pd.DataFrame(index=d.index,columns=['ATAC','ATAC_control','bp','bp_control'],dtype=float)
    for chrom,parts in arrays.items():
        l,r,v=[np.concatenate(b).astype(t) for b,t in zip(zip(*parts),(np.int64,np.int64,float))]
        assert (l<r).all() and (l[1:]>=r[:-1]).all() and (v>=0).all()
        bp+=int((r-l).sum())
        total+=float(((r-l)*v).sum())
        q=d.loc[d.mapped&(d.chrom==chrom)]
        if q.empty:continue
        for suffix in ('','_control'):
            a=q['mm9'+suffix].to_numpy()
            b=a+200
            i=np.searchsorted(r,a,side='right')
            j=np.searchsorted(l,b)
            # Integrate only recorded segments. Missing bases contribute zero to track area.
            area=[]
            length=[]
            for start,end,u,w in zip(a,b,i,j):
                widths=np.minimum(r[u:w],end)-np.maximum(l[u:w],start)
                area.append(float((widths*v[u:w]).sum()))
                length.append(widths.sum())
            assert max(length)<=200 and min(length)>=0
            z.loc[q.index,'ATAC'+suffix]=np.array(area)/200
            z.loc[q.index,'bp'+suffix]=length
            sums=np.r_[0.,np.cumsum((r-l)*v)]
            def prefix(x):
                k=np.searchsorted(r,x,side='right')
                m=k.clip(max=len(l)-1)
                return sums[k]+np.where(k==len(l),0.,(x-l[m]).clip(min=0)*v[m])
            err=abs((prefix(b)-prefix(a))/200-np.array(area)/200).max()
            checks.append((f.stem[:10]+' '+chrom+suffix+' integral',len(q),err))
    assert bp==target[0]
    checks.append((f.stem[:10]+' file signal relative error',bp,abs(total-target[3])/target[3]))
    assert z.dropna().index.equals(d[d.mapped].index)
    return z


def main():
    d=pd.read_table(RUN/'pestal_dialogue_phase5_v1/paired_accessibility.tsv')
    assert d.id.is_unique and len(d)==5018
    checks=[]
    for i in [1,2]:
        acc='GSM'+str(1545948+i)
        assert geo(63338)[acc].endswith('_ATAC_Perit'+str(i))
        q=read_track(next(EXT.glob(acc+'*.bigWig')),d,checks)
        d=d.join(q.add_prefix(f't{i}_'))
        d[f'gap{i}']=np.log2(q.ATAC.where(q.ATAC>0)/q.ATAC_control.where(q.ATAC_control>0))
    ok=d[['gap1','gap2']].notna().all(axis=1)
    d['gap']=d[['gap1','gap2']].abs().max(axis=1).where(ok)
    save(d[['id','chrom','dist','pu1','pu1_control','balanced','gap1','gap2','gap']+
           [k for k in d if k.startswith(('t1_','t2_'))]],'areas')
    rows=[]
    for label,t in [('Proximal',d.dist<2000),('Distal',d.dist>=2000)]:
        for key,mask in [('Mapped',d.mapped),('Positive',ok),('Within 4×',d.gap<=2),
                         ('Within 2×',d.gap<=1),('Within √2×',d.gap<=.5),
                         ('Twofold and Tang union',(d.gap<=1)&d.both_peak),
                         ('Twofold and Tang balanced',(d.gap<=1)&d.balanced)]:
            z=d[t&mask]
            x=z.pu1.astype(int)-z.pu1_control.astype(int)
            loo=[100*x[z.chrom!=c].mean() for c in z.chrom.unique()]
            rows.append(dict(stratum=label,subset=key,n=len(z),case=z.pu1.sum(),control=z.pu1_control.sum(),
                             difference=100*x.mean(),min_omit=min(loo,default=np.nan),max_omit=max(loo,default=np.nan),
                             median_gap1=z.gap1.median(),median_gap2=z.gap2.median()))
    table=pd.DataFrame(rows)
    save(table,'sensitivity')
    verify(checks)
    f=plate('05B   /   ACCESSIBILITY CHECK','How much does the accessibility measure matter?',
            'The same 200 bp pairs are filtered by the ATAC signal ratio in each of two peritoneal macrophage tracks from Lavin et al.',6.1)
    for n,col in enumerate([BLUE,TEAL]):
        t=table[table.stratum==['Proximal','Distal'][n]].iloc[:5]
        a=f.add_axes([.18+n*.43,.259,.285,.455])
        a.axvline(0,lw=1,c=GREY)
        for j,s in enumerate(t.itertuples()):
            a.plot([s.min_omit,s.max_omit],[j,j],color=col,lw=2)
            a.scatter(s.difference,j,c=col,s=42,zorder=3)
            a.text(1.04,j,f'{s.n:,}',va='center',transform=a.get_yaxis_transform(),size=9)
        a.set_yticks(range(5),t.subset if not n else ['']*5)
        a.set_ylim(4.6,-.55)
        a.set_title(['Under 2 kb from TSS','At least 2 kb from TSS'][n],fontsize=12)
        a.set_xlabel('PU.1 difference (percentage points)')
        a.grid(axis='x',color='#ebf0f5')
        m=max(12,np.ceil(table.iloc[[0,1,2,3,4,7,8,9,10,11]][['min_omit','max_omit']].abs().max().max()+1))
        a.set_xlim(-m,m)
    finish(f,'tracks','Labels give retained pairs. Lines show the range after dropping one chromosome. The twofold filter is the main sensitivity check.\nPositive requires signal on both sides in both tracks. Tracks measure local area, whereas Phase 5 used overlapping peak counts.')
if __name__=='__main__':main()
