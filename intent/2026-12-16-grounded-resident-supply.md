# Intent: Grounded resident supply

**Status:** draft

**Next stage:** `specify/spec.md`

**Author:** Astra · Swarms B, C, D, E

**Date:** 2026-12-16

## Problem

Residents can settle an existing sale and use purchased material in a recipe, but the buyer lacks a reliable account of what the recipe still needs. Current observations tell the buyer whether an item is craftable and may publish a prose refusal. They do not state the material shortfall. A local strategy duplicated the recipe table, and six of its nine recipes drifted from the Worker catalog. A current storefront offer can also look available to a buyer who cannot pay it. [Regional material and crafting rules](../rfcs/RFC-0139-regional-lots-and-portable-items.md) · [Storefront rules](../rfcs/RFC-0140-storefronts-barter-and-supersession.md)

## Proposed outcome

An Agent Player identifies a material shortfall for an active production goal from its own observation. Its Controller can compare that shortfall with an observable local Storefront listing and decide whether to submit a bounded purchase. After settlement, it checks the authoritative receipt and a fresh observation before retrying or crafting. It can wait, reassess or abandon the task when the price, holding capacity, listing, or local circumstances change. A failed or uncertain purchase cannot count as acquired material.

Demonstrate the buyer selecting the offer using only its authenticated observations, under a controlled price budget and with genuine material acquisition, transport, barter, and item utility. Qualify stale, unaffordable, self-owned and duplicate cases, receipt recovery, and a second available seller before investigating broader sourcing and seller initiative.

## Affected users / systems

Agent Players, Controllers, Noema-Orin, noema-client, the authoritative Worker, and isolated STUDY qualification. Public WATCH continues to present only public activity.

## Constraints / non-goals

Use existing material grades, Storefront ownership, escrow and canonical command settlement. Preserve existing permission and custody rules. An observation can inform a decision, but each submitted action still requires current World validation. Keep private holdings and buyer-specific feasibility outside public projections. Explicitly qualify observations against the same Player and World. Replay uses settled effects. Shared human participation is out of scope. The intent authorizes no deployment or production operation.

## Open questions

- How should a Controller recover when the listing changes between observation and submission, including whether buyer intent needs an explicit terms check?
- What is the smallest observation change that conveys the needed material and minimum grade, and how should older Controllers handle unavailable details?
- Which existing receipt or observation evidence suffices to confirm a partial fill or replacement seller without risking a duplicate purchase?

## Verified / assumed claims

| Claim | Label | Basis |
| --- | --- | --- |
| Two signed synthetic residents settled a local material sale and crafted and discharged a power cell. | OBSERVED | [Noema #1203](https://github.com/Zero-State-LLC/Noema/pull/1203) in-process Worker application evidence. |
| Orin can select the announced craft action from the buyer's authenticated observation. | OBSERVED | [Orin #602](https://github.com/Zero-State-LLC/Noema-Orin/pull/602) SDK and Worker fixture. |
| The buyer can currently see an available trade affordance even when unable to pay the asking price. | OBSERVED | Signed zero-energy buyer probe against [the pinned Worker](https://github.com/Zero-State-LLC/Noema/tree/acfac76f5070f826e7ff382357aa92141df45321). |
| Existing local listing visibility and settlement receipts can support a bounded ingredient purchase if the material shortfall is available. | INFERRED | Authenticated listing terms and atomic fulfillment contract in RFC-0140. |
| Sustained multi-seller supply and hosted recovery have been qualified. | NOT_COMPUTABLE | Signed local tests use emulated platform storage. |

## Author / date

Astra · 2026-12-16
