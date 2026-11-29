"""Validate deposited sparse MC38 matrices and summarize accession-level QC."""
import csv
import gzip
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.io import mmread
from threadpoolctl import threadpool_limits

deposits = Path("raw_data/ma25/deposits")
out = Path(sys.argv[1])
rows = []
fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.4), layout="constrained")
for gsm, label in (("GSM7496651", "SMTuACLYWT"), ("GSM7496652", "SMTuSCAPWT")):
    prefix = deposits / f"{gsm}_{label}"
    with gzip.open(f"{prefix}_features_002.tsv.gz", "rt") as source:
        features = list(csv.reader(source, delimiter="\t"))
    with gzip.open(f"{prefix}_barcodes_002.tsv.gz", "rt") as source:
        barcodes = [line.strip() for line in source]
    with threadpool_limits(limits=1):
        matrix = mmread(f"{prefix}_matrix_002.mtx.gz").tocsc()
    assert matrix.shape == (len(features), len(barcodes))
    assert len(set(barcodes)) == len(barcodes)
    assert np.issubdtype(matrix.dtype, np.integer) and np.all(matrix.data > 0)
    totals = np.asarray(matrix.sum(axis=0)).ravel()
    detected = np.diff(matrix.indptr)
    rows.append((gsm, label, *matrix.shape, matrix.nnz,
                 int(totals.sum()), float(np.median(totals)), float(np.median(detected))))
    for ax, values, axis_label in zip(axes, (totals, detected), ("UMIs per barcode", "Genes detected per barcode")):
        ax.hist(np.log10(1 + values), bins=np.linspace(0, 5, 51), histtype="step",
                linewidth=1.7, label=gsm)
        ax.set_xlabel(f"log₁₀(1 + {axis_label})")
        ax.set_ylabel("Barcodes")
    del matrix
axes[1].legend(frameon=False)
fig.suptitle("MC38 immune-cell deposit · GSE235195", fontweight="bold")
fig.savefig(out / "mc38_qc.png", dpi=175)
with (out / "mc38_summary.tsv").open("w", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(("gsm", "source_label", "features", "barcodes", "nonzero_entries",
                     "total_umis", "median_umis", "median_detected_genes"))
    writer.writerows(rows)
