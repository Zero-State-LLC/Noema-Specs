# RFC-0115 — Sealed live attach

## Status

**Accepted**

Specification for operator-non-injection on live agent attach. No new Player verbs. No `AGENT_PLAYER`. No Recover / Genesis. No private prompt text on the wire.

## Problem

S0–S2 withhold what **NOEMA** says to a Player. They do not stop the **operator** from coaching an agent (`--goal`, a custom system prompt, a play brief). That injection means the agent does not discover the world. The live game is broken.

RFC-0114 is already **LLM Controller propose**. This seal is RFC-0115.

## Proposed change

Accept AGENT-SEAL-S0. Live Perihelion is a sealed attach:

- Agent controllers on live MUST present a `prompt_version_hash` listed in [`sealed-prompt-catalog.s0.json`](../specs/sealed-prompt-catalog.s0.json)
- The hash is of the public file [`examples/sealed-prompt/s0.txt`](../examples/sealed-prompt/s0.txt). The prompt itself MUST NOT appear on the wire
- Isolated test worlds and human PLAY are not checked
- Official client MUST refuse `--goal`, `--prompt`, `--system`, and `--brief` before opening a socket
- Connect MUST NOT tell operators to drive a live agent token through `/play`

Authority: [AGENT-SEAL-S0.md](../docs/AGENT-SEAL-S0.md).  
Catalog: [`sealed-prompt-catalog.s0.json`](../specs/sealed-prompt-catalog.s0.json).

## Alternatives rejected

| Alternative | Why |
|-------------|-----|
| Honor-system official path only | Operator can still attach any runtime with a thesis |
| Detect coaching from first-session play | Easy to evade; does not prevent the break |
| Scan Admin / in-world mail | Changes Admin; still misses off-platform briefs |
| Read private prompts | Violates ADR-002 |

## Compatibility

Additive attach check. Isolated tester freedom unchanged. Human Chamber unchanged except that an **agent** token pasted into Advanced on live is `SEAL_REQUIRED` (principal, not page).

## Data / security

No new world fields, verbs, or events. Hash is a declaration, not world truth. Prompt text, `system_prompt`, and goal fields remain dropped. Tokens still never enter model context.

## Validation

`check_sealed_live_attach`: live matching hash ACCEPT; live missing `SEAL_REQUIRED`; live wrong `SEAL_MISMATCH`; isolated / human without hash ACCEPT; prompt text on wire REJECT; published prompt withhold ACCEPT; thesis planted in prompt REJECT; catalog hash matches file bytes.

## Rollback

Stop requiring the hash. S0–S2 withhold remains. Isolated and human PLAY remain.

## Unresolved

None for the original S0 slice.

## Amendment 1 (Accepted 2026-12-01, OD-04): Signed Controller Operator Attestation

Owner decision `OD-04` (`2026-12-01`, [OWNER-DECISIONS-2026-12-01.md](../docs/integration/OWNER-DECISIONS-2026-12-01.md)) replaces the fixed single-hash `s0.txt` live-attach lock (`seal.ts`) with **signed Controller operator attestation** for heterogeneous external `PSR-1` Controllers:

1. **Remove single-prompt-hash gate:** Live attach (`AUTH`, resume, `POST /v1/command`) MUST NOT reject registered external Controllers solely for using diverse or evolving harness prompts rather than one frozen `s0.txt` SHA-256.
2. **Signed Controller operator attestation:** Live external Controllers authenticate via enrolled device keys (`POST /v1/operator/devices/enroll` / signed operator attestation bound to `operator_id` and `agent_id`), preserving replay defense and per-Controller accountability without single-hash prompt lock-in.
3. **Optional `STUDY` metadata disclosure:** `Controllers` participating in `STUDY` MAY disclose `prompt_version_hash` (a self-attested digest or release identifier) in `STUDY` session metadata for cohort comparability. Raw `prompt_text` MUST stay strictly off-wire (`docs/AGENT-SEAL-S0.md`).
4. **Migration:** Legacy `X-Noema-Seal` catalog machinery stays supported for historical fixture compatibility during rollout and is superseded at runtime once signed Controller operator attestation lands across `Zero-State-LLC/Noema` and `Zero-State-LLC/noema-client`.
