"""Post-exposure checks. Keep phase results intact, including nulls and unmatched loci."""
from dialogue_common import *
from dialogue_phase3 import intervals, overlaps


def data(i,f):
    v=2 if i==2 else 1
    return pd.read_table(RUN/f"pestal_dialogue_phase{i}_v{v}/{f}.tsv")


def sensitivity():
    a=data(2,"origin_reference").set_index("gene")
    b=data(4,"joined").set_index("gene")
    rows=[]
    for t in [0,1,5]:
        sub=a[a[["WTAM1","WTAM2","KOAM1","KOAM2"]].ge(t).all(axis=1)].dropna(subset=["Klf4_loss"])
        for col,frame in [("origin",sub),("low",b.loc[b.index.intersection(sub.index)]),
                          ("high",b.loc[b.index.intersection(sub.index)])]:
            rows.append(dict(min_tpm=t,comparison=col,n=len(frame),rho=rankcorr(frame[col],frame.Klf4_loss)))
    save(pd.DataFrame(rows),"detection")
    # Use the full prespecified marker panel common to Pestal and Dörr.
    sel=b[b.panel].sort_values("Klf4_loss")
    save(sel[["Klf4_loss","low","high"]],"markers",True)
    f=plate("04   /   MARKER DETAIL","Which lung markers change together after factor loss?",
         "Within-study knockout minus control. The rows cover all jointly eligible genes in the marker panel, ordered by the Klf4 difference.",7.55)
    for j,chunk in enumerate(np.array_split(np.arange(len(sel)),2)):
        z=sel.iloc[chunk]
        heat(f.add_axes([.135+.465*j,.173+.637*(1-len(z)/14),.34,.637*len(z)/14]),z[["Klf4_loss","low","high"]],
             ["Klf4 KO","Cebpb KO\nCD11b-low","Cebpb KO\nCD11b-high"],z.index,5)
    finish(f,"markers","Klf4 uses log₂(TPM + 1) and Cebpb uses log₂(CPM + 1). Compare direction across studies. Color saturates at ±5. Groups share controls.")


def local():
    d=data(3,"pairs")
    h=intervals("GSM1533892_LPM.H3K4me2.notx.C57BL6.regions.txt.gz")
    u=intervals("GSM1533894_LPM.PU.1.notx.C57BL6.peaks.txt.gz")
    # Stronger control for the first candidate position in the 200 bp grid.
    keep=pd.Series(False,index=d.index)
    for c,g in d.groupby("chrom"):
        x=h[c]
        ok=np.ones(len(g),bool)
        for k in ["","_control"]:
            j=np.searchsorted(x[:,0],g["start"+k],side="right")-1
            ok&=(j>=0)&(np.maximum.accumulate(x[:,1])[j]>=g["end"+k].values)
        keep.loc[g.index]=ok
    rows=[]
    for label,mask in [("all",d.eligible),("interior",keep),("interior_distal",keep & (d.dist>=2000)),
                       ("interior_proximal",keep & (d.dist<2000))]:
        s=d[mask]
        rows.append(dict(group=label,n=len(s),hits=s.pu1.sum(),control_hits=s.pu1_control.sum(),
            difference_pp=100*(s.pu1.mean()-s.pu1_control.mean())))
    save(pd.DataFrame(rows),"interior")
    p=data(3,"peaks")
    save(p.groupby(["status","usable","marked","eligible","matched"],dropna=False).size().reset_index(name="n"),"flow")
    p.index=p.chrom.str.slice(3)+":"+p.mm39_l.astype(str)+"-"+p.mm39_r.astype(str)
    assert p.index.is_unique
    gene=effects("regulatory")
    symbols="Gata6 Rara Rarb Rarg Rxra Cebpb Bhlhe40 Timd4 Icam2 Mafb".split()
    records=[]
    summary=[]
    for sym in symbols:
        row=gene.loc[sym]
        ids=row.coordinates.split(";") if row.overlap else []
        assert len(ids)==row.overlap
        mapped=full=center=0
        for key in ids:
            q=p.loc[key]
            hit=np.nan
            if q.status=="reciprocal":
                mapped+=1
                l=int(q.mm10_l)
                r=l+int(q.mm39_r-q.mm39_l)
                hit=int(overlaps(u[q.chrom],np.array([l]),np.array([r]))[0])
                full+=hit
                center+=int(q.pu1)
            records.append(dict(gene=sym,mm39=key,peak_id=q.id,status=q.status,full_hit=hit,
                                center_hit=q.pu1,matched=q.matched))
        summary.append(dict(gene=sym,peaks=len(ids),mapped=mapped,full=full,central=center))
    save(pd.DataFrame(records),"loci")
    b=pd.DataFrame(summary)
    save(b,"locus_summary")
    f=plate("03   /   LOCUS DETAIL","Where do the called intervals intersect PU.1?",
            "Each row uses the archived gene body and ±2 kb TSS rule. A PU.1 hit anywhere in a long peak can be absent near its center.",6.7)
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
    finish(f,"loci","Window and full-peak counts use the same KLF2 calls. Genomic proximity alone cannot establish target regulation.")
if __name__=="__main__":
    sensitivity()
    local()
