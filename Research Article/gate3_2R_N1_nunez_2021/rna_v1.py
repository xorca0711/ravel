"""Descriptive library-level expression replay from deposited featureCounts data."""
import csv
import gzip
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path("raw_data/NU21")
HERE = Path(__file__).parent
SYMBOLS = ["ITGB1", "CD81", "CD151", "CLTA", "HIST2H2BE", "RAB11A",
           "HIST2H2AC", "HIST2H2AB", "BOLA1"]
out = Path(sys.argv[1])
annotation = {}
with gzip.open(ROOT / "gencode.v24lift37.annotation.gtf.gz", "rt") as source:
    for line in source:
        fields = line.split("\t")
        if len(fields) < 9 or fields[2] != "gene":
            continue
        symbol = re.search(r'gene_name "([^"]+)"', fields[8])[1]
        if symbol in SYMBOLS:
            gene = re.search(r'gene_id "([^"]+)"', fields[8])[1]
            if symbol in annotation:
                raise ValueError(f"Ambiguous annotation for {symbol}")
            annotation[symbol] = gene

samples = pd.read_csv(HERE / "rna_libraries.tsv", sep="\t")
library_rows, target_rows, estimates, genes = [], [], [], []
fig, axes = plt.subplots(3, 3, figsize=(11, 9), layout="constrained")
panels = iter(axes.ravel())
for matrix, rows in samples.groupby("matrix", sort=False):
    path = ROOT / f"GSE168012_RNAseq_{matrix}_read_counts.txt.gz"
    counts = pd.read_csv(path, sep="\t", index_col="Geneid").iloc[:, 5:]
    assert set(rows.column) == set(counts) and rows.column.is_unique and counts.index.is_unique
    assert np.issubdtype(counts.values.dtype, np.integer) and counts.min().min() >= 0
    for block, units in rows.groupby("block", sort=False):
        raw = counts[units.column]
        totals = raw.sum()
        assert (totals > 0).all()
        cpm = raw.div(totals) * 1e6
        for row in units.itertuples():
            library_rows.append((row.accession, row.column, block, row.day, row.arm,
                                 totals[row.column], (raw[row.column] > 0).sum(), path.name))
        for arm in units.arm.unique():
            if arm == "NT":
                continue
            test = units.loc[units.arm == arm, "column"].tolist()
            control = units.loc[units.arm == "NT", "column"].tolist()
            assert len(test) == len(control) == 2
            a, b = cpm[test].mean(axis=1), cpm[control].mean(axis=1)
            ratio = np.log2((a + .5) / (b + .5))
            keep = (a >= 1) | (b >= 1)
            for gene, left, right, delta, eligible in zip(raw.index, a, b, ratio, keep, strict=True):
                genes.append((block, arm, gene, left, right, delta, eligible))
            targets = [arm] if arm in annotation else (
                ["ITGB1", "CD81", "CD151"] if block == "WT" else [block])
            if arm == "HIST2H2BE":
                targets += ["HIST2H2AC", "HIST2H2AB", "BOLA1"]
            ax = next(panels)
            ax.scatter(np.log10((a[keep]+b[keep])/2+.5), ratio[keep],
                       s=2, alpha=.22, color="#506f86", rasterized=True)
            for symbol in targets:
                g = annotation[symbol]
                estimates.append((block, arm, symbol, g, a[g], b[g], ratio[g],
                                  int(keep.sum()), int((ratio[keep] <= -1).sum()),
                                  int((ratio[keep] >= 1).sum())))
                for row in units[units.arm.isin([arm, "NT"])].itertuples():
                    target_rows.append((block, arm, symbol, g, row.accession, row.arm,
                                        raw.at[g,row.column], cpm.at[g,row.column]))
                x = np.log10((a[g]+b[g])/2+.5)
                ax.scatter(x, ratio[g], color="#bc4d29", s=14)
                ax.annotate(symbol, (x, ratio[g]), xytext=(3, 4), textcoords="offset points",
                            fontsize=7)
            ax.axhline(0, color="#314554", linewidth=.5)
            ax.set_title(f"{block} · {arm} vs NT")
            ax.set_xlabel("log₁₀(mean CPM + 0.5)")
            ax.set_ylabel("log₂ CPM ratio")
fig.savefig(out / "rna.png", dpi=180)
for name, cols, records in [
    ("libraries", "accession column block day arm assigned_counts detected_genes matrix", library_rows),
    ("target_libraries", "block comparison symbol gene_id accession arm count CPM", target_rows),
    ("targets", "block comparison symbol gene_id mean_CPM mean_NT_CPM log2_ratio expressed down_2fold up_2fold", estimates),
    ("all_genes", "block comparison gene_id mean_CPM mean_NT_CPM log2_ratio expressed", genes),
]:
    pd.DataFrame(records, columns=cols.split()).to_csv(out / f"{name}.tsv", sep="\t", index=False)
