> Archived source review from the local integration evidence tree. This copy preserves the report text for auditability; the original test code and raw SQLite stores are not included. Source SHA-256: `20db3b0af8ab2130bd463b601bba3da2288c785c7ab47fd5ee996ec89e1c86d5`.

# L · Scenario E cooperative service

**One cooperative formed and supplied one material that enabled a workshop annex to open.** This was a bounded experiment on a fixed five-resident roster. The controls showed that the current policies depend on an observable role opportunity and a receiver request.

## Independent checks

I ran `node cooperative.test.mjs` in `integration` and observed four passing cases. The host controls were subsequently narrowed to remove only the relevant offer. I retested the final host independently with seed `garnet-125`, genesis `genesis.721bdc74a6f5d3cc`. In each fresh private lab, I polled `prepare()`, applied each message with `submit()`, then used `ack()` through round 17. I closed and reopened both databases before acknowledging the treasury harvest and delivery. Each duplicate submission returned the original receipt and the entire parsed world head remained unchanged.

All three arms used `coop/1`, `annex/1` and five resident identities. Source inspection confirmed that the host removed only the receiver's message offer to the steward or the founder's resource-office creation offer. Lumen's policy stayed active in both controls.

| Profile | End cycle / sequence | Works | Service result |
|---|---|---|---|
| cooperative | 5 / 57 | Occupied by Cinder | One delivery, 11 rooms, annex open |
| no-request | 10 / 52 | Occupied by Cinder | No delivery, 10 rooms, gantry incomplete |
| no-office | 12 / 53 | Absent | No delivery, 10 rooms, gantry incomplete |

Every non-WAIT receipt was settled. Both SQLite stores in each arm passed integrity checks. Checkpoints matched, outboxes were empty and the three world heads showed no unsettled records. Rounds were matched, elapsed cycles differed.

## Charges and custody

MesaSmith founded the Annex Cooperative. Cinder responded before membership and assignment to Works. Lumen requested one unit after assignment. Cinder harvested into the treasury and supplied Lumen. Lumen commissioned the annex and Nova completed a production node there and returned.

| Actor | Paid charges from non-WAIT events, including messages |
|---|---|
| MesaSmith | 8 compute, 7 influence |
| Cinder | 3 compute, 2 energy |
| Lumen | 2 compute, 2 energy, 1 material |

The treasury moved from zero units to one and back to zero. The SOUND SALVAGE_COMPOSITE lot retained its Civic Exchange source through delivery. It went to Lumen without occupying Cinder's pack. Lumen spent it at commissioning. Atlas separately spent five materials on the structure and Nova spent three on the production node.

## Scope of authority

On isolated copies of the funded head, the Worker refused a nonholder, a nonexistent office and a two-unit overdraft. The respective responses were FORBIDDEN, NOT_FOUND and BUDGET_EXCEEDED. The treasury and payer's budgets remained unchanged, with no settlement callbacks. In a separate comparison the authorized steward could direct a unit to Atlas under the Worker's general office grant. The local admission rule rejected that substitution. The named recipient and specific message exchange are policy constraints. They are not a binding treasury earmark or a general runtime consent rule.

The service was requested and delivered once. Repeated demand, alternative membership, succession, revocation under load, institution survival over time, comparative economic benefit, hosting and migration remain unqualified. No production traffic or build changes were involved.

Worker candidate `4932ae4`, Orin `f153e86`. Final host SHA-256 `7634cb54b9d81ef9d4b9ba94245f0d79caede923720bbace1b4e4b1757ecb62a`. Tested action bundle SHA-256 `22695caf7630c751ce59e8d9ea77d12948ec15e1c56f9ba77e71e8589d81a0e8`.
