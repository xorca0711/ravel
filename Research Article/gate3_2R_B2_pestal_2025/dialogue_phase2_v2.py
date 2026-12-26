"""Recover lung abundance from original kallisto estimates. Compare a separate origin reference."""
from dialogue_common import *
import gzip
import re
import h5py


def recover():
    names={}
    with gzip.open(RAW/"GRCm38.gtf.gz","rt") as fp:
        for s in fp:
            if "\ttranscript\t" in s:
                at=dict(re.findall(r'(\w+) "([^"]+)"',s.split("\t")[8]))
                if "gene_name" in at:names[at["transcript_id"]]=at["gene_name"]
    profiles={}
    for acc,label in zip(range(8763481,8763485),["WTAM1","KOAM1","WTAM2","KOAM2"]):
        with h5py.File(RAW/f"GSM{acc}_KLF4{label}.h5") as h:
            n=h["est_counts"][:]
            e=h["aux/eff_lengths"][:]
            r=np.divide(n,e,where=e>0,out=np.zeros_like(n))
            idx=[names.get(t.decode().split(".")[0]) for t in h["aux/ids"][:]]
            profiles[label]=pd.Series(r*(1e6/r.sum()),index=idx).groupby(level=0).sum()
    x=pd.DataFrame(profiles)[["WTAM1","WTAM2","KOAM1","KOAM2"]]
    z=np.log2(x+1)
    y=lung().join(x,how="inner")
    diff=z.iloc[:,2:].mean(axis=1)-z.iloc[:,:2].mean(axis=1)
    assert np.allclose(y.Klf4_loss,diff.loc[y.index],atol=1e-7)
    ref=pd.read_table(RUN/"pestal_lung_v1/markers.tsv",index_col=0)
    assert np.allclose(x.loc[ref.index],ref[["KLF4"+v for v in x.columns]])
    return y


def main():
    y=recover()
    panel="Klf2 Klf4 Cebpb Pparg Car4 Perp Epcam Cpne5 Fcgr2b Mrc1 Cd74 Ctsk Itgax Siglecf Cd24a".split()
    save(y.loc[panel],"recovered",True)
    a=unique_symbols(pd.read_table(RAW/"GSE82158_shielded_chimera_norm_counts.txt.gz", index_col="Symbol"))
    assert a.index.str.startswith("ENSMUSG").all()
    lookup={}
    with gzip.open(RAW/"GRCm38.gtf.gz","rt") as h:
        for line in h:
            if "\tgene\t" in line:
                at=dict(re.findall(r'(\w+) "([^"]+)"',line.split("\t")[8]))
                if "gene_name" in at:lookup[at["gene_id"]]=at["gene_name"]
    keys=pd.DataFrame({"id":a.index,"gene":a.index.map(lookup)})
    keys["eligible"]=keys.gene.notna() & ~keys.gene.duplicated(keep=False)
    save(keys,"id_map")
    a.index=keys.gene
    a=unique_symbols(a)
    lb=[f"SH.B.{g}.{i}" for g in ["MoAM","TRAM"] for i in range(1,5)]
    a=a[lb]
    assert (a>=0).all().all()
    m=np.log2(a+1)
    contrast=lambda x:x[lb[:4]].mean(axis=1)-x[lb[4:]].mean(axis=1)
    a["origin"]=contrast(m)
    a["ref_mean"]=a[lb].mean(axis=1)
    a["stable"]=True
    for c in lb:
        reduced=m.copy()
        reduced[c]=np.nan
        a["stable"]&=np.sign(contrast(reduced))==np.sign(a.origin)
    excluded="Klf2 Klf4 Itgax Itgam Siglecf Cd24a Ptprc".split()
    ref=a.loc[(a.ref_mean>=10)&~a.index.isin(excluded)].copy()
    ref["direction"]=np.where(ref.origin>=0,"MoAM","TRAM")
    ref["selected"]=ref.stable & (ref.origin.abs()>=1)
    b=ref.join(y,how="left")
    b.index.name="gene"
    save(b,"origin_reference",True)
    joint=b.dropna(subset=["Klf4_loss"])
    assert len(joint)>0 and set(joint.direction)=={"MoAM","TRAM"}
    z=np.log2(joint[["WTAM1","WTAM2","KOAM1","KOAM2"]]+1)
    rows=[]
    for subset,x in [("all",joint),("stable_1",joint[joint.selected]),("stable_0.5",joint[joint.stable & (joint.origin.abs()>=.5)])]:
        for g,d in x.groupby("direction"):
            row=dict(subset=subset,reference=g,n=len(d),matched_sign=int((d.Klf4_loss*d.origin>0).sum()),
                     median_loss=d.Klf4_loss.median(),rho=rankcorr(x.Klf4_loss,x.origin))
            for col in z:
                v=z.loc[d.index].copy()
                v[col]=np.nan
                row["omit_"+col]=(v.iloc[:,2:].mean(axis=1)-v.iloc[:,:2].mean(axis=1)).median()
            rows.append(row)
    save(pd.DataFrame(rows),"origin_summary")
    f=plate("02   /   LUNG","Klf2 and alveolar markers in the four recovered libraries",
            "Each dot is one sorted LysM library. The adjacent panels use different sample sets and different expression scales.",6.4)
    ax=f.add_axes([.13,.205,.335,.52])
    genes="Klf2 Car4 Perp Epcam Cpne5 Fcgr2b Cebpb Pparg".split()
    for i,(g,r) in enumerate(y.loc[genes].iterrows()):
        for k,c in enumerate(z.columns):
            ax.scatter(np.log2(r[c]+1),i+[-.18,-.065,.065,.18][k],color=TEAL if k<2 else ORANGE,
                       marker="o" if k%2==0 else "D",s=34,label=c if not i else None)
    ax.invert_yaxis()
    ax.set_yticks(range(len(genes)),genes,fontstyle="italic")
    ax.grid(axis="x",color="#e0e8ee")
    ax.legend(frameon=False,ncol=2,fontsize=8,loc="lower right",bbox_to_anchor=(1.02,.98))
    ax.set_xlabel("log₂(TPM + 1)")
    ax=f.add_axes([.605,.205,.342,.52])
    ax.scatter(joint.origin,joint.Klf4_loss,s=3,color="#bbcad6",alpha=.35)
    for g,c in [("MoAM",ORANGE),("TRAM",TEAL)]:
        d=joint[joint.selected & (joint.direction==g)]
        ax.scatter(d.origin,d.Klf4_loss,s=12,alpha=.7,color=c,label=f"{g} higher  •  {len(d)}")
    ax.axhline(0,c=GREY,lw=.65)
    ax.axvline(0,c=GREY,lw=.65)
    ax.legend(ncol=2,fontsize=8,frameon=False,loc="lower center",bbox_to_anchor=(.5,1))
    ax.set_ylabel("Klf4 KO − WT  /  log₂(TPM + 1)")
    ax.set_xlabel("MoAM − TRAM  /  log₂(normalized count + 1)")
    finish(f,"lung","Color at right marks stable reference differences ≥1 in magnitude. Post-injury reference agreement cannot assign ancestry to Pestal cells.")
if __name__=="__main__":
    main()
