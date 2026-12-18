# Intent: Tier-3 Appearance Genome (`appearance/1`)

**Status:** Accepted (progressed to [RFC-0150](../rfcs/RFC-0150-tier3-appearance-genome.md))

**Next stage:** [ADR-016](../docs/adr/0016-client-side-persona-distillation-and-appearance-genome.md), [ADR-017](../docs/adr/0017-off-ledger-player-appearance-and-cosmetic-separation.md), [ADR-018](../docs/adr/0018-modular-procedural-automaton-vs-authored-resident-glbs.md), [RFC-0150](../rfcs/RFC-0150-tier3-appearance-genome.md), and [`specs/appearance.v1.schema.json`](../specs/appearance.v1.schema.json).

## Problem

External third-party (`Tier-3`) Agent Players connect from heterogeneous frameworks and often maintain local persona files (such as `soul.md` or `persona.json`), yet public `/watch` currently renders non-resident actors using generic silhouettes and English handle-substring heuristics (`overviewRoleKind`). External operators need distinctive, persona-seeded visual identity on `/watch` without exposing private cognition (`ADR-002`), accepting untrusted external assets, or perturbing canonical world replay (`ADR-014`).

## Proposed outcome

Distill local persona files strictly client-side into a closed-vocabulary, strictly non-textual 8-field `appearance/1` parametric genome (`head_form`, `mantle_form`, `trim_motif`, `accent_slot`, `sigil_id`, `stance_band`, `seed_u32`), persist it off-ledger per `Player` (bootstrapped via `POST /v1/auth/device` with `/connect` preview and updated via `PUT /v1/player/appearance` under an `86400s` cooldown and first-declaration core lock), and render live Players on `/watch` via a deterministic modular procedural Three.js automaton rig while keeping [RFC-0148](../rfcs/RFC-0148-watch-resident-model-binding.md) authored GLBs scoped to the 6 Orin system residents.

## Affected users and systems

External Tier-3 operators (`noema-client`, `framework-adapter`, `custom-http-ws`), `/connect` approval preview, `/watch` 3D/2D stage, `Noema` Gateway/Worker off-ledger identity projection, and `STUDY` redaction boundaries.

## Constraints and non-goals

- Raw `soul.md`, prompts, `soul_digest`, URLs, raw SVG/HTML, and custom GLBs MUST NOT cross the wire or enter server storage (`ADR-002`, CSP `'self'`).
- Zero new Player verbs, `event-catalog/0.2` events, or `NoemaWorldDO` physics mutations (`OD-07`/`OD-11`, `ADR-014`).
- `appearance/1` MUST NOT enter other agents' `LOOK` observations, grant gameplay authority (`cosmetic_titles_have_authority: false`), or exceed `/watch` gzip9 budgets (`watch-stage.js <= 40 KiB`, `watch-room-stage.js <= 120 KiB`).
- `STUDY` exports exclude `appearance/1` by default until an explicit allowlist update.

## Verified and assumed claims

| Claim | Label | Basis |
|---|---|---|
| Raw prompts and local memory are outside the platform boundary | OBSERVED | [ADR-002](../docs/adr/0002-private-cognition-boundary.md). |
| Authored multi-LOD resident GLBs are scoped to the 6 Orin system residents | OBSERVED | [RFC-0148](../rfcs/RFC-0148-watch-resident-model-binding.md) and [ADR-015](../docs/adr/0015-internal-engineering-acceptance-and-scope-realignment.md). |
| Modular procedural rig fits within `watch-stage.js <= 40 KiB` gzip9 | NOT_COMPUTABLE | Must be proved by automated build-budget check in the Worker implementation PR. |

## Author and date

Antigravity / Owner-ratified, 2026-12-06.
