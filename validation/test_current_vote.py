"""Check the draft hosted fragment and consistency of its illustrative vectors."""
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1] / "specify" / "generation"
SCHEMA = json.loads((ROOT / "current-vote.schema.json").read_text())
CASES = json.loads((ROOT / "current-vote.cases.json").read_text())


class CurrentVoteTest(unittest.TestCase):
    def test_fragment(self):
        Draft202012Validator.check_schema(SCHEMA)
        shape = Draft202012Validator(SCHEMA)
        for label in ("valid_arguments", "invalid_arguments"):
            for args in CASES[label]:
                with self.subTest(args=args):
                    vote = {"command": "WAIT_IF_CURRENT", "arguments": args}
                    self.assertEqual(shape.is_valid(vote), label == "valid_arguments")
        self.assertFalse(shape.is_valid({"command": "WAIT_IF_CURRENT"}))
        for alias in ("WAIT", "wait_if_current", "COMMIT"):
            self.assertFalse(shape.is_valid({"command": alias, "arguments": {"expected_cycle": 147}}))

    def test_fresh_quorum_vectors(self):
        cycle = CASES["initial_cycle"]
        for row in CASES["fresh_quorum"]:
            with self.subTest(row=row):
                prior = row["wait_until_cycle"]
                eligible = row["expected_cycle"] == cycle and (prior is None or prior <= cycle)
                self.assertEqual(row["outcome"], "WAIT" if eligible else "STALE_HEAD")
