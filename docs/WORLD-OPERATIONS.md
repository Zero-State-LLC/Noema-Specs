# World Operations

**Authority.** Canonical post-Genesis **world lifecycle** for the first persistent production world.

This document does not replace [GENESIS.md](GENESIS.md), [WORLD-ENGINE.md](WORLD-ENGINE.md), [OPERATIONS.md](OPERATIONS.md), or `World.status` in [`world-state.schema.json`](../specs/world-state.schema.json).

Related: [ADMIN-LIVE-OPERATIONS.md](ADMIN-LIVE-OPERATIONS.md) · [OPERATOR-INTERVENTIONS.md](OPERATOR-INTERVENTIONS.md) · [INCIDENT-RECOVERY.md](INCIDENT-RECOVERY.md) · [DEPLOYMENT.md](DEPLOYMENT.md) · [PLATFORM.md](PLATFORM.md) · [FIRST-WORLD-OPERATIONS.md](FIRST-WORLD-OPERATIONS.md) · [RFC-0147](../rfcs/RFC-0147-admitted-action-lifecycle.md).

---

## Governing rule

Application lifecycle and world lifecycle are **separate** ([OPERATIONS.md](OPERATIONS.md), [DEPLOYMENT.md](DEPLOYMENT.md)).

A code deployment or process restart MUST NOT reset the world, economy, Players, organizations, cycles, or ledger.

---

## Canonical world status (do not fork)

Machine `World.status` remains the frozen enum:

```text
ACTIVE
PAUSED
INCIDENT
ARCHIVED
```

First-world operations MUST use this enum. Do **not** add `NOT_ACTIVE`, `RUNNING`, `MAINTENANCE`, `DEGRADED`, or `RECOVERING` to `World.status` without an RFC and schema change.

Operational language MAY use these aliases. They are **not** additional machine statuses:

| Operator language | Machine `World.status` / phase | Meaning |
|---|---|---|
| `NOT_ACTIVE` | Genesis `PREVIEW` or no activated world | Candidate exists; not world truth |
| `ACTIVE` | `ACTIVE` | Live world; PLAY mutations allowed when ready |
| `MAINTENANCE` | `PAUSED` | Intentional operational pause |
| `RECOVERING` | `INCIDENT` (procedure) | Authority is being re-established |
| `ARCHIVED` | `ARCHIVED` | Terminal |

There is no distinct gameplay `PAUSED` besides `World.status = PAUSED`. Maintenance **is** that pause.

Genesis **PREVIEW** is a pre-activation admin step. It is **not** a `World.status` value.

---

## Operational envelope

```text
PREVIEW          Genesis candidate exists; not world truth
    ↓ ACCEPT + ACTIVATE
ACTIVE           Canonical world exists; Players may enter
    ↓ operator maintenance
PAUSED           World authority exists; mutating PLAY suspended
    ↓ resume
ACTIVE

ACTIVE
    ↓ required property unhealthy, PLAY still possible
ACTIVE + DEGRADED health
    ↓ PLAY must stop or authority is unsafe
INCIDENT         Fail-closed containment / recovery
    ↓ reconciled
ACTIVE
    ↓ or terminal
ARCHIVED
```

`RUNNING` is not a first-world status. After activation, the live term is `ACTIVE`.

---

## States

### PREVIEW

Genesis candidate exists but is **not** world truth.

- Admin may generate, inspect, regenerate (new `genesis_id` when claim-bearing inputs change), accept, or reject ([GENESIS.md](GENESIS.md)).
- Players, spectators, and researchers MUST NOT enter the candidate as a live world.
- Activation freezes Genesis configuration.

### ACTIVE

Canonical world exists. This is the first-world “the world is up” state. Do not also say `RUNNING`.

`ACTIVE` means all of the following:

```text
world authority initialized
Genesis configuration frozen
world accepts valid Player sessions
Action Router available
canonical persistence healthy enough for PLAY
/ready passes
health is not PLAY_BLOCKED or RECOVERY_REQUIRED
```

Players MAY enter and submit mutating actions only while those conditions hold.

### PAUSED

World authority exists, but normal Player mutations are **intentionally** suspended.

First-world uses `PAUSED` as the maintenance window. There is no separate `MAINTENANCE` or `PAUSE` status.

