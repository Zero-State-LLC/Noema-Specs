# validation/test_memory_retention_profile.py

- load_fixture · function · L11-L12 — def load_fixture(name: str) -> dict
- MemoryRetentionProfileTests · class · L15-L47 — class MemoryRetentionProfileTests(unittest.TestCase)
- test_synthetic_profile_is_schema_and_semantically_valid · method · L16-L18 — def test_synthetic_profile_is_schema_and_semantically_valid(self)
- test_overcommitted_components_are_rejected · method · L20-L22 — def test_overcommitted_components_are_rejected(self)
- test_summary_and_pin_subquotas_cannot_exceed_database_budget · method · L24-L28 — def test_summary_and_pin_subquotas_cannot_exceed_database_budget(self)
- test_fixture_profile_cannot_qualify_deployment · method · L30-L32 — def test_fixture_profile_cannot_qualify_deployment(self)
- test_deployment_requires_both_pin_limits_to_be_zero · method · L34-L42 — def test_deployment_requires_both_pin_limits_to_be_zero(self)
- test_missing_compaction_reserve_field_is_rejected · method · L44-L47 — def test_missing_compaction_reserve_field_is_rejected(self)
