#!/usr/bin/env python3
"""Recompute the RNA reference and storage figures quoted in this audit.

Reads committed files only and uses the standard library. It re-derives saved
values; it runs no analysis and changes no result. Without --write it compares
the recomputed tables with the committed ones and exits 1 on a difference.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
from pathlib import Path
import statistics
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUN = "analysis/research/runs/pestal_dialogue_phase2_v2/origin_reference.tsv"
KO, WT = ("KOAM1", "KOAM2"), ("WTAM1", "WTAM2")
LARGE = 5_000_000

# Uses that receipts cannot show: a script builds the path in pieces, or an older
# analysis recorded its inputs elsewhere. Found by reading; the check below only
# confirms that each cited file still names the table.
NAMED_USES = {
    "Research Article/gate2_C2_england_2025/trials/continuation/EN6/simulation_ccdf.csv":
        ("script_reads", "Research Article/gate2_C2_england_2025/scripts/verify_continuation.py"),
    "analysis/research/runs/sx10_description_v1/all_gene_primary.csv":
        ("script_reads", "Research Article/gate3_07_saxton_2021_il10/scripts/verify_v1.py"),
    "archive/portfolio_2026-08/lung_scrna_portfolio_thesis_context.pdf":
        ("script_writes", "archive/portfolio_2026-08/09_write_portfolio_pdf.py"),
    "RQ_Specified/A1_transitional_epithelial_state_distinction/tables/cd44_closure/all_gene_effects.tsv":
        ("script_reads", "RQ_Specified/A1_transitional_epithelial_state_distinction/scripts/31_verify_and_render_closure.py"),
    "Research Article/gate2_N1_nabhan_2023/branch_analysis/trials/extension_v1/tables/mouse_context_summary.tsv":
        ("script_writes", "Research Article/gate2_N1_nabhan_2023/branch_analysis/scripts/03_mouse_context.py"),
    "Research Article/ungated_murthy_2022/GSE178360/tables/cell_metadata.csv":
        ("script_reads", "analysis/scripts/run_scrna_analysis.py"),
    "analysis/research/runs/wp_human_signature_transfer_v3/cell_scores.csv.gz":
        ("script_reads", "docs/audits/2026-10-07-repository-readiness/check_corrections.py"),
    "Research Article/gate1_01_niethamer_2025/GSE262927/tables/cell_metadata.csv":
        ("run", "Research Article/gate1_03_nabhan_2018/nb1/run_nb1.py"),
    "RQ_Specified/A1_transitional_epithelial_state_distinction/tables/ire1_stability_2026-09-25/all_gene_sensitivity.tsv":
        ("run", "RQ_Specified/A1_transitional_epithelial_state_distinction/tables/evidence_closure/prior_numerical_sha256.json"),
    "Research Article/gate2_N1_nabhan_2023/trials/bulk_v1/tables/gene_effects.tsv.gz":
        ("run", "Research Article/gate2_N1_nabhan_2023/branch_analysis/scripts/02_bulk_extensions.py"),
    "Research Article/gate2_N1_nabhan_2023/trials/bulk_v1/tables/normalized_log2CPM.tsv":
        ("run", "Research Article/gate2_N1_nabhan_2023/branch_analysis/scripts/02_bulk_extensions.py"),
    "docs/research_reviews/2026-11-03-tool-assisted-screening-review/prerequisites/A5_SELECTED_ANNOTATIONS_V2.json":
        ("run", "analysis/research/runs/A5_feature_context_display_v1_20261104/receipt.json"),
}


def tsv(rows: list[dict]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, rows[0].keys(), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def rna_reference() -> list[dict]:
    with (ROOT / RUN).open(encoding="utf-8", newline="") as handle:
        rows = [r for r in csv.DictReader(handle, delimiter="\t")
                if all(r[k] not in ("", "NA") for k in KO + WT)]

    def effect(row: dict, omit: str = "") -> float:
        def mean(keys):
            return statistics.fmean(math.log2(float(row[k]) + 1) for k in keys if k != omit)
        return mean(KO) - mean(WT)

    effects = [effect(r) for r in rows]
    center = statistics.median(effects)
    out = [("all", "genes", len(rows)),
           ("all", "median_ko_minus_wt", f"{center:+.6f}"),
           ("all", "genes_above_zero", sum(e > 0 for e in effects)),
           ("all", "percent_above_zero", f"{100 * sum(e > 0 for e in effects) / len(effects):.1f}")]
    out += [("all", f"median_without_{k}", f"{statistics.median(effect(r, k) for r in rows):+.6f}")
            for k in WT + KO]
    for reference, sign in (("MoAM", 1), ("TRAM", -1)):
        group = [effect(r) for r in rows if r["direction"] == reference
                 and r["stable"] == "True" and abs(float(r["origin"])) >= 1]
        out += [(reference, "genes", len(group)),
                (reference, "median_ko_minus_wt", f"{statistics.median(group):+.6f}"),
                (reference, "median_relative_to_all", f"{statistics.median(group) - center:+.6f}"),
                (reference, "same_direction", sum(sign * e > 0 for e in group)),
                (reference, "same_direction_after_centering", sum(sign * (e - center) > 0 for e in group))]
    return [dict(group=g, quantity=q, value=v) for g, q, v in out]


def strings(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from strings(value)
    elif isinstance(node, list):
        for value in node:
            yield from strings(value)
    elif isinstance(node, str):
        yield node


def storage() -> list[dict]:
    # Sizes come from the committed blobs, so line-ending conversion cannot change them.
    tree = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "-r", "-l", "-z", "HEAD"], check=True,
                          capture_output=True).stdout.decode("utf-8").split("\0")
    sizes = {entry.split("\t", 1)[1]: int(entry.split("\t", 1)[0].split()[3]) for entry in tree if entry}
    large = {p: size for p, size in sizes.items() if size >= LARGE}
    consumers: dict[str, list[str]] = {p: [] for p in large}
    for name in sizes:
        # An execution receipt lists what its run read and what it wrote.
        if not name.endswith("/receipt.json"):
            continue
        receipt = json.loads((ROOT / name).read_text(encoding="utf-8"))
        for path in set(strings(receipt.get("inputs", []))) & large.keys():
            consumers[path].append(name)
    rows = []
    for path, size in sorted(large.items(), key=lambda item: (-item[1], item[0])):
        if consumers[path]:
            use, evidence = "run", sorted(consumers[path])[0]
        elif path in NAMED_USES:
            use, evidence = NAMED_USES[path]
            text = (ROOT / evidence).read_text(encoding="utf-8", errors="replace")
            if Path(path).name not in text:
                raise SystemExit(f"{evidence} does not name {Path(path).name}")
        else:
            use, evidence = "own_record", "-"
        rows.append(dict(bytes=size, use=use, path=path, evidence=evidence))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace the committed tables")
    args = parser.parse_args()
    stores = storage()
    failed = False
    for name, rows in (("rna_reference.tsv", rna_reference()), ("storage_uses.tsv", stores)):
        text, target = tsv(rows), HERE / name
        if args.write:
            target.write_text(text, encoding="utf-8", newline="\n")
        same = target.is_file() and target.read_text(encoding="utf-8") == text
        failed |= not same
        print(f"{name}: {'matches' if same else 'DIFFERS'} ({len(rows)} rows)")
    for use in ("run", "script_reads", "script_writes", "own_record"):
        sizes = [r["bytes"] for r in stores if r["use"] == use]
        print(f"  {use}: {len(sizes)} files, {sum(sizes) / 1e6:.0f} MB")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
