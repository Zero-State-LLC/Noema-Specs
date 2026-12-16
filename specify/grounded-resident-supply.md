# Grounded resident supply

**Status:** Draft. Requires version review before shipping any observation changes.

**Intent:** [Grounded resident supply](../intent/2026-12-16-grounded-resident-supply.md).

**Authority:** [RFC-0139](../rfcs/RFC-0139-regional-lots-and-portable-items.md) and [RFC-0140](../rfcs/RFC-0140-storefronts-barter-and-supersession.md) remain the governing rules for crafting, reserve backing and fulfillment.

## Workflows

1. The resident selects a recipe for a persistent production goal. It reads its authenticated observation and determines which ingredients it lacks.
2. It evaluates current local listings that can cover the shortfall. It compares output material, grade, quantity and asking price against its goal, hold space and resource reserve.
3. It records a purchase attempt before dispatch. The authoritative runtime revalidates presence, escrow, fees, inventory, actor permissions, action identity and funds. Only it can settle the transfer.
4. The Controller recovers a committed result by binding it to the same authenticated scope and command. It confirms the material is present in a fresh observation before advancing to craft.
5. An unaffordable, closed, invalid or ambiguous listing can lead to reassessment. An uncertain submission keeps the purchase pending until resolved. It cannot count as completed work or authorize a replacement purchase.

## Proposed observation extension

An authenticated CRAFT affordance may include a `material_deficits` array for its default action parameters. Each entry contains a material archetype, minimum grade, and a positive integer quantity missing from the resident's reconciled hold. An empty array means that default ingredient requirements are met at the observation head. An omitted array means the shortfall is unknown to this consumer. It does not permit guessing from a previously cached catalog or a prose reason.

The Worker computes ingredient eligibility using the same material definitions and hold reconciliation as action execution. The array is bounded by the recipe's distinct input types and contains each missing type once. It is scoped to the authenticated actor and current world, genesis, room, recipe and observation head, and is excluded from WATCH. The existing affordance availability also accounts for site, budgets and the output hold requirement. A material deficit is neither a reservation nor an availability guarantee for a later command. Explicit action variants with different minimum grades remain independently validated.

The Controller treats the CRAFT quote, observed listing, and fulfillment affordance as same-observation evidence. The listing ID identifies its immutable terms. Remaining fills, eligibility and fees can change dynamically, so no local projection commits a purchase. When purchasing is enabled, the Controller must check its maximum spend and reserves after the proposed transaction. It must explicitly handle unknown or mismatched source evidence without spending.

## Attempt and settlement

| State | Entry evidence | Next valid outcome |
| --- | --- | --- |
| Prepared | One intent and exact canonical request envelope are durably recorded under the resident's active scope | Submitted, explicitly superseded once proved unsent, or stopped for review |
| Pending | Transport or authoritative admission may have accepted the attempt | Confirmed, definitely refused, or unresolved |
| Confirmed | Authenticated terminal receipt matches the stored request and canonical fill effects | Fresh observation verifies material receipt and enables the next goal step |
| Definitely refused | Matching authoritative terminal evidence establishes nonexecution | Reobserve and reevaluate the goal before proposing again |
| Unresolved | Key conflict, missing receipt, uncertain settlement or unusable response | Reconcile canonical effects or keep the goal blocked on this attempt |

Persist the complete prepared wire including the request ID, idempotency key, command and arguments, client sequence, and protocol. Bind the receipt to the submitted wire and actor/world/genesis/controller scope at the authenticated transport boundary. Storing identifiers or a local purchase prediction does not prove settlement. A queued acknowledgement with `settled:false` proves admission only. The settled trade event and both resource-transfer legs must bind the same fill; a missing listing alone does not identify who bought it.

Recovery may resend the exact original envelope only when the available receipt and admission semantics make that safe. A resend of a previously unsent request can still newly spend. After a disconnect, use authenticated receipt lookup or a currently valid guarded execution decision before admitting a potentially unsent purchase under changed conditions. The prototype evaluates the same-envelope behavior on an unchanged live offer and does not authorize an unguarded production retry policy.

## Acceptance criteria

- The resident chooses a correctly typed, correctly graded current listing from its own authenticated observations and declines absent, inconsistent, stale, self-owned and over-budget evidence.
- Multiple competing sellers can offer suitable materials. Removing or exhausting the preferred listing leads to bounded re-evaluation, with no duplicate fulfillment.
- A process dies after durable prepare but before its first send. It recovers the exact envelope and does not spend if fresh admissibility evidence no longer holds.
- After an acknowledged or unacknowledged Writer commit, recovery returns the same fill, without a second debit, even after another canonical mutation and process restart.
- A missing or foreign receipt, changed envelope, admission-only response, or unmatched payment/transfer leg leaves the material unconfirmed.
- An observed ingredient increase is attributable to the authenticated settled fill before craft runs. Repeated receipt delivery cannot repeat the purchase or advance the goal twice.
- Generated work demonstrates acquired, transported and bargained material becoming a usable item. Public observers see only existing approved effects and no private deficits.

## Integration and qualification

1. Specify and version the authenticated observation schema, compatibility behavior, and the recovery admission mechanism. Keep the World action and receipt authority in the Worker.
2. Implement projection and conformance in Noema and lossless decoding plus exact send/recovery in noema-client. Implement bounded goals and outbox integration in Noema-Orin.
3. Exercise matched baseline and candidate with live local HTTP and a real isolated PostgreSQL receipt store. Execute the before-send and after-commit cuts, concurrent terms and budget changes, receipt lookup outage, teardown and resumed use. Compare results to the in-process evidence.
4. Run sustained independent supplier/buyer trials across multiple residents. Record goal completion, actual spending and waste, repeated attempts, storage bounds and unresolved outcomes before operational qualification.
