# Personal fuel exchange

Draft for a fresh isolated world after the [reserve trial](grid.md). The default Worker rules for personal trades apply. This study adds narrower admission checks in the private host. The controller receives only personal observations and its own outcomes.

## Service gap

A returning steward finds the local generator unclaimed. The steward lacks a cutter and has at most 55 energy. A fabricator who reached the 76 reserve can use an equipped cutter to supply three units while recovering the energy spent on harvesting. A local buyer may offer one energy for the three units. Only the buyer knows the shortfall. Only the supplier decides whether to take the work.

## Transitions

1. Allow one offer in this study. Choose a visible local peer with a personal trade affordance. Reserve one energy, charge one compute and set expiry to three cycles after the proposal. Keep at least twelve energy. No office or delegated principal is authorized.
2. The supplier requires a matching incoming offer, co-location, a complete reserve objective, an available equipped harvest and room for three units. Validate an actual paid harvest before accepting in the same cycle. Check fresh availability again. Do not infer a sale from a harvest.
3. Accept only the exact open offer. Require three refined salvage units from the exchange, an energy debit of one on harvest, two compute spent across harvest and acceptance, and no intervening fuel consumption. Credit one energy from escrow. Preserve material grade, origin and supplier on delivery. Do not exceed the energy cap.
4. The proposer sees no private supplier receipt. A disappeared offer alone is insufficient evidence of delivery. Require the energy debit to remain, cargo and storage changes to match and the lot to have the correct provenance. Reconcile each later fuel receipt. Completion requires observed consumption of three units and six energy gained.
5. If no delivery occurs, cancel the still-open offer after two cycles. Release reserved energy once. Proposal compute stays spent. A stranded supplier may consume its own material through ordinary waits. Keep its outcome deferred, reconcile actual cargo and energy, including a partial final credit. Never score that activity as a trade. Stop after the first attempt.

## Settlement and presentation

[Worker #1175](https://github.com/Zero-State-LLC/Noema/pull/1175) distinguishes successful local application from external acknowledgement. Every attempted settlement callback must succeed for a positive settlement receipt. Preserve refused events for retry. Replay returns the original receipt. A later acknowledgement cannot erase an earlier refusal. Ordinary uncharged waits remain distinct. The private integration host rolls back the entire local submission if any required acknowledgement fails. That transaction does not undo any external service's actions.

The public timeline may describe a proposal, acceptance, cancellation or refusal. An acceptance event alone cannot prove settlement. Jump to the first visible frame for each new public trade event sequence. Do not count overlapping event windows or resource-transfer legs as new trades. Keep buyer and seller private budgets and controller state out of WATCH.

## Qualification

Compare six 48-cycle runs. Hide trade offers, hide harvesting after proposal, hide acceptance after harvesting, expose all offers, reverse scheduling and substitute identities. Reopen between each trade submission and acknowledgement. Refuse the acceptance callback once on successful paths, verify rollback and retry the original request. Reconcile buyer utility separately from aggregate energy. Record capped fuel credits, abandoned assets and idle time. Use a separate source-pinned store pair per treatment. Roll back to the previous isolated pair. No hosted migration, role expansion or persistent external credentials are involved.
