"""Pe25-P01. Shared presentation and lossless tabulation for the dialogue runs."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

RAW = Path("raw_data/barton")
RUN = Path("analysis/research/runs")
OUT = Path(sys.argv[1])
INK, TEAL, ORANGE, GREY, BLUE = "#132f45", "#007e78", "#b34b26", "#486279", "#3261a0"
DIV = LinearSegmentedColormap.from_list("direction", [ORANGE, "#f9d6be", "#f5f7f8", "#c0e5dc", TEAL])
mpl.rcParams.update({"font.size": 10, "font.family":"DejaVu Sans", "text.color":INK,
    "axes.labelcolor":INK, "xtick.color":GREY, "ytick.color":INK, "axes.edgecolor":"#d5dfe7",
    "axes.spines.right":False, "axes.spines.top":False, "axes.spines.left":False,
    "axes.titleweight":"bold", "axes.titlelocation":"left", "axes.titlepad":12,
    "xtick.major.size":3, "ytick.major.size":0, "axes.axisbelow":True})


def save(table, stem, index=False):
    table.to_csv(OUT / (stem+".tsv"), sep="\t", index=index, na_rep="NA", lineterminator="\n")


def plate(k, title, caption, height=6):
    f=plt.figure(figsize=(12,height), facecolor="white")
    for h,s,sz,col,w in [(.32,"PESTAL ET AL.    /    EXPLORATORY ANALYSIS     •     "+k,9,TEAL,"bold"),
                         (.72,title,17,INK,"bold"),(1.04,caption,10,GREY,"normal")]:
        f.text(.048,1-h/height,s,fontsize=sz,color=col,weight=w)
    return f


def finish(f, stem, foot):
    f.text(.048,.041,foot,fontsize=9,color=GREY,linespacing=1.5)
    f.savefig(OUT/(stem+".png"),dpi=170,facecolor="white")
    plt.close(f)


def heat(ax, values, x, y, cap=3):
    a=np.asarray(values,float)
    ax.imshow(a,aspect="auto",cmap=DIV,vmin=-cap,vmax=cap)
    ax.set_yticks(range(len(y)),y,fontstyle="italic")
    ax.set_xticks(range(len(x)),x,fontsize=9)
    ax.tick_params(axis="x",bottom=False,pad=7)
    for (i,j),v in np.ndenumerate(a):
        ax.text(j,i,"—" if np.isnan(v) else f"{v:+.2f}",ha="center",va="center",
                fontsize=9,color="white" if abs(v)>cap*.82 else INK)
    ax.spines["bottom"].set_visible(False)


def effects(group):
    return pd.read_table(RUN/f"pestal_{group}_v1/effects.tsv",index_col=0)


def lung():
    a=effects("lung").rename(columns={"WT_KO":"pestal_wt_minus_ko"})
    a["Klf4_loss"]=-a.pestal_wt_minus_ko
    return a


def unique_symbols(x):
    x=x.loc[x.index.notna() & ~x.index.duplicated(keep=False)]
    return x.dropna().astype(float)


def rankcorr(a,b):
    return a.rank().corr(b.rank())
