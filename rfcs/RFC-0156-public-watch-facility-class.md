# RFC-0156: Public WATCH facility class

**Status:** Draft.

**Intent:** [Distinguish completed facilities in public WATCH](../intent/2026-12-16-watch-public-facility-kind.md)

**Specification:** [Public WATCH facility class](../specify/watch-public-facility-kind.md)

## Problem

The public WATCH record for a commissioned Workshop exposes its label, a generic infrastructure type and glyph, and a condition band. The Godot viewer cannot select a Workshop model from those fields reliably. A display label can change, and the same label can name unrelated infrastructure.

## Context

[WATCH Lightweight Spectator, §6](../docs/WATCH-LIGHTWEIGHT-SPECTATOR.md) owns the public live entity projection. [WATCH Real-Time Mapping](../docs/WATCH-REAL-TIME-MAPPING.md) defines the public uses of that projection. [RFC-0153 Gate A](RFC-0153-resident-built-topology-and-commissioning.md) owns the proposed facility and topology model. This RFC changes only the spectator presentation contract. Facility service admission and execution retain their owning contracts.

## Proposed change

On acceptance, add an optional `facility_kind` to `rooms[].entities[]` on the public `watch-live/1.0` snapshot. The only producer value in this revision is the exact JSON string `"workshop"`. The [machine-readable fragment](../specs/watch-public-facility-kind.draft.schema.json) validates its relationship to the entity type. Its scope is this optional property. Every other field continues to use the existing public allowlist.

A producer implementing this field MUST apply existing public room and entity filtering first. It MUST emit `"workshop"` for each visible authoritative entity row explicitly typed `INFRASTRUCTURE` with an explicit persisted typed infrastructure classification of `workshop`. The producer MUST omit the field for all other rows, including when either typed value is missing, unrecognized, or conflicting. Legacy producers and recorded snapshots may lack the field. It MUST NOT use presentation labels, glyphs, identifiers, narrative, service grants, or private state to infer, override, or confirm the class. Visibility and classification provide no admission to a service.

HTTP and WebSocket MUST use the same snapshot projector. A reconnect uses the ordinary public initial snapshot. This RFC adds no push trigger at an unchanged sequence. Existing public construction, scar, ownership and condition-band flags keep their meaning. Facility class alone does not imply construction completion, operational status, or a repair action.

A consumer MAY use a recognized class to choose geometry. A consumer MUST keep readable generic geometry, or its ordinary text presentation, when the field is absent, malformed, unknown, or conflicts with the supplied entity type. Producer validation is strict. Tolerant presentation by a reader does not establish an accepted producer value. A change solely to this presentation field at the same world head MAY refresh the presentation on an already-received snapshot. It MUST NOT advance time, produce an event, bypass existing same-head checks on authoritative room fields, or invalidate identical-body cache reuse.

## Alternatives

Deriving facility class from labels would confuse renamed workshops and lookalike objects. Exposing internal IDs or preimages would widen disclosure without being needed for geometry selection. Extending the glyph catalog would also require a bounded authoritative classification and would couple different presentation concerns.

## Compatibility

Retain the 1.0 envelope after supported readers are shown to tolerate this additive field. The existing portal script in a test DOM and the previous Linux WATCH export tolerated the exact annotated response. If a supported closed reader cannot tolerate it, review separate version negotiation before deployment. Historical snapshot bytes and their digests retain their original identity. Replay takes the field only from each recorded response, so a later projection cannot enrich an older archive.

## Data and research impact

This is bounded derived output. It requires no stored state or ledger rewrite. Public class does not substantiate a service outcome or any resident intent. Evidence describing an actual repair continues to need authoritative command and settlement records. Rendering comparisons should state the client, source snapshot and whether the artifact is a scene test or a rendered capture.

## Security impact

The field conveys a closed category for already-public infrastructure. It carries no entity ID, raw infrastructure payload, exact condition, facility or service pin, granted capability, ownership, settlement receipt, or private event. The producer MUST omit hidden records before this classification step. No access checks or action handlers derive authority from the public snapshot.

## Migration and rollout

The Worker can implement the field in its shared WATCH projector and the client can install its reader independently. Use the bounded candidate schema and compatibility classes in the existing qualification. Production activation follows review and the applicable operational and display-backed qualification. This RFC does not move a topology service into a live registry.

## Validation

- The local Worker experiment passed 121 WATCH tests and TypeScript. The hosted disposable bundle passed actual signed commissioning, entry, cold repair, and agreement between public HTTP, an active socket, and a reconnected socket. The archived sequences `4, 12, 13, 16` contain the already-public Foundry Workshop throughout. The typed annex Workshop first appears at 12.
- The previous Linux export and the official portal script in a test DOM accepted the annotated feed. The new Godot reader checked submitted Workshop geometry, unchanged-head field changes, fallback, ordered replay, rewind and restoration on forward seek. Four exports built. Browser canvas execution is unverified.
- The executable fragment tests distinguish valid closed producer values from wrong-type, unknown, null, and differently cased values. Generic and legacy records remain valid without the field.

[Hosted Workerd qualification](https://github.com/Zero-State-LLC/Noema/actions/runs/49845588136/job/153590563849) · [Private Godot draft](https://github.com/Zero-State-LLC/Noema-godot/pull/2)

## Rollback

Stop emitting the optional field. Tolerant clients then use generic infrastructure presentation. Persisted world state and existing recordings remain available under their existing contracts.

## Documentation updates on acceptance

Update the public entity allowlist in Lightweight WATCH §6, the mapping and presentation guidance, and the versioning statement as one contract change. Keep service and action rules in their owning specifications.
