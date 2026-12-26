"""Numerical checks using the same source observations. No new biological analysis."""
from dialogue_common import *
from collections import defaultdict
from bisect import bisect_left,bisect_right
from math import log2
from statistics import mean
import re
import gzip
import h5py
from scipy.stats import spearmanr


def result(name,table):
    return pd.read_table(RUN/("pestal_dialogue_"+name)/(table+".tsv"))


def check():
    a=result("phase1_v1","contrasts").set_index("gene")
    for i in [1,2]:
        v=pd.read_table(RUN/f"roberts17_b1_withdrawal_exp{i}_r84_v1/withdrawal.tsv")
        for row in v.itertuples():
            est=log2(((row.culture_1_tpm+1)*(row.culture_2_tpm+1))**.5/(row.ex_vivo_tpm+1))
            assert np.isclose(est,a.at[row.symbol,f"withdrawal{i}_log2_difference"])
    for g,c in [("transfer",["WT_KO_day0","WT_KO_day7","WT_KO_day7_without_GSM8763472"]),
                ("regulatory",["KLF2_EV","GATA6_EV"])]:
        x=pd.read_table(RUN/f"pestal_{g}_v1/effects.tsv",index_col=0)
        for col in c:np.testing.assert_allclose(a[col],x.loc[a.index,col])
    # Independent target-only RNA calculation with scalar summation.
    ids=set()
    with gzip.open(RAW/"GRCm38.gtf.gz","rt") as fh:
        for line in fh:
            if '\ttranscript\t' in line and 'gene_name "Klf2";' in line:
                ids.add(re.search(r'transcript_id "([^"]+)"',line)[1])
    rec=result("phase2_v2","recovered").set_index("gene")
    for n,k in enumerate(["WTAM1","KOAM1","WTAM2","KOAM2"],8763481):
        with h5py.File(RAW/f"GSM{n}_KLF4{k}.h5") as h:
            total=hit=0.
            for t,c,e in zip(h["aux/ids"][:],h["est_counts"][:],h["aux/eff_lengths"][:]):
                if e<=0:continue
                total+=c/e
                if t.decode().split(".")[0] in ids:hit+=c/e
            np.testing.assert_allclose(hit*1e6/total,rec.at["Klf2",k])
    m=pd.read_table(RAW/"GSE82158_shielded_chimera_norm_counts.txt.gz",index_col=0)
    ref=result("phase2_v2","origin_reference").set_index("gene")
    keys=result("phase2_v2","id_map")
    assert keys.id.is_unique
    idx=keys[keys.eligible].set_index("gene").loc[ref.index,"id"]
    assert idx.is_unique
    x=m.loc[idx].to_numpy()+1
    assert list(m.columns)==[f"SH.B.{s}.{k}" for s in ["MoAM","TRAM"] for k in range(1,5)]
    np.testing.assert_allclose(np.log2(x[:,:4].prod(1)/x[:,4:].prod(1))/4,ref.origin,atol=1e-10)
    summary=result("phase2_v2","origin_summary")
    joint=ref.dropna(subset=["Klf4_loss"])
    assert len(joint)==summary.loc[summary.subset=="all","n"].sum()
    np.testing.assert_allclose(spearmanr(joint.origin,joint.Klf4_loss).statistic,summary.rho.iloc[0])
    # Independently count PU.1 hits as starts before right minus ends at/before left.
    lo,hi=defaultdict(list),defaultdict(list)
    with gzip.open(RAW/"GSM1533894_LPM.PU.1.notx.C57BL6.peaks.txt.gz","rt") as fh:
        next(fh)
        for line in fh:
            c,l,r,*_=line.split()
            lo[c].append(int(l))
            hi[c].append(int(r))
    for c in lo:lo[c].sort();hi[c].sort()
    def hit(c,l,r):
        return bisect_left(lo[c],r)>bisect_right(hi[c],l)
    pairs=result("phase3_v1","pairs")
    assert pairs.id.is_unique and not pairs.duplicated(["chrom","start_control"]).any()
    for t in pairs.itertuples():
        assert t.end-t.start==t.end_control-t.start_control==200
        assert hit(t.chrom,t.start,t.end)==t.pu1
        assert hit(t.chrom,t.start_control,t.end_control)==t.pu1_control
        assert t.gc//10==t.gc_control//10
        assert bisect_right([500,2000,10000,50000],t.dist)==bisect_right([500,2000,10000,50000],t.dist_control)
    tab=result("phase3_v1","overlap")
    for i,mask in enumerate([pairs.eligible,pairs.dist<2000,pairs.dist>=2000,pairs.acetyl,~pairs.acetyl]):
        b=pairs[mask]
        assert (len(b),b.pu1.sum(),b.pu1_control.sum())==tuple(tab.loc[i,["n","hits","controls"]])
    loc=result("detail_v1","loci")
    positions=result("phase3_v1","peaks").set_index("id")
    for t in loc.itertuples():
        if t.status=="reciprocal":
            y=positions.loc[t.peak_id]
            assert hit(y.chrom,y.mm10_l,y.mm10_l+y.mm39_r-y.mm39_l)==t.full_hit
    z=result("phase4_v1","joined").set_index("gene")
    counts=pd.read_csv(RAW/"GSE173970_RNAseq_samples_gene_counts.csv.gz",index_col=0).set_index("gene_name")
    assert list(counts.columns[:12])==[f"Cebpb{s}_{j}" for s in ["WT","KOCD11blow","KOCD11bhigh"] for j in range(1,5)]
    vals=counts.iloc[:,:12].to_numpy()
    pos=counts.index.isin(z.index)
    x=vals[pos]*1e6/np.sum(vals,axis=0)+1
    idx=counts.index[pos]
    assert idx.is_unique and len(idx)==len(z)
    out=result("phase4_v1","concordance")
    for k,start in [("low",4),("high",8)]:
        delta=np.log2(x[:,start:start+4].prod(1)/x[:,:4].prod(1))/4
        np.testing.assert_allclose(delta,z.loc[idx,k],atol=1e-9)
        sig=out[(out.stratum==k)&(out.universe=="eligible")].rho.iloc[0]
        np.testing.assert_allclose(spearmanr(delta,z.loc[idx,"Klf4_loss"]).statistic,sig)
    save(pd.DataFrame({"check":["clearance","Klf2 libraries","reference join","PU.1 pairs","Cebpb effects"],
                        "rows":[len(a),4,len(joint),len(pairs),len(z)],"passed":True}),"verification")


