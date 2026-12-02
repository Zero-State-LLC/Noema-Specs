# STUDY Privacy Redaction Allowlist & Negative Fixtures (`study-redaction-allowlist/1`)

Synthetic conformance fixtures for [`docs/STUDY-PRIVACY-REDACTION-SPEC.md`](../../docs/STUDY-PRIVACY-REDACTION-SPEC.md) (`Noema#1027`, `Noema-Specs#490` F2).

## What these fixtures prove

1. **Payload-type + field-name enforcement (not field-name-only):**
   - Private/disallowed payload types (`MESSAGE`, `private_inbox_item`, `controller_private_cognition`) carrying public-looking field names (`text`, `reason`, `description`) MUST have those fields dropped.
   - Public event payload types (`TRADE_CANCELLED`) drop free-text fields not registered for that specific payload type (`text`, `description`) while keeping their registered field (`reason`).
2. **Unknown-key dropping and zero-value-echo audit reporting:**
   - Unlisted keys are dropped from exported payloads and reported strictly by sorted bounded key name (`dropped_unknown_keys`) and count (`dropped_unknown_key_count`). Dropped values MUST NEVER appear in exported payloads or audit metadata.
3. **Mandatory value-level scrubbing inside allowlisted strings:**
   - Even inside an allowlisted `(payload_type, field_name)` string, deterministic value-level scrubbing redacts emails, bearer/API tokens, JWTs, private key blocks, credential patterns, host filesystem paths, and internal entity/UUID markers.

All values in `cases.json` are synthetic test placeholders (RFC 2606 `.invalid` domains, unsigned `alg: none` JWT shapes, synthetic tokens/paths). No real credentials or prompts appear anywhere in this corpus.
