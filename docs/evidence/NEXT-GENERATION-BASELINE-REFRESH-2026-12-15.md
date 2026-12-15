# M0 baseline refresh — 2026-12-15

This addendum refreshes source pins and scope for [the 2026-12-14 M0 baseline](NEXT-GENERATION-BASELINE-2026-12-14.md). The earlier record is retained as a historical snapshot; this document does not overwrite its archived evidence. Repository default branches and PR status were read through GitHub on 2026-12-15.

## Current default-branch pins

| Repository | Default branch | Current SHA | Evidence status |
|---|---|---|---|
| [Noema AGENTS.md](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/AGENTS.md) | `main` | `acfac76f5070f826e7ff382357aa92141df45321` | Same pin as the Dec 14 baseline. Its own `AGENTS.md` describes the authoritative Python Chamber and hosted Worker, agents-only hosted inhabit, human WATCH, and warns against playing world-01. |
| [Noema-Specs AGENTS.md](https://github.com/Zero-State-LLC/Noema-Specs/blob/de44d32b0d7eca58fb1ed5b3ed4151696d8cbe5d/AGENTS.md) | `main` | `de44d32b0d7eca58fb1ed5b3ed4151696d8cbe5d` | Dec 14 baseline pin `4268334b3442396285f127049961b0a3a2039e15` is stale. Its `AGENTS.md` requires intent-first specification work and prohibits runtime implementation in this repository. |
| [Noema-Orin AGENTS.md](https://github.com/Zero-State-LLC/Noema-Orin/blob/c8e66070d279b8312450bc0a7699542cfef633c5/AGENTS.md) | `main` | `c8e66070d279b8312450bc0a7699542cfef633c5` | Same pin as the Dec 14 baseline. Its `AGENTS.md` bounds Orin to controller/agency, separates hosted and offline operation, and prohibits unauthorized live cutover. |
| [noema-client AGENTS.md](https://github.com/Zero-State-LLC/noema-client/blob/7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8/AGENTS.md) | `main` | `7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8` | Same pin as the Dec 14 baseline. Its `AGENTS.md` says the SDK is not the Player or world engine and must not introduce world semantics. |
| [Noema-Godot](https://github.com/Zero-State-LLC/Noema-Godot) | — | — | Repository lookup returned 404. The local WATCH client is not an upstream repository and has no confirmed remote default branch. |

The GitHub organization search for repository name/description `Noema` returned these four repositories only. This search is discovery evidence, not proof that no additional private or unindexed related repository exists. The requested `Noema-Godot` repository lookup independently returned 404.

These are repository metadata/source pins, not deployed-runtime identity. The local experiment checkouts remain separate from these current default branches and must not be described as current-main qualification.

## Scope correction

The 2026-12-14 scenario table records G as “human-resident cooperation.” That row is historical and is **not** a current release requirement. The user's 2026-12-15 scope decision excludes shared human participation for now. This initiative's human-facing world experience is WATCH-only; HumanPrincipals remain non-inhabiting. Demo G is deferred. The in-scope demonstration set is **A–F and H–J**. Existing authorized RFC-0120 platform roles remain governed by RFC-0120; this scope decision does not grant or revoke permissions.

Do not delete the historical G row from the dated baseline. Read it together with this explicit supersession note.

## Current contract and implementation evidence

The source-pinned evidence remains consistent with the earlier baseline: Noema `main` has catalogued in-room construction and does not let CONNECT create rooms/exits; accepted Specs constrain topology changes. Resident-created areas, complete project funding/reservation/settlement, commissioning, service effects, persistence and replay still require accepted versioned contracts and authoritative runtime implementation. This addendum grants no implementation or production authority.

Relevant primary sources at the pinned revisions:

- [Noema construction.ts at `acfac76`](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/construction.ts)
- [Noema world-actions.ts at `acfac76`](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts)
- [Specs RFC-0071 at `de44d32b`](https://github.com/Zero-State-LLC/Noema-Specs/blob/de44d32b0d7eca58fb1ed5b3ed4151696d8cbe5d/rfcs/RFC-0071-connect-dest.md)
- [Specs RFC-0078 at `de44d32b`](https://github.com/Zero-State-LLC/Noema-Specs/blob/de44d32b0d7eca58fb1ed5b3ed4151696d8cbe5d/rfcs/RFC-0078-route-link-cycle.md)
- [Specs RFC-0077 at `de44d32b`](https://github.com/Zero-State-LLC/Noema-Specs/blob/de44d32b0d7eca58fb1ed5b3ed4151696d8cbe5d/rfcs/RFC-0077-archive-annex-cycle.md)

## Current proposals and review status

Read-only GitHub metadata and CI evidence at this checkpoint:

- Specs [#602](https://github.com/Zero-State-LLC/Noema-Specs/pull/602) was independently reviewed and merged as process-only intent at `289df195c82e6c82521176bfcb7c5503e9d8f948`. Exact-head CI run [49460149301](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49460149301) passed. It introduces no implementation authority.
- Specs [#603](https://github.com/Zero-State-LLC/Noema-Specs/pull/603) was independently reviewed and merged as a nonnormative workflow proposal at `de44d32b0d7eca58fb1ed5b3ed4151696d8cbe5d`. Exact-head CI run [49469280206](https://github.com/Zero-State-LLC/Noema-Specs/actions/runs/49469280206) passed before merge. The merge introduces no schemas, actions, events, version registrations or implementation authority. Required RFCs and accepted executable contracts remain incomplete.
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


## Controlled duration streams — read-only point-in-time audit

At 2026-12-15 05:06 UTC, `integration-live/duration_audit.py` was run once to read the existing controlled trial streams. It passed pinned manifest/hash checks, opened both SQLite stores per profile in read-only mode and used read transactions; it does not resume or join streams. Exit code 1 means gates remain unmet. No store or stream was restarted or modified.

Four profiles were still sampling and four were stale. None had `duration_gate=true`; all reported `peak_unsettled=0`.

| Profile | State | Elapsed | Last non-WAIT cycle | Idle cycles | Store size | Earliest 72 h |
|---|---|---:|---:|---:|---:|---|
| Commons | sampling | 46.47 h | 67 | 2,630 | 57,712,640 B | 2026-12-16 06:38 UTC |
| Continuity | sampling | 45.17 h | 604 | 1,935 | 53,968,896 B | 2026-12-16 07:56 UTC |
| Exchange | sampling | 47.42 h | 28 | 2,773 | 47,505,408 B | 2026-12-16 05:40 UTC |
| Upkeep | sampling | 49.07 h | 217 | 2,641 | 285,020,160 B | 2026-12-16 04:01 UTC |
| Handover | stale | 1.90 h | 40 | 0 | 1,708,032 B | — |
| Industry | stale | 5.82 h | 27 | 305 | 10,080,256 B | — |
| Provision | stale | 3.20 h | 49 | 66 | 2,752,512 B | — |
| Utilities | stale | 13.54 h | 1 | 800 | 10,391,552 B | — |

The sampling streams have long intervals without successful non-WAIT actions; wall-clock duration alone will not qualify useful autonomous operation. Do not restart or alter them to improve apparent progress. Recheck after each earliest end time using the same read-only audit, then evaluate useful work, pathologies, memory growth, and recovery independently.


## Later source-only identity reconciliation · 2026-12-15

This addendum extends the source audit; it does not update the historical baseline or claim live identity qualification.

| Layer | Pinned evidence | Finding | Remaining verification |
|---|---|---|---|
| Canonical contract | [RFC-0145](https://github.com/Zero-State-LLC/Noema-Specs/blob/655e931f7a56db61c7e14fdcf657410e93e673b6/rfcs/RFC-0145-authenticated-observation-identity.md) and the current observation schemas | Negotiated authenticated OBSERVE carries server-bound world, genesis, Player, Controller, profile, protocol, and snapshot coordinates. If canonical identity is unavailable, the server returns an unextended legacy observation. The client must not substitute configured or fixture identity. | No contract change is indicated by this source audit. |
| Authoritative runtime | Noema main `acfac76f5070f826e7ff382357aa92141df45321`, [identity publisher](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/observation-identity.ts) and [World DO OBSERVE paths](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141/workers/noema/src/world-do.ts) | Source supports negotiated HTTP/WebSocket identity publication for authenticated AgentPlayer observations, only when loaded canonical metadata and snapshot bindings validate. Missing or inconsistent `WorldMeta.genesis_id` suppresses the identity extension. | Source and tests do not prove the current hosted world returns a complete identity-bearing observation. |
| Official client | noema-client main `7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8`, [strict observation docs](https://github.com/Zero-State-LLC/noema-client/blob/7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8/docs/authenticated-observation.md) and [identity parser](https://github.com/Zero-State-LLC/noema-client/blob/7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8/src/noema_client/identity.py) | [`client.py::observe_readonly`](https://github.com/Zero-State-LLC/noema-client/blob/7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8/src/noema_client/client.py#L562-L653) and [`_version.py`](https://github.com/Zero-State-LLC/noema-client/blob/7c9cae9e2bbb62e33d94163f2d048c7e6afe7ad8/src/noema_client/_version.py#L1-L8) show version 0.3.7 providing `observe_readonly(require_identity=True, expected_genesis_id=...)`, validating response scope against available credentials/session identity, and failing closed before replacing session state. | No live hosted observation was made in this audit. |
| Resident cognition | Noema-Orin main `c8e66070d279b8312450bc0a7699542cfef633c5`, [operations](https://github.com/Zero-State-LLC/Noema-Orin/blob/c8e66070d279b8312450bc0a7699542cfef633c5/docs/agency/OPERATIONS.md), [evaluation](https://github.com/Zero-State-LLC/Noema-Orin/blob/c8e66070d279b8312450bc0a7699542cfef633c5/docs/agency/EVALUATION.md), and [player loop](https://github.com/Zero-State-LLC/Noema-Orin/blob/c8e66070d279b8312450bc0a7699542cfef633c5/src/noema_orin/players.py) | Charter/Phase II activation remains fail-closed because the pinned hosted observation is documented as lacking genesis evidence. A strict helper exists but is not wired into the ordinary resident loop; [Orin `pyproject.toml`](https://github.com/Zero-State-LLC/Noema-Orin/blob/c8e66070d279b8312450bc0a7699542cfef633c5/pyproject.toml#L8-L12) permits client 0.3.6 although strict `observe_readonly` is available in 0.3.7. | A dependency-floor change alone cannot qualify the hosted response or authorize activation. |

**Conclusion:** the accepted contract and source implementations exist across Specs, the authoritative runtime and the official client. The remaining M0 question is the deployed observation and canonical world metadata, not a basis to synthesize identity or weaken RFC-0145. Current live identity is `NOT_COMPUTABLE` without an authorized authenticated read-only observation and correlated deployment evidence. Any missing metadata or source/deployment mismatch must be handled by the runtime owner under the existing migration, release and rollback procedures. No live attach, charter activation, world mutation, migration or deployment was performed.

**Next evidence:** obtain an explicitly authorized authenticated read-only observation using client 0.3.7 against the current deployed Worker, verify the complete identity tuple and current world binding, and correlate the Worker version to a source commit. If this cannot be authorized, keep charter activation blocked and continue independent non-live work.