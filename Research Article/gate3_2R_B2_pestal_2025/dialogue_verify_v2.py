"""Numerical checks using the same source observations. No new biological analysis."""
from dialogue_common import *
from collections import defaultdict
from bisect import bisect_left,bisect_right
from math import log2
import shutil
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
    z=pd.read_table(OUT/"joined.tsv",index_col="gene")
    assert z.Klf4_loss.notna().all()
    # The detail marker panel and common-universe sensitivity must retain their rows.
    panel=result("detail_v1","markers").set_index("gene")
    np.testing.assert_allclose(panel,z.loc[panel.index,panel.columns])
    assert set(z[z.panel].index)==set(panel.index)
    old=result("phase4_v1","joined").set_index("gene")
    assert set(old.index)-set(z.index)==set(old[old.Klf4_loss.isna()].index)
    assert not (set(old.index)-set(z.index)) & set(joint.index)
    counts=pd.read_csv(RAW/"GSE173970_RNAseq_samples_gene_counts.csv.gz",index_col=0).set_index("gene_name")
    assert list(counts.columns[:12])==[f"Cebpb{s}_{j}" for s in ["WT","KOCD11blow","KOCD11bhigh"] for j in range(1,5)]
    vals=counts.iloc[:,:12].to_numpy()
    pos=counts.index.isin(z.index)
    x=vals[pos]*1e6/np.sum(vals,axis=0)+1
    idx=counts.index[pos]
    assert idx.is_unique and len(idx)==len(z)
    out=pd.read_table(OUT/"concordance.tsv")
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



def main():
    x=pd.read_csv(RAW/"GSE173970_RNAseq_samples_gene_counts.csv.gz",index_col=0)
    groups=[[prefix+"_"+str(i) for i in range(1,5)] for prefix in
            ["CebpbWT","CebpbKOCD11blow","CebpbKOCD11bhigh"]]
    cols=sum(groups,[])
    counts=x.set_index("gene_name")[cols].astype(float)
    assert counts.notna().all().all() and (counts>=0).all().all()
    # Compute each library denominator before restricting to unambiguous gene symbols.
    cpm=unique_symbols(counts*1e6/counts.sum())
    keep=(cpm>=1).sum(axis=1)>=4
    y=lung()
    a=y.join(cpm[keep],how="inner")
    save(a[a.Klf4_loss.isna()].reset_index()[["gene"]],"missing")
    a=a.dropna(subset=["Klf4_loss"])
    a.index.name="gene"
    marker="Car4 Perp Epcam Cpne5 Fcgr2b Mrc1 Cd74 Ctsk Itgax Siglecf Cd24a Pparg Itgam Marco Fabp4 Abcg1 Abca1 Lpl Ear1 Ear2 Chil3 Lyz2 Mertk Cd68 Klf2 Klf4 Cebpb Ptprc".split()
    a["panel"]=a.index.isin(marker)
    rows=[]
    for stratum,k in [("low",1),("high",2)]:
        wt,ko=groups[0],groups[k]
        z=np.log2(a[wt+ko]+1)
        change=lambda m:m[ko].mean(axis=1)-m[wt].mean(axis=1)
        delta=change(z)
        a[stratum]=delta
        # Retain sensitivity to removal of any one reference library.
        loo=pd.DataFrame({c:change(z.assign(**{c:np.nan})) for c in z})
        a[stratum+"_range_min"]=loo.min(axis=1)
        a[stratum+"_range_max"]=loo.max(axis=1)
        stable=(np.sign(loo).eq(np.sign(delta),axis=0)).all(axis=1)
        a[stratum+"_selected"]=stable & (delta.abs()>=1)
        for name,sel in [("eligible",a.panel|~a.panel),("excluding_panel",~a.panel),
                         ("WT_CPM_ge5",a[wt].mean(axis=1)>=5),("panel_only",a.panel)]:
            b=a[sel]
            for label,side in [("all",sel),("higher",a[stratum+"_selected"]&(delta>0)),
                               ("lower",a[stratum+"_selected"]&(delta<0))]:
                d=a[sel & side]
                rhos=[rankcorr(loo.loc[b.index,c],b.Klf4_loss) for c in z]
                rows.append(dict(stratum=stratum,universe=name,response=label,n=len(d),
                         same_sign=int((d.Klf4_loss*d[stratum]>0).sum()),
                         median_Klf4_loss=d.Klf4_loss.median(),rho=rankcorr(b[stratum],b.Klf4_loss),
                         min_omit_rho=min(rhos),max_omit_rho=max(rhos),
                         author_rho=rankcorr(b[stratum],-b.S5_author_lfc)))
    save(a,"joined",True)
    save(pd.DataFrame(rows),"concordance")
    f=plate("04   /   LUNG","Do Klf4 and Cebpb loss shift the same genes?",
           "Each point represents one gene. Both Cebpb contrasts use the same four WT libraries. Pestal’s comparison is shared across panels.",6.35)
    limit=1.06*a[["low","high","Klf4_loss"]].abs().max().max()
    for j,g in enumerate(["low","high"]):
        ax=f.add_axes([.094+.46*j,.2,.384,.50])
        for ispanel,col in [(False,BLUE),(True,ORANGE)]:
            d=a[a.panel==ispanel]
            ax.scatter(d[g],d.Klf4_loss,color=col,s=23 if ispanel else 4,alpha=.82 if ispanel else .16,linewidths=0)
        for m in ["Pparg","Car4","Cebpb","Klf2"]:
            if m in a.index:
                ax.annotate(m,(a.at[m,g],a.at[m,"Klf4_loss"]),xytext=(4,4),textcoords="offset points",fontsize=8,
                            bbox=dict(facecolor="white",alpha=.82,edgecolor="none",pad=.3))
        ax.set(xlim=(-limit,limit),ylim=(-limit,limit))
        ax.axhline(0,color=GREY,lw=.6)
        ax.axvline(0,color=GREY,lw=.6)
        ax.set_title(f"CD11b-{g} KO vs WT    /    rank ρ = {rankcorr(a[g],a.Klf4_loss):.2f}",fontsize=11)
        ax.set_xlabel("Cebpb KO − WT  /  log₂(CPM + 1)")
        if not j:ax.set_ylabel("Klf4 KO − WT  /  log₂(TPM + 1)")
    finish(f,"convergence",f"Orange marks {int(a.panel.sum())} prespecified markers and regulators among {len(a):,} genes. Shared expression changes can reflect maturation or selection.")

if __name__=="__main__":
    main()
    check()
    plot()
    shutil.copyfile(RAW/"failed_verify_v1/receipt.json",OUT/"failed_receipt.json")
