# Recurring relay maintenance

**Status:** Draft specification.

**Intent:** [Recurring infrastructure maintenance](../intent/2026-12-15-recurring-infrastructure-maintenance.md).

The first qualification covers the scheduled-pressure relay from the paired experiment. It preserves existing repair costs, budgets, access and scheduling rules. This draft defines lifecycle and acceptance behavior before choosing a wire representation or submitting an RFC.

## Identity and state transitions

| Record | Scope and lifetime |
| --- | --- |
| Infrastructure entity | World and genesis. Its identity survives condition changes. Destruction retires this identity. |
| Maintenance incident | World, genesis, infrastructure entity, governing policy version and the authoritative opening occurrence. Remains active across successive condition changes below the recovery threshold. |
| Resident duty | Stable association with the incident and any continuing project lineage. Several paid action steps can contribute. |
| Command attempt | Existing command intent and idempotency binding, with the expected incident for an opted-in repair. A terminal receipt records one attempt. |

The Writer creates the incident when an eligible, admitted condition mutation moves the relay from at least 80 to below 80. The same incident remains active while condition stays below 80. A transition back to at least 80 resolves it. Retirement terminates work against the old identity without recording service recovery. A ruin or replacement needs its own identity and applicable provenance before it can enter maintenance. Checkpoint and delta hydration reconstitute canonical state and preserve its recorded occurrence, policy version and scope. Event replay is a separate verification of the ordered transitions.

The pressure scheduler and construction classifier currently identify relays differently. Bind the first conformance scenario to the pinned eligible relay with explicit identity and condition. Before expanding eligibility, resolve the predicates for explicitly typed infrastructure, legacy rows, hidden entities and construction in progress. Missing condition is unknown. Current runtime fallback numbers have context-specific meanings and do not establish an observed condition.

## Workflows

### Observe a fresh need

A relay at or above the applicable service threshold that drops below it enters a new maintenance incident. The authoritative transition associates the entity, world genesis, applicable policy version and the opening occurrence. Settlement publishes the new state and opening evidence together. The accepted transition supplies the order. Each condition mutation in a Writer candidate is processed in execution order, including when damage and repair land in a single canonical commit. A 79→94→79 batch closes the old incident and opens a new incident even though the final condition equals the starting condition. When settlement refuses the candidate, the prior condition, costs and incident remain the published state. Client observation time and the most recent global sequence alone cannot establish an incident.

For the first relay qualification, use 80 as the proposed shared entry and recovery boundary because it reproduces the current eligible relay policy. Start isolated qualification from an attributed canonical transition, including initial seeding with explicit provenance when required. Exclude existing damaged entities without attributable provenance from incident-aware dispatch until the migration policy is specified. Their currently admitted repair path remains available.

A resident that reconnects after recovery and a later drop receives the currently visible active incident through authenticated observation. It does not need a private memory of the missing transitions. The authorized view does not expose other entities' hidden conditions, other actors' private receipts or identity details.

### Continue working

The same incident remains active while condition is below the threshold. A 79→64 pressure transition retains the incident. A settled 64→79 repair also retains it. Record the causal effect and paid cost and update progress. The Orin agenda can schedule a subsequent attempt when a current eligible quote and available budget permit it. The resident's duty has a stable association with the incident. An individual action step or receipt may be terminal while the duty stays active. Further wear or another beneficial partial repair updates progress on that duty. It does not create another duty.

Each consequential attempt obtains its own existing command identity and binds the incident it expects. A client persists the original attempt before submission. An explicit terminal refusal may lead to a new proposal after reacquiring observation and authority. Durable reconciliation of an admitted attempt must distinguish terminal refusal from an unresolved attempt after local replay state is gone. The existing success receipt path and a retained local refusal are distinct evidence. An unverified timeout, lost response or outage leaves the original attempt pending. Preserve that attempt and suspend automatic replacement for the affected duty while reconciling.

### Restore and recur

A settled transition that reaches the recovery threshold closes the need. Conditions 79→80 and 79→94 both close it in the first qualification. Reconcile any active project steps with the attributed outcome. A third party reaching the threshold resolves the shared need and does not award the resident a settlement credit. Later damage below the threshold opens a new incident on the same relay. Keep entity, project lineage and historical receipts addressable.

