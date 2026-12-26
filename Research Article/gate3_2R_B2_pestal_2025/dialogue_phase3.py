"""Strict reciprocal placement and within-stratum nonpeak comparison on mm10."""
from dialogue_common import *
from collections import defaultdict
import gzip
import struct
import mmap

CHROM=["chr"+str(i) for i in range(1,20)]+["chrX","chrY"]


def blocks(src):
    """Read target-to-query chain blocks. Restrict to collinear, same-chromosome blocks."""
    a=defaultdict(list)
    with gzip.open(RAW/src,"rt") as fh:
        for s in fh:
            z=s.split()
            if not z:continue
            if z[0]=="chain":
                name=z[2]
                ok=name in CHROM and name==z[7] and z[4]==z[9]=="+"
                start,end=int(z[5]),int(z[10])
            elif ok:
                n=int(z[0])
                a[name].append((start,start+n,end-start))
                if len(z)==3:
                    start+=n+int(z[1])
                    end+=n+int(z[2])
    return {k:np.asarray(sorted(v)) for k,v in a.items()}


def translate(chain,c,start,end):
    if c not in chain:return None
    tab=chain[c]
    hit=tab[(tab[:,0]<=start)&(tab[:,1]>=end)]
    if len(hit)==1:return int(start+hit[0,2])
    return None


def intervals(name):
    a=defaultdict(list)
    with gzip.open(RAW/name,"rt") as fp:
        for line in fp:
            if line.startswith(("#","track","browser")):continue
            c,l,r,*_=line.split()
            if c in CHROM:a[c].append((int(l),int(r)))
    return {k:np.asarray(sorted(v),dtype=np.int64) for k,v in a.items()}


def overlaps(intervals,starts,ends):
    if intervals is None or len(intervals)==0:return np.zeros(len(starts),bool)
    j=np.searchsorted(intervals[:,0],ends,side="left")-1
    return (j>=0)&(np.maximum.accumulate(intervals[:,1])[j]>starts)


