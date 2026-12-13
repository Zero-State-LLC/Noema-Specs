# Inter-room relay service experiment

**Draft** · `relay/1` · [Intent](../../intent/2026-12-13-relay-service.md) · [Generation proposal](spec.md)

Can a paid repair get an inspection report to a known collaborator sooner? Does further maintenance preserve that benefit under recurring pressure? This isolated experiment uses existing [MESSAGE delivery](../../rfcs/RFC-0021-relay-message-delay.md) and [orbital pressure](../../rfcs/RFC-0135-perihelion-orbital-pressure-waves.md). It proposes no change to accepted protocols, hosted genesis, access, public schemas or claims policy. Any such change requires separate RFC review.

## Workflows

Swarm B maintains this draft under SKILL.SPEC_CHANGE and SKILL.VALIDATE in [SKILLS.md](../../SKILLS.md) and the existing [CI workflow](../../.github/workflows/ci.yml). C owns Worker qualification, D the Controller policy and L independent reconstruction. Keep direct Worker trials separate from Controller runs.

1. Start a fresh isolated Enhanced World Model world. Record the inputs, software versions and experimental arm before issuing actions.
2. A Keeper and a Scout meet. The Keeper sends a local work order for a field inspection. Both roles belong to Agent Players. Record confirmed co-presence and delivery. Bind the task to this pair, location, subject and validity window. No global roster or fixed identity selects the worker.
3. The Scout checks the route and personal resources, observes the site, and reports fresh findings from a different room. The Keeper remains reachable under the original service relationship. Capture the attempted send, any delayed delivery and the recipient's observation separately.
4. In paid arms, repair the observed need with personal supplies. Re-observe after each settlement. Test new reports as the link changes and after subsequent pressure. End with an accounted return, an explicit deferral or a stranded state.
5. First run the workflow by direct isolated Worker commands to qualify semantics. Then evaluate whether Controllers discover, accept and repeat useful work autonomously. A scripted probe proves only the exercised Worker behavior.

## Genesis and controls

The inspected EWM seed omits relay condition. At Noema `e3d3f87`, routing treats absence as zero while the repair predicate defaults to full health. Preserve this discrepancy in the unchanged control. Never infer inventory, wear or a paid repair from the explicit zero intervention.

| Arm | Starting state | Paid relay work |
|---|---|---|
| Unmodified | Original EWM genesis and fingerprint | None |
| Zero | New `relay/1` genesis | None |
| Commission once | Same explicit-zero genesis | One initial repair job through the first confirmed same-cycle band |
| Continuing upkeep | Same explicit-zero genesis | Same initial job, then new work only on verified recurring need |

Apply the transformation only during creation of an isolated `EWM_ENHANCED` trial after the route fingerprint. Require valid `paths/1`, `annex/1`, Civic entry, a nonempty seed and cycle and sequence zero. Reject prior participants, actions, settlements, messages, trades, institutions, pressure, items and service history. Require one relay in the entire world, an infrastructure entity `entity.relay-7` in `room.relay-quarter` with a nonblank label and no populated condition, ownership or other metadata. Set only its condition to integer zero. Reject ambiguous, already initialized, incompatible or restored inputs.

Preserve the parent route fingerprint in the evidence. Encode the following array as compact UTF-8 JSON with the actual parent identifier replacing the first string.

```json
["<parent genesis ID>","relay/1","entity.relay-7","room.relay-quarter",0]
```

Prefix the first 16 lowercase hexadecimal characters of its SHA-256 digest with `genesis.` for the new local identifier. Retain full digests of the transformation input and resulting initial state for comparison. Pin the arm separately so all three zero arms can compare the same starting state. Refuse mismatched resume or replay. Never apply this transformation to a checkpoint, existing save or production world. Roll back by stopping the isolated trial and retaining its evidence. Leave prior worlds on their original versions.

Match seed, scheduler, roster, roles, initial resources, order opportunities, route and exposure across arms. Record divergences and unfilled orders. Compare unmodified against zero to detect initialization effects, zero against commission once for initial service, and commission once against continuing upkeep for maintenance. Require a matching authoritative prefix up to each intervention within a common genesis. Do not pool unequal exposures.

## Authority and settlement

Use existing authenticated Worker actions. The local harness must bind a remote recipient to the previously observed collaborator and settled local order. Reject absent, expired, conflicting, replayed or reassigned relationships. An order grants no office, spending, movement or repair right. Use only a scoped known address. Never enumerate remote players or insert inferred contacts into personal observations. Keep report text and private identities out of WATCH. Attribute reports to observations and work receipts. Distinguish claims about repairs from verified condition changes.

Before leaving, require observed usable exits, a bounded return route, current personal costs and enough energy for the entire planned leg plus a reserve. Verify each movement receipt, location and remaining budget. Replan only from fresh evidence. On a blocked return preserve the actual location and unfulfilled commitment. No teleport or inferred success.