While a relay stays near the threshold, each actual settled exit from and return to need follows the same rule. Measure whether this causes unnecessary action or agenda churn. Compare with a versioned hysteresis policy before expanding the facility scope. Evaluate any change under a new rule version while replaying older transitions under the recorded version.

### Admit, settle and retry

Authenticate and bind the actor and original command intent before reconciliation. An exact replay within the existing supported retention and retry window reconciles the original canonical outcome and causes no further mutation or debit. Returning the historical response, including its observation, requires current authorization for that response. If the controller can reconcile the attempt but cannot view its historical observation, disclose only the currently authorized outcome. If current disclosure authority cannot be established, withhold the historical response. This also applies after recovery or the opening of a newer incident. A reuse of the same request identity with changed intent is rejected under the existing binding rule. When lookup is ambiguous, preserve the pending attempt and fail closed to new side effects. The existing receipt store scopes lookup to world, actor and key. The incident-aware command path needs an explicit genesis binding and safe response when that binding cannot be established. A previous genesis receipt cannot authorize or describe a live repair in the new genesis.

For a new attempt, validate the currently visible entity, permissions, resource cost and expected incident inside the authoritative ordered mutation boundary. A stale incident binding refuses before resource consumption or condition change. Under same-entity concurrent settlement, the losing proposal must revalidate against the winning committed state. If a repair closes the incident, a later queued proposal for it must revalidate at execution before charging resources, including when admission and execution occur in separate cycles or slots of the same batch. If both settle lawful partial improvements in order, each authoritative outcome records its own actual cost and resulting condition.

## Acceptance cases

| Case | Required observation |
| --- | --- |
| Continuing wear and useful work | 94→79 opens incident A. 79→64 retains A. 64→79 pays once and retains A. 79→94 pays once and closes A. |
| Controller misses intervening transitions | A different authorized actor restores service while the original controller is offline. A later loss opens B. After restart the controller sees B without old private observations. |
| Response lost after commit | Restart before response receipt. Retry the same attempt after B opens. Verify original outcome, exactly one debit and one effect for that attempt, and no condition change on B. |
| Stale new attempt | Submit a new attempt bound to A while B is active, with sufficient resources and an otherwise valid current quote. Verify refusal and unchanged resources and condition. |
| Queued refusal recovery | Admit two repairs for the same incident before resolution. The first repair restores service. The second refuses before debit. Reconcile the original refusal after a restart and after the local resolved-slot snapshot is replaced. Verify canonical terminal evidence and no reapplication. |
| Pending attempt | Lose visibility of the settlement result. Verify no replacement command is submitted for that duty until the original attempt has a verified terminal outcome. |
| Concurrent mutations | Resolve two repairs and a scheduled condition change in the authoritative order. Verify each charge and condition delta corresponds to one admitted settlement and that no stale attempt crosses incident closure. |
| Durable recovery | Rebuild from checkpoint and subsequent deltas. Compare incident and condition state, applicable rule version, canonical effect order and retained receipt results before and after recovery. |
| Threshold and legacy controls | Verify 79→80 closes, 80→79 opens, 80→80 is unchanged. Verify absent or ambiguous legacy provenance does not enable incident-aware dispatch. |
| Authenticated observation | The scoped SDK path exposes only currently permitted incident state. Scope or genesis mismatch leaves no actionable incident. Ordinary observation and WATCH use their current projections. |
| Eligibility and retirement | An unknown condition, unsupported class or out-of-scope entity cannot open actionable work. Removing an eligible relay terminates its old duty without settling a repair. A replacement cannot inherit the destroyed relay's active incident. |
| Non-repair condition changes | Scheduled pressure and contest disruption can open need. A lawful restoration that lowers condition can also open need. An operation name or event family alone never establishes recovery. |
| Receipt disclosure | Change the viewer permission within the same genesis after the original attempt settles. A retry causes no new write or debit and discloses only currently authorized historical data. |
| Same-condition batch | Start at 79 with A. Settle an ordered 79→94 repair then 94→79 damage in one commit. Verify A closes and a new B opens despite equal start and end conditions. Repeat with the settlement refused and verify the published head stays at A without the candidate debit. |
| Application round-trip | After entity lookup, ordinary projection, a later mutation and cold hydration, verify incident provenance survives in authoritative state and is available only through authorized observation. |
| Policy lineage | Restore an old checkpoint and its deltas under the version that governed the recorded transition. A later policy version cannot re-label the old incident or change its settled costs. |

