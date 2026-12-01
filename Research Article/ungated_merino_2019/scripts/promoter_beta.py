"""Pair deposited day-7 beta values and summarize a fixed EPIC promoter panel."""
import argparse
from collections import Counter
import csv
import gzip
from io import TextIOWrapper
import json
import math
from pathlib import Path
import re
from statistics import median
from zipfile import ZipFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
import numpy as np

RAW = Path("raw_data/merino_2019")
GENES = ("PDCD1", "LAG3", "TIGIT")
PROMOTER = {"TSS200", "TSS1500"}
DONORS = ("953", "959", "961", "1027", "1195", "1211", "1243")
CONDITIONS = {
    "isotype antibody": "isotype",
    "NKG2C antibody": "anti-NKG2C",
    "NKG2C/A antibody": "anti-NKG2C/A",
}


def write_table(path, headers, rows):
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(rows)


def sample_map():
    samples = {}
    with gzip.open(RAW / "GSE131973_family.soft.gz", "rt") as handle:
        for line in handle:
            key, sep, value = line.strip().partition(" = ")
            if key == "^SAMPLE":
                record = {"gsm": value}
                samples[value] = record
            elif key in {"!Sample_title", "!Sample_source_name_ch1"}:
                record[key] = value
    mapped = {}
    for record in samples.values():
        title = record["!Sample_title"]
        if not re.fullmatch(r"\d+[ABC]", title):
            continue
        source = record["!Sample_source_name_ch1"].removeprefix("pelleted Nk cells after culture with ")
        if title in mapped:
            raise ValueError(f"Duplicate GEO title: {title}")
        mapped[title] = (record["gsm"], CONDITIONS[source])
    return mapped


def promoter_map():
    promoters = set()
    targets = {}
    with ZipFile(RAW / "epic_b4.zip") as archive:
        member, = [name for name in archive.namelist() if name.lower().endswith(".csv")]
        with TextIOWrapper(archive.open(member), encoding="utf-8-sig", errors="strict", newline="") as handle:
            rows = csv.reader(handle)
            for header in rows:
                if header and header[0] == "IlmnID":
                    break
            indices = [header.index(field) for field in
                       ("Name", "UCSC_RefGene_Name", "UCSC_RefGene_Group", "CHR", "MAPINFO")]
            for row in rows:
                if row and row[0] == "[Controls]":
                    break
                if len(row) <= max(indices):
                    continue
                probe, names, groups, chromosome, position = (row[index] for index in indices)
                if re.fullmatch(r"cg\d+", probe) is None or not names or not groups:
                    continue
                symbols = names.split(";")
                regions = groups.split(";")
                if len(symbols) != len(regions):
                    raise ValueError(f"Unaligned manifest transcript annotations: {probe}")
                annotations = {(symbol, region) for symbol, region in zip(symbols, regions)
                               if symbol and region in PROMOTER}
                if annotations:
                    if probe in promoters:
                        raise ValueError(f"Duplicate promoter probe: {probe}")
                    promoters.add(probe)
                for gene in GENES:
                    categories = sorted(region for symbol, region in annotations if symbol == gene)
                    if categories:
                        targets.setdefault(probe, []).append((gene, ";".join(categories), chromosome, int(position)))
    return promoters, targets


def beta(value):
    if value.strip().upper() in {"", "NA", "NAN", "NULL"}:
        return None
    number = float(value)
    if not math.isfinite(number) or not 0 <= number <= 1:
        raise ValueError(f"Invalid beta: {value}")
    return number


