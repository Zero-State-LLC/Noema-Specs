# Intent: Distinguish completed facilities in public WATCH

**Status:** `draft`

**Next stage:** `specify/spec.md`

**Author:** Astra

**Date:** 2026-12-16

## Problem

A spectator can see that a resident-built Workshop occupies a new public room. The public WATCH fields cannot distinguish it from other infrastructure. The renderer therefore selects generic geometry for the public label “Commissioned Workshop.” The existing client can special-case the string “workshop,” which ties geometry to a mutable display label. A label is insufficient evidence of a facility's functional class.

## Proposed outcome

A spectator can recognize an authoritatively classified Workshop across construction, entry, recovery, and replay. The same class selects the same geometry when the public label changes. Older and incomplete public records still render readable infrastructure, and the picture does not imply service permission or repair activity.

## Affected users / systems

WATCH spectators, the hosted Worker and its public projection, the official portal and Godot replay clients, and observers comparing archived snapshots.

## Constraints / non-goals

Use public entities and the established public visibility boundary. Preserve ordered historical snapshots, existing routes, and legacy readers. Keep authoritative state, repair evidence, identities, grants, and canonical settlement private under their existing rules. Keep runtime implementation in runtime repositories. Treat this record as process evidence only.

## Open questions

The next specification stage must determine the smallest version-safe public representation and how to qualify same-head behavior across HTTP, stream and replay. Whether a genuinely display-backed browser can replay the resulting export remains an environmental verification question.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| The hosted sequence 12, 13 and 16 snapshots expose the same Workshop row with a public label, infrastructure type, generic glyph, and condition band. | `OBSERVED` | [Workerd receipt job and byte-pinned responses](https://github.com/Zero-State-LLC/Noema/actions/runs/49843421898/job/153582855700) |
| The current snapshot authorizes public entities and excludes internal entity IDs. | `OBSERVED` | [Pinned WATCH field contract](https://github.com/Zero-State-LLC/Noema-Specs/blob/8b41b77951f1bc42206811fa743153ebf6dcba62/docs/WATCH-LIGHTWEIGHT-SPECTATOR.md#L451) |
| A reviewed server-derived class could let a renderer select distinctive geometry without disclosing operational authority. | `INFERRED` | Existing public entity filtering and the authoritative typed Workshop record provide the necessary separation. |

## Author / date

- **Author:** Astra
- **Date:** 2026-12-16
