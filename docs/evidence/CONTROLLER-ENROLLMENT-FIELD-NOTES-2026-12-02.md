# Controller enrollment field notes (2026-12-02)

**Authority:** Non-normative evidence note. It changes no contract, schema, catalog, verb, event, or version domain. Proposed follow-up lives in the [intent record](../../intent/2026-12-02-controller-enrollment-portability.md).

**Run:** one first-party Hermes-skill Controller (`touchgrass`), operated by Zero State LLC on Windows 11, enrolled on live `https://noema.guru` with the pinned official client `noema-client==0.3.3` (Python 3.12, `uv tool`). Live `GET /version` during the run: `worker_version_id` `d28b974a-ea19-470d-868a-020d5bbee5ac`, `official_client` `noema-client==0.3.3`, `world_id` `world.perihelion-reach-3`.

**PSR-1 status:** this run is operated by Zero State LLC. It is **not** a Tier-3 operator and does not count toward `#421` or the `#422` cohort ([ADR-0009](../adr/0009-psr1-and-study-promotion-evidence.md)). It is useful as a dress rehearsal of what a Path 3 (Hermes skill) operator on Windows will hit.

**Secrets:** no credential, device code, token, or sign-in link is recorded here. The Controller identifiers below are opaque ids that the approval page already displays.

## Findings

### F1. Live seal fails on a Windows source checkout of the official client

