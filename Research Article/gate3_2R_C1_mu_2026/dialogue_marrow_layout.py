"""Replace only the overlapping legend layout on gallery page eight. Same source values."""
import sys
from pathlib import Path

import numpy as np
import pymupdf

from dialogue_gallery import RUNS, DULL, GREEN, GRID, COLORS, sheet, new, finish


def marrow(out):
    fig = sheet(8,"Marrow accessibility after balancing marker groups",
                "One lineage-negative marrow file per genotype. Marker groups describe accessibility patterns and do not identify clones.",6.1)
    a = fig.add_axes([.14,.225,.30,.465])
    b = fig.add_axes([.648,.225,.309,.465])
    groups = ["primitive","myeloid","lymphoid","erythroid","unassigned"]
    data = new("fragments","composition")
    base = data[(data.annotation == "markers1000") & (data.balance == "state")]
    a.set_title("A   Share of retained barcodes",loc="left")
    for i, lab in enumerate(["control","T3"]):
        y = np.arange(4,-1,-1)+(.5-i)*.325
        vec = base.loc[base.file==lab].set_index("state").share.reindex(groups).fillna(0)*100
        a.barh(y,vec,height=.30,color=COLORS[i],label=["Cre","T3"][i])
        for s, v in zip(y,vec):
            a.text(v+.75,s,f"{v:.1f}",va="center",fontsize=8.5)
    a.set_yticks(range(4,-1,-1),[x.capitalize() for x in groups])
    a.set_xlabel("Barcodes (%)",labelpad=8)
    a.set_xlim(0,base.share.max()*118+2)
    a.legend(ncol=2,frameon=False,loc="lower left",bbox_to_anchor=(0,1.155),fontsize=9)
    a.set_axisbelow(True)
    a.grid(axis="x",color=GRID,linewidth=.65)
    std = new("fragments","standardized")
    subdata = std[std.file=="T3"].set_index(["annotation","balance"])
    b.set_title("B   Difference in panel accessibility",loc="left")
    b.axvline(0, color=DULL, lw=.8)
    b.spines["left"].set_visible(False)
    xx = []
    for i, k in enumerate(["markers1000","fragments1000","markers4000"]):
        st = subdata.loc[(k,"state")]
        dp = subdata.loc[(k,"state + depth")]
        v = [st.observed_T3_minus_control, st.standardized_T3_minus_control, dp.standardized_T3_minus_control]
        xx.extend(v)
        for j,(mark,col) in enumerate(zip(["o","s","D"],[DULL,"#ab6b10",GREEN])):
            b.scatter(v[j],2-i+(.5-j*.5)*.37,marker=mark,s=42,color=col,
                      label=["Raw","Group","Group + depth"][j] if i==0 else None)
        for j, value in enumerate(v):
            shift = .060 if j == 0 else -.080 if j == 1 else .057
            b.text(value+shift, 2-i+(.5-j*.5)*.37, f"{value:.3f}", ha="center", va="center", fontsize=8)
        b.plot(v,2-i+np.array([.185,0,-.185]),lw=1,color=GRID,zorder=0)
    ext = max(abs(np.array(xx)))*1.18 or 1
    b.set_xlim(min(-.10*ext,min(xx)*1.30),max(.10*ext,max(xx)*1.18))
    b.set_ylim(-.6,2.55)
    b.set_yticks([2,1,0],["Distinct genes\n≥1k fragments","Marker hits\n≥1k fragments","Distinct genes\n≥4k fragments"])
    b.tick_params(pad=6)
    b.legend(ncol=3,frameon=False,fontsize=8,loc="lower left",bbox_to_anchor=(-.05,1.155),columnspacing=.7,handletextpad=.3)
    b.set_xlabel("T3 − Cre per 10,000 fragments",labelpad=8)
    finish(fig,out,"marrow",
           "A uses distinct marker genes and ≥1,000 autosomal fragments. Ambiguous barcodes remain unassigned. B compares mean signal at\n"
           "16 separate inflammatory promoters before and after equalizing group shares, then group and depth shares on common support.")



if __name__ == "__main__":
    output = Path(sys.argv[1])
    marrow(output)
    source = RUNS/"mu26d_gallery_v1/Mu_2026_gallery.pdf"
    with pymupdf.open(source) as original, pymupdf.open(output/"marrow.pdf") as updated, pymupdf.open() as doc:
        assert len(original) == 9 and len(updated) == 1
        doc.insert_pdf(original, from_page=0, to_page=6)
        doc.insert_pdf(updated)
        doc.insert_pdf(original, from_page=8, to_page=8)
        doc.set_toc(original.get_toc())
        doc.set_metadata({"title":original.metadata["title"]})
        doc.save(output/"Mu_2026_gallery.pdf", garbage=3, deflate=True)
