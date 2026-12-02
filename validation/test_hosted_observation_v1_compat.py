"""Compatibility boundary tests for canonical hosted-observation.v1 affordances.

Regression guard for Noema #1044 and Draft Noema-Specs #494:
canonical ``specs/hosted-observation.v1.schema.json`` closes ``$defs/affordance``
(``additionalProperties: false``) so legacy and negotiated v1 observers continue
receiving strictly v1-valid affordance rows without unnegotiated extensions such
as ``governance_publication``.
"""

import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
HOSTED_V1_SCHEMA = ROOT / "specs/hosted-observation.v1.schema.json"
HOSTED_NEGOTIATED_FIXTURE = (
    ROOT / "examples/observation-identity-v1/hosted-negotiated-response.json"
)


def _valid_org_office_act_affordance() -> dict:
    return {
        "action": "ORG_OFFICE_ACT",
        "verb": "COMMIT",
        "operation": "ORG_OFFICE_ACT",
        "label": "Post Synthetic Guild notice",
        "cmd": "",
        "org_id": "org.synthetic",
        "target_id": "org.synthetic",
        "requires": {"compute": 1},
        "available": True,
        "kind": "organization",
    }


class HostedObservationV1CompatTests(unittest.TestCase):
    def _load_schema(self) -> dict:
        schema = json.loads(HOSTED_V1_SCHEMA.read_text())
        Draft202012Validator.check_schema(schema)
        return schema

    def _base_observation(self) -> dict:
        return copy.deepcopy(
            json.loads(HOSTED_NEGOTIATED_FIXTURE.read_text())["observation"]
        )

    def test_v1_affordance_schema_stays_closed_without_governance_publication(self):
        schema = self._load_schema()
        affordance_def = schema["$defs"]["affordance"]
        self.assertIs(affordance_def.get("additionalProperties"), False)
        self.assertNotIn("governance_publication", affordance_def.get("properties", {}))

    def test_v1_accepts_org_office_act_affordance_without_governance_publication(self):
        validator = Draft202012Validator(self._load_schema())
        observation = self._base_observation()
        observation["available_actions"] = ["ORG_OFFICE_ACT"]
        observation["affordances"] = [_valid_org_office_act_affordance()]
        self.assertEqual(list(validator.iter_errors(observation)), [])

    def test_v1_rejects_unnegotiated_governance_publication_on_affordance(self):
        validator = Draft202012Validator(self._load_schema())
        for candidate_value in (True, False):
            with self.subTest(governance_publication=candidate_value):
                observation = self._base_observation()
                affordance = _valid_org_office_act_affordance()
                affordance["governance_publication"] = candidate_value
                observation["available_actions"] = ["ORG_OFFICE_ACT"]
                observation["affordances"] = [affordance]

                errors = list(validator.iter_errors(observation))
                self.assertTrue(
                    errors,
                    "hosted-observation.v1 must reject unnegotiated governance_publication",
                )
                self.assertTrue(
                    any(
                        error.validator == "additionalProperties"
                        and list(error.path) == ["affordances", 0]
                        and "governance_publication" in error.message
                        for error in errors
                    ),
                    f"expected additionalProperties error on affordances[0], got: {errors}",
                )


if __name__ == "__main__":
    unittest.main()
