"""Source-only full-wire and identity-shape conformance for Draft RFC-0145."""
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

    def test_closed_generic_full_wire_rejects_unconditional_extension(self):
        legacy = json.loads((ROOT / "examples/observations/look-room-ok.json").read_text())
        validator = Draft202012Validator(json.loads((ROOT / "specs/observation.schema.json").read_text()))
        self.assertTrue(validator.is_valid(legacy))
        extended = dict(legacy, identity_schema="noema.observation-identity/1",
                        genesis_id="genesis.synthetic", player_id="player.synthetic",
                        controller_id="controller.synthetic", profile="hosted",
                        protocol="agent-protocol/v1", sequence=1)
        self.assertFalse(validator.is_valid(extended))
        self.assertTrue(any(error.validator == "additionalProperties"
                            for error in validator.iter_errors(extended)))
        self.assertIs(validator.schema["additionalProperties"], False)

    def wire_schema(self):
        schema = json.loads((ROOT / "specs/hosted-observation.v1.schema.json").read_text())
        Draft202012Validator.check_schema(schema)
        return schema

    def wire_response(self, kind="negotiated"):
        return json.loads((FIXTURES.parent / f"hosted-{kind}-response.json").read_text())

    def test_complete_hosted_legacy_and_negotiated_observations(self):
        schema = self.wire_schema()
        full = Draft202012Validator(schema)
        negotiated = self.wire_response()
        legacy = self.wire_response("legacy")
        for response in (legacy, negotiated):
            self.assertEqual(set(response), {"ok", "request_id", "observation"})
            self.assertIs(response["ok"], True)
            self.assertGreater(len(response["observation"]), 30)
        self.assertEqual(list(full.iter_errors(negotiated["observation"])), [])
        self.assertTrue(self.validator().is_valid(negotiated["observation"]))
        self.assertFalse(full.is_valid(legacy["observation"]))
        self.assertFalse(self.validator().is_valid(legacy["observation"]))
        self.assertFalse(full.is_valid(negotiated), "schema targets observation, not envelope")
        extension = {"identity_schema", "world_id", "genesis_id", "controller_id", "profile", "protocol", "revision"}
        stripped = {k: v for k, v in negotiated["observation"].items() if k not in extension}
        self.assertEqual(stripped, legacy["observation"], "negotiation must not rewrite gameplay payload")
        # A test-local source-shaped legacy view, NOT a replacement generic contract.
        legacy_shape = copy.deepcopy(schema)
        legacy_shape["required"] = [k for k in schema["required"] if k not in extension]
        for key in extension:
            del legacy_shape["properties"][key]
        self.assertEqual(list(Draft202012Validator(legacy_shape).iter_errors(legacy["observation"])), [])
        generic = Draft202012Validator(json.loads((ROOT / "specs/observation.schema.json").read_text()))
        self.assertFalse(generic.is_valid(legacy["observation"]), "pre-existing hosted/generic representation mismatch")
        self.assertFalse(generic.is_valid(negotiated["observation"]))

    def test_full_wire_required_fields_and_nested_shape(self):
        schema = self.wire_schema()
        validator = Draft202012Validator(schema)
        base = self.wire_response()["observation"]
        for field in schema["required"]:
            value = copy.deepcopy(base)
            del value[field]
            with self.subTest(missing=field):
                self.assertFalse(validator.is_valid(value))
        mutations = [
            (("available_actions",), "OBSERVE"),
            (("cycle",), True), (("sequence",), -1), (("revision",), False),
            (("identity_schema",), "noema.observation-identity/2"),
            (("genesis_id",), " bad"), (("profile",), "offline"),
            (("location", "exits", 0, "two_way"), "yes"),
            (("location", "entities", 0, "condition"), "good"),
            (("budgets", "energy"), "80"),
            (("budgets", "energy"), 80.5),
            (("budgets", "influence"), 1.5),
            (("budgets", "attention"), 8.5),
            (("budgets", "compute"), 64.25),
            (("budgets", "storage"), 16.5),
            (("messages", 0, "delivered_cycle"), True),
            (("organizations", 0, "members"), {}),
            (("affordances", 0, "available"), "true"),
            (("inventory", 0, "condition"), None),
            (("open_contracts", 0, "target_condition"), "90"),
            (("services", 0, "operations"), "TRADE"),
            (("unregistered_field",), "must not silently extend complete wire"),
        ]
        for path, bad in mutations:
            value = copy.deepcopy(base)
            parent = value
            for key in path[:-1]:
                parent = parent[key]
            parent[path[-1]] = bad
            with self.subTest(path=path):
                self.assertFalse(validator.is_valid(value))
        fragment = json.loads(FIXTURES.read_text())["cases"][0]["observation"]
        self.assertTrue(self.validator().is_valid(fragment))
        self.assertFalse(validator.is_valid(fragment), "identity fragment is not a full observation")

    def test_open_contracts_absence_and_empty_array_both_valid_and_distinct(self):
        schema = self.wire_schema()
        validator = Draft202012Validator(schema)
        self.assertNotIn("open_contracts", schema["required"])
        absent = copy.deepcopy(self.wire_response()["observation"])
        absent.pop("open_contracts", None)
        empty = copy.deepcopy(absent)
        empty["open_contracts"] = []
        null_val = copy.deepcopy(absent)
        null_val["open_contracts"] = None
        self.assertEqual(list(validator.iter_errors(absent)), [])
        self.assertEqual(list(validator.iter_errors(empty)), [])
        self.assertNotEqual(absent, empty)
        self.assertFalse(validator.is_valid(null_val), "wire null is invalid; absence must omit key")

    def test_full_wire_shape_does_not_authenticate_world(self):
        value = self.wire_response()["observation"]
        value["world_id"] = "world.other"
        value["player_id"] = "player.other"
        self.assertTrue(Draft202012Validator(self.wire_schema()).is_valid(value))
        # Binding rejection belongs to the authenticated runtime/SDK, not JSON Schema.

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
