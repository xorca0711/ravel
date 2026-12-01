"""Reconstruct the deposited six-preparation Itpkb comparison."""
import argparse
import csv
from decimal import Decimal
import gzip
from pathlib import Path
import re
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAW = Path("raw_data/jo_2026")
MATRIX = "GSE336796_vehicle_vs_iono_TPM.csv.gz"
SOFT = "GSE336796_family.soft.gz"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    output = parser.parse_args().output
    with gzip.open(RAW / SOFT, "rt") as handle:
        blocks = dict(re.findall(r"(?ms)^\^SAMPLE = (GSM\d+)\n(.*?)(?=^\^|\Z)", handle.read()))
    samples = []
    for arm, first, prefix in (("vehicle", 9842575, "V"), ("ionomycin", 9842578, "I")):
        for index in range(3):
            gsm = f"GSM{first + index}"
            column = f"{prefix}{index + 1}"
            block = blocks[gsm]
            title = re.findall(r"(?m)^!Sample_title = (.*)$", block)
            mapping = re.findall(r"(?m)^!Sample_description = Column name in vehicle_vs_iono_TPM.csv: (.*)$", block)
            if (len(title) != 1 or f"WT mouse treated with {arm} for 22 hours" not in title[0]
                    or mapping != [column]):
                raise ValueError(f"Title or column mapping mismatch: {gsm}")
            samples.append((gsm, column, arm))
    with gzip.open(RAW / MATRIX, "rt", newline="") as handle:
        reader = csv.DictReader(handle)
        for column in [item[1] for item in samples] + ["symbol", "gene_id"]:
            if reader.fieldnames.count(column) != 1:
                raise ValueError(f"Missing or repeated column {column}")
        gene, = [row for row in reader if row["symbol"] == "Itpkb"]
    rows = [(gsm, col, arm, gene["gene_id"], Decimal(gene[col])) for gsm, col, arm in samples]
    if any(not value.is_finite() or value < 0 for *_, value in rows):
        raise ValueError("TPM outside valid domain")
    with (output / "values.tsv").open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["gsm", "matrix_column", "arm", "gene_id", "tpm"])
        writer.writerows(rows)
    fig, ax = plt.subplots(figsize=(5.4, 4.2), layout="constrained")
    means = {}
    with (output / "summary.tsv").open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["comparison", "n", "mean_or_difference_tpm", "min_tpm", "max_tpm"])
        for position, arm, color in [(0, "vehicle", "#3B6384"), (1, "ionomycin", "#AD542A")]:
            values = [row[-1] for row in rows if row[2] == arm]
            means[arm] = mean(values)
            writer.writerow([arm, len(values), means[arm], min(values), max(values)])
            ax.scatter([position - 0.06, position, position + 0.06], list(map(float, values)),
                       color=color, s=56, zorder=3)
            ax.hlines(float(means[arm]), position - 0.16, position + 0.16, color=color)
        writer.writerow(["ionomycin_minus_vehicle", "", means["ionomycin"] - means["vehicle"], "", ""])
    ax.set(xticks=[0, 1], xticklabels=["Vehicle", "Ionomycin"], xlim=(-0.45, 1.45),
           ylabel="Itpkb (TPM)", title="Mouse splenic NK cells at 22 hours")
    ax.set_ylim(bottom=0)
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(output / "itpkb.png", dpi=175)
    plt.close(fig)


if __name__ == "__main__":
    main()
