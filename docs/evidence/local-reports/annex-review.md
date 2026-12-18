> Archived source review from the local integration evidence tree. This copy preserves the report text for auditability; the original test code and raw SQLite stores are not included. Source SHA-256: `68b1384f041a2e6df6624653a001c4d61d9c24f1afbd6d81da21b84e3ce6f80d`.

# L · Independent annex verification

**The isolated experiment passed. Hosted publication and settlement recovery remain unqualified.** I used the existing bundles without rebuilding, contacting live services or changing any source.

## Reproduction

From `integration`, run `node annex.test.mjs`. All three tests passed. The suite exercises Controller admission, the seed pair canyon-29 and foundry-1, and process exits before dispatch, inside settlement and after the world transaction commits. It compares rooms, sequence, annex metadata, budgets, Controller phases, pending count, settlement event types and receipt summaries. These are selected invariants. The suite does not compare every receipt body or all historical state.

I separately ran `openLab` with profile `annex` and seed `harbor-77` in a private temporary directory. This yielded genesis `genesis.345f23fb2269aaeb`. I polled `prepare()` and submitted each proposed envelope. For the operator's CONSTRUCT I terminated the process with code 75 after successful submission and before acknowledging. A new process reopened the same pair, matched the pending message to the outbox, retried it, compared the result to the stored receipt, acknowledged, then continued to round ten.

| Sequence | Observation |
|---|---|
| 0–5 | The world started with ten rooms. Atlas, Cinder and Lumen entered. Atlas surveyed the site. |
| 8–13 | Atlas gathered and spent five materials to raise the gantry. Cinder gathered one. No new room existed yet. |
| 14–16 | Cinder paid two energy, one compute and one material. The Worker completed the gantry and recorded one ROOM_COMMISSIONED settlement. |
| 19–22 | Lumen gathered three materials, moved up and spent three materials, seven energy and three compute on a production node. The process exited before acknowledgment. |
| 22–23 | The retry returned the original result and the entire parsed world head was unchanged. Lumen then returned down to Civic Exchange. |
| 33 | At cycle three the world had eleven rooms and a single reciprocal link between the entry and `room.civic-exchange.annex`. Both the workshop and production node were complete at condition 100. WATCH exposed Workshop Annex. |

Both SQLite databases passed integrity checks. Checkpoints matched, the outbox was empty, and no unsettled records remained in the successful run. The resident phases were extended, commissioned and returned. These are local trial identities.

## Authority and failure checks

I cloned the pre-commission head separately for each check and called the bundled Worker directly. The surveyor trying to complete their own site, a contributor without submission scope, a mismatched principal world, and removal of the opt-in flag each resulted in NOT_OBSERVABLE, no settlement callbacks and a closed site. The Worker checks a distinct eligible agent and the project state in `src/annex.ts`. The lab checks the roster's named roles in `integration/autonomy.mjs`. This does not establish role-based authorization at a hosted gateway.

**Settlement limitation.** I replayed the recorded envelopes from a fresh genesis in memory through the commissioning request. I returned false from the settlement callback for just ENTITY_UPDATE, then in another trial for just ROOM_COMMISSIONED. In both cases the Worker returned `ok=true`, `settled=false`, left the failed event in `unsettled` and exposed phase open on that working copy. An identical command retry returned the unsettled receipt without invoking settlement again. A control with successful callbacks returned both flags true and an empty queue. The direct handler mutates its working copy before settlement in `world-actions.ts` around lines 7099–7107. The local wrapper requires settled results for this command and uses a SQLite transaction. A command retry alone cannot demonstrate recovery of a refused settlement. Test hosted queue replay, publication fencing and restart after partial acknowledgment before claiming hosted atomicity.

## Scope

This feature requires the isolated world ID and trial flag. It implements one predetermined upward site, one workshop design and a fixed population of three policies. No second annex, general collision detection, project reassignment, human use, external settlement, replication, cold migration, full event reconstruction, rendered visual fidelity or long-duration behavior was verified. The node's successful construction demonstrates facility use. No output from that production node was measured.

Worker candidate `1bbdd923e3707a706cee61b6ab0c2478c7f15774`, Orin `396f996`, SDK candidate `22c6d58`. The SHA-256 of the tested Worker action bundle was `b23919674737785f038ec5c7365a8c14decf03c4eaaf7b774f144b8a91de2fcf` and of the lab module was `35db6e6b26a36e9f6461c744441a65db928c8160504e98740076a418ed1ec22b`.
