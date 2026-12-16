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


if __name__ == "__main__":
    unittest.main()
