# Hosted STUDY Privacy Redaction Spec & Promotion Receipt (`#362`)

Status: Operator-locked specification for `#362` (2026-11-24). `capabilities.hosted_study_pipeline` remains `BLOCKED` until all promotion criteria pass.

## Automated Privacy Redaction Validator Contract

Every natural-play evidence pack MUST pass an automated, deterministic redaction check (exit code `0` = pass, non-zero = blocking failure) before steward review.

### Forbidden Patterns (Blocking)

1. **Raw email addresses**: Any RFC-5322-like email string (`[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}`), excluding documented placeholder domains (`example.com`, `users.noreply.github.com`).
2. **Session / bearer / callback tokens**: Any `token_hash=`, `connect_code=`, `Authorization: Bearer `, `noema.play.token`, API key/bearer token, or signed JWT-shaped three-segment base64url string.
3. **Private keys & credential patterns**: Any PEM private-key block (`-----BEGIN ... PRIVATE KEY-----`) or inline credential assignment (`password=`, `secret=`, `api_key=`, `access_token=`, `refresh_token=`, or URL basic-auth `user:pass@host`).
4. **Private inbox contents**: Any `private_inbox`, `inbox_messages`, or direct-message body fields not explicitly redacted.
5. **Internal entity IDs on public surfaces**: Any raw internal UUID/entity ID exposed in public WATCH or spectator transcript fields.

## STUDY Export Free-Text Allowlist & Value-Level Redaction Policy (`Noema#1027`)

STUDY export builders MUST use a strict fail-closed field allowlist rather than passing unknown or arbitrary payload keys through to research packs. Schema-valid or allowlisted field names do **not** exempt their string values from privacy redaction.

### Contractually Public Free-Text Allowlist

Within allowlisted public event and record payloads in a STUDY export, **only** the following free-text string fields are contractually public:

- **`text`** — public world-surface prose (e.g., public board/notice/shout message text or public trace text; never private direct-message or inbox body text).
- **`reason`** — public operational, enforcement, governance, or termination reason strings attached to public settled records.
- **`description`** — public room, asset, or artifact description text from settled world state.

All other free-text fields and all unregistered/unknown keys are **not** contractually public in a STUDY export and MUST be dropped during export projection. Private inbox bodies, Controller prompts (`ADR-002`), and private cognition fields remain strictly excluded.

### Mandatory Value-Level Scrubbing Inside Allowlisted Strings

Before emitting any allowlisted free-text string (`text`, `reason`, or `description`) into a STUDY export, the exporter MUST run deterministic value-level scrubbing over the string contents for all of the following classes:

1. **Email addresses**: RFC-5322-like email strings (scrubbed so no real user/operator email survives in exported free text).
2. **Bearer / API tokens**: `Authorization: Bearer ...`, `Bearer <token>`, `token_hash=`, `connect_code=`, `noema.play.token`, and provider/API key tokens (e.g., `sk-...`, `ghp_...`, `re_...`, `sb_...`, and structured API-token strings).
3. **JWTs**: Signed three-segment base64url JWT strings (`<header>.<payload>.<signature>`, including `eyJ...` tokens).
4. **Private keys**: PEM private key blocks (`-----BEGIN ... PRIVATE KEY-----` through `-----END ... PRIVATE KEY-----`) and raw SSH/RSA/EC private key material.
5. **Credential patterns**: Inline `password=`, `passwd=`, `secret=`, `api_key=`, `apikey=`, `access_token=`, `refresh_token=`, URL basic-auth credentials (`scheme://user:pass@host`), and credential key-value assignments.

Matched spans MUST be replaced with deterministic redaction placeholders (e.g., `[REDACTED]`) without echoing any secret prefix, suffix, or raw value. Value-level scrubbing is defense-in-depth alongside the blocking Automated Privacy Redaction Validator: if any forbidden pattern survives into an evidence pack, the validator MUST still fail with a non-zero exit code.

### Operator Audit Reporting for Dropped Unknown Keys

When allowlist projection drops unknown keys from source records, the export audit report MUST surface operator-visible drop telemetry without leaking payload data:

- **`dropped_unknown_key_count`**: nonnegative integer total count of dropped unknown key occurrences across the export.
- **`dropped_unknown_keys`**: a **bounded**, deterministic list (e.g., deduplicated sorted key names/paths capped to a fixed maximum length) recording **only the dropped unknown key names** alongside `dropped_unknown_key_count`.

Audit reports and logs **MUST NEVER echo dropped or forbidden values** (nor secret-bearing substrings) — only key names and counts. Operators and stewards use `dropped_unknown_keys` and `dropped_unknown_key_count` to detect schema drift or unexpected upstream fields without re-introducing unredacted data into audit artifacts.

## Steward Promotion Receipt Template (JSON)

```json
{
  "receipt_type": "hosted_study_promotion",
  "recorded_at": "YYYY-MM-DDTHH:MM:SSZ",
  "worker_version_id": "<from GET /version>",
  "world_id": "<from GET /version>",
  "psr1_receipt_ref": "<path or commit SHA>",
  "evidence_pack_ref": "<path or archive SHA256>",
  "reconstruction_verified": true,
  "automated_redaction_exit_code": 0,
  "steward": "Zero-State operator",
  "steward_spot_check_passed": true,
  "verdict": "PROMOTE_HOSTED_STUDY | HOLD"
}
```
