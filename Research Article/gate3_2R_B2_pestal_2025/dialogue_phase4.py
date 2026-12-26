"""Comparison to Cebpb deficiency within each reported adult BAL stratum."""
from dialogue_common import *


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
