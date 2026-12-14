"""Proposal-level validation; successful shape does not grant runtime authority."""

from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "specs/human-world-actor-v1.schema.json").read_text())
FIXTURE = json.loads((ROOT / "examples/generation/human-world-actor.json").read_text())
ACTION_SCHEMA = json.loads((ROOT / "specs/human-world-action-v1.schema.json").read_text())
ACTION = json.loads((ROOT / "examples/generation/human-world-action.json").read_text())
MANIFEST_SCHEMA = json.loads((ROOT / "specs/human-action-capabilities-v1.schema.json").read_text())
MANIFEST = json.loads((ROOT / "examples/generation/human-action-capabilities-1.0.json").read_text())
ARGUMENT_SCHEMAS = {
    "human-move-arguments/1.0": json.loads((ROOT / "specs/human-move-arguments-v1.schema.json").read_text()),
    "human-message-arguments/1.0": json.loads((ROOT / "specs/human-message-arguments-v1.schema.json").read_text()),
    "human-build-contribute-arguments/1.0": json.loads((ROOT / "specs/human-build-contribute-arguments-v1.schema.json").read_text()),
}
MESSAGE_ACTION = json.loads((ROOT / "examples/generation/human-world-message-action.json").read_text())


def grant_is_current(grant: dict, world_cycle: int, unix_ms: int) -> bool:
    return (
        grant["expires_at_cycle"] > grant["issued_at"]["cycle"]
        and world_cycle < grant["expires_at_cycle"]
        and grant["expires_at_unix_ms"] > grant["issued_at_unix_ms"]
        and unix_ms < grant["expires_at_unix_ms"]
    )


def request_fits_grant(request: dict, grant: dict, manifest: dict) -> bool:
    capability_id = request["capability_id"]
    if request["manifest_id"] != manifest["manifest_id"]:
        return False
    if capability_id not in grant["capability_ids"]:
        return False
    capability = next((c for c in manifest["capabilities"] if c["capability_id"] == capability_id), None)
    if capability is None:
        return False
    schema = ARGUMENT_SCHEMAS.get(capability["arguments_schema_id"])
    if schema is None:
        return False
    return not list(Draft202012Validator(schema).iter_errors(request["arguments"]))


class HumanWorldActorV1Tests(unittest.TestCase):
    def test_explicit_opt_in_fixture_is_valid(self) -> None:
        Draft202012Validator(SCHEMA).validate(FIXTURE)

    def test_server_bound_human_action_envelope_is_valid(self) -> None:
        Draft202012Validator(ACTION_SCHEMA).validate(ACTION)
        Draft202012Validator(MANIFEST_SCHEMA).validate(MANIFEST)
        Draft202012Validator(ACTION_SCHEMA).validate(MESSAGE_ACTION)
        self.assertTrue(request_fits_grant(MESSAGE_ACTION, FIXTURE["session_grant"], MANIFEST))
        Draft202012Validator(ARGUMENT_SCHEMAS["human-message-arguments/1.0"]).validate(MESSAGE_ACTION["arguments"])
        self.assertEqual("player.Atlas", MESSAGE_ACTION["arguments"]["recipient_id"])

    def test_action_capability_and_closed_arguments_are_bound_to_grant(self) -> None:
        grant = FIXTURE["session_grant"]
        self.assertTrue(request_fits_grant(ACTION, grant, MANIFEST))
        ungranted = copy.deepcopy(grant)
        ungranted["capability_ids"].remove(ACTION["capability_id"])
        self.assertFalse(request_fits_grant(ACTION, ungranted, MANIFEST))
        wrong_arguments = copy.deepcopy(ACTION)
        wrong_arguments["arguments"]["privileged"] = True
        Draft202012Validator(ACTION_SCHEMA).validate(wrong_arguments)
        self.assertFalse(request_fits_grant(wrong_arguments, grant, MANIFEST))
        wrong_manifest = copy.deepcopy(ACTION)
        wrong_manifest["manifest_id"] = "human-action-capabilities/2.0"
        self.assertFalse(request_fits_grant(wrong_manifest, grant, MANIFEST))

    def test_human_action_cannot_supply_world_actor_identity(self) -> None:
        case = copy.deepcopy(ACTION)
        case["actor_id"] = FIXTURE["actor_id"]
        with self.assertRaises(ValidationError):
            Draft202012Validator(ACTION_SCHEMA).validate(case)
        case = copy.deepcopy(ACTION)
        case["arguments"]["player_id"] = "player.forged"
        with self.assertRaises(ValidationError):
            Draft202012Validator(ACTION_SCHEMA).validate(case)

    def test_research_export_is_explicit_and_defaults_false(self) -> None:
        self.assertFalse(FIXTURE["consent"]["research_export"])
        Draft202012Validator(SCHEMA).validate(FIXTURE)
        missing = copy.deepcopy(FIXTURE)
        del missing["consent"]["research_export"]
        with self.assertRaises(ValidationError):
            Draft202012Validator(SCHEMA).validate(missing)

    def test_unknown_manifest_capability_is_denied(self) -> None:
        unknown = copy.deepcopy(ACTION)
        unknown["capability_id"] = "human.teleport/1.0"
        self.assertFalse(request_fits_grant(unknown, FIXTURE["session_grant"], MANIFEST))

    def test_agent_identity_cannot_be_added(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["player_id"] = "player.from-human-account"
        with self.assertRaises(ValidationError):
            Draft202012Validator(SCHEMA).validate(case)

    def test_account_identity_cannot_be_added(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["email"] = "person@example.invalid"
        with self.assertRaises(ValidationError):
            Draft202012Validator(SCHEMA).validate(case)

    def test_inhabitation_requires_explicit_consent(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["consent"]["world_inhabitation"] = False
        with self.assertRaises(ValidationError):
            Draft202012Validator(SCHEMA).validate(case)

    def test_duplicate_capability_grant_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["session_grant"]["capability_ids"] = ["human.move/1.0", "human.move/1.0"]
        with self.assertRaises(ValidationError):
            Draft202012Validator(SCHEMA).validate(case)

    def test_unknown_capability_grant_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["session_grant"]["capability_ids"].append("human.teleport/1.0")
        with self.assertRaises(ValidationError):
            Draft202012Validator(SCHEMA).validate(case)

    def test_expired_grant_is_rejected_by_semantic_check(self) -> None:
        grant = FIXTURE["session_grant"]
        self.assertTrue(grant_is_current(grant, 23, 1797203599999))
        self.assertFalse(grant_is_current(grant, 24, 1797200000001))
        self.assertFalse(grant_is_current(grant, 13, 1797203600000))
        invalid = copy.deepcopy(grant)
        invalid["expires_at_cycle"] = invalid["issued_at"]["cycle"]
        self.assertFalse(grant_is_current(invalid, 12, 1797200000000))


if __name__ == "__main__":
    unittest.main()
