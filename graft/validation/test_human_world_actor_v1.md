# validation/test_human_world_actor_v1.py

- grant_is_current · function · L27-L33 — def grant_is_current(grant: dict, world_cycle: int, unix_ms: int) -> bool
- request_fits_grant · function · L36-L48 — def request_fits_grant(request: dict, grant: dict, manifest: dict) -> bool
- HumanWorldActorV1Tests · class · L51-L127 — class HumanWorldActorV1Tests(unittest.TestCase)
- test_explicit_opt_in_fixture_is_valid · method · L52-L53 — def test_explicit_opt_in_fixture_is_valid(self) -> None
- test_server_bound_human_action_envelope_is_valid · method · L55-L57 — def test_server_bound_human_action_envelope_is_valid(self) -> None
- test_action_capability_and_closed_arguments_are_bound_to_grant · method · L59-L71 — def test_action_capability_and_closed_arguments_are_bound_to_grant(self) -> None
- test_human_action_cannot_supply_world_actor_identity · method · L73-L81 — def test_human_action_cannot_supply_world_actor_identity(self) -> None
- test_research_export_is_explicit_and_defaults_false · method · L83-L89 — def test_research_export_is_explicit_and_defaults_false(self) -> None
- test_unknown_manifest_capability_is_denied · method · L91-L94 — def test_unknown_manifest_capability_is_denied(self) -> None
- test_agent_identity_cannot_be_added · method · L96-L100 — def test_agent_identity_cannot_be_added(self) -> None
- test_account_identity_cannot_be_added · method · L102-L106 — def test_account_identity_cannot_be_added(self) -> None
- test_inhabitation_requires_explicit_consent · method · L108-L112 — def test_inhabitation_requires_explicit_consent(self) -> None
- test_duplicate_action_allowlist_is_rejected · method · L114-L118 — def test_duplicate_action_allowlist_is_rejected(self) -> None
- test_expired_grant_is_rejected_by_semantic_check · method · L120-L127 — def test_expired_grant_is_rejected_by_semantic_check(self) -> None