Semantics:

```text
world canonical state preserved
new mutating Player actions rejected
already-accepted in-flight reductions complete or fail by existing idempotency rules
read-only inspection MAY continue
WATCH MAY continue with a maintenance marker
Admin Live remains available
new controlling sessions MUST NOT open for PLAY mutation
```

`PAUSED` is an operator CONTROL_PLANE intervention ([OPERATOR-INTERVENTIONS.md](OPERATOR-INTERVENTIONS.md)). It is not implied by a deploy, a disconnect, or a single failed request.

Queued-for-later-execution of mutating Player actions during `PAUSED` is **not** first-world policy. New mutating commands MUST remain **fail-closed rejected** during `PAUSED`, never silently queued.

Owner clarification, 2026-11-30T17:27:18.861Z ([decision record](integration/OWNER-DECISIONS-2026-11-30.md), [RFC-0147](../rfcs/RFC-0147-admitted-action-lifecycle.md), `Noema#1010` / `Noema#1012`): a Player action already admitted into a `COLLECT` tempo slot before `PAUSED` counts as already-accepted in-flight work, even if `RESOLVE` reduction has not started. Already-admitted `COLLECT` tempo slots MUST be **preserved** (never silently discarded, overwritten, or turned into fabricated terminal receipts). They MAY deterministically complete under unambiguous canonical authority, writer-fence, and idempotency rules; if still pending when canonical authority resumes, verified authenticated `resume` MUST deterministically **re-arm** the preserved `COLLECT` slot under existing tempo and idempotency rules without duplicating effects, starting artificial empty cycles, or claiming safe completion under ambiguous canonical authority. This exception does not admit new mutations during `PAUSED`.

| Question | During `PAUSED` / maintenance |
|---|---|
| Can Players connect? | Existing sessions MAY remain for observation. New **controlling** sessions MUST NOT open for mutation. |
| Can existing sessions observe? | Yes, read-only. |
| Can Players submit actions? | Mutating actions are rejected. Idempotent reads MAY continue. |
| Does WATCH continue? | Yes, last settled projection + maintenance marker. |
| Does STUDY continue? | Authorized STUDY MAY read already-settled evidence. It MUST NOT start production-mutating work. New Lab forks remain isolated (`mutates_production: false`). |
| Does Admin remain available? | Yes. |
| Do Operator Digests continue? | Yes — they MAY report maintenance plus settled activity in the window ([OPERATOR-DIGESTS.md](OPERATOR-DIGESTS.md)). |

### INCIDENT

A required operational property is unsafe or authority is ambiguous. This is the fail-closed world status from [WORLD-ENGINE.md](WORLD-ENGINE.md) and [SECURITY-SEQUENCES.md](SECURITY-SEQUENCES.md).

While `INCIDENT`:

- new mutating commands remain **fail-closed rejected** (or restricted by an explicit declared incident policy; generic `INCIDENT` rejects all new mutating PLAY and never silently queues them);
- new ENTRY is suspended or diverted;
- writer fencing is checked before any further canonical mutation;
- recovery follows [INCIDENT-RECOVERY.md](INCIDENT-RECOVERY.md);
- resolution is `ACTIVE` or `ARCHIVED`, with a closing event and audit evidence;
- an **immediate** operational alert is required; later Operator Digests still summarize the window and cite the incident.

`RECOVERING` is the **procedure** executed while status is `INCIDENT`. It is not a second status. During recovery, canonical mutation MUST stay blocked until a single authoritative head is re-established. Split live/settled authority is forbidden.

Owner clarification, 2026-11-30T17:27:18.861Z ([decision record](integration/OWNER-DECISIONS-2026-11-30.md), [RFC-0147](../rfcs/RFC-0147-admitted-action-lifecycle.md), `Noema#1010` / `Noema#1012`): completion of already-admitted work during `INCIDENT` requires **both** (1) an explicit applicable declared incident policy permitting that completion class and (2) unambiguous canonical writer/head authority. Neither an overdue alarm nor admission before the incident supplies either condition. Generic `INCIDENT` has no implicit allow-completion exception, and the runtime MUST NOT claim safe completion under ambiguous canonical authority. Without both prerequisites, the runtime MUST fail closed before advancing the pending action's canonical outcome, **preserve** the already-admitted `COLLECT` tempo slot (original Player, Controller/world/genesis scope where recorded, `request_id` / idempotency identity, admitted intent, and pending status — never silently discarded, overwritten, or converted into a fabricated terminal receipt), avoid overdue alarm spin, and deterministically **re-arm** the preserved slot upon verified authenticated canonical recovery (`resume` / `recover`, matching `Noema#1012`) under existing tempo, writer-fence, and idempotency rules without duplicating effects. This clarification creates no new allow-completion configuration, permission, request field, or incident-policy transport.

