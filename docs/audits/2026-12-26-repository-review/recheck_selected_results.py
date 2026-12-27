"""Check the review matrix and selected arithmetic against retained tables.

Run from any directory with Python 3.10+. No model fitting or source downloads.
The matrix records manual review. Only the separate arithmetic CSV is generated.
"""
import argparse
import collections
import csv
import json
import math
import statistics as stats
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUNS = ROOT / "analysis/research/runs"
MATRIX = HERE / "Question-numerical-coverage.csv"
ARITHMETIC = HERE / "Arithmetic-verification.csv"


def read(path, delimiter="\t"):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter=delimiter))


def check_matrix():
    registry = json.loads((ROOT / "analysis/research/registry.json").read_bytes())
    questions = {q["id"]: q["evidence"] for q in registry["questions"]}
    rows = read(MATRIX, ",")
    ids = {r["ID"] for r in rows}
    if len(rows) != len(ids) or ids != {f"A{i}" for i in range(37)} or not ids <= questions.keys():
        raise ValueError("Nonunique or incomplete coverage of the A0–A36 audit cohort")
    paths = set()
    for row in rows:
        qid = row["ID"]
        if row["Question home"] not in questions[qid]:
            raise ValueError(f"{qid}: home absent from registered evidence")
        for column in list(row)[7:]:
            name = row[column]
            if name:
                path = (ROOT / name).resolve()
                if not path.is_relative_to(ROOT) or not path.is_file() or path.relative_to(ROOT).as_posix() != name:
                    raise ValueError(f"{qid}: invalid reference {name}")
                paths.add(name)
    # Check the published grouping as well as the count. The groups describe
    # the reviewer's work and cannot be inferred from table names alone.
    page = (HERE / "README.md").read_text(encoding="utf-8").splitlines()
    for depth in ("Arithmetic", "Contrast", "Coverage", "Source"):
        members = [r["ID"] for r in rows if r["Check depth"] == depth]
        prefix = f"| {depth} | {len(members)} | {', '.join(members)} |"
        if not any(line.startswith(prefix) for line in page):
            raise ValueError(f"Review table differs from {depth} rows")
    print(f"{len(rows)} question records, {len(paths)} distinct evidence paths")


def ranks(values):
    positions = collections.defaultdict(list)
    for i, value in enumerate(sorted(values), 1):
        positions[value].append(i)
    return [stats.mean(positions[value]) for value in values]


def check_predictions(check):
    path = ROOT / "RQ_Specified/A22_epithelial_identity_niche_response/tables/identity_amount_v2"
    predictions = read(path / "predictions.tsv")
    metrics = read(path / "metrics.tsv")
    wells = read(path / "joined_wells.tsv")

    def mse(rows, column):
        by_target = collections.defaultdict(list)
        for r in rows:
            by_target[r["target"]].append((float(r["observed"]) - float(r[column])) ** 2)
        return stats.mean(stats.mean(errors) for errors in by_target.values())

    for variant, mode, count, targets, change in [
        ("primary", "target_holdout", 672, 201, -0.638),
        ("primary", "plate_shift", 672, 201, 34.996),
        ("without_NKX21", "target_holdout", 668, 200, 0.971),
    ]:
        def same(r):
            return (r["variant"], r["mode"], r["endpoint"]) == (variant, mode, "chemokines_figure4")

        rows = [r for r in predictions if same(r)]
        [summary] = [r for r in metrics if same(r) and r["fold"] == "pooled"]
        expected = {r["library"] for r in wells if variant == "primary" or r["target"] != "NKX21"}
        prefix = f"A22 {variant} {mode} "
        if len(rows) != len(expected) or {r["library"] for r in rows} != expected:
            raise ValueError(prefix + "well identities differ")
        check(prefix + "wells", len(rows), count)
        check(prefix + "targets", len({r["target"] for r in rows}), targets)
        value = 100 * (mse(rows, "plus_identity") / mse(rows, "baseline") - 1)
        check(prefix + "MSE change (%)", value, change, 0.0005)
        check(prefix + "vs pooled error (%)", value, -100 * float(summary["relative_target_mse_reduction"]), 1e-10)


def check_skin(check):
    path = RUNS / "dv26_adpairs_v1"
    capture = [r for r in read(path / "capture.tsv") if r["population"] == "Keratinocytes"]
    cells = sum(int(r["cells_LS"]) + int(r["cells_NL"]) for r in capture)
    check("Divekar keratinocyte count", cells, 85785)
    for gene, positive in [("WTAP", 2), ("S100A9", 9), ("SERPINB3", 10)]:
        def select(r):
            return r["population"] == "Keratinocytes" and r["rule"] == "main" and r["gene"] == gene

        rows = [r for r in read(path / "paired.tsv") if select(r)]
        [summary] = [r for r in read(path / "transcripts.tsv") if select(r)]
        prefix = f"Divekar {gene} "
        donors = {r["donor"] for r in rows}
        if len(donors) != len(rows):
            raise ValueError(prefix + "duplicate donor")
        check(prefix + "paired donors", len(donors), 10)
        diffs = [float(r["LS"]) - float(r["NL"]) for r in rows]
        check(prefix + "increases", sum(x > 0 for x in diffs), positive)
        check(prefix + "median", stats.median(diffs), float(summary["median"]), 1e-8)
        omissions = [stats.median(diffs[:i] + diffs[i + 1:]) for i in range(len(diffs))]
        for key, func in [("omit_low", min), ("omit_high", max)]:
            check(prefix + key, func(omissions), float(summary[key]), 1e-8)


