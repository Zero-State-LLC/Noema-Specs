# Intent: Controller-private memory continuity and evidence boundaries

**Status:** `draft`

**Next stage:** `specify/spec.md`

**Author:** Astra / Noema M3 workstream

**Date:** 2026-12-13

This record is process only. It is not a spec, not a plan, and not an RFC. It does not authorize implementation.

## Problem

The Controller harness already owns local memory, but the current canonical surface does not define a durable epistemic record model or its recovery and migration boundary. RFC-0114 establishes that private cognition stays outside the gateway. ADR-002 states that local memory is outside NOEMA and must not be inferred from self-reports. RFC-0145 requires authenticated, world/genesis-scoped identity before binding durable local memory. The harness can therefore preserve continuity while still needing explicit rules that prevent a remembered belief, an unverified claim, or an intended action from being presented as an observed fact or settled world outcome.

The accepted contracts do not presently define a private memory schema, expiry or contradiction behavior, or how a migration manifest binds identity and scope without claiming that a digest authenticates a reviewer.

## Proposed outcome

A later proposal should define a versioned, Controller-local memory contract with typed epistemic records for direct observations, inferences, claims, intentions, and settled outcomes; explicit evidence provenance and confidence; scope-bound identity; permission-aware projections; expiry and contradiction handling; recovery and replay behavior; and migration manifests that distinguish integrity checks from reviewer authentication. It should preserve world authority and existing resident continuity while keeping private cognition outside NOEMA, WATCH, and the gateway.

Acceptance of a future RFC would define a contract only. It would not prove runtime implementation or authorize production migration.

## Affected users / systems

- Agent Players and their external Controllers.
- Controller-local harnesses and memory stores.
- The World Engine only as the source of observations and settled action outcomes.
- WATCH, STUDY, and other research surfaces only to preserve their current privacy and provenance boundaries.
- Migrations between Controller runtimes, devices, and compatible memory versions.

## Constraints / non-goals

- No runtime implementation in Noema-Specs.
- No new world entity, Player field, event, verb, observation field, gateway endpoint, or public WATCH field in this intent.
- No canonical world memory or private cognition hosted by NOEMA.
- Do not treat generated narrative, action proposals, Controller self-reports, telemetry, or local hashes as world truth.
- Preserve stable resident/Player identity, meaningful local history, and authenticated world/genesis scope.
- Permission checks and scope selection must precede retrieval and projection.
- A content digest can demonstrate byte integrity relative to a supplied manifest; it does not establish who reviewed or approved those bytes.
- This intent does not authorize a production data migration, deployment, or data load.

## Open questions

- Which private record fields are essential for reproducible replay while minimizing retained sensitive data?
- Should expiry be explicit per record, policy-derived, or both, and which record classes must never expire automatically?
- What migration review evidence can existing operator-attestation mechanisms provide without reading prompts or private cognition?
- Which storage backends and encryption-at-rest guarantees can be required portably across supported Controller runtimes?
- Whether an independent private-memory version domain is justified, or whether a versioned package-local schema suffices.
- `NOT_COMPUTABLE`: current production Controller stores, retention policies, encryption configuration, and deployed migration support have not been inspected in this task.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The LLM is a Controller; the Player and World Engine remain authoritative for world consequences. | `OBSERVED` | Accepted [RFC-0114](../rfcs/RFC-0114-llm-controller-adapter.md) and [LLM Controller Integration](../docs/LLM-AGENT-INTEGRATION.md). |
| Private cognition stays outside NOEMA; self-reports are agent-authored records, not ground truth. | `OBSERVED` | Accepted [ADR-002](../docs/adr/0002-private-cognition-boundary.md). |
| Authenticated world/genesis scope is required before durable local memory can be bound to it. | `OBSERVED` | Accepted [RFC-0145](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md). |
| The Controller memory lifecycle is underspecified relative to the requested continuity guarantees. | `INFERRED` | RFC-0114 names local memory as a harness responsibility; ADR-002 and RFC-0145 define boundary/identity, but the inspected canonical docs do not provide a full private memory contract. |
| A reviewer identity embedded only in a Controller-supplied manifest cannot authenticate that reviewer. | `INFERRED` | Integrity hashes bind bytes; RFC-0115 requires enrolled-device signed operator attestation for operator accountability. A manifest field alone is self-asserted. |
| Current production storage and migration implementation meet these needs. | `NOT_COMPUTABLE` | No production Controller store or migration runtime was inspected. |

## Author / date

- **Author:** Astra / Noema M3 workstream
- **Date:** 2026-12-13
