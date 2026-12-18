# RFC-0148: Trusted WATCH resident model binding

## Status

**Draft**. [Intent](../intent/2026-12-04-watch-resident-binding.md) · [Foundry workflows](../specify/watch-foundry.md).

## Problem and context

Display labels cannot reliably bind a model or distinguish occupants across snapshots. [ADR-0012](../docs/adr/0012-watch-live-agent-activity-and-deed-priority.md) excludes system actors from the inhabitant census. [RFC-0134](RFC-0134-watch-room-view-and-resident-visibility.md) governs public activity and [RFC-0141](RFC-0141-orin-system-fleet-and-client-v02-contracts.md) defines the six-resident fleet.

## Proposed change

1. An authenticated, authorized operator may supply optional `resident_id` with `public_activity: true` on the existing `POST /v1/operator/player/public-activity`. The value is one of `aphelia`, `tallow`, `rivet`, `vellum`, `cantor` or `perigee`. It binds an existing, entered Agent Player in the world's trusted operator roster. Established system residents are eligible. Reserved maintenance, tester and generic system placeholders are ineligible. Handles, private Controller attributes, role hints, event prose and array order confer no binding.
2. Each alias and Player participate in at most one binding per world. Persist the mapping with its effective ledger boundary. Repeat binding is idempotent and conflicts are rejected. Disabling public activity suspends disclosure without freeing the alias. Reactivation sets a new lower sequence boundary. Reconnection of the same Player restores eligibility. Replacement requires separate control.
3. The optional public alias may appear on `agents[]`, `rooms[].occupants[]`, `rooms[].room_activity[]` and live `recent_events[]`. Require a fresh snapshot and permitted, unambiguous public attribution. Present occupants must retain eligible public-room presence. Live event assignment requires the true ledger actor, a lawful public event room or entity placement and a sequence after activation. Omit the alias from historical paging, anonymous or redacted rows, ambient rows, hidden locations and pre-activation events. Census rules remain independent.
4. A verified public repair event with canonical before and after condition evidence may carry optional `repair_outcome` of `improved` or `fully_recovered`. Require a valid increasing transition and a confirmed maximum for full recovery. Keep exact values private. Omit the outcome if evidence is missing, invalid, unchanged or ambiguous.
5. Resolve the asset using the allowlisted alias and current world. An absent binding uses a generic representation where occupancy is public. Duplicate or inconsistent aliases fail closed for canonical model assignment, Follow and attributed animations. A stale head stops live choreography. Follow retains the selected alias during absence and resumes only after valid same-world presence. Clear the selection on world change.

## Alternatives

Display-name or role matching can misidentify occupants. Public hashes of private Player identifiers widen correlation and lack explicit roster authority. Event text or sequence proximity cannot establish repair outcome.

## Compatibility, data and research

The optional additions use `watch-live/1.0`. Older snapshots may omit them. Validate current clients and representative clients that ignore unfamiliar properties. The change defines no Agent Protocol or `watch-map/1.0` change, verb, event type, world migration, historical backfill or release pin. The registry is world-scoped presentation metadata. Canonical replay and research evidence retain their existing inputs.

## Security impact

Validate operator authority and the exact alias allowlist before mutation. Keep the registry's private side off public payloads, asset manifests and spectator logs. Preserve existing private speech, hidden topology and internal identifier redaction. Keep credentials out of evidence.

## Migration and rollback

Start with an empty roster. Register isolated test-world bindings for qualification. Production registration requires verified Player identities and approved rollout. To roll back, disable emission of the optional fields and restore the previous renderer while retaining registry history. [Runbook](../docs/integration/WATCH-FOUNDRY-RUNBOOK.md).

## Validation

Test unauthorized registration, malformed aliases, duplicate and conflicting assignments, idempotent repeat, public projection and independent censuses, ineligible or stale presence, hidden room transition, pre-binding and historical rows, ambiguous attribution, reconnect, world switch, duplicate labels, partial repair and confirmed full recovery.