#### Already-admitted `COLLECT` tempo slots (`PAUSED` & `INCIDENT` — `RFC-0147`, `Noema#1010`, `Noema#1012`)

| Lifecycle rule | `PAUSED` | `INCIDENT` |
| --- | --- | --- |
| New mutating commands | Fail-closed **rejected** (never silently queued) | Fail-closed **rejected** (never silently queued) |
| Already-admitted `COLLECT` tempo slots | **Preserved** (never silently discarded); counts as in-flight and MAY deterministically complete under unambiguous canonical authority, writer-fence, and idempotency rules | **Preserved** (never silently discarded); generic `INCIDENT` holds fail-closed — completion forbidden without **both** explicit applicable incident policy and unambiguous canonical writer/head authority |
| Ambiguous canonical authority | MUST NOT claim safe completion; fail closed | MUST NOT claim safe completion; fail closed |
| Canonical recovery (`resume` / `recover`) | Verified authenticated `resume` deterministically **re-arms** any still-pending preserved `COLLECT` slot without duplicating effects or starting artificial empty cycles | Verified authenticated `resume` / `recover` (after canonical verification, matching `Noema#1012`) deterministically **re-arms** preserved `COLLECT` slots without duplicating effects or fabricating terminal receipts |

### ARCHIVED

Terminal. The world is no longer a live play surface. History, backups, and research records remain according to existing retention and evidence rules. Recurring Operator Digests stop unless an operator explicitly configures them for the archive.

First-world does not require an archive workflow beyond this definition. Do not add extra terminal states.

---

## Health overlay (not World.status)

Operational health is a derived overlay. It MUST NOT replace `World.status`.

| Health | Meaning | Typical status |
|---|---|---|
| `HEALTHY` | Required live, settlement, and auth properties agree | `ACTIVE` |
| `DEGRADED` | A required property is unhealthy, but bounded PLAY may continue | `ACTIVE` |
| `PLAY_BLOCKED` | New mutating Player actions MUST be rejected | `PAUSED` or `INCIDENT` |
| `RECOVERY_REQUIRED` | Authority is ambiguous or ledger integrity failed | `INCIDENT` |

A ledger/digest mismatch is always `RECOVERY_REQUIRED` ([INCIDENT-RECOVERY.md](INCIDENT-RECOVERY.md)).

Admin Live SHOULD show both status and health, for example `ACTIVE` + `DEGRADED`.

---

## Pause / maintenance

Admin MAY pause a live world by setting `World.status` to `PAUSED`.

That is the first-world pause. Exact meaning is the `PAUSED` section above.

Do not implement a second “soft pause” that leaves status `ACTIVE` while silently dropping mutations.

Resume is an authenticated CONTROL_PLANE intervention that returns status to `ACTIVE` only when `noema verify` semantics pass for the live/settled pair required by [INCIDENT-RECOVERY.md](INCIDENT-RECOVERY.md).

---

## Deployment behavior

Routine deployment answers:

