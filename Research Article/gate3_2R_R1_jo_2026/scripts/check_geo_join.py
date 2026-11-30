"""Audit the deposited sample-to-column mapping without reading outcome rows."""
import argparse
import csv
import gzip
from pathlib import Path

SOURCE = Path("raw_data/jo_2026")
ARM_MARKERS = {
    "medium": "left in medium",
    "NKp46_NKG2D_Ab": "anti-NKp46 and anti-NKG2D",
    "NKp46_DNAM1_Ab": "anti-NKp46 and anti-DNAM-1",
}
DESCRIPTION_PREFIX = "!Sample_description = Column name in ab_combo_TPM_processed.csv: "
EXPECTED = {f"GSM{number}" for number in range(9842584, 9842593)}


def samples():
    """Read the title and declared deposited column for each GSM."""
    with gzip.open(SOURCE / "GSE336796_family.soft.gz", "rt") as handle:
        accession = ""
        records = {gsm: {} for gsm in sorted(EXPECTED)}
        for line in handle:
            key, _, value = line.rstrip("\n").partition(" = ")
            if key == "^SAMPLE":
                accession = value
            if accession not in records:
                continue
            if key == "!Sample_title":
                records[accession]["title"] = value
            if line.startswith(DESCRIPTION_PREFIX):
                records[accession]["column"] = line.removeprefix(DESCRIPTION_PREFIX).strip()
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    with gzip.open(SOURCE / "GSE336796_ab_combo_TPM_processed.csv.gz", "rt", newline="") as handle:
        header = next(csv.reader(handle))
    fields = ["gsm", "title", "declared_column", "title_arm", "column_arm", "agreement"]
    rows = []
    for gsm, record in samples().items():
        title = record["title"]
        column = record["column"]
        title_arms = [arm for arm, marker in ARM_MARKERS.items() if marker in title]
        prefix, _, column_arm = column.partition("_")
        if (len(title_arms) != 1 or column_arm not in ARM_MARKERS
                or prefix not in {"WT1", "WT2", "WT3"} or header.count(column) != 1):
            raise ValueError(f"Unexpected sample mapping for {gsm}")
        title_arm, = title_arms
        rows.append([gsm, title, column, title_arm, column_arm, str(title_arm == column_arm).lower()])
    if len({row[2] for row in rows}) != len(EXPECTED):
        raise ValueError("SOFT columns are not one-to-one")
    with (output / "sample_join.tsv").open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)


if __name__ == "__main__":
    main()
