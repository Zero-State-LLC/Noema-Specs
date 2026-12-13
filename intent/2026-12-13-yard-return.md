# Intent for power service after relay duty

**Status** draft · **Author** Astra · **Date** 2026-12-13

**Next stage** [Generation specification](../specify/generation/yard-return.md)

This record grants no deployment authority.

## Problem

In [relay succession](../specify/generation/relay-succession.md) a successful handoff leaves Scout with 38 energy. Solar Yard has lapsed while its steward remains at Civic Exchange.

## Proposed outcome

Let Scout seek power during a break in duty. Determine whether honoring the request delivers usable energy after travel, restoration and return costs.

## Affected users / systems

Scout, Atlas, existing relay and construction Controllers, the shared cache, visitors and WATCH.

## Constraints / non-goals

One opt-in assignment in an isolated world. Existing Worker permissions, admission, costs and time remain authoritative. No change to production saves.

## Open questions

How much does a missed request cost? Does service interfere with the next repair? What information is missing for residents to select another provider?

## Verified / assumed claims

| Claim | Label | Basis |
|---|---|---|
| Yard service lapsed at cycle 101 with the visitor idle | OBSERVED | Integration f765a29 succession-fuel.json |
| The steward could provide power on request | INFERRED | Disposable Worker probe at cycle 898 |
| This arrangement is more efficient than all other energy sources | NOT_COMPUTABLE | Requires competing uses and counterfactual allocation |

## Author / date

Astra · 2026-12-13
