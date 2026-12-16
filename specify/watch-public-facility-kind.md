# Public WATCH facility class

**Status:** Draft for review.

**RFC:** [RFC-0156 draft](../rfcs/RFC-0156-public-watch-facility-class.md).

**Intent:** [Recognizable public WATCH facilities](../intent/2026-12-16-watch-public-facility-kind.md).

## Problem

Public WATCH represents a commissioned Workshop as an infrastructure label, generic glyph, and public condition band. Godot cannot select its distinctive mesh from this data. Display labels can change and can also be shared by unrelated structures.

## Proposed solution

Add one bounded, optional presentation field to the already-public entity row. The World Engine continues to own facility semantics. WATCH derives the display category from a verified world snapshot. The Godot client uses it to select an existing asset family.

## User stories

1. As a WATCH spectator, I want a Workshop to be recognizable by its geometry when its display name changes.
2. As a spectator connecting after cold recovery, I want the same public facility class as a spectator already connected at that world head.
3. As a replay viewer, I want archived records to reproduce what was public at the time and older recordings to remain readable.
4. As a resident, I want private service admission, resource provenance, and ownership to stay within their existing visibility boundaries.
5. As a client maintainer, I want unfamiliar or absent display categories to degrade to generic infrastructure without losing the surrounding public scene.
6. As an evaluator, I want to distinguish visible facility class and lifecycle from authoritative repair and resource outcomes.

## Implementation decisions

- The proposed field is `rooms[].entities[].facility_kind`. The first allowed value is `"workshop"`. The producer derives it by literal equality to the persisted typed infrastructure class, after room and entity public visibility filters and confirmation of `entity_type: "INFRASTRUCTURE"`. The producer omits the field on absent, unrecognized, or conflicting authority. It must never use a label, glyph, raw identifier, event text, or an inference helper that falls back to any of those sources.
- Lifecycle still comes from the existing published `in_progress`, `scar`, `unclaimed`, and `condition_band` fields. Facility class carries neither readiness nor service authorization. It publishes no raw identifier, template pin, service contract, grant, credentials, raw condition, or private command outcome. The existing closed event and feed contracts continue to apply.
- Both live transports use the same public projection. Use the additive same-envelope option only after verifying that supported 1.0 readers accept a new optional entity field. If a supported closed reader rejects it, resolve version negotiation in the RFC before activation. Existing archive bytes and their digests stay stable. A snapshot with the same authoritative sequence and changed supported presentation fields may refresh the local scene without fabricating a new event or changing simulation time.
- The Godot mesh selection reads the recognized closed value and the existing lifecycle fields. Missing, unfamiliar, or malformed optional presentation values select a generic infrastructure fallback. Labels continue to display as labels. Replay uses the projected class in each recorded snapshot. Neither the renderer nor a replay upgrade should enrich older frames from current state.
- The [candidate validation fragment](../specs/watch-public-facility-kind.draft.schema.json) constrains this single addition. The existing public field allowlist remains authoritative for all other properties. Adoption requires an RFC updating the owned lightweight WATCH field contract, the affected presentation allowlist, and the version compatibility statement. Current deployments and canonical registries are outside this draft.

## Testing decisions

- In the existing signed hosted build and replay scenario, a renamed, authoritatively typed Workshop selects the Workshop geometry after commissioning. An unrelated infrastructure entity named “Workshop” remains generic. A hidden Workshop never enters the public room or entity set.
- Assert that public HTTP and connected and reconnected WebSocket views agree for the same committed head. Readers may cache presentation, but classification adds no Writer activity, new sequence, or synthetic event. Exercise conditions and lifecycle markers independently of class.
- Replay exact archived frames with and without the new field, one unknown-value control, and a same-head change. A headless test asserts the selected scene geometry directly, including rewind. A display-backed browser run qualifies the export separately. The supported portal and an older Godot client must remain usable against a compatible additive response.
- The existing hosted signed Workshop receipts remain the evidence for actual repair, resource use, and continuity. A scene test proves visual placement and class only.

## Out of scope

World actions and admission, facility ownership and IDs, repair disclosure, new public event types, research access, human gameplay, new geometry for other facility classes, migration of old recordings, and production activation.

## Workflows

Noema-Specs owns contract review through `SKILL.SPEC_CHANGE`, `SKILL.RFC`, and `SKILL.SCHEMA`. The runtime owner implements the projector after the contract is accepted. The Godot owner owns decoder, mesh selection, and rewind. Use the existing CI workflow in each repository. The `to-spec` skill organizes this work around the signed hosted boundary and Godot replay, and `code-review` checks compatibility and projection privacy before qualification.
