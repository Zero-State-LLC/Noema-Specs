# RFC-0147: Admitted action lifecycle at PAUSED and INCIDENT

## Status

**Accepted**

Date: 2026-11-30. Owner accepted the lifecycle recommendation at **2026-11-30T17:27:18.861Z**, following the explicit decision question for Noema#1010. [Decision record](../docs/integration/OWNER-DECISIONS-2026-11-30.md). This accepts the contract, not runtime implementation, independent review, protected source landing or production rollout.

Intent: [admitted action lifecycle](../intent/2026-11-30-admitted-action-lifecycle.md). Specification and workflows: [admitted action lifecycle](../specify/admitted-action-lifecycle.md).

## Motivation and authority

Existing [WORLD-OPERATIONS](../docs/WORLD-OPERATIONS.md) allows already-accepted in-flight PAUSED reductions to complete or fail under existing idempotency rules. [SECURITY-SEQUENCES](../docs/SECURITY-SEQUENCES.md) permits INCIDENT completion only when incident policy authorizes deterministic completion, subject to canonical writer fencing. [Player tempo](RFC-0128-player-tempo-and-cycle-admission.md) distinguishes admission in COLLECT from reduction. The owner clarified that boundary without making the tempo proposal otherwise Accepted.

**OBSERVED:** isolated source campaigns completed an already-admitted MOVE after both PAUSED and INCIDENT at an overdue alarm. Original universal-hold assertions and their RED receipt remain preserved in runtime `test/proposals/civilization-lifecycle-hold.ts.fixture`. That proposed blanket hold is not this contract: PAUSED deterministic completion is selected, while generic INCIDENT is fail closed.

## Normative clarification

### PAUSED

An action admitted before PAUSED into an existing COLLECT slot is already-accepted in-flight work, whether or not RESOLVE has begun. It MAY complete deterministically under the existing canonical authority, writer-fence and idempotency rules. PAUSED does not erase admission or authorize duplicate reduction.

New mutating Player actions submitted during PAUSED MUST remain rejected, never silently queued for resume. The exception MUST NOT start artificial empty cycles, bypass canonical authority or create a second world writer.

### INCIDENT

Already-admitted completion during INCIDENT requires **both**:

1. An explicit applicable declared incident policy authorizing that class of deterministic completion.
2. Unambiguous canonical writer and head authority under existing recovery/fencing rules.

Without both, the runtime MUST fail closed before advancing the pending action's canonical outcome. Admission before INCIDENT, an overdue alarm, a local snapshot, a recent observation or an uninterpreted policy label is not permission to complete. Generic INCIDENT has no implicit allow-completion exception.

No new wire field, policy carrier, administrative permission or allow-completion switch is introduced. Until an applicable policy mechanism is separately specified and qualified, a generic INCIDENT implementation must hold admitted work. Known ambiguity, failed authoritative reads or stale writer evidence MUST NOT be treated as a safe head.

### Retention and recovery

A held action MUST preserve its original Player, Controller/world/genesis scope where recorded, request identity, admitted intent and pending status across supported recovery. Holding MUST NOT silently cancel or replace work, manufacture a terminal receipt or duplicate an effect. Retention is a contract requirement, not proof that every deployed storage path already satisfies it.

Overdue held alarms MUST NOT spin indefinitely or manufacture cycle progress. Alarm scheduling is implementation-owned bookkeeping. After existing canonical verification and authenticated recovery/resume, retained work must be rearmed under existing tempo and idempotency semantics. A failed or unauthorized resume does not grant settlement authority. No new admission is inferred merely because an old request is retained.

## Acceptance campaigns

Use actual isolated Gateway authentication, World DO, reducer and alarm interfaces:

- Admit lawful work before PAUSED, reject later mutation, restart, invoke due alarm, observe one deterministic effect and original-identity replay.
- Admit lawful work before generic INCIDENT, restart, invoke overdue alarms, preserve pending identity and unchanged canonical outcome without alarm spin.
- Reject unauthorized resume and preserve the held slot.
- Verify canonical authority, authenticate resume, rearm and complete retained work once, then replay/restart without duplicate effects.
- Exercise unavailable/ambiguous head controls and retain existing writer-fence, empty COLLECT and ACTIVE behavior.

Preserve the original proposal and failed expectations unchanged. New tests must identify this accepted policy rather than retroactively relabel the old universal-hold proposal as passing. Local storage fixtures do not prove cold canonical Postgres receipt recovery.

## Compatibility and versioning

No existing request, response, observation schema, action legality, event type or stored identity changes. This clarifies operational containment at existing statuses and accepted admission boundaries. No new version domain or live pin is registered. Default identity negotiation remains governed separately by RFC-0145.

A runtime that continues generic INCIDENT settlement without the two prerequisites is not qualified for this clarified contract. Record exact source/deployment compatibility instead of inferring deployed compliance from this Accepted status.

## Review lenses and rollout

- Compatibility: preserve PAUSED in-flight completion and new-mutation rejection, pending identities and ordinary ACTIVE behavior.
- Data impact: no migration or history deletion. Retention and exactly-once attribution must be tested on actual supported stores.
- Security: fail closed under missing policy or ambiguous authority, keep authenticated operator control and writer fencing.
- Research/privacy: no private cognition, new public pending-action detail or evidence promotion.
- Validation: assertion RED precedes any source repair, with exact-head native and cross-repository checks and independent source review.
- Rollback: retain pending identities, ledger history and already-settled effects. A code rollback is not reversal of world consequences.
- Deployment: separate occurrence-specific operator approval, recovery dependency qualification and staged health/stop checks remain mandatory.

**NOT_COMPUTABLE:** production durability, source deployment status, sustained performance or live effectiveness from this contract acceptance alone.