def check_origin(check):
    path = RUNS / "pestal_dialogue_phase2_v2"
    genes, errors = {}, []
    for row in read(path / "origin_reference.tsv"):
        if row["Klf4_loss"].lower() in ("", "na", "nan"):
            continue

        def logged(group):
            return stats.mean(math.log2(1 + float(row[group + str(j)])) for j in (1, 2))

        value = logged("KOAM") - logged("WTAM")
        if row["gene"] in genes:
            raise ValueError("Duplicate Pestal gene")
        genes[row["gene"]] = (row, value)
        errors.append(abs(value - float(row["Klf4_loss"])))
    check("Pestal complete contrasts", len(genes), 10358)
    check("Pestal maximum reconstruction error", max(errors), 0, 1e-14)
    check("Pestal median across joined genes", stats.median(v for _, v in genes.values()), 0.118955, 5e-7)
    for group, count in [("MoAM", 66), ("TRAM", 46)]:
        values = [v for r, v in genes.values() if r["selected"] == "True" and r["direction"] == group]
        [target] = [r for r in read(path / "origin_summary.tsv")
                    if r["subset"] == "stable_1" and r["reference"] == group]
        check(f"Pestal {group} genes", len(values), count)
        check(f"Pestal {group} median", stats.median(values), float(target["median_loss"]), 1e-14)


def arithmetic():
    checks = []

    def check(label, value, expected, atol=0):
        if not math.isclose(value, expected, abs_tol=atol, rel_tol=0):
            raise ValueError(f"{label}: {value} vs {expected}, tolerance {atol}")
        checks.append(dict(check=label, observed=value, expected=expected,
                           max_abs_difference=atol, passed=True))

    path = ROOT / "RQ_Specified/Retired/A2_areg_source_delivery"
    budget = json.loads((path / "config/a2_leg2_depth_spec.json").read_bytes())["budgets"]["primary"]
    rows = [r for r in read(path / "tables/leg2_depth_donor_values.tsv") if int(r["budget"]) == budget]
    check("A2 distinct donors", len({r["donor"] for r in rows}), 22)
    check("A2 donor rows", len(rows), 22)
    ranked = [ranks([float(r[k]) for r in rows]) for k in ("activation", "machinery")]
    check("A2 primary Spearman correlation", stats.correlation(*ranked), 0.29305, 5e-6)

    rows = [r for r in read(RUNS / "g1_a11_capacity_qualification_v1/duplicate_predictions.tsv")
            if float(r["penalty"]) == 1 and r["duplicated_feature"] == "HALLMARK_P53_PATHWAY"]
    check("A11 patients", len({r["patient"] for r in rows}), 8)
    for column, target in [("baseline_log_loss", 0.226980), ("lesion_log_loss", 0.191987), ("duplicate_p53", 0.190882)]:
        loss = stats.mean(-math.log(float(r["probability"])) if column == "duplicate_p53"
                          else float(r[column]) for r in rows)
        check("A11 " + column, loss, target, 5e-7)

    check_predictions(check)
    rows = read(RUNS / "wang18_s4_context_v1/context_directions.tsv")
    check("Wang S4 genes", len(rows), 5)
    [gene] = [r for r in rows if float(r["wang_omit_min"]) <= 0 <= float(r["wang_omit_max"])]
    if gene["gene"] != "Ccr2":
        raise ValueError("Unexpected Wang omission crossing")
    check("Wang Ccr2 minimum", float(gene["wang_omit_min"]), -0.1799, 5e-5)
    check("Wang Ccr2 maximum", float(gene["wang_omit_max"]), 0.3481, 5e-5)
    check_skin(check)
    check_origin(check)
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate only the arithmetic CSV")
    args = parser.parse_args()
    verify(args.write)


def verify(write=False):
    check_matrix()
    checks = arithmetic()
    if write:
        with ARITHMETIC.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=checks[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(checks)
    for current, saved in zip(checks, read(ARITHMETIC, ","), strict=True):
        if saved.keys() != current.keys() or current["check"] != saved["check"] or saved["passed"] != "True":
            raise ValueError(f"Unexpected arithmetic record: {saved}")
        # Allow only roundoff between standard-library implementations.
        for key in ("observed", "expected", "max_abs_difference"):
            tol = min(current["max_abs_difference"], 1e-13) if key != "max_abs_difference" else 0
            if not math.isclose(current[key], float(saved[key]), rel_tol=0, abs_tol=tol):
                raise ValueError(f"{current['check']}: changed {key}")
    print(f"{len(checks)} arithmetic checks match")


if __name__ == "__main__":
    main()
