"""Shape-only conformance for the proposed hosted identity extension."""
import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "specs/observation-identity.v1.schema.json"
FIXTURES = ROOT / "examples/observation-identity-v1/cases.json"


class ObservationIdentityTests(unittest.TestCase):
    def validator(self):
        self.assertTrue(SCHEMA.is_file(), "dedicated candidate identity schema must exist")
        schema = json.loads(SCHEMA.read_text())
        Draft202012Validator.check_schema(schema)
        return Draft202012Validator(schema)

    def test_candidate_schema_exists(self):
        self.validator()

    def test_machine_cases(self):
        validator = self.validator()
        packet = json.loads(FIXTURES.read_text())
        self.assertEqual(packet["status"], "synthetic_candidate_shape_only")
        self.assertGreaterEqual(len(packet["cases"]), 8)
        for case in packet["cases"]:
            with self.subTest(case=case["id"]):
                self.assertEqual(validator.is_valid(case["observation"]), case["valid"])

    def test_every_required_field_and_numeric_boolean_rejection(self):
        validator = self.validator()
        base = dict(identity_schema="noema.observation-identity/1", world_id="world.test",
                    genesis_id="genesis.test", player_id="player.test", controller_id="controller.test",
                    profile="hosted", protocol="agent-protocol/v1", cycle=0, sequence=0)
        self.assertTrue(validator.is_valid(base))
        for field in base:
            value = copy.deepcopy(base)
            del value[field]
            with self.subTest(missing=field):
                self.assertFalse(validator.is_valid(value))
        for field in ("sequence", "cycle", "revision"):
            for bad in (True, False, -1, 1.5, "1", None):
                with self.subTest(field=field, bad=bad):
                    self.assertFalse(validator.is_valid(dict(base, **{field: bad})))
        for field in ("world_id", "genesis_id", "player_id", "controller_id"):
            for bad in ("", " x", "x ", "x\n", "x\u0000y", "x" * 257):
                with self.subTest(field=field, bad=repr(bad)):
                    self.assertFalse(validator.is_valid(dict(base, **{field: bad})))


if __name__ == "__main__":
    unittest.main()