def plot():
    b=result("detail_v1","locus_summary")
    f=plate("03   /   LOCUS DETAIL","Where do the called intervals intersect PU.1?",
            "Counts use the archived gene body and ±2 kb TSS rule. Full intervals and fixed windows can capture different positions.",6.7)
    ax=f.add_axes([.165,.177,.695,.526])
    for i,col,color,name in [(0,"mapped","#dae5ea","Reciprocal KLF2 intervals"),
                              (1,"full",BLUE,"Full peak overlaps PU.1"),(2,"central",TEAL,"Central window overlaps PU.1")]:
        ax.barh(np.arange(len(b))+(i-1)*.235,b[col],height=.225,color=color,label=name)
    ax.set_yticks(range(len(b)),b.gene,fontstyle="italic")
    ax.set_ylim(len(b)-.4,-.6)
    ax.set_xlim(0,b.peaks.max()+1.35)
    ax.set_xlabel("Number of intervals")
    ax.grid(axis="x",color="#e2e9ee")
    ax.legend(frameon=False,ncol=3,loc="lower center",bbox_to_anchor=(.5,1.02),fontsize=9)
    for j,r in b.iterrows():
        if r.peaks==0:ax.text(.15,j,"No KLF2 interval called within feature",va="center",color=GREY,fontsize=9)
        elif r.mapped==0:ax.text(.15,j,"One KLF2 interval failed genome conversion",va="center",color=ORANGE,fontsize=9)
    finish(f,"loci","The two studies used different samples. Genomic proximity alone cannot establish target regulation.")
if __name__=="__main__":
    check()
    plot()
