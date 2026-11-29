"""Extract whole-gene signal and FPKM for published sentinel labels."""
import argparse
import csv
import gzip
import math
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PAPER = Path(__file__).resolve().parent
DEPOSITS = Path("raw_data/ma25/deposits")
FPKM = "GSE235006_Acss2OE_fpkm.txt.gz"
COLUMNS = ("Acss2WT_1 FPKM", "Acss2WT_2 FPKM", "Acss2OE_1 FPKM", "Acss2OE_2 FPKM")
MARKS = ("H3K27ac", "H3K9ac", "H4ac")
ARMS = ("EV", "ACSS2NLS")
COLORS = ("#56697a", "#087d81")


def write_table(path, headers, rows):
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(rows)


def source_genes():
    with (PAPER / "source" / "marker_sets_v1.tsv").open() as handle:
        labels = list(csv.DictReader(handle, delimiter="\t"))
    with gzip.open(DEPOSITS / FPKM, "rt") as handle:
        reader = csv.reader(handle, delimiter="\t")
        header = next(reader)
        assert tuple(header[8:]) == COLUMNS
        matches = {}
        for row in reader:
            gene = row[7].split("|")[0]
            if gene in {label["gene"] for label in labels}:
                if gene in matches:
                    raise ValueError(f"Ambiguous symbol: {gene}")
                matches[gene] = row
    if {row["gene"] for row in labels} != matches.keys():
        raise ValueError("Missing prespecified marker")
    return [(label, matches[label["gene"]]) for label in labels]


def metadata(gsm):
    with (PAPER / "source" / f"{gsm}.soft").open() as handle:
        return dict(line.strip().split(" = ", 1) for line in handle if " = " in line)


def read_tracks(genes, output):
    with (PAPER / "source" / "intervals_v1.tsv").open() as handle:
        fixed = list(csv.reader(handle, delimiter="\t"))[1:]
    assert fixed == [[label["gene"], label["program"], *source[:5]] for label, source in genes]
    import pyBigWig

    rows, tracks = [], []
    for n in range(7493083, 7493095):
        gsm = f"GSM{n}"
        meta = metadata(gsm)
        _, arm, mark, replicate = meta["!Sample_title"].split("_")
        url = meta["!Sample_supplementary_file_1"].replace("ftp:", "https:")
        assert arm in ARMS and mark in MARKS and "!Sample_data_processing" in meta
        bw = pyBigWig.open(str(DEPOSITS / url.rsplit("/", 1)[1]))
        try:
            assert bw.isBigWig() and bw.chroms("chr1") == 195471971
            assert bw.chroms("chrX") == 171031299
            header = bw.header()
            denominator = header["sumData"]
            assert denominator > 0
            tracks.append((gsm, arm, mark, replicate, url, denominator, header["nBasesCovered"]))
            for label, source in genes:
                tx, chrom, start, end = source[:4]
                start, end = int(start), int(end)
                assert 0 <= start < end <= bw.chroms(chrom)
                intervals = bw.intervals(chrom, start, end) or ()
                clipped = [(max(lo, start), min(hi, end), signal) for lo, hi, signal in intervals]
                covered = sum(hi - lo for lo, hi, _ in clipped)
                total = math.fsum((hi - lo) * value for lo, hi, value in clipped)
                assert covered <= end - start
                exact_covered_mean = bw.stats(chrom, start, end, exact=True)[0]
                if covered:
                    assert math.isclose(total / covered, exact_covered_mean, rel_tol=1e-6)
                rows.append((gsm, arm, mark, replicate, label["program"], label["gene"], tx,
                             chrom, start, end, covered, total / (end-start) if covered else "",
                             1e9 * total / ((end-start) * denominator) if covered else "",
                             "covered" if covered else "no_coverage"))
        finally:
            bw.close()
    write_table(output / "track_headers.tsv", ["gsm", "arm", "mark", "replicate_label", "url",
                 "sumData", "nBasesCovered"], tracks)
    write_table(output / "interval_signal.tsv", ["gsm", "arm", "mark", "replicate_label",
                 "program", "gene", "refseq", "chrom", "start", "end", "covered_bp",
                 "deposited_signal_per_bp", "relative_signal_per_bp", "status"], rows)
    contrasts = []
    for label, _ in genes:
        for mark in MARKS:
            data = [[r[12] for r in rows if r[5] == label["gene"] and r[2] == mark
                     and r[1] == arm and r[12] != ""] for arm in ARMS]
            a, b = data
            delta = mean(b) - mean(a) if len(a) == len(b) == 2 else ""
            contrasts.append((label["gene"], label["program"], mark, len(a), len(b), delta))
    write_table(output / "track_contrasts.tsv", ["gene", "program", "mark", "EV_tracks",
                 "ACSS2NLS_tracks", "ACSS2NLS_minus_EV_relative_per_bp"], contrasts)
    for mark in MARKS:
        by_gene = {label["gene"]: [] for label, _ in genes}
        for row in rows:
            if row[2] == mark and row[12] != "":
                by_gene[row[5]].append((row[1], row[3], row[12]))
        plot(output / f"{mark}.png", genes, by_gene, f"{mark} · GSE235005",
             "Relative signal per bp (10⁹ × interval mean / track sum)")


