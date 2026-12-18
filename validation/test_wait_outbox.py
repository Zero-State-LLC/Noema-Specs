"""Check recovery vectors for internal consistency, without sending commands."""
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1] / "specify" / "generation"


class RecoveryVectors(unittest.TestCase):
    def test_single_guarded_intent(self):
        schema = json.loads((ROOT / "current-vote.schema.json").read_text())
        contract = json.loads((ROOT / "current-vote.cases.json").read_text())
        study = json.loads((ROOT / "wait-outbox.cases.json").read_text())
        self.assertEqual(study["profile"], contract["profile"])
        Draft202012Validator(schema).validate(study["request"])
        submitted = study["request"]["arguments"]["expected_cycle"]
        repeats = study["repeat_votes"]
        self.assertEqual({(v["confirmed_cycle"], v["cycle"], v["identity_matches"]) for v in repeats},
                         {(submitted, submitted, True), (submitted, submitted - 1, True),
                          (submitted, submitted, False), (submitted + 1, submitted, True)})
        for repeat in repeats:
            self.assertEqual(repeat["sends"], 0)
            current = repeat["cycle"] == submitted == repeat["confirmed_cycle"] and repeat["identity_matches"]
            self.assertEqual(repeat["reason"], "WAIT_OUTBOX_CURRENT" if current else "WAIT_OUTBOX_BLOCKED")
        cases = study["recovery_invocations"]
        self.assertEqual(len(cases), len({(r["cut"], r.get("reply")) for r in cases}))
        self.assertEqual({r["state"] for r in cases}, {"completed", "pending", "blocked"})
        self.assertTrue({"STALE_HEAD", "SETTLEMENT_RESYNC", "missing_receipt", "wrong_request"}
                        <= {r.get("reply") for r in cases})
        for case in cases:
            with self.subTest(case=case):
                self.assertEqual(case["sends"], int("reply" in case))
                if case.get("reply") in ("accepted_nonclosing", "retained_closing"):
                    self.assertEqual(case["state"], "completed")
                    self.assertEqual(case["completed_cycle"], submitted)
                else:
                    self.assertNotIn("completed_cycle", case)
                    self.assertEqual(case["state"], "pending" if case["sends"] else "blocked")
