# validation/test_memory_capacity_status.py

- load_fixture · function · L11-L12 — def load_fixture(name: str) -> dict
- MemoryCapacityStatusTests · class · L15-L57 — class MemoryCapacityStatusTests(unittest.TestCase)
- test_synthetic_capacity_status_is_valid · method · L16-L17 — def test_synthetic_capacity_status_is_valid(self)
- test_private_payload_is_rejected · method · L19-L21 — def test_private_payload_is_rejected(self)
- test_inconsistent_component_sum_is_rejected · method · L23-L25 — def test_inconsistent_component_sum_is_rejected(self)
- test_total_above_physical_cap_is_rejected · method · L27-L29 — def test_total_above_physical_cap_is_rejected(self)
- test_unknown_state_is_rejected · method · L31-L34 — def test_unknown_state_is_rejected(self)
- test_missing_or_invalid_profile_can_report_unknown_cap · method · L36-L45 — def test_missing_or_invalid_profile_can_report_unknown_cap(self)
- test_unknown_cap_is_explicit_and_limited_to_profile_errors · method · L47-L57 — def test_unknown_cap_is_explicit_and_limited_to_profile_errors(self)