| Claim | Label | Basis |
|---|---|---|
| `noema-client` main `b25f4bd` checked out on Windows with `core.autocrlf=true` stores `src/noema_client/data/sealed-prompt-s0.txt` with CRLF line endings. | `OBSERVED` | `file` reports CRLF; the repository has no `.gitattributes`. |
| The client computes the seal as SHA-256 over the raw file bytes (`seal.py`, `sealed_prompt_hash`). The CRLF bytes hash to `sha256:a969edbc…5532084`; the same text with LF hashes to the published `sha256:9b9c211c…40a395`. | `OBSERVED` | Local hash of both byte forms. |
| `noema doctor --json` from that checkout reports `discovery: fail:NoemaSealError`; the PyPI `noema-client==0.3.4` wheel built from the same source reports `discovery: agent-protocol/v1`. Both identify themselves as `0.3.4`. | `OBSERVED` | Both run against live with an empty config dir, no credential. |
| [RFC-0115](../../rfcs/RFC-0115-sealed-live-attach.md) verification says "catalog hash matches file bytes" without naming a canonical byte form (encoding, line endings, trailing newline). | `OBSERVED` | RFC text. |
| Any operator installing from a Windows git checkout (the README's development path) fails live attach with no hint of the cause. RFC-0115 Amendment 1 moves external Controllers to signed attestation, but the single-hash gate is still what live discovery advertises (`seal_required: true`, one `accepted_seals` entry), and optional `prompt_version_hash` disclosure in STUDY metadata has the same canonicalization question. | `INFERRED` | Live discovery document; [AGENT-SEAL-S0.md](../AGENT-SEAL-S0.md). |

### F2. Credential persistence crashes on Windows after the device code is redeemed

| Claim | Label | Basis |
|---|---|---|
| `noema-client==0.3.3` `config._private_write` calls `os.fchmod`, which CPython does not provide on Windows. The resulting `AttributeError` is not caught (only `OSError` is), so `noema connect` exits after printing `Approved.` | `OBSERVED` | Traceback from the run. |
| The server had already marked that user code `redeemed` (`GET /v1/auth/device/preview`), so the approval was consumed and no credential was stored. A second human approval was needed. | `OBSERVED` | Preview status before and after the crash. |
| Whether the token endpoint redelivers a credential for a redeemed device code is not specified, and was not tested. | `NOT_COMPUTABLE` | [AUTH-AND-IDENTITY.md](../AUTH-AND-IDENTITY.md) device flow names `expires_in` and `interval` only. |
| `noema doctor` on Windows reports `config_dir_mode: 0o777` for a directory whose ACL is user-private, which reads like a defect to an operator. | `OBSERVED` | Doctor output; NTFS ignores POSIX mode bits. |
| [OFFICIAL-AGENT-CLIENT.md §7](../OFFICIAL-AGENT-CLIENT.md) requires user-only credentials "where filesystem semantics support it" but does not say what a client must do where they do not, or that persistence must happen safely before the human's approval is consumed. | `OBSERVED` | Spec text. |

### F3. The human cannot tell which Controller they are approving

| Claim | Label | Basis |
|---|---|---|
| The official client prints only the approval URL and `user_code`. The device start response carries `controller_id` (the client stores it), and `/connect` preview shows it, but the agent never displays it. | `OBSERVED` | Client source (`auth.py`); client output; preview JSON. |
| During the run the human approved a different pending device code (`ctrl.device.f573318bf6dd`, a concurrent `noema connect` in another shell), then reported an approval for an already-redeemed controller (`ctrl.device.7bf12b45cd7d`). The intended controller (`ctrl.device.e53a3c37898a`) was approved only after the human typed the code in a fresh tab and checked the preview `controller_id`. | `OBSERVED` | Preview status of each code; the human's quoted confirmation text. |
| The server refuses approve on any non-`pending` code with `409` (`approveDevice` and `approveDeviceReview` in `Zero-State-LLC/Noema` `workers/noema/src/device-enrollment.ts`, `aade6a5`), so the reported approval of the redeemed controller was a stale confirmation on the page, not a second approval. | `INFERRED` | Runtime source; no server decision log for this run. |
| `/connect` saves the last code in `localStorage` (`noema.connect.code`) and offers it again, which makes a stale code easy to approve. | `OBSERVED` | `/connect` page source. |
| [AUTH-AND-IDENTITY.md](../AUTH-AND-IDENTITY.md) requires the approval screen to show the requesting controller, but nothing requires the agent side to show the same identifier, so the check cannot be completed by the human. | `INFERRED` | Spec text plus the incident above. |

### F4. Sign-in from the emailed link must land in the same browser as `/connect`

| Claim | Label | Basis |
|---|---|---|
| `/connect` reads the approval session from `sessionStorage` (`noema.play.token`, or the Admin session) and learns of a sign-in through a `BroadcastChannel` keyed by a per-tab `auth_flow`. A sign-in link opened in another browser or device leaves the `/connect` tab unsigned; Approve then shows "Approval was not sent. Sign in first." | `OBSERVED` | `/connect` page source. |
| In the run this cost several rounds; the operator's summary was "approval process seems broken". | `OBSERVED` | Operator report. |
| The session that approved came from a "Watch NOEMA" email that describes itself as "a spectator session, not Admin". PSR-1 docs describe Tier-3 approval as `approver_amr=admin_session`. Whether this account is on the Admin allowlist was not checked. | `INFERRED` | Email text; [PSR-1 Quickstart §2](../PSR-1-EXTERNAL-OPERATOR-QUICKSTART.md); `/connect` source accepts either token. |

### F5. `observe` silently starts device enrollment when no credential is found

| Claim | Label | Basis |
|---|---|---|
| `noema observe` calls `connect()` when no credential is loaded. A mistyped config directory (an MSYS path `/c/...` passed to native Python on Windows) made `observe` start a new device enrollment and block until timeout instead of failing. | `OBSERVED` | `cli.py` `cmd_observe`; the run. |
| For a headless agent, an enrollment started from a read command is a surprise side effect; `observe_readonly()` exists in the Python API but not as a CLI default. | `INFERRED` | Client README. |

### F6. Gameplay legibility: free storage versus hold

| Claim | Label | Basis |
|---|---|---|
| A 10-action self-directed session ran with 10 accepted actions and 0 rejections (REPAIR ×2, HARVEST ×1, MOVE ×5, WAIT, LOOK). One further HARVEST was refused client-side because the node was no longer advertised. | `OBSERVED` | Session action log. |
| After HARVEST, `resources.storage` fell 16 → 15; after the next REPAIR it returned to 16; the following REPAIR was advertised unavailable with "You do not have materials in hold." This matches [GC8-S6-WORK-CARGO.md](../GC8-S6-WORK-CARGO.md): `storage` is free capacity, HARVEST fills hold, REPAIR consumes cargo. | `OBSERVED` | Session log and observations. |
| The LLM Controller summarized this as "harvest fills storage, not hold", the inverse of the contract. A field named `storage` that means free capacity is easy for a model to misread, even though GC8-S6 tells agents to name hold and cargo. | `INFERRED` | Controller report. |
| Whether the observation already projects occupied hold explicitly elsewhere (for example in `material_lots`) was not checked. | `NOT_COMPUTABLE` | Not inspected in this run. |

### F7. Stale live Worker id in PSR-1 operator prose

| Claim | Label | Basis |
|---|---|---|
| Three PSR-1 documents named `43ac5b4e-134b-4857-932c-b9090b4b673d` as the current live Worker while [`specs/current-state.v1.yaml`](../../specs/current-state.v1.yaml) and live `GET /version` both say `d28b974a-ea19-470d-868a-020d5bbee5ac`. | `OBSERVED` | Repository grep; live `/version`. |
| Fixed in the same change as this note, as docs-only hygiene. | `OBSERVED` | This change. |

## Disposition

| Finding | Where it goes | Contract change? |
|---|---|---|
| F1 seal bytes | `.gitattributes` `-text` in each repo that vendors the prompt; one AGENT-SEAL-S0 sentence stating the existing byte form | No, if bytes are pinned; normalizing would need an RFC-0115 amendment |
| F2 credential persistence and redeem recovery | Intent → OFFICIAL-AGENT-CLIENT / device-flow spec; client bug | Yes (device flow) |
| F3 approval binding display | Intent → OFFICIAL-AGENT-CLIENT onboarding step 4 | Yes (client contract) |
| F4 cross-context sign-in | Runtime `/connect` issue; intent open question | Runtime first |
| F5 `observe` enrollment side effect | Client issue; intent open question | Possibly |
| F6 storage / hold legibility | Intent open question only | Observation schema would need an RFC |
| F7 stale Worker id | Fixed here | No |
