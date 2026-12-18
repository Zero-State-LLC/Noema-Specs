"""Validation for RFC-0156's bounded public WATCH facility class fragment."""
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


class WatchFacilityKindContractTests(unittest.TestCase):
    def test_fixture_matrix(self):
        schema_path = ROOT / "specs" / "watch-public-facility-kind.draft.schema.json"
        cases_path = ROOT / "examples" / "watch-public-facility-kind" / "contract-cases.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        cases = json.loads(cases_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema)
        self.assertEqual(set(cases), {"valid", "invalid"})
        for group, expected in (("valid", True), ("invalid", False)):
            self.assertTrue(cases[group])
            for value in cases[group]:
                with self.subTest(group=group, value=value):
                    self.assertEqual(validator.is_valid(value), expected)


if __name__ == "__main__":
    unittest.main()
