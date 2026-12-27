"""Redraw Pestal S6 on one absolute scale and replace only the last PDF page."""
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "analysis/lib"))
from figure_style_v1 import INK, COLORS, SHAPES, export, use_style

RUNS = Path("analysis/research/runs")
STEM = "Pe25_S06"
BOOK = "Pestal_gallery.pdf"
IDS = ["KLF4WTAM1", "KLF4WTAM2", "KLF4KOAM1", "KLF4KOAM2"]


def label_colour(rgb):
    """Use whichever of white or black gives greater luminance contrast."""
    values = np.asarray(rgb[:3])
    linear = np.where(values <= .04045, values/12.92, ((values+.055)/1.055)**2.4)
    luminance = linear @ [.2126, .7152, .0722]
    return "black" if luminance > .179 else "white"


def draw(folder):
    use_style()
    source = pd.read_csv(RUNS/"pestal_lung_v1"/"markers.tsv", sep="\t", index_col="gene")
    values = np.log2(1 + source[IDS])
    if values.shape != (12, 4) or not values.index.is_unique or not ((values >= 0) & (values <= 11)).all().all():
        raise ValueError("S6 expects 12 markers and four libraries, all finite inside the scale")
    fig = plt.figure(figsize=(9.7, 7.6))
    fig.text(.145, .937, "Alveolar macrophage RNA by library", size=13, weight="bold")
    ax = fig.add_axes([.145, .172, .69, .642])
    ax.set_xlim(0, 4)
    ax.set_ylim(12, 0)
    ax.set_yticks(np.arange(12)+.5, values.index, fontstyle="italic", fontsize=10, color=INK)
    ax.tick_params(length=0, pad=8)
    ax.set_xticks(np.arange(4)+.5, IDS, fontsize=9, color=INK)
    ax.xaxis.tick_top()
    ax.spines[:].set_visible(False)
    ramp = mpl.colormaps["YlGnBu"]
    norm = mpl.colors.Normalize(0, 11)
    mesh = ax.pcolormesh(values.to_numpy(), cmap=ramp, norm=norm, edgecolors="white", linewidth=.75)
    ax.axvline(2, color="white", lw=4)
    for i, name in enumerate(["Wild type", "Klf4 knockout"]):
        center = (i+.5)/2
        ax.text(center, 1.109, name, transform=ax.transAxes, ha="center", va="center",
                weight="bold", color=INK, size=10.5)
        ax.scatter(center-(.067 if i == 0 else .094), 1.109, color=COLORS[i],
                   marker=SHAPES[i], s=31, transform=ax.transAxes, clip_on=False)
    for (row, col), v in np.ndenumerate(values.to_numpy()):
        ax.text(col+.5, row+.5, f"{v:.2f}", ha="center", va="center", size=10.5,
                color=label_colour(ramp(norm(v))))
    cb = fig.colorbar(mesh, cax=fig.add_axes([.87, .172, .018, .642]), ticks=np.arange(12))
    cb.outline.set_visible(False)
    cb.set_label("log₂(gene TPM + 1)", labelpad=10)
    fig.text(.055, .055, "Fig. S6    Each column represents one RNA library. All 48 values use the same log₂(gene TPM + 1) scale.\n"
             "Library numbers identify samples within each genotype. They do not establish pairing or the number of independent mice.",
             size=9, linespacing=1.5)
    export(fig, folder, STEM)
    plt.close(fig)
    # Confirm that the searchable labels match the source at each cell centre.
    with pymupdf.open(folder/(STEM+".pdf")) as rendered:
        pg = rendered[0]
        for (i, j), v in np.ndenumerate(values.to_numpy()):
            x = pg.rect.width*(.145+.69*(j+.5)/4)
            y = pg.rect.height*(1-.814+.642*(i+.5)/12)
            label = pg.get_text(clip=pymupdf.Rect(x-23,y-11,x+23,y+11)).strip()
            if label != f"{v:.2f}":
                raise ValueError(f"S6 label mismatch in {values.index[i]}, {IDS[j]}")


def replace_last(folder):
    with pymupdf.open(RUNS/"pe25_standard_d_v1"/BOOK) as original, \
            pymupdf.open(folder/(STEM+".pdf")) as replacement, pymupdf.open() as revised:
        toc = original.get_toc()
        if len(original) != 18 or toc[-1] != [1,"Pe25 S06",18]:
            raise ValueError("The original Pestal book must end with S6")
        revised.insert_pdf(original, from_page=0, to_page=16)
        revised.insert_pdf(replacement)
        revised.set_toc(toc)
        revised.set_metadata({"title": original.metadata["title"]})
        revised.save(folder/BOOK, garbage=4, deflate=True)
        with pymupdf.open(folder/BOOK) as check:
            if check.get_toc() != toc or len(check) != 18:
                raise ValueError("Unexpected change to page order")
            for i in range(17):
                if check[i].get_pixmap().digest != original[i].get_pixmap().digest:
                    raise ValueError(f"Unexpected visible change on page {i+1}")
            if check[-1].get_pixmap().digest != replacement[0].get_pixmap().digest:
                raise ValueError("Final page does not match S6")


if __name__ == "__main__":
    output = Path(sys.argv[1])
    draw(output)
    replace_last(output)
