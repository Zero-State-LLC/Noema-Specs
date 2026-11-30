# Hosted observation wire fixtures

## Current authority, 2026-11-30 17:27Z

The owner accepted RFC0145 at 2026-11-30T17:27:18.861Z. [Decision record](../../docs/integration/OWNER-DECISIONS-2026-11-30.md). The historical fixture provenance and labels below describe their original Draft execution, not current acceptance or deployed support. No historical result or data is rewritten.

## Historical Draft fixture record

**Candidate, not Accepted. Synthetic, source-only, no live data.** These are representative full hosted command response shapes, not captures of production traffic and not proof of runtime behavior. [RFC-0145](../../rfcs/RFC-0145-authenticated-hosted-observation-identity.md) owns negotiation and binding. [Complete schema](../../specs/hosted-observation.v1.schema.json) applies to the `observation` member, not the command response envelope.

## Provenance and coverage

Read-only sibling source inspection on 2026-11-30 used `noema-civilization`, Git HEAD `e02f49ef0700e9bb731f0e1cdc24d1ec424c9bbf`, plus the local Candidate identity work visible at inspection. This is a source baseline, not a clean-tree or published revision claim. Exact source spans: `workers/noema/src/types.ts:136-518` (`ObservationEntity`, `ObservationAffordance`, `Observation`, `CommandResult`), `workers/noema/src/world-actions.ts:1014-1589` (`buildObservation`) and `workers/noema/src/reputation.ts:245-291` (`semanticAttach`). Source was read only, no runtime helper or live endpoint was executed.

- [hosted-legacy-response.json](hosted-legacy-response.json): complete representative hosted response before opt-in, including room/exits/entities, budgets, messages, trades, organizations, affordances, portable inventory/equipment, material lots, contracts, services and presentation lines. Values and identifiers are synthetic. Optional source fields may be absent.
- [hosted-negotiated-response.json](hosted-negotiated-response.json): the same complete gameplay payload plus authenticated identity shape. Selection is `OBSERVE` with `arguments.observation_schema="noema.hosted-observation/1"`. It also represents optional `observe_readonly(require_identity=False)` negotiation, because that call still opts in. `revision` is absent because no source attribution for this synthetic snapshot is claimed.
- [cases.json](cases.json): identity projection fragments only, never complete wire conformance cases.
- [Generic legacy fixture](../observations/look-room-ok.json): existing `observation/1.0` representation accepted by the unchanged generic schema. It is intentionally distinct from actual hosted top-level `location`/`player_id`/`available_actions` wire structure. Existing hosted/generic divergence does not license unconditional new fields.

The complete schema includes the declared hosted type surface and builder-emitted `location.exits[].two_way`, `organizations[].created_cycle`, `affordances[].resource`, and `open_contracts[].target_condition`, which are not all present in the declared interfaces. Open asset values (`offer_asset`, `ask_asset`) remain unconstrained as in the source's `unknown` types, not newly invented asset contracts. Default optionality follows source types. Closed object boundaries make unsupported new fields visible for explicit version review.

## Expected selection outcomes, not executed runtime evidence

| Request | Binding/server | Expected outcome |
|---|---|---|
| `OBSERVE`, selector absent | any existing behavior | unchanged legacy response |
| non-`OBSERVE`, selector absent | any existing behavior | unchanged existing response |
| `OBSERVE`, supported string selector | qualified binding | complete negotiated identity-bearing observation |
| `OBSERVE`, supported string selector | binding/genesis unavailable | full legacy unextended observation, strict SDK abstains |
| `OBSERVE`, supported string selector | old server ignores selector | full legacy response, strict SDK abstains |
| `OBSERVE`, unsupported string or nonstring selector | any | existing `INVALID_REQUEST` before world apply |
| non-`OBSERVE`, selector present, even supported | any | existing `INVALID_REQUEST` before world apply |

Selector presence includes null, false, number, empty string, object and array. It is not truthiness. This table is a contract, not a mocked producer implementation. Invalid-request order, HTTP/WebSocket parity, cache isolation, immutable publication and strict SDK binding must be tested in their owning runtime/client repositories.

## Source receipts

Exact compatibility RED, before repair (2026-11-30 15:52:05Z):

```text
/Users/appliedalchemylabs/Noema-Specs/.venv/bin/python -m unittest validation.test_observation_identity.ObservationIdentityTests.test_old_full_wire_compatibility_claim -v
AssertionError: False is not true : old claim: unconditionally extended full wire remains generic-compatible
Ran 1 test in 0.004s
FAILED (failures=1)
```

The generic legacy fixture passed first. The failed assertion was that adding identity to that full wire would still validate. The repaired regression asserts rejection specifically via `additionalProperties` rather than weakening the schema. Full hosted tests separately validate legacy gameplay shape, negotiated shape and unchanged payload equality after extension removal. Malformed nested gameplay controls prove the complete schema does more than validate identity fragments. Wrong-world/wrong-Player complete shapes still pass schema, explicitly demonstrating the authentication limitation.

GREEN receipts from this repair: focused suite 7 tests `OK` at 15:57:35Z. Required full command `NOEMA_VALIDATION_VENV=/Users/appliedalchemylabs/Noema-Specs/.venv bash validation/run.sh` exited 0 at 15:56:49Z, including 38 discovered tests `OK`, internal Markdown links, validator `PASS`, direction/freshness and 67 Gate B rows. Focused 7 are included in the 38, not 45 unique tests. A read-only TypeScript AST inventory at 15:57:35Z found zero missing declared fields across `Observation` (60), `ObservationEntity` (11) and `ObservationAffordance` (62). This inventory checks field coverage, not semantic equivalence or all possible runtime payloads. `git diff --check` and unchanged generic-schema diff passed. The full command is replayed after final documentation/fixture edits before freezing.

## Frozen ownership for root integration

Only these paths belong to this repair, all source-only and uncommitted for the root to integrate:

- `rfcs/RFC-0145-authenticated-hosted-observation-identity.md`
- `specs/observation-identity.v1.schema.json`
- `specs/hosted-observation.v1.schema.json`
- `examples/observation-identity-v1/README.md`
- `examples/observation-identity-v1/hosted-legacy-response.json`
- `examples/observation-identity-v1/hosted-negotiated-response.json`
- `validation/test_observation_identity.py`
- `docs/AUTHENTICATED-OBSERVATION.md`
- `protocols/agent-protocol-v1.md` (minimal Draft pointer only)

Existing `cases.json` and generic `specs/observation.schema.json` are preserved. Pre-existing untracked `.trail/.gitignore` is not owned. No competing repository edits, commits, push, machine transitions, graft changes, deployment, credential use, live calls or mounted runtime qualification were performed. Root owns integration, lifecycle reconciliation and CI. No Candidate has become Accepted.
