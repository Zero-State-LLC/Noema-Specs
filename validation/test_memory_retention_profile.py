import json
import unittest
from pathlib import Path

from memory_retention_profile import validate_profile

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "examples" / "controller-memory-retention"


def load_fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class MemoryRetentionProfileTests(unittest.TestCase):
    def test_synthetic_profile_is_schema_and_semantically_valid(self):
        profile = load_fixture("fixture-profile.json")
        self.assertEqual(validate_profile(profile), [])

    def test_overcommitted_components_are_rejected(self):
        profile = load_fixture("negative-overcommitted-profile.json")
        self.assertTrue(any("exceed max_total_bytes" in e for e in validate_profile(profile)))

    def test_summary_and_pin_subquotas_cannot_exceed_database_budget(self):
        profile = load_fixture("negative-summary-profile.json")
        errors = validate_profile(profile)
        self.assertTrue(any("max_summary_bytes" in e for e in errors))
        self.assertTrue(any("max_operator_pin_bytes" in e for e in errors))

    def test_fixture_profile_cannot_qualify_deployment(self):
        profile = load_fixture("fixture-profile.json")
        self.assertTrue(any("fixture profile" in e for e in validate_profile(profile, deployment=True)))

    def test_deployment_requires_both_pin_limits_to_be_zero(self):
        profile = load_fixture("fixture-profile.json")
        profile["qualification_status"] = "measured"
        self.assertEqual(validate_profile(profile, deployment=True), [])
        for count, size in ((1, 256), (1, 0), (0, 256)):
            with self.subTest(count=count, size=size):
                profile["limits"].update(max_operator_pin_count=count, max_operator_pin_bytes=size)
                errors = validate_profile(profile, deployment=True)
                self.assertTrue(any("deployment requires disabled operator pins" in e for e in errors))

    def test_missing_compaction_reserve_field_is_rejected(self):
        profile = load_fixture("fixture-profile.json")
        del profile["limits"]["reserve_compaction_temp_bytes"]
        self.assertTrue(any("reserve_compaction_temp_bytes" in e for e in validate_profile(profile)))


if __name__ == "__main__":
    unittest.main()
