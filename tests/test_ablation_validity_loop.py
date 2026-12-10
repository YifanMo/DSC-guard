from __future__ import annotations

import sys
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import run_ablation_validity_loop as ablation  # type: ignore


class AblationValidityLoopTests(unittest.TestCase):
    def test_builds_six_variants_over_both_datasets(self) -> None:
        result = ablation.build_result(runtime_hours=4)

        self.assertEqual("RQ4", result["rq"])
        self.assertEqual(6, len(result["variants"]))
        self.assertEqual(470, result["denominators"]["incident_logs_total"])
        self.assertEqual(10_000, result["denominators"]["benign_logs_total"])
        self.assertEqual(34, result["denominators"]["final_failure_sites"])

        for row in result["variants"]:
            self.assertIn("ground_truth", row)
            self.assertIn("large_scale", row)
            self.assertNotIn("actor_recall", row)

    def test_full_variant_reproduces_current_paper_numbers(self) -> None:
        result = ablation.build_result(runtime_hours=4)
        full = next(row for row in result["variants"] if row["variant"] == "full_dsc_guard")

        self.assertEqual(6, full["ground_truth"]["labelled_failures_detected"])
        self.assertEqual(6, full["ground_truth"]["labelled_failures_total"])
        self.assertEqual(431, full["ground_truth"]["incident_logs_retained"])
        self.assertEqual(349, full["ground_truth"]["benign_logs_reported"])
        self.assertEqual(9_651, full["ground_truth"]["benign_logs_filtered"])
        self.assertEqual(3_712, full["large_scale"]["rows_retained_for_semantic_check"])
        self.assertEqual(1_589, full["large_scale"]["verified_normal_rows_filtered"])
        self.assertEqual(34, full["large_scale"]["final_failure_sites"])
        self.assertEqual(62_977, full["large_scale"]["large_scale_semantic_logs_retained"])
        self.assertEqual(62_977, full["large_scale"]["large_scale_semantic_logs_total"])

    def test_large_scale_metrics_are_not_precision_recall_labels(self) -> None:
        result = ablation.build_result(runtime_hours=4)
        for row in result["variants"]:
            large_scale = row["large_scale"]
            self.assertIn("rows_retained_for_semantic_check", large_scale)
            self.assertIn("verified_normal_rows_filtered", large_scale)
            self.assertIn("review_or_unknown_rows", large_scale)
            self.assertNotIn("precision", large_scale)
            self.assertNotIn("recall", large_scale)


if __name__ == "__main__":
    unittest.main()
