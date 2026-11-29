"""Software-only regression cases. All measurements are synthetic."""
import csv
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from primary_comparison import COLUMNS, OWNERS, execute, summarize

def obs(endpoint, feature, arm, unit, value, stratum="4"):
    return dict(zip(COLUMNS, (endpoint, "fixture", feature, stratum, arm, unit, str(value),
                              "synthetic_source", "synthetic row"), strict=True))

class PrimaryTests(unittest.TestCase):
    def test_n1_preserves_missing_timepoint_arm(self):
        rows = [obs("off_percent", "MYL6", "CRISPRoff", "a", 70),
                obs("off_percent", "MYL6", "mutant", "b", 20),
                obs("off_percent", "MYL6", "CRISPRoff", "a", 5, "30")]
        results = {r[3]: r for r in summarize("N1", rows)}
        self.assertEqual(results["4"][-3:], (50, "percentage_points", "descriptive"))
        self.assertEqual(results["30"][-1], "missing_arm")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            summarize("N1", [rows[0], rows[0]])
        with self.assertRaisesRegex(ValueError, "outside"):
            summarize("N1", [obs("off_percent", "MYL6", "mutant", "a", 150)])

    def test_n2_different_scales(self):
        rows = [obs("establishment_FSS", "WTAP", "CRISPRoff", "a", 2),
                obs("establishment_FSS", "WTAP", "CRISPRi", "b", .5),
                obs("maintenance_reactivation_percent", "WTAP", "perturbation", "c", 4),
                obs("maintenance_reactivation_percent", "WTAP", "NT", "d", 5)]
        self.assertEqual([(r[-3], r[-2]) for r in summarize("N2", rows)],
                         [(1.5, "FSS_difference"), (-1, "percentage_points")])

    def test_m1_only_uses_matched_preparations(self):
        ep = "loading_normalized_protein"
        rows = [obs(ep, f, a, "shared", v) for f, a, v in [
            ("PKCtheta", "agonist", 2), ("PKCtheta", "vehicle", 8),
            ("PKCeta", "agonist", 8), ("PKCeta", "vehicle", 4)]]
        rows.append(obs(ep, "PKCtheta", "agonist", "unmatched", 100))
        results = {r[2]: r for r in summarize("M1", rows)}
        self.assertEqual(results["PKCtheta"][-3:], (-2, "log2_ratio", "partial_pairs"))
        self.assertEqual(results["PKCtheta_minus_PKCeta"][8:10], (1, -3))

    def test_m2_separates_marks_and_pools(self):
        rows = [obs("normalized_interval_signal", "interval", arm, unit, n, mark)
                for arm, unit, n, mark in [("ACSS2NLS", "p1", 9, "H3K27ac"),
                                           ("EV", "p2", 4, "H3K27ac"),
                                           ("EV", "p2", 10, "H4ac")]]
        results = {r[3]: r for r in summarize("M2", rows)}
        self.assertEqual(results["H3K27ac"][-3], 5)
        self.assertEqual(results["H4ac"][-1], "missing_arm")

    def test_freeze_and_source_binding(self):
        rows = [obs("off_percent", "MYL6", "CRISPRoff", "a", 70)]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            table = root / "synthetic.tsv"
            with table.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=COLUMNS, delimiter="\t")
                writer.writeheader()
                writer.writerows(rows)
            contract = root / "fixture.json"
            c = {"owner": OWNERS["N1"], "status": "draft", "inputs": [],
                 "expected_outputs": ["observations.tsv", "contrasts.tsv", "figure_index.tsv", "figures/panel_01.png"]}
            contract.write_text(json.dumps(c))
            with self.assertRaisesRegex(ValueError, "frozen S1"):
                execute(contract, table, root)
            c["status"] = "frozen"
            c["inputs"].append({"path": table.as_posix(), "role": "discovery",
                                "sha256": hashlib.sha256(table.read_bytes()).hexdigest()})
            contract.write_text(json.dumps(c))
            with self.assertRaisesRegex(ValueError, "original measured source"):
                execute(contract, table, root)
            c["inputs"].append({"path": "synthetic_source", "role": "discovery"})
            contract.write_text(json.dumps(c))
            import primary_comparison
            with patch.object(primary_comparison, "plot") as mock_plot:
                execute(contract, table, root)
                mock_plot.assert_called_once()
            self.assertIn("missing_arm", (root / "contrasts.tsv").read_text())

if __name__ == "__main__":
    unittest.main()
