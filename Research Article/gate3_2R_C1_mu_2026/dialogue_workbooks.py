"""Mu dialogue. Recover exact publisher values and descriptive omission checks."""
import csv
import math
import statistics as st
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import openpyxl

LUNG = [
    # Panel, workbook, raw ranges in Cre / T3 order, cached mean addresses, expected counts.
    ("7f myeloid", 9, "A56:F56", "M56:R56", "AB61", "AC61", 6, 6),
    ("7f T cell", 9, "G56:L56", "S56:X56", "AD61", "AE61", 6, 6),
]
CONTEXT = [
    ("3j marrow", 5, "A87:H87", "I87:P87", "T87", "U87", 8, 8),
    ("6j mixed", 8, "A80:I80", "J80:O80", "R80", "S80", 9, 6),
]
BLOOD = [
    (f"ED2a week {4*(i+1)}", 11, f"B{i+3}:O{i+3}", f"P{i+3}:AC{i+3}", a, b, 14, 14)
    for i, (a, b) in enumerate([("AG4", "AH4"), ("AK4", "AL4"), ("AO4", "AP4"), ("AS4", "AT4")])
] + [
    ("ED2b primary", 11, "A13:A21", "B13:B21", "G14", "H14", 9, 8),
    ("ED2b secondary", 11, "A25:A33", "B25:B34", "G26", "H26", 9, 10),
    ("ED2c 7-AAD", 11, "A38:A47", "B38:B47", "G39", "H39", 10, 8),
]


def write(out, name, header, rows):
    with (out / (name + ".tsv")).open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


def effect(groups, fn):
    means = [st.fmean(g) for g in groups]
    omitted = []
    for j, g in enumerate(groups):
        for k in range(len(g)):
            trial = means.copy()
            trial[j] = st.fmean(g[:k] + g[k+1:])
            omitted.append(fn(*trial))
    return fn(*means), min(omitted), max(omitted)


def main(mode, out):
    obs, summaries, comparisons, all_groups = [], [], [], []
    for panel, num, ra, rb, ma, mb, na, nb in dict(lung=LUNG, context=CONTEXT, blood=BLOOD)[mode]:
        source = Path(f"raw_data/mu26d/MOESM{num}.xlsx")
        sheet = openpyxl.load_workbook(source, data_only=True)["Feuil1"]
        with ZipFile(source) as z:
            root = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
        values = {c.get("r"): c.findtext("{*}v") for c in root.findall(".//{*}c")}
        groups = []
        for label, area, avg, n in [("Cre", ra, ma, na), ("T3", rb, mb, nb)]:
            group = []
            for row in sheet[area]:
                for cell in row:
                    if cell.value is None:
                        continue
                    x = float(cell.value)
                    assert math.isfinite(x) and x == float(values[cell.coordinate])
                    assert 0 <= x <= 100 if mode == "blood" else x > 0
                    group.append(x)
                    obs.append([panel, label, source.name, cell.coordinate, x])
            assert len(group) == n
            mu = st.fmean(group)
            check = float(sheet[avg].value)
            assert math.isclose(check, mu, rel_tol=1e-7, abs_tol=1e-8), (panel, label, check, mu)
            summaries.append([panel, label, n, mu, avg, check, mu - check])
            groups.append(group)
        all_groups.extend(groups)
        comparisons.append([panel, "T3-Cre", *effect(groups, lambda a, b: b-a)])
        if mode != "blood":
            comparisons.append([panel, "T3/Cre", *effect(groups, lambda a, b: b/a)])
    if mode == "lung":
        comparisons.append(["7f lineage", "myeloid ratio / T cell ratio",
                            *effect(all_groups, lambda a, b, c, d: (b/a)/(d/c))])
    write(out, "observations", "panel group workbook cell value", obs)
    write(out, "summaries", "panel group n mean address published delta", summaries)
    write(out, "contrasts", "panel comparison estimate omit_min omit_max", comparisons)


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]))