def read_rna(genes, output):
    gsms = [f"GSM{n}" for n in range(7493095, 7493099)]
    labels = [(arm, f"rep{r}") for arm in ARMS for r in (1, 2)]
    for gsm, (arm, rep) in zip(gsms, labels, strict=True):
        assert metadata(gsm)["!Sample_title"] == f"TIL_{arm}_{rep}"
    rows, contrasts, by_gene = [], [], {}
    for label, source in genes:
        gene, program = label["gene"], label["program"]
        values = [float(value) for value in source[8:]]
        by_gene[gene] = []
        for gsm, (arm, rep), column, value in zip(gsms, labels, COLUMNS, values, strict=True):
            rows.append((gsm, arm, rep, column, gene, program, source[0], value))
            by_gene[gene].append((arm, rep, math.log2(1 + value)))
        contrasts.append((gene, program, mean(values[:2]), mean(values[2:]),
                          mean(values[2:]) - mean(values[:2])))
    write_table(output / "bulk_fpkm.tsv", ["gsm", "arm", "replicate_label", "source_column",
                 "gene", "program", "refseq", "fpkm"], rows)
    write_table(output / "bulk_contrasts.tsv", ["gene", "program", "EV_mean_FPKM",
                 "ACSS2NLS_mean_FPKM", "ACSS2NLS_minus_EV_FPKM"], contrasts)
    plot(output / "bulk_fpkm.png", genes, by_gene, "Bulk TIL RNA · GSE235006", "log₂(1 + FPKM)")


def plot(path, genes, data, title, xlabel):
    fig, ax = plt.subplots(figsize=(8.2, 7.4), layout="constrained")
    markers = {"rep1": "o", "rep2": "D"}
    for y, (label, _) in enumerate(genes):
        for arm, rep, value in data[label["gene"]]:
            i = ARMS.index(arm)
            ax.scatter(value, y + (-.17, .17)[i] + (-.055 if rep == "rep1" else .055),
                       marker=markers[rep], color=COLORS[i], s=28)
    for i, arm in enumerate(ARMS):
        for rep, marker in markers.items():
            ax.scatter([], [], marker=marker, color=COLORS[i], label=f"{arm} {rep} (pooled)")
    boundary = next(i for i, (label, _) in enumerate(genes) if label["program"] == "terminal")
    ax.axhline(boundary - .5, color="#9fa9aa", lw=.8)
    ax.set_yticks(range(len(genes)), [label["gene"] for label, _ in genes])
    ax.invert_yaxis()
    ax.set_xlabel(xlabel)
    ax.set_title(title, loc="left", fontweight="bold")
    ax.grid(axis="x", alpha=.22)
    ax.legend(loc="upper center", bbox_to_anchor=(.5, -.065), ncol=2, frameon=False)
    fig.savefig(path, dpi=175)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assay", choices=("track", "rna"))
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    genes = source_genes()
    args.output.mkdir(parents=True, exist_ok=True)
    (read_tracks if args.assay == "track" else read_rna)(genes, args.output)


if __name__ == "__main__":
    main()