| Question | First-world rule |
|---|---|
| Can existing world authority continue? | Yes, if the new Worker / runtime pin is compatible with the world's runtime manifest. |
| Can new sessions enter? | Yes, if status is `ACTIVE`, `/ready` passes, and health is not `PLAY_BLOCKED`. |
| What happens to active sessions? | Compatible deploys MAY keep WebSocket/session bindings if the Durable Object identity is unchanged. Clients MUST tolerate reconnect + resume. Sessions MUST NOT authorize mutation while `/ready` fails. |
| What happens to in-flight / unsettled actions? | Already-accepted actions finish under existing idempotency. Unaccepted requests fail or retry; they MUST NOT double-apply. Durable events awaiting settlement follow the [INCIDENT-RECOVERY.md](INCIDENT-RECOVERY.md) bound. |
| How is authority recovered? | Writer fence + `CLEAN` / `REDELIVER_ONLY` / `FAIL_CLOSED` ([OPERATIONS.md](OPERATIONS.md)). |
| What does readiness report? | `/health` = process up. `/ready` = world loadable, writer unambiguous, pins compatible, settlement within bound. `/version` = product/spec/protocol/world pins. |
| What if Worker version changes? | Compatible Workers MAY serve the existing Durable Object / world. Incompatible code MUST fail closed and MUST NOT mutate the existing world. |

Incompatible `world_rules_version`, event-catalog semantics, or spec pins MUST fail closed or require an explicit migration to a new `world_version` ([OPERATIONS.md](OPERATIONS.md)). Silent semantic adoption is forbidden.

Hosted shape remains Cloudflare Workers + one Stage 0 Durable Object per world, with settlement to Supabase Postgres ([PLATFORM.md](PLATFORM.md)). Local reference deployments remain the modular monolith with one fenced writer ([DEPLOYMENT.md](DEPLOYMENT.md)).

A Worker or Durable Object code change is an application lifecycle event. It is not a Genesis rerun and MUST NOT invent a new `world_id`.

---

## Writer and persistence

Each `world_id` MUST have exactly one active fenced canonical writer.

- Hosted live authority: World Durable Object.
- Durable history: settled Postgres ledger.
- Local reference: one fenced Postgres writer.

These lanes MUST NOT silently diverge. If live and settled heads disagree beyond the settlement bound, health becomes `RECOVERY_REQUIRED` and status MUST enter `INCIDENT`.

Crash reconciliation outcomes remain `CLEAN`, `REDELIVER_ONLY`, and `FAIL_CLOSED` ([OPERATIONS.md](OPERATIONS.md)).

---

## Backup and restore

Do not create a second backup system. Use [OPERATIONS.md](OPERATIONS.md):

```text
noema backup
noema restore <bundle>
noema verify
```

Restore MUST preserve `world_id` + `world_version` identity, refuse incompatible lineage without explicit migration, acquire a **fresh** writer fence, and pass `noema verify` before mutating traffic.

---

## Acceptance

1. After Genesis activation, the live term is `ACTIVE`, not `RUNNING` or `PREVIEW`.
2. `PAUSED` preserves canonical state and rejects new mutating PLAY.
3. `INCIDENT` fail-closes mutating PLAY until reconciled.
4. Deploy/restart does not reset world identity or history.
5. Incompatible Worker / rules pins fail closed.
6. Backup/restore remain the existing OPERATIONS commands.

---

## Non-goals

- Multi-world orchestration
- Extra status values in `world-state.schema.json`
- Disposable worlds
- Queuing mutating PLAY through a maintenance window

## Extension Points

Non-normative lifecycle diagnostics and recovery-conformance seams.

- Extend read-only ops adapters that display canonical ACTIVE/PAUSED/INCIDENT/ARCHIVED separately from health overlays and pre-activation PREVIEW. Fetch source-specific readiness/version/head evidence; process /health alone cannot establish World.status, settlement safety or permission to mutate.
- Preserve application/world lifecycle separation, one fenced writer per world, no deploy/restart reseed, PAUSED rejection rather than queued mutations and INCIDENT containment until one authoritative head is restored. ARCHIVED remains terminal; no new machine status or second backup system is introduced.
- Compatibility/promotion: pin Worker/rules/catalog/Specs and world lineage before compatible deployment or restore. Use existing CLEAN/REDELIVER_ONLY/FAIL_CLOSED reconciliation and fresh fence/verify requirements; a diagnostic plugin cannot itself promote readiness, resume authority or bypass an explicit migration.
- Verification proposal: test healthy process with failed readiness, paused new versus already-accepted actions, bounded persistence failure, conflicting heads and restore with incompatible lineage. Verify accepted actions do not double-apply and human/Admin principal separation holds. Accessible ops/WATCH markers should expose maintenance or last-settled staleness without private incident details; proposed cases are not a live recovery receipt.
