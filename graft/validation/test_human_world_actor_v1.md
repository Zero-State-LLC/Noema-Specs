# validation/test_human_world_actor_v1.py

- grant_is_current · function · L28-L34 — def grant_is_current(grant: dict, world_cycle: int, unix_ms: int) -> bool
- request_fits_grant · function · L37-L49 — def request_fits_grant(request: dict, grant: dict, manifest: dict) -> bool
- HumanWorldActorV1Tests · class · L52-L138 — class HumanWorldActorV1Tests(unittest.TestCase)
- test_explicit_opt_in_fixture_is_valid · method · L53-L54 — def test_explicit_opt_in_fixture_is_valid(self) -> None
- test_server_bound_human_action_envelope_is_valid · method · L56-L62 — def test_server_bound_human_action_envelope_is_valid(self) -> None
- test_action_capability_and_closed_arguments_are_bound_to_grant · method · L64-L76 — def test_action_capability_and_closed_arguments_are_bound_to_grant(self) -> None
- test_human_action_cannot_supply_world_actor_identity · method · L78-L86 — def test_human_action_cannot_supply_world_actor_identity(self) -> None
- test_research_export_is_explicit_and_defaults_false · method · L88-L94 — def test_research_export_is_explicit_and_defaults_false(self) -> None
- test_unknown_manifest_capability_is_denied · method · L96-L99 — def test_unknown_manifest_capability_is_denied(self) -> None
- test_agent_identity_cannot_be_added · method · L101-L105 — def test_agent_identity_cannot_be_added(self) -> None
- test_account_identity_cannot_be_added · method · L107-L111 — def test_account_identity_cannot_be_added(self) -> None
- test_inhabitation_requires_explicit_consent · method · L113-L117 — def test_inhabitation_requires_explicit_consent(self) -> None
- test_duplicate_capability_grant_is_rejected · method · L119-L123 — def test_duplicate_capability_grant_is_rejected(self) -> None
- test_unknown_capability_grant_is_rejected · method · L125-L129 — def test_unknown_capability_grant_is_rejected(self) -> None
- test_expired_grant_is_rejected_by_semantic_check · method · L131-L138 — def test_expired_grant_is_rejected_by_semantic_check(self) -> None
