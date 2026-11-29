"""Render the author-processed screen and thresholded APEX2 supplements."""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FACTORS = ("WTAP", "VIRMA", "ZC3H13", "METTL3", "METTL14", "YTHDC1", "YTHDC2",
           "YTHDF1", "YTHDF2", "YTHDF3", "FTO", "ALKBH5",
           "SETDB1", "TRIM28", "ZNF10", "DNMT1", "DNMT3A", "DNMT3B", "DNMT3L")
APEX_FACTORS = FACTORS + ("RBM15", "RBM15B", "UHRF1", "SIN3A", "HDAC2", "KDM1A", "CBX5")
NUMBER = re.compile(r"[+−-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?")
BOUNDARIES = {1: (116, 217, 280), 2: (120, 187, 254), 3: (120, 187),
              4: (120, 187), 5: (120, 203)}
APEX_LABELS = ("S3 · 24 h, N-terminal", "S4 · 24 h, C-terminal", "S5 · 48 h, N-terminal*")


def read_pdf(path, table):
    """Read original glyphs by baseline and column, including touching cells."""
    with fitz.open(path) as document:
        for page_number, page in enumerate(document, 1):
            rows = defaultdict(lambda: [""] * (len(BOUNDARIES[table]) + 1))
            for block in page.get_text("rawdict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        for char in span["chars"]:
                            x, y = char["origin"]
                            column = sum(x >= edge - 0.15 for edge in BOUNDARIES[table])
                            rows[round(y, 2)][column] += char["c"]
            for row_number, cells in sorted(rows.items()):
                cells = [cell.strip().replace("−", "-") for cell in cells]
                if table == 2 and page_number >= 436:
                    cells = [cells[0], "".join(cells[1:]), "", ""]
                has_scores = all(NUMBER.fullmatch(value) for value in cells[-2:])
                if table <= 2:
                    if not cells[0].startswith(f"Lib{'AB'[table - 1]}_"):
                        continue
                    if not cells[1] or (not has_scores and any(cells[-2:])):
                        raise ValueError((table, page_number, row_number, cells))
                elif not has_scores:
                    continue
                yield (f"S{table}", page_number, row_number, *cells)


def write_tsv(path, headings, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(headings)
        writer.writerows(rows)


def screen_plot(screen, destination):
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), sharex=True, sharey=True)
    for ax, table in zip(axes, ("S1", "S2")):
        rows = [r for r in screen if r[0] == table and r[-1]]
        control = [r for r in rows if "NO_SITE" in r[4]]
        ax.scatter([float(r[5]) for r in rows], [float(r[6]) for r in rows],
                   s=3, c="#41687f", alpha=.18, rasterized=True, label="All scored rows")
        if control:
            ax.scatter([float(r[5]) for r in control], [float(r[6]) for r in control],
                       s=6, c="#bd9b63", alpha=.35, label="No-site rows")
        ax.axline((0, 0), slope=1, color="#637079", lw=.8, ls="--")
        for _, _, _, _, gene, i, off in rows:
            if gene in FACTORS:
                ax.scatter(float(i), float(off), c="#a63154", s=13, zorder=4)
        ax.set_title(f"{table} · Humagne {'A' if table == 'S1' else 'B'} · {len(rows):,} scored")
        ax.set_xlabel("CRISPRi log₂ enrichment")
        ax.grid(alpha=.12)
    axes[0].set_ylabel("CRISPRoff log₂ enrichment")
    axes[0].legend(loc="lower right", frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(destination, dpi=180)
    plt.close(fig)


def effects_plot(screen, destination):
    selected = {(r[0], r[4]): float(r[6]) - float(r[5])
                for r in screen if r[4] in FACTORS and r[-1]}
    fig, ax = plt.subplots(figsize=(7.4, 7))
    for table, offset, color in (("S1", -.14, "#127377"), ("S2", .14, "#a63154")):
        points = [(selected[table, gene], i + offset) for i, gene in enumerate(FACTORS)
                  if (table, gene) in selected]
        ax.scatter(*zip(*points), label=table, color=color)
    ax.set_yticks(range(len(FACTORS)), FACTORS)
    ax.invert_yaxis()
    ax.axvline(0, color="#637079", ls="--", lw=.9)
    ax.set_xlabel("CRISPRoff − CRISPRi log₂ enrichment")
    ax.grid(axis="y", alpha=.15)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(destination, dpi=180)
    plt.close(fig)


def apex_plot(apex, destination):
    selected = {(r[0], r[3]): float(r[4]) for r in apex}
    genes = [gene for gene in APEX_FACTORS if any((f"S{n}", gene) in selected for n in (3, 4, 5))]
    matrix = np.asarray([[selected.get((f"S{n}", gene), np.nan) for n in (3, 4, 5)]
                         for gene in genes])
    fig, ax = plt.subplots(figsize=(8, 6))
    cmap = plt.colormaps["viridis"].with_extremes(bad="#e9ecef")
    image = ax.imshow(matrix, vmin=0, cmap=cmap, aspect="auto")
    for (y, x), value in np.ndenumerate(matrix):
        ax.text(x, y, "·" if np.isnan(value) else f"{value:.2f}", ha="center", va="center",
                color="white" if 0 <= value < 5 else "#222222")
    ax.set_xticks(range(3), APEX_LABELS, rotation=14, ha="right")
    ax.set_yticks(range(len(genes)), genes)
    fig.colorbar(image, ax=ax, label="Author APEX2 log₂ fold change")
    fig.tight_layout()
    fig.savefig(destination, dpi=180)
    plt.close(fig)


def apex_rank_plot(apex, destination):
    fig, axes = plt.subplots(1, 3, figsize=(11, 4.2))
    for n, (ax, label) in enumerate(zip(axes, APEX_LABELS), 3):
        rows = sorted((r for r in apex if r[0] == f"S{n}"),
                      key=lambda r: float(r[4]), reverse=True)
        ranks = list(range(1, len(rows) + 1))
        scores = [float(r[4]) for r in rows]
        ax.scatter(ranks, scores, color="#41687f", s=7, alpha=.7)
        marked = [i for i, r in enumerate(rows) if r[3] in APEX_FACTORS]
        ax.scatter([ranks[i] for i in marked], [scores[i] for i in marked],
                   color="#a63154", s=15)
        ax.set_title(label)
        ax.set_xlabel("Rank among released hits")
        ax.grid(alpha=.12)
    axes[0].set_ylabel("Author APEX2 log₂ fold change")
    fig.tight_layout()
    fig.savefig(destination, dpi=180)
    plt.close(fig)


def main(source, output):
    screen = [r for n in (1, 2) for r in read_pdf(source / f"media-{n}.pdf", n)]
    apex = [r for n in (3, 4, 5) for r in read_pdf(source / f"media-{n}.pdf", n)]
    write_tsv(output / "screen.tsv", ("table", "pdf_page", "baseline_pt", "sgrna_visible",
              "gene", "crispri_log2fc", "crisproff_log2fc"), screen)
    write_tsv(output / "apex.tsv", ("table", "pdf_page", "baseline_pt", "gene",
              "log2fc", "negative_log10_p"), apex)
    write_tsv(output / "screen_factors.tsv", ("table", "gene", "crispri_log2fc",
              "crisproff_log2fc", "off_minus_i"), ((r[0], *r[4:],
              f"{float(r[6]) - float(r[5]):.9g}") for r in screen if r[4] in FACTORS and r[-1]))
    for table in ("S1", "S2", "S3", "S4", "S5"):
        rows = [r for r in screen + apex if r[0] == table]
        print(table, "rows", len(rows), "scored", sum(bool(r[-1]) for r in rows))
    screen_plot(screen, output / "screen.png")
    effects_plot(screen, output / "screen_factors.png")
    apex_plot(apex, output / "apex.png")
    apex_rank_plot(apex, output / "apex_rank.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