Use authoritative Writer settlement, the real receipt store and the pinned hosted SDK in an isolated environment. Report total condition improvement, cycles below service threshold, resources paid, outstanding attempts and missed opportunities. The paired pressure experiment is a baseline for comparison. A second local regression exercises real Worker handlers with an in-memory receipt adapter, including a lost acknowledgement and a later pressure event. A fixture round-trip exercises canonical hashing and delta hydration for experimental per-entity provenance. A separate isolated producer prototype feeds real repair and pressure effects into a local candidate and commits through an emulated RPC. Entity enrichment strips unrecognized entity properties, so this prototype keeps evidence in a Writer state slot. It verifies ordered renewal and refused settlement. The stale-attempt guard is fixture code. An isolated source candidate exercises signed HTTP admission and the Durable Object alarm with two queued repairs. The second command refuses before debit once the first closes the fixture incident. In its emulated receipt backend, the first command has a receipt and the second does not. The refusal repeats after instance restart with the same retained world. Production execution-time fencing, refusal reconciliation after slot eviction, authenticated projection, PostgreSQL durability and deployment remain unverified. [Evidence register](https://linear.app/zer0state/issue/ZER-139)

## Durable refusal alternatives

After a later cycle replaces the resolved-slot record, the tested live handling path returns the existing missing-receipt status. It does not reconstruct the original refusal. A test-only alternative stores one minimal refusal record with the committed candidate checkpoint. A fresh local store reconstructed from that checkpoint can reconcile the original command identity even with a new transport request ID. The successful command still uses the ordinary receipt store. The prototype uses an emulated SQL backend and a 16-entry cap for the test. That cap is not a proposed retention guarantee, and a bounded snapshot record would require a visibility and storage-cost audit.

The current SQL receipt contract accepts only successful outcomes, and its peer binding currently covers actor, command key and intent. A typed terminal receipt alongside a successful command is the candidate for the first durable mixed-batch qualification. Its binding needs to cover the disposition and evidence, verify actor, genesis and intent, and keep historical observation disclosure under current permission. It must not turn a transport failure or an ambiguous commit into a terminal refusal. Preserve existing success receipt behavior and reject a changed disposition for the same bound attempt. Verify that malformed or unbound refusal evidence rejects the proposed batch atomically. A second isolated alternative uses a typed peer receipt with the earlier committed repair of the same bound occurrence as closing evidence. An unrelated repair of the same relay cannot witness a refusal that was already stale. The test path checks the exact intent, active actor and current genesis, omits historical observations, and returns the stored refusal after the local slot and cache are gone. The candidate binds refusal kind, code, original request identity and evidence in a separately versioned digest. The previous digest remains unchanged for success-only peer sets. A malformed closing reference aborts the entire batch in the emulated adapter. These results leave the actual SQL constraints, atomicity and binding parity to a versioned database conformance test.

An all-refused batch requires an explicit finalization path because the current eventless path does not create a canonical settlement. Do not synthesize a paid repair or a world effect to anchor a refusal.

## Open specification work

Map the contract onto existing state, delta, authenticated observation and receipt version domains. Apply the transition at authoritative settlement and verify every supported condition mutation, including scheduled pressure, repair, contest disruption, entity creation, dismantling and restorative transfers that cap condition. Verify recharge and resource conversion against their class-specific rules. Keep isolated research interventions and research checkpoint resume outside the hosted settlement guarantee. [World actions](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/world-actions.ts) · [Receipt binding](https://github.com/Zero-State-LLC/Noema/blob/acfac76f5070f826e7ff382357aa92141df45321/workers/noema/src/settle.ts#L680-L729) · [Authenticated observation](../rfcs/RFC-0145-authenticated-hosted-observation-identity.md)

Determine legacy adoption and supported receipt lookup windows from durable implementation evidence. Choose machine-readable contracts and replay fixtures for the RFC. Persist incident data through both canonical encoding and runtime normalization. If using entity data, teach the entity normalizer to preserve the supported fields explicitly. Public schemas, wire representations and event catalog edits require that review.
