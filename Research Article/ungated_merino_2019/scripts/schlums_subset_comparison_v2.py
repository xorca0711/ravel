"""Compare exact promoter CpGs between two donor-paired human NK contrasts."""
import argparse
import csv
import gzip
from pathlib import Path
from statistics import median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


SOURCE = Path("raw_data/schlums_2015/GSE66562_series_matrix.txt.gz")
MERINO = Path("analysis/research/runs/merino19_promoter_v1/sites.tsv")
GENES = ("PDCD1", "LAG3", "TIGIT")
# Adaptive and canonical samples, respectively. Titles are checked independently.
PAIRS = {1: ("GSM1624998", "GSM1624995"), 2: ("GSM1625003", "GSM1625002"),
         3: ("GSM1625006", "GSM1625009")}


def matrix_rows(targets):
    values = {}
    columns = None
    with gzip.open(SOURCE, "rt", encoding="utf-8") as handle:
        for line in handle:
            if line.startswith(("!Sample_title", "!Sample_geo_accession", '"ID_REF"')):
                fields = next(csv.reader([line], delimiter="\t"))
                if fields[0] == "!Sample_title":
                    titles = fields[1:]
                elif fields[0] == "!Sample_geo_accession":
                    accessions = fields[1:]
                else:
                    if fields[1:] != accessions or len(titles) != len(accessions):
                        raise ValueError("GEO headers disagree")
                    columns = {}
                    for donor, pair in PAIRS.items():
                        for gsm, label in zip(pair, ("EAT-2- adaptive", "EAT-2+ canonical")):
                            index = accessions.index(gsm)
                            expected = f"genomic DNA from Donor {donor} CD3-CD56+CD57+{label} NK cells"
                            if accessions.count(gsm) != 1 or titles[index] != expected:
                                raise ValueError(f"Unqualified donor or subset for {gsm}")
                            columns[gsm] = index + 1
            probe = line.partition("\t")[0].strip('"')
            if probe in targets:
                if columns is None or probe in values:
                    raise ValueError(f"Missing header or duplicate probe: {probe}")
                fields = line.rstrip("\r\n").split("\t")
                beta = {gsm: float(fields[index]) for gsm, index in columns.items()}
                if not all(0 <= value <= 1 for value in beta.values()):
                    raise ValueError(f"Invalid beta value for {probe}")
                values[probe] = beta
    return values


def write_rows(path, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def agreement(first, second):
    if first == 0 or second == 0:
        return "zero"
    return "same" if (first > 0) == (second > 0) else "opposite"


def plot(output, sites, paired):
    fig, axes = plt.subplots(1, 3, figsize=(12, 5.8), sharex=True, layout="constrained")
    for ax, gene in zip(axes, GENES):
        selected = [row for row in sites if row["gene"] == gene and row["coverage"] == "shared"]
        for y, row in enumerate(selected):
            a, b = row["merino_pp"], row["schlums_pp"]
            ax.plot([a, b], [y, y], color="#b8bec4", linewidth=1.2, zorder=1)
            for i, donor in enumerate(paired[row["probe"]]):
                ax.scatter(donor, y + (i-1)*0.105, s=15, color="#a1a9b2", zorder=2)
            ax.scatter(a, y, marker="s", color="#14655f", s=32, zorder=3)
            ax.scatter(b, y, marker="D", facecolors="none", edgecolors="#ad4b16",
                       linewidths=1.6, s=54, zorder=4)
        ax.axvline(0, color="#68717b", linestyle=":", zorder=0)
        ax.set_yticks(range(len(selected)), [r["probe"] for r in selected], fontsize=8)
        ax.set_ylim(len(selected)-0.4, -0.6)
        ax.set_title(gene, fontstyle="italic", loc="left")
        ax.spines[["top","right","left"]].set_visible(False)
        ax.tick_params(axis="y", length=0)
    legend = [Line2D([], [], marker=m, color=c, markerfacecolor=fill, linestyle="none", label=label)
              for m, c, fill, label in [
                  ("s", "#14655f", "#14655f", "Merino: stimulated − isotype (7-donor median)"),
                  ("D", "#ad4b16", "none", "Schlums: adaptive − canonical (3-donor median)"),
                  ("o", "#a1a9b2", "#a1a9b2", "Schlums individual donors")]]
    fig.legend(handles=legend, loc="outside lower center", ncol=2, frameon=False, fontsize=9)
    fig.suptitle("Paired methylation differences at shared NK-cell promoter CpGs", fontsize=16)
    fig.supxlabel("Methylation difference (percentage points)", fontsize=11)
    fig.savefig(output / "subset_comparison.png", dpi=170, bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    with MERINO.open(encoding="utf-8") as handle:
        targets = list(csv.DictReader(handle, delimiter="\t"))
    unique = {r["probe"] for r in targets}
    if len(unique) != len(targets) or len(unique) != 22:
        raise ValueError("Merino inventory changed")
    values = matrix_rows(unique)
    sites, donors, paired = [], [], {}
    for target in targets:
        gene, probe = target["gene"], target["probe"]
        row = dict(gene=gene, probe=probe, merino_n=int(target["n"]),
                   merino_pp=float(target["donor_median_pp"]) if target["donor_median_pp"] else "",
                   coverage="absent_from_schlums", schlums_pp="", direction="")
        if probe in values:
            if target["status"] != "complete" or row["merino_n"] != 7:
                raise ValueError(f"Incomplete Merino coverage: {probe}")
            effects = []
            for donor, (adaptive, canonical) in PAIRS.items():
                a, c = values[probe][adaptive], values[probe][canonical]
                delta = 100 * (a - c)
                effects.append(delta)
                donors.append(dict(gene=gene, probe=probe, donor=donor, adaptive_gsm=adaptive,
                                   canonical_gsm=canonical, adaptive_beta=a, canonical_beta=c, delta_pp=delta))
            paired[probe] = effects
            center = median(effects)
            row.update(coverage="shared", schlums_pp=center, direction=agreement(row["merino_pp"], center))
        sites.append(row)
    if [sum(r["gene"] == g and r["coverage"] == "shared" for r in sites) for g in GENES] != [6, 8, 4]:
        raise ValueError("Shared probe coverage changed")
    summaries = []
    for gene in (*GENES, "all"):
        shared = [r for r in sites if r["coverage"] == "shared" and (gene == "all" or r["gene"] == gene)]
        for omitted in (None, *PAIRS):
            comparisons = []
            for row in shared:
                remaining = [v for donor, v in zip(PAIRS, paired[row["probe"]]) if donor != omitted]
                comparisons.append(agreement(row["merino_pp"], median(remaining)))
            summaries.append(dict(gene=gene, omitted_donor=omitted or "none", n_sites=len(shared),
                                  same=comparisons.count("same"), opposite=comparisons.count("opposite"),
                                  zero=comparisons.count("zero")))
    write_rows(output / "site_comparison.tsv", sites)
    write_rows(output / "paired_beta.tsv", donors)
    write_rows(output / "direction_counts.tsv", summaries)
    plot(output, sites, paired)


if __name__ == "__main__":
    main()
