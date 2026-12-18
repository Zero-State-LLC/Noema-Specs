"""Offline regression cases for the external receipt chain in ADR-0009."""
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COHORT = "evidence/psr1-study/psr1_cohort_summary.json"


class ReceiptCustody(unittest.TestCase):
    def setUp(self):
        # Synthetic fragments exercise the links only. No operator evidence is created.
        self.enrollment = {"receipt_type": "psr1_tier3_enrollment"}
        self.cohort = {"delta_cycle": 24, "world_id": "example", "worker_version_id": "v"}
        self.study = {"verdict": "PROMOTE_HOSTED_STUDY", "psr1_receipt_ref": COHORT,
                      "world_id": "example", "worker_version_id": "v"}

    def check(self, enrollment=None, cohort=None, study=None, snapshot=None):
        from psr_custody import assess
        return assess(enrollment, cohort, study, snapshot)

    def test_empty_directory_is_pending(self):
        self.assertEqual(self.check(), "PENDING")

    def test_enrollment_alone_is_pending_cohort(self):
        self.assertEqual(self.check(self.enrollment), "ENROLLMENT")

    def test_cohort_is_pending_study(self):
        self.assertEqual(self.check(self.enrollment, self.cohort), "COHORT")

    def test_linked_chain_supports_both_documented_path_bases(self):
        for ref in [COHORT, Path(COHORT).name, "./" + COHORT]:
            with self.subTest(ref=ref):
                self.assertEqual(self.check(self.enrollment, self.cohort,
                                            dict(self.study, psr1_receipt_ref=ref)), "LINKED")

    def test_reject_cohort_without_enrollment(self):
        with self.assertRaisesRegex(ValueError, "enrollment"):
            self.check(None, self.cohort)

    def test_reject_study_without_both_predecessors(self):
        with self.assertRaises(ValueError):
            self.check(study=self.study)

    def test_reject_study_missing_cohort(self):
        with self.assertRaisesRegex(ValueError, "cohort"):
            self.check(self.enrollment, None, self.study)

    def test_reject_study_missing_enrollment(self):
        with self.assertRaisesRegex(ValueError, "enrollment"):
            self.check(None, self.cohort, self.study)

    def test_hold_never_counts_as_a_promotion(self):
        for enrollment, cohort in [(None, None), (self.enrollment, self.cohort)]:
            self.assertEqual(self.check(enrollment, cohort, dict(self.study, verdict="HOLD")), "HOLD")

    def test_reject_unrecognized_verdict(self):
        with self.assertRaises(ValueError):
            self.check(self.enrollment, self.cohort, dict(self.study, verdict="unknown"))

    def test_reject_non_cohort_references(self):
        for ref in ["internal_cohort_acceptance.json", "psr1_tier3_enrollment.json",
                    "../elsewhere/psr1_cohort_summary.json", "/"+COHORT, "main", "", None]:
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                self.check(self.enrollment, self.cohort, dict(self.study, psr1_receipt_ref=ref))

    def test_reject_internal_evidence_at_an_external_path(self):
        for field, value in [("provenance", "internal_test_world"), ("world_scope", "isolated_test_world"),
                             ("receipt_type", "internal_cohort_acceptance"),
                             ("external_tier3_claimed", False),
                             ("evidence_class", "INTERNAL_HETEROGENEOUS_COHORT")]:
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "internal"):
                self.check(self.enrollment, {**self.cohort, field: value}, self.study)

    def test_reject_mixed_world_or_worker(self):
        for key in ("world_id", "worker_version_id"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, key):
                self.check(self.enrollment, self.cohort, {**self.study, key: "other"})

    def test_absent_optional_cohort_metadata_is_not_a_verified_window(self):
        self.assertEqual(self.check(self.enrollment, {"delta_cycle": 24}, self.study), "UNVERIFIED")

    def test_commit_ref_requires_the_same_summary(self):
        for revision in ("b" * 8, "b" * 40):
            study = dict(self.study, psr1_receipt_ref=revision)
            self.assertEqual(self.check(self.enrollment, self.cohort, study, self.cohort), "LINKED")
            with self.assertRaises(ValueError):
                self.check(self.enrollment, self.cohort, study, dict(self.cohort, delta_cycle=27))
            with self.assertRaises(ValueError):
                self.check(self.enrollment, self.cohort, study, None)

    def test_ref_lookup_reads_only_the_canonical_cohort(self):
        from psr_custody import at_commit
        from unittest.mock import patch
        with patch("subprocess.check_output", return_value=json.dumps(self.cohort).encode()) as git:
            sha = "a" * 40
            self.assertEqual(at_commit(sha), self.cohort)
            self.assertIn(sha + "^{commit}:" + COHORT, git.call_args.args[0])
            git.reset_mock()
            with self.assertRaises(ValueError):
                at_commit("HEAD")
            git.assert_not_called()

    def test_unknown_revision_is_rejected(self):
        from psr_custody import at_commit
        with self.assertRaises(ValueError):
            at_commit("0" * 40)

    def test_internal_only_directory_stays_pending(self):
        from psr_custody import audit
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "internal_cohort_acceptance.json").write_text("{}")
            self.assertEqual(audit(directory), "PENDING")

    def test_directory_follows_the_referenced_commit(self):
        from psr_custody import audit
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            sha = "d" * 40
            for name, data in (("psr1_tier3_enrollment", self.enrollment),
                               ("psr1_cohort_summary", self.cohort),
                               ("hosted_study_promotion", dict(self.study, psr1_receipt_ref=sha))):
                (directory / (name + ".json")).write_text(json.dumps(data))
            with patch("psr_custody.at_commit", return_value=self.cohort) as lookup:
                self.assertEqual(audit(directory), "LINKED")
                lookup.assert_called_once_with(sha)

    def test_scenario_distinguishes_harvest_from_later_review(self):
        doc = (ROOT / "docs/PSR-2-STUDY-READINESS-SCENARIO.md").read_text()
        timing, = (line for line in doc.splitlines() if line.startswith("| Timing |"))
        self.assertIn("adr/0009-psr1-and-study-promotion-evidence.md", timing)
        self.assertIn("same PSR-1 cohort window", timing)
        self.assertIn("never count as natural play", timing)
        self.assertNotIn("Separate from, and after", timing)
