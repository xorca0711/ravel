"""First biological comparisons for the four second-round papers; input units are qualified upstream."""
import argparse
import csv
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean

OWNERS = {"N1": "Nu21-P01", "N2": "Di26-P01", "M1": "Mn24-P01", "M2": "Ma25-P01"}
COLUMNS = ("endpoint", "block", "feature", "stratum", "arm", "unit", "value", "source_path", "locator")
# In all differences the second arm is the reference. Maintenance has gene-specific contrasts.
ARMS = {
    "off_percent": ("CRISPRoff", "mutant"),
    "establishment_FSS": ("CRISPRoff", "CRISPRi"),
    "maintenance_reactivation_percent": ("perturbation", "NT"),
    "loading_normalized_protein": ("agonist", "vehicle"),
    "normalized_interval_signal": ("ACSS2NLS", "EV"),
}
ENDPOINTS = {
    "N1": ("off_percent",),
    "N2": ("establishment_FSS", "maintenance_reactivation_percent"),
    "M1": ("loading_normalized_protein",),
    "M2": ("normalized_interval_signal",),
}

def key_and_value(paper, row):
    if any(not row.get(k, "").strip() for k in COLUMNS):
        raise ValueError("Incomplete measurement or source locator")
    ep, block, feature, stratum, arm, unit = (row[k] for k in COLUMNS[:6])
    if ep not in ENDPOINTS[paper] or arm not in ARMS[ep]:
        raise ValueError(f"Unknown assay or arm: {ep}, {arm}")
    value = float(row["value"])
    if not math.isfinite(value):
        raise ValueError("Expected a finite observed measurement")
    if ep.endswith("percent") and not 0 <= value <= 100:
        raise ValueError("Percentage outside 0–100")
    if paper == "N1":
        if feature not in {"DYNC2LI1", "LAMP2", "MYL6"} or not stratum.isascii() or not stratum.isdigit():
            raise ValueError("Fig. 5 requires a named reporter and a nonnegative integer day")
        stratum = str(int(stratum))
    if paper == "M1" and (feature not in {"PKCtheta", "PKCeta"} or value <= 0):
        raise ValueError("Within-blot ratios need positive loading-normalized PKCtheta or PKCeta values")
    if paper == "M2" and stratum not in {"H3K27ac", "H3K9ac", "H4ac"}:
        raise ValueError("Unknown histone mark")
    return (ep, block, feature, stratum), arm, unit, value

def summarize(paper, rows):
    groups = defaultdict(lambda: defaultdict(dict))
    for row in rows:
        key, arm, unit, value = key_and_value(paper, row)
        group = groups[key][arm]
        if unit in group:
            raise ValueError(f"Duplicate unit in an assay arm: {key}, {arm}, {unit}")
        group[unit] = value
    if not groups:
        raise ValueError("Empty qualified table")
    results = []
    for key, arms in sorted(groups.items()):
        ep, block, feature, stratum = key
        a, b = ARMS[ep]
        left, right = arms[a], arms[b]
        common = sorted(left.keys() & right.keys())
        if not left or not right:
            effect, status = "", "missing_arm"
        elif paper == "M1":
            # unit is a shared preparation/blot with the same exposure and loading controls.
            if common:
                effect = mean(math.log2(left[u] / right[u]) for u in common)
                status = "complete_pairs" if len(common) == len(left) == len(right) else "partial_pairs"
            else:
                effect, status = "", "no_matched_preparations"
        else:
            effect, status = mean(left.values()) - mean(right.values()), "descriptive"
        scale = {"off_percent": "percentage_points", "maintenance_reactivation_percent": "percentage_points",
                 "loading_normalized_protein": "log2_ratio", "normalized_interval_signal": "signal_difference",
                 "establishment_FSS": "FSS_difference"}[ep]
        results.append((ep, block, feature, stratum, a, b, len(left), len(right),
                        len(common) if paper == "M1" else "", effect, scale, status))
    if paper == "M1":
        for block, stratum in sorted({(k[1], k[3]) for k in groups}):
            theta = groups.get(("loading_normalized_protein", block, "PKCtheta", stratum), {})
            eta = groups.get(("loading_normalized_protein", block, "PKCeta", stratum), {})
            t1, t0 = theta.get("agonist", {}), theta.get("vehicle", {})
            e1, e0 = eta.get("agonist", {}), eta.get("vehicle", {})
            paired = sorted(t1.keys() & t0.keys() & e1.keys() & e0.keys())
            deltas = [math.log2(t1[u] / t0[u]) - math.log2(e1[u] / e0[u]) for u in paired]
            results.append(("isoform_difference", block, "PKCtheta_minus_PKCeta", stratum,
                            "theta_response", "eta_response", len(t1.keys() & t0.keys()),
                            len(e1.keys() & e0.keys()), len(paired), mean(deltas) if deltas else "",
                            "difference_of_log2_ratios", "matched_four_lanes" if deltas else "no_matched_preparations"))
    return results

