from __future__ import annotations

import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import run_dsc_guard_experiments as exp  # type: ignore  # noqa: E402
from verify_trace import Verifier  # type: ignore  # noqa: E402


class DscGuardExperimentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cases = exp._active_cases()

    def test_rq1_gold_loader_covers_active_cases(self) -> None:
        result = exp.run_rq1(self.cases)
        self.assertEqual(6, result["case_count"])
        self.assertEqual(set(self.cases), {row["case"] for row in result["cases"]})
        self.assertEqual(6, result["automatic_case_count"])
        self.assertEqual(0, result["manual_seed_supported_case_count"])

    def test_rq2_excludes_unknown_from_fp_denominator(self) -> None:
        result = exp.run_rq2(self.cases)
        benign = result["benign"]
        self.assertIsNotNone(benign)
        self.assertEqual(
            benign["sample_rows"],
            benign["labelled_benign_rows"] + benign["unknown_rows"],
        )
        self.assertEqual(0, benign["full_dsc_guard"]["labelled_row_fp"])
        self.assertIn("abi_only_parser", result["baselines"])
        self.assertIn("tx_level_only_impact_visibility", result["baselines"])
        self.assertIn("full_dsc_guard", result["baselines"])

    def test_rq2_log_level_metrics_have_labelled_and_unknown_denominators(self) -> None:
        result = exp.run_rq2(self.cases)
        log_level = result["log_level"]
        positive = log_level["positive"]
        benign = log_level["benign"]
        self.assertGreater(positive["target_log_records"], 0)
        self.assertEqual(positive["target_log_records"], positive["detected_target_log_records"])
        self.assertGreater(positive["context_only_records_excluded_from_recall"], 0)
        self.assertGreater(positive["early_evidence_target_log_records"], 0)
        self.assertEqual(
            positive["early_evidence_target_log_records"],
            positive["directly_alerted_context_log_records"],
        )
        self.assertEqual(1.0, positive["direct_violation_recall"])
        self.assertEqual(
            positive["all_semantic_log_records"],
            positive["target_log_records"] + positive["support_only_context_records"],
        )
        self.assertEqual(
            positive["context_log_records_included_in_all_denominator"],
            positive["early_evidence_target_log_records"] + positive["support_only_context_records"],
        )
        self.assertLess(positive["all_semantic_log_alert_recall"], 1.0)
        self.assertGreater(positive["incident_log_warning_recall"], 0.85)
        self.assertEqual(1.0, positive["semantic_log_replay_coverage"])
        self.assertGreater(positive["semantic_marker_target_records"], 0)
        self.assertEqual(0, benign["confirmed_fp_log_rows"])
        self.assertEqual(0.0, benign["fp_log_rate"])
        self.assertEqual(1.0, log_level["labelled_benign_precision"])
        self.assertEqual(
            benign["materialized_log_rows"],
            benign["labelled_benign_log_rows"] + benign["unknown_log_rows_excluded"],
        )
        self.assertNotIn("needs_review_case_asset_other_feed", benign["status_counts"])
        self.assertEqual(
            benign["labelled_benign_log_rows"],
            benign["status_counts"]["labelled_benign_after_artifact_inspection"],
        )

    def test_collateral_enabling_supply_requires_same_actor_impact(self) -> None:
        case = self.cases["venus_luna"]
        stale = {
            "event_type": "STALE_ORACLE_START",
            "tx_hash": "0x" + "1" * 64,
            "block_number": 1,
            "decoded": {"asset": "LUNA", "reason": "fixture"},
        }
        supply = {
            "event_type": "SUPPLY",
            "tx_hash": "0x" + "2" * 64,
            "block_number": 2,
            "decoded": {"asset": "LUNA", "supplier": "0xaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "amount": "100"},
        }
        no_impact = Verifier(case, [stale, supply]).replay()
        self.assertNotIn(
            "collateral_enabling_supply_under_stale_oracle",
            {alert["type"] for alert in no_impact["alerts"]},
        )

        borrow = {
            "event_type": "BORROW",
            "tx_hash": "0x" + "3" * 64,
            "block_number": 3,
            "decoded": {
                "borrower": "0xaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
                "collateral_asset": "LUNA",
                "borrow_asset": "BUSD",
                "borrow_amount": "1",
            },
        }
        with_impact = Verifier(case, [stale, supply, borrow]).replay()
        self.assertIn(
            "collateral_enabling_supply_under_stale_oracle",
            {alert["type"] for alert in with_impact["alerts"]},
        )

    def test_rq3_does_not_fabricate_negative_lead_time(self) -> None:
        result = exp.run_rq3(self.cases)
        self.assertEqual(6, result["case_count"])
        for row in result["cases"]:
            if row["lead_time_seconds"] is not None:
                self.assertGreaterEqual(row["lead_time_seconds"], 0)
            self.assertIn(
                row["lead_time_status"],
                {"pre_attack_observed", "semantic_marker_only", "same_tx", "same_block", "not_observed"},
            )

    def test_rq4_actor_localization_metrics_are_bounded(self) -> None:
        result = exp.run_rq4(self.cases)
        self.assertEqual(6, result["case_count"])
        self.assertGreater(result["known_actor_total"], 0)
        self.assertGreaterEqual(result["micro_actor_recall"], 0)
        self.assertLessEqual(result["micro_actor_recall"], 1)
        for row in result["cases"]:
            if row["actor_recall"] is not None:
                self.assertGreaterEqual(row["actor_recall"], 0)
                self.assertLessEqual(row["actor_recall"], 1)


if __name__ == "__main__":
    unittest.main()
