"""Keep the two withdrawal experiments and both overexpression contrasts separate."""
from dialogue_common import *


def main():
    genes="Timd4 Marco Olr1 Socs3 Dusp1 Ptpn6 Tlr9".split()
    context="Gata6 Rara Rarb Rarg Rxra".split()
    a=effects("transfer").join(effects("regulatory").drop(columns=["S2_author_lfc","S2_author_padj"]),how="outer")
    a=a.loc[genes+context].copy()
    for i in (1,2):
        b=pd.read_table(RUN/f"roberts17_b1_withdrawal_exp{i}_r84_v1/withdrawal.tsv",index_col="symbol")
        assert set(genes)==set(b.index) and len(b)==7
        a=a.join(b.drop(columns="experiment").add_prefix(f"withdrawal{i}_"))
    a.index.name="gene"
    cols=["withdrawal1_log2_difference","withdrawal2_log2_difference","WT_KO_day0",
          "WT_KO_day7","WT_KO_day7_without_GSM8763472","KLF2_EV","GATA6_EV"]
    assert a.loc[genes,cols].notna().all().all()
    save(a,"contrasts",True)
    f=plate("01   /   CAVITY","Clearance receptors and inflammatory regulators across experiments",
            "Each cell shows a separate log₂ expression contrast. Positive values favor the first condition in each label.",7.4)
    ax=f.add_axes([.117,.405,.838,.405])
    heat(ax,a.loc[genes,cols],["Culture − fresh\nRoberts 1","Culture − fresh\nRoberts 2","WT − KO\ninput","WT − KO\nday 7","WT − KO\nday 7, omit WT3","KLF2 − vector","GATA6 − vector"],genes)
    for v in [1.5,4.5]:ax.axvline(v,color="white",lw=4)
    for v in [2.5,5.5]:ax.axhline(v,color="white",lw=3)
    ax=f.add_axes([.117,.15,.838,.128])
    heat(ax,a.loc[context,["KLF2_EV","GATA6_EV"]].T,context,["KLF2 − vector","GATA6 − vector"])
    finish(f,"clearance","Roberts 60 h culture and Pestal Klf2 loss or overexpression use distinct preparations. Color saturates at ±3. RNA does not measure uptake.")
if __name__=="__main__":
    main()
