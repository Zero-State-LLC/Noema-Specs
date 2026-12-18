import json
import unittest
from pathlib import Path

from memory_capacity_status import validate_capacity_status

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "examples" / "controller-memory-retention"


def load_fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class MemoryCapacityStatusTests(unittest.TestCase):
    def test_synthetic_capacity_status_is_valid(self):
        self.assertEqual(validate_capacity_status(load_fixture("fixture-capacity-status.json")), [])

    def test_private_payload_is_rejected(self):
        errors = validate_capacity_status(load_fixture("negative-capacity-status-private-payload.json"))
        self.assertTrue(any("private_payload" in error for error in errors))

    def test_inconsistent_component_sum_is_rejected(self):
        errors = validate_capacity_status(load_fixture("negative-capacity-status-total-mismatch.json"))
        self.assertTrue(any("must equal database_bytes" in error for error in errors))

    def test_total_above_physical_cap_is_rejected(self):
        errors = validate_capacity_status(load_fixture("negative-capacity-status-over-cap.json"))
        self.assertTrue(any("exceeds max_total_bytes" in error for error in errors))

    def test_unknown_state_is_rejected(self):
        status = load_fixture("fixture-capacity-status.json")
        status["state"] = "WORLD_PAUSED"
        self.assertTrue(validate_capacity_status(status))

    def test_missing_or_invalid_profile_can_report_unknown_cap(self):
        for reason in ("PROFILE_MISSING", "PROFILE_INVALID"):
            with self.subTest(reason=reason):
                status = load_fixture("fixture-capacity-status.json")
                status.update(state="DEGRADED", reason_code=reason, profile_id=None)
                status["usage"]["max_total_bytes"] = None
                self.assertEqual(validate_capacity_status(status), [])
                status["usage"]["total_bytes"] += 1
                errors = validate_capacity_status(status)
                self.assertTrue(any("must equal database_bytes" in e for e in errors))

    def test_unknown_cap_is_explicit_and_limited_to_profile_errors(self):
        status = load_fixture("fixture-capacity-status.json")
        status["usage"]["max_total_bytes"] = None
        self.assertTrue(validate_capacity_status(status))
        status.update(state="DEGRADED", reason_code="PROFILE_UNQUALIFIED")
        self.assertTrue(validate_capacity_status(status))
        status["reason_code"] = "PROFILE_INVALID"
        status["usage"]["max_total_bytes"] = 0
        self.assertTrue(validate_capacity_status(status))
        del status["usage"]["max_total_bytes"]
        self.assertTrue(validate_capacity_status(status))


if __name__ == "__main__":
    unittest.main()
