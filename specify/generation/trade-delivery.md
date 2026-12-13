# Personal trade completion

Draft isolated contract trade-delivery/1 · [Intent](../../intent/2026-12-13-trade-delivery.md)

## Workflows

A courier delivers materials to an engineer. The engineer accepts, pays and converts material to usable energy. The courier observes settlement without needing to infer it from the disappearance of an open offer. Existing prices, obligations, identity, quorum and idempotency rules apply.

In fresh worlds with trade_delivery_version set to trade-delivery/1, retain up to eight settled personal trades per participant, newest eight in ascending completion order. Only record after the accepted event and both transfer legs have settled with no outstanding predecessor. Exclude represented trades. Expose trade_deliveries only in personal observations of marked worlds. Require an active entered party, matching controller, world and observation permission. Never place this list in WATCH. Do not add closed trades to the open trade list.

Each record contains trade_id, proposer_id, counterparty_id, offered, requested, sequence and cycle. Resource maps describe the actual terms. Sequence identifies the final transfer. Return copies. Never grant a second transfer on replay.

An offered courier checks the same scoped pair, unique trade, typed terms, ordering, absence of the same open offer and personal cargo. Record delivered only with consistent evidence. Missing, expired, ambiguous or evicted evidence leaves the offer unresolved. Preserve historical memories without inventing anchors. Treat actual material lots as the basis for the current load. The engineer distinguishes buying cargo from spending it. Successful delivery establishes neither future willingness nor continuing generator service.

## Qualification

Compare fresh matched histories, unmarked and marked, including controlled process reopen before proposal and acceptance acknowledgements. Require no extra paid actions, matching outcomes and public frames, private evidence for both parties and no evidence for observers. Verify the causal path from materials through payment to power. A past repair remains historical if a later local report indicates lost stewardship. No automatic backfill or migration. Retain the original executable with each save.
