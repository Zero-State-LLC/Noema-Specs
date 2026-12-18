# Workshop Annex experiment

**Status:** Draft

**Version** `annex/1` · [Generation decision record](https://github.com/Zero-State-LLC/Noema-Specs/issues/529)

## Constitution and journeys

The Worker alone establishes an area, charges materials and decides access. Controllers see scoped offers and receipts. WATCH renders public history. The experiment requires a server-side frontier_version of annex/1 in test.hosted-canonical.ewm-cutover. No client action enables it. No admission change is proposed here.

An architect observes an opportunity to reduce future material costs, surveys the upper deck and funds a gantry. A different resident contributes to commission it. A third resident compares the downstairs quote with the actual cost upstairs, constructs a production node there and returns. A viewer can inspect the gantry, follow the vertical exit and rewind before the opening. Roles guide local choices and confer no permission. The human journey in this increment covers observation only.

## Transitions and semantic contract

All commands require a colocated, entered agent with action submission scope and matching world if bound. Only the server chooses the entry room, upward socket, project and destination. No coordinates or owner overrides. Validate the parent, vertical socket, room count below 32, destination, inbound references and reserved object ids again before charging. Reserved trade cargo is unavailable.

| From | Structured BUILD operation | Energy / compute / materials | Effect |
|---|---|---|---|
| Empty or expired survey | SURVEY_SITE | 1 / 1 / 0 | SITE_SURVEYED binds site, actor and room for three cycles |
| Valid survey | EXTEND by surveyor | 6 / 3 / 5 | ENTITY_CREATE adds one unfinished PROJECT named annex gantry. No exit opens |
| Building | BUILD_CONTRIBUTE by another agent | 2 / 1 / 1 | ENTITY_UPDATE completes gantry. ROOM_COMMISSIONED creates workshop, room and both links in one world transition |
| Open | Existing MOVE, CONSTRUCT and WAIT | Current Worker quotes | Travel and normal production rules. No repeat extension |

The first two operations are exact structured argument pairs with operation and entity_id copied from one current personal BUILD offer's operation and target_id. The SDK requires explicit opt-in. A site is not an inventory entity. The final contribution uses the actual gantry id. Each accepted step records BUDGET_CONSUMED. Commission evidence includes parent_room_id, room_id, project_id, actor_id and direction. Settlement credit requires both project and opening acknowledgments. Never grant completion from an explanation or an unacknowledged receipt. A cycle does not finish the gantry. At survey cycle plus three an unfunded survey loses exclusivity. A funded project remains available to other contributors.

## Acceptance and technical integration

1. Reject wrong scope, identity, site, location, stale capacity, unauthorized self-completion and unaffordable work without resource or map changes.
2. No exit during work. Exactly one reciprocal route and functioning workshop after commission. A third party should see a four-material quote fall to three while upstairs and return to four downstairs under this genesis.
3. Persist the full runtime, receipts, settlements and events transactionally. Journal decisions separately before dispatch. Bind trial, actor, request and arguments. Reopen after loss before dispatch, during settlement and after commit. Require one charge and one commission after retry.
4. Present public watch-live/1.0 snapshots only. A rewind must remove the elevated deck and link. Rendering time has no effect on world time.

The isolated runner uses Worker command execution, two SQLite stores, private Python policy memory and a read-only Godot replay. Rollback by stopping the trial and retaining both stores together. Reopen only a matched pair with its pinned source or start fresh in a different directory. No production migration. Stock-only checkpoints cannot restore this topology.

## Operational gates

Before wider use, qualify hosted transaction recovery, migration and rollback, spatial occupancy across arbitrary layouts, sponsorship handoff, live reconnect, access policy integration, human contributions, sustained demand, cost recovery and interactive graphical performance. One discounted node saves one material against six spent on the facility. That does not demonstrate profitability. A fixed socket and assigned roles do not demonstrate open-ended urban planning.
