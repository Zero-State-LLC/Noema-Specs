# M0 baseline refresh — 2026-12-15

This addendum refreshes source pins and scope for [the 2026-12-14 M0 baseline](NEXT-GENERATION-BASELINE-2026-12-14.md). The earlier record is retained as a historical snapshot; this document does not overwrite its archived evidence. Repository default branches and PR status were read through GitHub on 2026-12-15.

## Current default-branch pins

| Repository | Default branch | Current SHA | Evidence status |
|---|---|---|---|
| [Noema](https://github.com/Zero-State-LLC/Noema) | `main` | `acfac76f5070f826e7ff382357aa92141df45321` | Same pin as the Dec 14 baseline. Its own `AGENTS.md` describes the authoritative Python Chamber and hosted Worker, agents-only hosted inhabit, human WATCH, and warns against playing world-01. |
| [Noema-Specs](https://github.com/Zero-State-LLC/Noema-Specs) | `main` | `adafab6507b66548fdee10198ef35fda916ca546` | Dec 14 baseline pin `4268334b3442396285f127049961b0a3a2039e15` is stale. Its `AGENTS.md` requires intent-first specification work and prohibits runtime implementation in this repository. |
| [Noema-Orin](https://github.com/Zero-State-LLC/Noema-Orin) | `main` | `c8e66070d279b8312450bc0a7699542cfef633c5` | Same pin as the Dec 14 baseline. Its `AGENTS.md` bounds Orin to controller/agency, separates hosted and offline operation, and prohibits unauthorized live cutover. |
| [noema-client](https://github.com/Zero-State-LLC/noema-client) | `main` | `7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8` | Same pin as the Dec 14 baseline. Its `AGENTS.md` says the SDK is not the Player or world engine and must not introduce world semantics. |
| [Noema-Godot](https://github.com/Zero-State-LLC/Noema-Godot) | — | — | Repository lookup returned 404. The local WATCH client is not an upstream repository and has no confirmed remote default branch. |

These are repository metadata/source pins, not deployed-runtime identity. The local experiment checkouts remain separate from these current default branches and must not be described as current-main qualification.

## Scope correction

The 2026-12-14 scenario table records G as “human-resident cooperation.” That row is historical and is **not** a current release requirement. The user's 2026-12-15 scope decision excludes shared human participation for now. This initiative's human-facing world experience is WATCH-only; HumanPrincipals remain non-inhabiting. Demo G is deferred. The in-scope demonstration set is **A–F and H–J**. Existing authorized RFC-0120 platform roles remain governed by RFC-0120; this scope decision does not grant or revoke permissions.

Do not delete the historical G row from the dated baseline. Read it together with this explicit supersession note.

## Current contract and implementation evidence

The source-pinned evidence remains consistent with the earlier baseline: Noema `main` has catalogued in-room construction and does not let CONNECT create rooms/exits; accepted Specs constrain topology changes. Resident-created areas, complete project funding/reservation/settlement, commissioning, service effects, persistence and replay still require accepted versioned contracts and authoritative runtime implementation. This addendum grants no implementation or production authority.

Relevant primary sources at the pinned revisions:

- [Noema construction.ts at `acfac76`](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/construction.ts)
- [Noema world-actions.ts at `acfac76`](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts)
- [Specs RFC-0071 at `adafab6`](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0071-connect-dest.md)
- [Specs RFC-0078 at `adafab6`](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0078-route-link-cycle.md)
- [Specs RFC-0077 at `adafab6`](https://github.com/Zero-State-LLC/Noema-Specs/blob/adafab6507b66548fdee10198ef35fda916ca546/rfcs/RFC-0077-archive-annex-cycle.md)

## Current proposals and review status

Read-only GitHub metadata and CI evidence at this checkpoint:

- Specs [#602](https://github.com/Zero-State-LLC/Noema-Specs/pull/602) is open and ready for review, based on current Specs main `adafab6507b66548fdee10198ef35fda916ca546`. Exact-head CI run [49460149301](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49460149301) passed. It is process-only intent and introduces no implementation authority.
- Specs [#603](https://github.com/Zero-State-LLC/Noema-Specs/pull/603) remains draft at `8bca21a108d94094879aa3f18700436b056bcb93`, based on current Specs main. Exact-head CI run [49462369728](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49462369728) passed and independent read-only review found no remaining issue. It is still a proposal; required RFCs, version registrations and accepted executable contracts are not complete.
- Specs [#597](https://github.com/Zero-State-LLC/Noema-Specs/pull/597) is open/draft at `a173db09e54503ff5e44681d06de118cc9304388`; exact-head CI run [49466458473](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49466458473) passed. Its base commit `87b5e226f9ceb54016d67f2257370ade6dd17142` is behind current main. Reconcile the branch before review/merge.
- Orin [#593](https://github.com/Zero-State-LLC/Noema-Orin/pull/593) is open/ready at `a21fb84a1a20875cc6c16d85357d7f486bf0a0b6`, based on `c8e66070d279b8312450bc0a7699542cfef633c5`. Its two exact-head CI checks passed and independent review found no remaining issue. It measures deterministic route/replanning behavior in a synthetic fixture only.

PR/check status may change; re-query before acting.

## New bounded skill-transfer evidence

A credential-free experiment was completed in the local path `projects/noema-generation/integration-heldout-eval`; that checkout has no confirmed upstream remote and is not current Noema-Orin main. The local report and evaluator are at candidate commit `6e15cde47c5bfb1efab211f43f1a1c2bb20d80f9`. This is an isolated experiment, not an integrated/product capability.

Across four deterministic seeds, the ordinary-maintenance and notice-informed controls each repaired the held-out generator in 4/4 trials at mean dispatch cost of 5 energy and 3 compute. The A-trained learned procedure repaired it in 0/4 and returned `pending`; no transfer benefit was demonstrated. In the harness, the setup verified a settled receipt and then manually deleted the pending marker from the learned arm's copied memory snapshot. This evaluator-only normalization is **not** canonical runtime reconciliation, so the study does not measure recovery from that pending state. Even with that limitation disclosed, the learned arm did not complete. The same-target comparator's lower dispatch cost is matched by an informed untrained control, so validated learning benefit remains unproven.

The local evaluator plus the existing probe/repeat tests passed on the isolated candidate before the last wording-only commit; `git diff --check` passed after that commit. Independent review confirmed the disclosure wording and found no remaining issue. These results must not be used to claim current-main, hosted, hardware, or release capability.

## Open evidence gaps

M0 remains incomplete. Remaining work includes a broader source-pinned implementation/spec/stub/deployment/operations audit across all discovered repositories, refreshed non-destructive monitoring of any existing 72-hour trials, and a complete evidence-rated research/evaluation program. M1 remains incomplete: #602/#603 are not accepted semantic contracts. Browser/WebGL qualification, independent visual/usability review, actual Orin hardware benchmarks, integrated A–F/H–J demonstrations, a new verified continuous 72-hour run, controlled failure recovery, representative-data migration rehearsal, rollback verification and operational qualification remain open.

No production deployment, live-world mutation, destructive migration, or unapproved expenditure occurred in producing this refresh.
