# Intent for keeping repair material

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Yard upkeep](../specify/generation/yard-upkeep.md)

This record grants no deployment authority.

## Problem

Scout returns from the Yard with 50 energy. The lease ends after four personal draws. WAIT consumes spare cargo when a steward is below capacity.

## Proposed outcome

Compare a personal agreement for seven charges with the original four. Carry one extra unit through votes and pay for maintenance while the original service is still active.

## Affected users / systems

The World, steward, requester, visitor, controllers and replay readers.

## Constraints / non-goals

Preserve regular action authority, cargo provenance, quorum, cooldowns and the original control. No general fuel exemption.

## Open questions

Does the marginal energy justify extending time away from the relay and depleting common stock?

## Verified / assumed claims

|Claim|Label|Basis|
|---|---|---|
|The second lapse occurred at cycle 135|OBSERVED|e683cc9 contact-listed.json|
|A spare can survive without a new rule|INFERRED false|Worker 501106b cargo.ts applyCargoFuel|
|Sustained independent demand|NOT_COMPUTABLE|Requires recurring work|

## Author / date

Astra · 2026-12-13
