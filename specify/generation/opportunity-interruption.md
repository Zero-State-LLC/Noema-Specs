# Interrupted preventive duty

Draft isolated extension to [opportunity/1](opportunity.md) · [Intent](../../intent/2026-12-13-opportunity-interruption.md)

A resident has collected repair materials. Before the resident can submit a repair, the same generator shows a different condition. The withdrawal stands. End the duty without a repair and return the materials to ordinary grid accounting.

## Workflows

The Controller specialist owns reconciliation. The host checks the evidence independently and persists the outcome. Only the Worker settles actions. Use SKILL.ORIENT, SKILL.SPEC_CHANGE and SKILL.DETERMINISM with the existing [CI workflow](../../.github/workflows/ci.yml).

1. Preserve the [selection and admission checks](opportunity.md), including the normal personal WAIT history requirement. Start this branch only with a pending harvest and its unique, successful, settled personal receipt. Match world, actor, request, location, tool, sequence, cycle, costs, transfer and stock change. The generator in the harvest observation must still match the original target and prior condition.
2. Require a later personal observation in that same cycle, at Civic Exchange, of the same unique generator with a different valid integer condition. The actor, complete personal budgets, equipment, inventory and material custody must still match the harvest outcome. A message, a different generator, an absent reading or contradictory evidence cannot establish interruption. A matching condition leaves the existing repair checks in force.
3. Emit no further proposal for this duty. Clear the pending step and persist the following private terminal record.

| Field | Source |
|---|---|
| `last.status` | `interrupted` |
| `last.target` | Original generator ID |
| `last.before` | Generator condition before collection |
| `last.sequence` and `last.cycle` | Matched harvest receipt’s observation |

Advance the private observation clock to the later reading while retaining the earlier payment in `last`. The later reading explains why the resident stopped. Its sequence cannot replace the payment boundary. Do not attribute the change to any particular actor. The host must verify the original receipt and the later observation itself, reject mismatched summaries and require that no second duty command was issued. Terminal status prevents another attempt, including after a restart. Never count interruption as completion, a repair, skill credit or improved service.

## Custody and ordinary work

Commit the terminal record and the primary grid update together before the next scheduled WAIT. Reconcile one energy and one compute spent, three condition lost on the same cutter and three refined salvage composite units collected from Civic Exchange. The hold has 12 free storage and three units loaded. No material was spent on a repair. Record the actual harvest energy, free storage, cargo, room, tool condition and paid clock boundary. Preserve the original grid assignment, draw records, costs and commitments.

Resume the primary Controller and normal `idle_fuel` handling. Count each [WAIT fuel conversion](../../rfcs/RFC-0119-wait-cargo-fuel.md) only once, from the corresponding settled personal receipt. Verify one cargo consumed, one free storage recovered and the actual energy gain capped at 80. Three units in custody do not guarantee three conversions. Preserve any unused units. Continue advancing the primary observation clocks.

Unresolved delivery retains the existing outbox request for reconciliation. A missing payment, conflicting personal state, changed cycle or different target must not trigger this handoff. Stop the transition without inventing success, resubmitting under a fresh identifier or refunding the withdrawal. Retain the original executable with its own save for rollback.

## Qualification

Use fresh, private canyon-29 worlds. Keep one ordinary timing control. In two isolated comparison runs disable only the prior WAIT timing check, keeping the other admission checks, Worker, roster, scheduler, costs and seed fixed. Attempt to reproduce the earlier cycle 66 collision. Never inject a condition change or select a resident by name to force the result.

Run one collision trial through normally. In the other, terminate the host after the Worker commits the harvest and before local acknowledgement. Reopen the paired stores with the matching executable. Require the same request, single payment, wear and withdrawal, terminal interruption, no duty repair and no duplicate work after restart. Compare normalized receipts, custody at every subsequent fuel payment, advancing grid clocks, energy, stock, projects, Solar Yard and relay service at a common world cycle. Report host rounds separately. Loss of Solar Yard fails qualification.

Challenge altered receipts, wrong actor, tool or lot, duplicate delivery, unchanged condition and a change first observed in a later cycle. If the collision or process interruption is absent, report incomplete coverage. This trial tests recovery from a conflict. It cannot establish a benefit from disabling the timing check.
