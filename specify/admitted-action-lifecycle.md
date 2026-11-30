# Admitted action lifecycle clarification

**Status:** accepted

Intent: [admitted action lifecycle](../intent/2026-11-30-admitted-action-lifecycle.md).
Authority: [RFC-0147](../rfcs/RFC-0147-admitted-action-lifecycle.md), owner acceptance 2026-11-30T17:27:18.861Z.

## Scope

Clarify existing in-flight completion at the COLLECT boundary without authorizing a new action, permission, public projection or production change.

## Requirements

1. An action admitted before PAUSED is in-flight even if not reducing. Deterministic completion remains permitted under existing authority and idempotency checks. New mutating submissions during PAUSED remain rejected.
2. INCIDENT completion requires both explicit applicable policy and unambiguous canonical writer/head authority. No implicit generic exception exists. Missing or ambiguous prerequisites fail closed.
3. Holding must preserve the original admitted identity, scope, action and pending outcome across restart without settling, inventing a terminal receipt or admitting replacement work.
4. Authenticated verified recovery/resume rearms retained work. Replay must not duplicate a completed effect. Alarm bookkeeping must remain bounded and must not spin on an overdue held deadline.
5. Existing ACTIVE, empty COLLECT, presentation, recovery and writer-fence contracts remain unchanged.

## Workflows

### PAUSED with an admitted action

Authenticate two isolated Players, admit lawful work, authenticate pause, recreate the DO, trigger the due alarm and observe its deterministic completion. Verify that a newly submitted mutation is rejected and the original request replay does not duplicate effects.

### Generic INCIDENT with admitted work

Admit lawful work, enter INCIDENT through authenticated operator control and recreate the DO. Trigger an overdue alarm. Verify unchanged canonical outcome, retained request identity and bounded alarm behavior. Repeat the alarm and observation without losing or replacing the pending action.

### Verified recovery/resume

Reject unauthorized resume. After existing canonical verification and authenticated resume, rearm retained work and complete it once. Restart and replay the original identity. An unavailable or ambiguous authoritative head must not be interpreted as permission to complete.

## Verification and limits

Use actual Gateway, World DO, reducer, alarm and authentication boundaries in isolated fixtures. Preserve the original six-case proposed hold file and its RED receipt unchanged. Encode owner-selected PAUSED and INCIDENT expectations in a separate conformance test. Test success does not establish cold Postgres recovery, deployed compatibility or live behavior.

## Rollout

Source review and normal protected landing remain required. Production rollout needs a separate occurrence-specific decision and dependency qualification. A local rollback cannot undo settled effects or erase retained pending identities.