def write_tsv(path, header, rows):
    with path.open("x", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)

def plot(paper, rows, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    groups = defaultdict(list)
    for row in rows:
        (ep, block, feature, stratum), arm, _, value = key_and_value(paper, row)
        groups[(ep, block, feature)].append((stratum, arm, value))
    # One figure per block/feature. No multi-assay scale and no grid that grows with data size.
    panels = output / "figures"
    panels.mkdir()
    index = []
    for number, ((ep, block, feature), values) in enumerate(sorted(groups.items()), 1):
        fig, ax = plt.subplots(figsize=(6.3, 3.6), layout="constrained")
        strata = sorted({s for s, _, _ in values}, key=int if paper == "N1" else str)
        ticks = [int(s) for s in strata] if paper == "N1" else list(range(len(strata)))
        for arm, color, offset in zip(ARMS[ep], ("#166577", "#a65032"), (-0.10, 0.10), strict=True):
            positions, centers = [], []
            for x, s in zip(ticks, strata, strict=True):
                measured = sorted(v for st, a, v in values if st == s and a == arm)
                if not measured:
                    continue
                spread = [0.09 * (i - (len(measured) - 1) / 2) / max(1, len(measured) - 1)
                          for i in range(len(measured))]
                ax.scatter([x + offset + j for j in spread], measured, color=color, alpha=.75, s=24)
                positions.append(x + offset)
                centers.append(mean(measured))
            if positions:
                ax.plot(positions, centers, linestyle="-" if paper == "N1" else "none",
                        marker="_", markersize=14, color=color, label=arm)
        ax.set_xticks(ticks, strata)
        ax.set_xlabel("Day after transfection" if paper == "N1" else "Source-defined stratum")
        ax.set_ylabel(ep.replace("_", " "))
        ax.set_title(f"{feature} · {block}")
        ax.legend(frameon=False)
        path = f"figures/panel_{number:02}.png"
        fig.savefig(output / path, dpi=150)
        plt.close(fig)
        index.append((ep, block, feature, path))
    write_tsv(output / "figure_index.tsv", ["endpoint", "block", "feature", "path"], index)

def execute(contract_path, table_path, output):
    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    if contract["status"] != "frozen":
        raise ValueError("A new frozen S1 contract must bind the qualified table and its measured sources")
    paper = next(p for p, owner in OWNERS.items() if owner == contract["owner"])
    declared = {entry["path"]: entry for entry in contract["inputs"]}
    record = declared.get(table_path.as_posix())
    if not record or record["role"] != "discovery":
        raise ValueError("Qualified measurement table must be a declared discovery input")
    with table_path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != record["sha256"]:
            raise ValueError("Qualified table checksum mismatch")
    with table_path.open(encoding="utf-8-sig", newline="") as src:
        reader = csv.DictReader(src, delimiter="\t")
        if reader.fieldnames != list(COLUMNS):
            raise ValueError("Unexpected qualified table schema")
        rows = list(reader)
    for row in rows:
        source = declared.get(row["source_path"])
        if not source or source["role"] != "discovery" or source is record:
            raise ValueError("Bind the original measured source separately from the extracted table")
    summary = summarize(paper, rows)
    panels = {(r["endpoint"], r["block"], r["feature"]) for r in rows}
    expected = {"observations.tsv", "contrasts.tsv", "figure_index.tsv"}
    expected.update(f"figures/panel_{i:02}.png" for i in range(1, len(panels) + 1))
    if set(contract["expected_outputs"]) != expected:
        raise ValueError("Freeze the full list of figures and tables for the qualified input before execution")
    write_tsv(output / "observations.tsv", COLUMNS, ([row[k] for k in COLUMNS] for row in rows))
    write_tsv(output / "contrasts.tsv", ["endpoint", "block", "feature", "stratum", "arm", "reference",
              "n_arm", "n_reference", "n_paired", "effect", "scale", "status"], summary)
    plot(paper, rows, output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("contract", "table", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    execute(args.contract, args.table, args.output)
