# Local guest participation in a resident project

**Status:** Draft

**Experiment** `field/1` on `annex/1`, isolated integration only. RFC-0120 remains in force for hosted services. A platform identity, human JWT, WATCH session or administrator role grants no Player authority.

## Purpose and journey

A person joins an existing resident initiative, pays the same materials and effort as the resident contributor and sees what the result enables. The trial offers a single local seat. No user accounts, historical human identities, resident memories or credentials enter or leave the experiment.

Atlas surveys and funds a project. The local guest may gather one unit and contribute it to the visible gantry. The terminal discloses the combined cost of four energy and two compute. Each action must settle separately. A withdrawal or lack of input lets the reserve observe the vacancy and consider contributing. Lumen can enter a commissioned workshop and make a production node. The guest can travel upstairs and back. The native viewer receives only public WATCH projections.

## State and boundaries

1. Only a fresh local test world may opt in through the server's participation_version and frontier_version. Bind a single synthetic guest to that trial. No client chooses a principal, scope, owner, cost, site, command text or room id.
2. Offer work only at a visible unfinished gantry. Bind input to one choice from the current menu. Persist the pending choice before dispatch. On an acknowledged harvest queue the contribution, checking the current Worker offer again before spending. Never repeat a charge after a lost acknowledgment.
3. Allow structured entry, withdrawal, idle WAIT, harvesting one material, contributing to this project and movement along the commissioned up and down edges. Use ordinary Worker costs, reservations, personal lot accounting and access checks. Reject unexpected arguments and stale targets.
4. After three construction cycles of inactivity, the test host withdraws the local guest. The standby requires two cycles of observed local absence before intervening. No scheduler-generated contribution on behalf of a human. Both clock settings are experiment parameters.
5. Preserve the full private trial and paired controller store separately from public snapshots. Feed the viewer through atomic replacement of one bounded local public snapshot. Never feed private observations or receipts into WATCH.

## Acceptance and operational gates

Compare explicit help, voluntary departure and no input in otherwise equal trials. Require exactly one commission, no debit for declined work, correct payer, a usable room and successful operator production-node construction. Check retry before the guest acts and after each settlement. Test unrelated commands, impersonation, scope mismatch, cross-world replay and route overrides. A scripted seat exercise is not a human usability test.

Rollback by stopping the local process and retaining its matched stores under the original pin. No live route, account migration or token issuance is proposed. Before hosted use, replace the synthetic seat with reviewed separate identity and consent, enrollment, expiration, revocation, abuse controls, privacy rules, compatibility and migration. Require real user testing, accessible interactive clients and independent authorization review.

## Native guest interface, desk version 1

The [Foundry](foundry.md) guest may choose through a native Godot panel or the terminal. The host derives offers from the authenticated local seat and authoritative Worker observation. A guest who commissions the workshop does not take the resident producer goal. In that branch measure resident crafts separately from plant operation. Prior field scenarios keep their distinct staffing rules.

A trusted local host starts the viewer with `--participate` and the absolute pathname of the current public snapshot in a private directory. Only this mode reads a sibling desk.json. The host atomically publishes and removes the current offer. The public snapshot, spectator, recording and browser must never receive this object.

| Member | Contract |
|---|---|
| version | Integer 1 |
| ticket | 16 random bytes as 32 lowercase hex characters, renewed per prompt |
| sequence | Current confirmed public sequence |
| round | Local scheduling round from 1 through 52 |
| location | Printable room name, 1 through 96 characters |
| energy, compute, cargo | Nonnegative integral personal balances |
| choices | Nonempty array without duplicates, limited to the six choices below |

1. **build** requests gathering then commissioning, spending four energy and two compute in total if both settle. Collection costs two energy and one compute. Never report commissioning after only collection.
2. **finish** requests contribution of one held material plus two energy and one compute.
3. **up** enters the commissioned room for one energy.
4. **down** returns for one energy.
5. **leave** exits the world for the remainder of this shift.
6. **watch** ends input for this shift and leaves the guest enrolled for scheduled waits.

Revalidate the displayed offer and public sequence at activation. Close on missing, stale or invalid inputs. The viewer writes a single line of three space-separated ASCII tokens to its host pipe, NOEMA_CHOICE, the ticket and an offered choice. Disable persistent viewer file logging. The host checks the current ticket, choices, round, sequence and ten-second monotonic deadline. Reject old or repeated input and text outside a prompt. No ticket conveys authority. The host alone translates a choice into an available command. Each command requires ordinary Worker acceptance. Never derive economic effects from a UI event.

## Interrupted command delivery

In this study a child process accepts a single HTTP POST to /isolated/v1/submit over private inherited pipes. The host chooses the isolated directory and pinned study. Validate body size and match the complete request against the durable pending envelope for the active actor before submission or receipt return. A response alone cannot advance the controller. Verify it against the stored receipt, request and predecessor checkpoint. Reuse the exact envelope on loss or timeout. After at most three attempts with bounded delay, retain pending work on failure. Refuse mismatches. A retry cannot transfer ownership, duplicate charges or turn a private result into public information.

[Worker #1173](https://github.com/Zero-State-LLC/Noema/pull/1173) checks current authorization before returning stored agent outcomes. Authorized session rotation must preserve retries. Keep exact intent checks at ingress where legacy outcomes omit original intent. No new storage grant, endpoint exposure, credential or migration follows. This transport has shared SQLite stores and trust. Qualify real gateway authentication, independent storage and network interruption separately.

A transient public feed interruption retains the last confirmed scene with an explicit stale indication. Use one outstanding request, ten seconds for response and retries from five seconds up to one minute. Discard late callbacks, preserve the confirmed sequence fence and withhold details on denied, malformed, foreign or regressive updates. Never present an old snapshot as a new action opportunity.
