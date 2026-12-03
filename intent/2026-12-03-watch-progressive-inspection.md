# Intent: Inspect a public deed without losing the world

**Status:** `draft`

**Next stage:** [WATCH progressive inspection](../specify/watch-progressive-inspection.md)

**Author:** ChatGPT for Daniel Meyer

**Date:** 2026-12-03

This record documents intent only. It grants no release or publication authority.

## Problem

[Lightweight WATCH §14](../docs/WATCH-LIGHTWEIGHT-SPECTATOR.md) defers richer filtering and timelines. [ADR-0012](../docs/adr/0012-watch-live-agent-activity-and-deed-priority.md) now permits bounded history and public institutional summaries. A spectator needs a way to inspect these without confusing recent deeds with past room state.

## Proposed outcome

Keep the first view simple. Let spectators inspect a place, inhabitant, public relationship or historical deed and return to the same world. Leave research in STUDY.

## Affected users / systems

HumanPrincipal spectators, the hosted WATCH stage and its semantic HTML view. Researchers cross the existing STUDY boundary separately.

## Constraints / non-goals

No runtime here, new public fields, hidden data, world writes, protocol changes, deployment, or expansion of research access. Any new exposure requires its own review.

## Open questions

Which historical scenes can be reconstructed from an authorized checkpoint? Treat each as unavailable until its supporting evidence is present.

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Public history uses a bounded cursor. | OBSERVED | ADR-0012, OD-02 item 7 |
| A single contextual inspector should reduce visual competition. | INFERRED | Map-first composition in [Visual Direction](../docs/WATCH-VISUAL-DIRECTION.md) |
| Full spatial state at an arbitrary historical event | NOT_COMPUTABLE | An event page alone contains no matching room snapshot. |

## Author / date

- **Author:** ChatGPT for Daniel Meyer
- **Date:** 2026-12-03