class Genome:
    """Read UCSC 2bit directly, including N blocks. Lowercase masks remain sequence."""
    def __init__(self):
        self.stream=(RAW/"mm10.2bit").open("rb")
        self.mm=mmap.mmap(self.stream.fileno(),0,access=mmap.ACCESS_READ)
        magic=self.mm[:4]
        self.endian=">" if magic==bytes.fromhex("1a412743") else "<"
        assert self.uint(0)==0x1a412743 and self.uint(4)==0
        self.offsets={}
        ix=16
        for _ in range(self.uint(8)):
            n=self.mm[ix]
            self.offsets[self.mm[ix+1:ix+n+1].decode()]=self.uint(ix+n+1)
            ix+=5+n
        self.gc=np.array([sum(((i>>s)&3) in (1,3) for s in (0,2,4,6)) for i in range(256)],dtype=np.int16)

    def uint(self,i):return struct.unpack_from(self.endian+"I",self.mm,i)[0]

    def seq(self,c):
        ix=self.offsets[c]
        length,n=self.uint(ix),self.uint(ix+4)
        start=np.frombuffer(self.mm,self.endian+"u4",n,ix+8).astype(np.int64)
        size=np.frombuffer(self.mm,self.endian+"u4",n,ix+8+4*n)
        pos=ix+8+8*n
        ptr=pos+8+8*self.uint(pos)
        return length,np.column_stack([start,start+size]),np.frombuffer(self.mm,"u1",(length+3)//4,ptr)


def main():
    forward=blocks("mm39ToMm10.over.chain.gz")
    back=blocks("mm10ToMm39.over.chain.gz")
    records=[]
    with gzip.open(RAW/"GSE288282_antiGFP.vs.IgG.bed.gz","rt") as fp:
        for line in fp:
            c,x,y,k,*_=line.split()
            c="chr"+c
            x,y=int(x),int(y)
            q=translate(forward,c,x,y)
            status="unmapped"
            if q is not None:
                status="reciprocal" if translate(back,c,q,q+y-x)==x else "nonreciprocal"
            records.append((k,c,x,y,q,status))
    peaks=pd.DataFrame(records,columns="id chrom mm39_l mm39_r mm10_l status".split())
    assert peaks.id.is_unique
    good=peaks[peaks.status=="reciprocal"].copy()
    good["center"]=good.mm10_l.astype(int)+(good.mm39_r-good.mm39_l)//2
    genome=Genome()
    pu,me,ac=[intervals(next(RAW.glob("GSM153389"+i+"_LPM*gz")).name) for i in "420"]
    blacklist=intervals("mm10-blacklist.v2.bed.gz")
    umap=intervals("k50.umap.bed.gz")
    tss=defaultdict(list)
    with gzip.open(RAW/"refGene.txt.gz","rt") as fh:
        for s in fh:
            z=s.split()
            if z[2] in CHROM:tss[z[2]].append(int(z[4]) if z[3]=="+" else int(z[5])-1)
    rng=np.random.default_rng(20261225)
    matches=[]
    audits=[]
    for c,d in good.groupby("chrom",sort=True):
        if c not in me or not tss[c]:continue
        size,gaps,seq=genome.seq(c)
        # 200 bp grid in H3K4me2 domains. First candidate is near the domain boundary.
        domains=me[c]
        grid=np.unique(np.concatenate([np.arange(l,r,200) for l,r in domains]))
        grid=grid[(grid>110)&(grid<size-110)]
        centers=d.center.to_numpy()
        center=np.r_[centers,grid]
        # Adjust center by at most 2 bp to read whole packed bytes.
        left=((center+2)//4)*4-100
        right=left+200
        assert min(left)>=0 and max(right)<=size
        t=np.sort(tss[c])
        idx=np.searchsorted(t,center)
        distance=np.minimum(abs(t[np.maximum(0,idx-1)]-center),abs(t[np.minimum(idx,len(t)-1)]-center))
        bad=overlaps(gaps,left,right)|overlaps(blacklist.get(c),left,right)
        # Require the full window inside one single-read mappable span.
        u=umap[c]
        j=np.searchsorted(u[:,0],left,side="right")-1
        ok=(j>=0)&(np.maximum.accumulate(u[:,1])[j]>=right)&~bad
        gc=genome.gc[seq[left[:,None]//4+np.arange(50)]].sum(axis=1)
        assert gc.max()<=200
        a=pd.DataFrame(dict(chrom=c,start=left,end=right,center=center,dist=distance,
          bin=np.searchsorted([500,2000,10000,50000],distance,side="right"),gc=gc,gc_bin=gc//10,
          acetyl=overlaps(ac.get(c),center,center+1),marked=overlaps(me[c],center,center+1),
          pu1=overlaps(pu.get(c),left,right),usable=ok))
        a["eligible"]=a.usable & a.marked
        obs=a.iloc[:len(d)].copy()
        obs["id"]=d.id.values
        audits.append(obs)
        avoid=np.asarray(sorted(zip(d.mm10_l.astype(int),d.mm10_l.astype(int)+d.mm39_r-d.mm39_l)))
        iscontrol=(np.arange(len(a))>=len(d)) & a.eligible & ~overlaps(avoid,left,right)
        pool=a[iscontrol].copy()
        keys=["bin","gc_bin","acetyl"]
        # Sample without replacement in each chromosome and feature stratum.
        obs=obs[obs.eligible].sample(frac=1,random_state=rng).copy()
        pool=pool.sample(frac=1,random_state=rng)
        for group in (obs,pool):
            group["order"]=group.groupby(keys).cumcount()
        pool["pool_rate"]=pool.groupby(keys).pu1.transform("mean")
        pool["pool_size"]=pool.groupby(keys).pu1.transform("size")
        matches.append(obs.merge(pool,on=keys+["order","chrom"],suffixes=("","_control"),validate="one_to_one"))
    audit=peaks.merge(pd.concat(audits),on=["id","chrom"],how="left",validate="one_to_one")
    pair=pd.concat(matches,ignore_index=True)
    assert len(pair)>0 and pair.id.is_unique and not pair.duplicated(["chrom","start_control"]).any()
    audit["matched"]=audit.id.isin(pair.id)
    save(audit,"peaks")
    save(pair,"pairs")
    rows=[]
    for label,mask in [("All matched",pair.eligible),("Within 2 kb",pair.dist<2000),
                       ("Beyond 2 kb",pair.dist>=2000),("H3K27ac +",pair.acetyl),("H3K27ac −",~pair.acetyl)]:
        d=pair[mask]
        rows.append(dict(group=label,n=len(d),hits=int(d.pu1.sum()),controls=int(d.pu1_control.sum()),
                         rate=d.pu1.mean(),control_rate=d.pu1_control.mean(),mean_pool_rate=d.pool_rate.mean(),
                         delta_pp=100*(d.pu1.mean()-d.pu1_control.mean()),
                         observed_gc=d.gc.mean()/200,control_gc=d.gc_control.mean()/200))
    b=pd.DataFrame(rows)
    save(b,"overlap")
    f=plate("03   /   CHROMATIN","PU.1 overlap within H3K4me2-marked chromatin",
        "Each comparison uses a KLF2-centered window and a 200 bp nonpeak window with similar sequence and chromatin features.",6.15)
    ax=f.add_axes([.20,.223,.64,.49])
    for i,r in b.iterrows():
        ax.plot([r.control_rate*100,r.rate*100],[i,i],color="#afc6cb",lw=3)
        for v,col,marker,lab in [(r.rate,TEAL,"o","KLF2 peak"),(r.control_rate,ORANGE,"s","Matched window"),
                                 (r.mean_pool_rate,INK,"|","Control pool mean")]:
            ax.scatter(v*100,i,c=col,marker=marker,s=78,label=lab if not i else None,zorder=4)
        ax.text(102,i,f"{r.delta_pp:+.1f} pp",va="center",weight="bold")
    ax.set_yticks(range(len(b)),[f"{r.group}   ({r.n:,})" for _,r in b.iterrows()])
    ax.set(xlim=(0,100),ylim=(4.5,-.5),xlabel="Windows intersecting a PU.1 peak (%)")
    ax.grid(axis="x",color="#e2e9ee")
    ax.legend(frameon=False,ncol=3,loc="lower center",bbox_to_anchor=(.5,1.01))
    finish(f,"occupancy",f"{len(peaks):,} called peaks   /   {len(good):,} reciprocal placements   /   {len(pair):,} pairs. Strata overlap. The studies sampled different cells.")
if __name__=="__main__":
    main()