def measurements(output, samples, promoters, targets):
    seen = set()
    values = {}
    background = []
    coverage = Counter()
    with gzip.open(RAW / "GSE131973_normalized.txt.gz", "rt", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        header = next(reader)
        if header[0] != "ID_REF" or any(not field.endswith(".AVG_Beta") for field in header[1:]):
            raise ValueError("Unexpected matrix header")
        labels = [field.removesuffix(".AVG_Beta") for field in header[1:]]
        expected = {donor + arm for donor in (*DONORS, "1089") for arm in "ABC"}
        if set(labels) != expected or len(labels) != len(expected):
            raise ValueError("Unexpected matrix sample roster")
        annotated = {label: samples[label] for label in labels}
        if any(annotated[label][1] != "anti-NKG2C/A" for label in ("1089B", "1089C")):
            raise ValueError("Donor 1089 arm metadata changed")
        pairs = []
        mapping = []
        for donor in DONORS:
            columns = {annotated[label][1]: index for index, label in enumerate(labels, 1)
                       if label[:-1] == donor}
            if set(columns) != set(CONDITIONS.values()):
                raise ValueError(f"Nonunique arm mapping for donor {donor}")
            control = columns["isotype"]
            exposure = columns["anti-NKG2C"]
            pairs.append((control, exposure))
        for label in sorted(labels):
            gsm, arm = annotated[label]
            disposition = ("ambiguous_donor_1089" if label.startswith("1089") else
                           "other_arm" if arm == "anti-NKG2C/A" else "included")
            mapping.append((label, gsm, label[:-1], arm, disposition))
        for label, (gsm, arm) in sorted(samples.items()):
            if label not in expected:
                if label[:-1] not in {"1215", "1233"}:
                    raise ValueError(f"Unexpected GEO-only biological library {label}")
                mapping.append((label, gsm, label[:-1], arm, "deposit_qc_excluded"))
        write_table(output / "sample_map.tsv", ["column_label", "gsm", "donor", "geo_arm", "disposition"], mapping)
        for row in reader:
            if not row or row[0] not in promoters:
                continue
            probe = row[0]
            if probe in seen or len(row) != len(header):
                raise ValueError(f"Duplicate or malformed matrix row {probe}")
            seen.add(probe)
            pairs_beta = [(beta(row[i]), beta(row[j])) for i, j in pairs]
            deltas = [None if a is None or b is None else round(100 * (b - a), 12)
                      for a, b in pairs_beta]
            complete = None not in deltas
            if probe in targets:
                values[probe] = list(zip(pairs_beta, deltas))
            elif complete:
                background.append(median(deltas))
            else:
                coverage["background_incomplete"] += 1
    coverage["background_absent"] = len(promoters - seen - targets.keys())
    return values, np.asarray(background), coverage


def report(output, targets, values, background, coverage):
    long_rows = []
    site_rows = []
    images = {gene: [] for gene in GENES}
    summaries = []
    for gene in GENES:
        probes = sorted((pos, probe, chrom, categories)
                        for probe, hits in targets.items()
                        for symbol, categories, chrom, pos in hits if symbol == gene)
        medians = []
        discordant = 0
        for pos, probe, chrom, categories in probes:
            data = values.get(probe, [((None, None), None)] * len(DONORS))
            deltas = [delta for _, delta in data if delta is not None]
            complete = len(deltas) == len(DONORS)
            counts = (sum(d < 0 for d in deltas), deltas.count(0), sum(d > 0 for d in deltas))
            mixed = bool(counts[0] and counts[2])
            description = "complete" if complete else "incomplete" if probe in values else "absent"
            center = median(deltas) if complete else None
            site_rows.append((gene, probe, chrom, pos, categories, description, len(deltas), *counts, mixed, center))
            for donor, ((control, exposure), delta) in zip(DONORS, data):
                long_rows.append((gene, probe, donor, control, exposure, delta))
            if complete:
                medians.append(center)
                discordant += mixed
            images[gene].append((probe, [float("nan") if delta is None else delta for _, delta in data]))
        if not medians:
            raise ValueError(f"No complete target probe for {gene}")
        summaries.append((gene, len(probes), len(medians), median(medians), min(medians), max(medians),
                          sum(x < 0 for x in medians), medians.count(0), sum(x > 0 for x in medians), discordant))
    write_table(output / "paired_beta.tsv", ["gene", "probe", "donor", "isotype_beta", "anti_NKG2C_beta", "delta_pp"], long_rows)
    write_table(output / "sites.tsv", ["gene", "probe", "chr", "hg19_pos", "promoter_group", "status", "n",
                                       "negative", "zero", "positive", "mixed_donor_signs", "donor_median_pp"], site_rows)
    write_table(output / "promoters.tsv", ["gene", "annotated_sites", "complete_sites", "median_site_median_pp",
                                           "min_site_median_pp", "max_site_median_pp", "negative_site_medians",
                                           "zero_site_medians", "positive_site_medians", "mixed_donor_sites"], summaries)
    q = [0, 1, 5, 25, 50, 75, 95, 99, 100]
    stats = {"complete_sites": len(background), **coverage,
             "percentiles_pp": dict(zip(q, np.percentile(background, q).tolist()))}
    (output / "background.json").write_text(json.dumps(stats, indent=2) + "\n")
    plot(output, images, background)


def plot(output, images, background):
    counts = [len(images[gene]) for gene in GENES]
    fig, axes = plt.subplots(3, 1, figsize=(7.5, 0.3 * sum(counts) + 4), layout="constrained",
                             gridspec_kw={"height_ratios": counts})
    limit = max(1.0, max(abs(delta) for rows in images.values() for _, deltas in rows
                         for delta in deltas if math.isfinite(delta)))
    norm = TwoSlopeNorm(vmin=-limit, vcenter=0, vmax=limit)
    colors = plt.get_cmap("RdBu_r").copy()
    colors.set_bad("#d1d5db")
    for ax, (gene, pairs) in zip(axes, images.items()):
        ids, data = zip(*pairs)
        image = ax.imshow(data, aspect="auto", cmap=colors, norm=norm, interpolation="nearest")
        ax.set(yticks=range(len(ids)), yticklabels=ids, xticks=range(len(DONORS)),
               xticklabels=DONORS, title=gene)
        ax.tick_params(axis="both", labelsize=8, length=0)
    axes[-1].set_xlabel("GEO donor label")
    fig.colorbar(image, ax=axes, label="Anti-NKG2C minus isotype (percentage points)", shrink=0.8)
    fig.suptitle("Day-7 promoter methylation · paired donor differences")
    fig.savefig(output / "promoter_deltas.png", dpi=160)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(6.6, 4), layout="constrained")
    ax.hist(background, bins=np.linspace(-100, 100, 201), color="#637b8b")
    ax.set(yscale="log", xlabel="Donor-median difference (percentage points)", ylabel="Complete promoter CpGs",
           title="Other EPIC promoter probes")
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(output / "background.png", dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    promoters, targets = promoter_map()
    values, background, coverage = measurements(output, sample_map(), promoters, targets)
    report(output, targets, values, background, coverage)


if __name__ == "__main__":
    main()