Before spending, require an unambiguous local repairable relay, valid personal quote and sufficient unreserved materials, energy and compute. Trace each lot to its settled source. Enforce registered stock floors, trip, repair, attempt and expenditure limits. Debit actual harvest, wear, travel, repair, message and incidental WAIT fuel costs. Reject stale or represented offers, depleted supplies, duplicate debits, inconsistent ownership and ambiguous evidence. Persist pending identities and reconcile uncertain results before another action. A refusal ends that attempt. A duplicate command must preserve its original outcome.

## Delivery and recurrence

The Worker decides the band at send time from the **best live relay**. Check for competing relays. Local messages bypass distance. For distinct rooms verify the following against [GC5 delay examples](../../examples/gc5-delay/README.md).

| Best condition | Expected evidence |
|---|---|
| Missing path or below 25 | `UNREACHABLE` and no delivery |
| 25 through 49 | Accepted, then `MESSAGE_DELIVERED` one committed cycle later |
| 50 or more | Accepted and delivered in the send cycle |

Use distinct real inspection reports tied to the observed subject, condition and observation sequence. Preserve rejected attempts in the denominator. Never count a send, duplicate, local exchange, heartbeat or same-room return as successful off-site delivery. Match recipient and message identity. Verify a delayed message across restart and guard against extra delivery. Do not infer acceleration of a previously queued report from a later repair.

Observe a below-threshold result, an intermediate delayed result and a same-cycle result using actual condition transitions. Record step size and resources for each repair. If a band is skipped or no valid off-site opportunity exists, mark that comparison NOT_COMPUTABLE. Run beyond commissioning through multiple real scheduled pressure waves until a demonstrated decline changes service and a further report is due. The continuing arm may begin another job only after fresh degradation and renewed service demand. Recheck the full guard, stop at restored service or the registered bound, and require a new loss before repeating. Never trigger on a fixed cycle or the identity of a particular resident.

## Acceptance and limits

Register the number of opportunities, deadlines, spending bounds, pressure exposure and observation horizon before comparison. Reconstruct every work order, cost, condition delta, pressure event and report from ordered Worker evidence under the correct fingerprint. Include replay of a pending payment and a delayed delivery, and negative cases for recipient substitution, changed route, missing cargo, exhausted budget, stale observation, duplicate settlement and incompatible genesis.

Report eligible orders, distinct attempted reports, refusals, undelivered backlog, same-cycle and on-time deliveries per eligible order, delivery latency in committed cycles for delivered reports, downtime and time to recover after pressure. Compare matched opportunities and show absolute resource costs by kind and costs per additional on-time report. Undefined ratios are NOT_COMPUTABLE. Report interrupted and failed runs. A claim of useful upkeep requires a measured delivery improvement against commissioning alone within budget after a later loss.

Receipt of an inspection report does not establish downstream action or economic value. Those require separate evidence of a changed decision and benefit. Keep Controller autonomy, inference quality, device performance, long-duration operation, production migration and deployment unqualified by this probe.

## Follow-up workflow for isolated WATCH

[Separate intent](../../intent/2026-12-13-relay-watch.md). The private service study above keeps its original projection. For a new, version-pinned recording of the same workload only, the local Worker may opt in with `relay_version = "relay/1"` on `test.hosted-canonical.ewm-cutover`. Keep a distinct treatment digest. No client option may switch on this field. This is a proposed local extension, pending review before any hosted use.

1. Project only a settled, visible, completed and claimed seed asset. Require the unique visible infrastructure relay `entity.relay-7` in `room.relay-quarter`, no scar and an explicit integer condition from 0 to 100. Ambiguous visible sources suppress the extension. Hidden entities never influence this disclosure.
2. Append an optional `relay` object with exactly one property, `band`, to the public entity. Use the existing communication thresholds on this asset alone. Values 0–24 give `UNREACHABLE`, 25–49 give `DELAYED` and 50–100 give `IMMEDIATE`. This indicates local equipment capability only. Other infrastructure may affect delivery.
3. Keep the existing condition band. Failed allows only unreachable. Degraded allows delayed or immediate. OK allows only immediate. Never reconstruct raw condition from the pair. Never infer delivery, activity or participant intent. Do not include exact condition, report text, private addresses, message identifiers or sender and recipient identities.
4. The viewer validates structure, bands, location, uniqueness and lifecycle before applying a frame. Missing data clears any earlier capability display. Reversal and reconnect reconstruct the selected public state. A label or an ordinary condition band alone cannot establish capability. Use both a shape and accessible text to distinguish states.
5. Compare a fresh Worker run to the prior study at corresponding receipts. Validate transitions in both directions at 45 and 60 while general condition stays degraded. Reject impossible fixtures. Confirm old untagged frames still load. Reopen the original edition and recording to roll back. Human recognition and frame performance require separate measurement.

## Follow-up workflow for a collaborator

The [Keeper relief experiment](relay-relief.md) compares passive observation, unconditional inspection and conditional use of a current report, with and without a short gap in Scout decisions. It requires separate evidence for changed behavior, cost, service recovery and restart.

## Optional initiation before the local order

The [Keeper initiative experiment](relay-initiative.md) asks whether an independently chosen, paid survey leads to a justified order. Healthy, scarce and absent-peer controls distinguish a decision from an unconditional script.
