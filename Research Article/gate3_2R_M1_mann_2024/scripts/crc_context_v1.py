"""Summarize deposited colorectal tumor Smart-seq2 TPM by sample and author cluster."""
import argparse
import csv
import gzip
import math
from pathlib import Path
from statistics import mean, median

GENES = ("PRKCH", "PRKCQ")
CLUSTERS = ("hT15_CD8-GZMK", "hT18_CD8-LAYN")


def write(path, header, rows):
    with path.open("x", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main(meta, matrix, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    with gzip.open(meta, "rt") as stream:
        selected = [r for r in csv.DictReader(stream, delimiter="\t")
                    if r["Tissue"] == "T" and r["Platform"] == "Smart-seq2"
                    and r["Sub_Cluster"] in CLUSTERS]
    cells = {r["CellName"]: (r["Sample"], r["Sub_Cluster"]) for r in selected}
    if len(cells) != len(selected):
        raise ValueError("Duplicated cell names in metadata")
    with gzip.open(matrix, "rt") as stream:
        names = next(stream).replace('"', "").split()
        if len(set(names)) != len(names) or cells.keys() - set(names):
            raise ValueError("Non-unique expression columns or missing selected cells")
        keep = [(i, name) for i, name in enumerate(names) if name in cells]
        records = {}
        for row in stream:
            key = row.split(maxsplit=1)[0].strip('"')
            if key not in GENES:
                continue
            values = row.split()[1:]
            if key in records or len(values) != len(names):
                raise ValueError("Duplicate gene or mismatched expression columns")
            records[key] = {name: float(values[i]) for i, name in keep}
    if set(records) != set(GENES):
        raise ValueError("Expected both gene rows")

    groups = {}
    observations = []
    for gene, values in sorted(records.items()):
        for cell, tpm in sorted(values.items()):
            if not math.isfinite(tpm) or tpm < 0:
                raise ValueError("Invalid TPM")
            sample, cluster = cells[cell]
            observations.append((gene, sample, cluster, cell, tpm))
            groups.setdefault((gene, sample, cluster), []).append(tpm)

    write(out / "cell_values.tsv", ("gene", "sample", "cluster", "cell", "TPM"), observations)
    summaries = {key: (len(vals), mean(math.log2(1 + v) for v in vals),
                       mean(v > 0 for v in vals)) for key, vals in groups.items()}
    write(out / "sample_summary.tsv", ("gene", "sample", "cluster", "n_cells",
          "mean_log2_1p_TPM", "detected_fraction"),
          ((*key, *summary) for key, summary in sorted(summaries.items())))

    contrasts = []
    fig, axes = plt.subplots(1, 2, figsize=(8.5, 4.1), sharey=True, layout="constrained")
    for ax, gene in zip(axes, GENES, strict=True):
        samples = sorted({s for g, s, _ in summaries if g == gene})
        pairs = []
        for sample in samples:
            a, b = (summaries.get((gene, sample, cluster)) for cluster in CLUSTERS)
            status = "paired" if a and b else "missing_cluster"
            delta = b[1] - a[1] if a and b else ""
            contrasts.append((gene, sample, a[0] if a else 0, b[0] if b else 0, delta, status))
            if a and b:
                pairs.append(delta)
                ax.plot((0, 1), (a[1], b[1]), color="#7F9CA4", marker="o", alpha=.72)
        if not pairs:
            raise ValueError("No samples contain both clusters")
        ax.set_title(f"{gene} · {len(pairs)} paired samples")
        ax.set_xticks((0, 1), ("CD8-GZMK", "CD8-LAYN"))
        ax.text(.05, .95, f"Median paired difference {median(pairs):+.2f}",
                transform=ax.transAxes, va="top", fontsize=9)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("Sample mean log₂(1 + TPM)")
    fig.suptitle("Colorectal tumor CD8 T cells · GSE146771", fontweight="bold")
    fig.savefig(out / "crc_paired_tpm.png", dpi=180)
    plt.close(fig)
    write(out / "paired_contrasts.tsv", ("gene", "sample", "n_GZMK", "n_LAYN",
          "LAYN_minus_GZMK", "status"), contrasts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("metadata", "matrix", "output"):
        parser.add_argument(name, type=Path)
    main(*vars(parser.parse_args()).values())
