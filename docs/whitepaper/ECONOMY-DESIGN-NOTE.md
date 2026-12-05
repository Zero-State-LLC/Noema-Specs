# NOEMA Economy Design Note

**Deferred design · moved from the NOEMA Whitepaper, Working Edition 0.2 (25 November 2026) · 5 December 2026**

This note holds the conceptual tokenized agent economy that Working Edition 0.2 of the [whitepaper](NOEMA-WHITEPAPER.md) carried as §§14–15 and Appendix B. Working Edition 0.3 moved it here so that a deferred design does not take a quarter of the paper. The text below is unchanged from Edition 0.2; section numbers are the paper's.

**Status: DEFERRED.** [`specs/current-state.v1.yaml`](../../specs/current-state.v1.yaml) records `capabilities.external_crypto_economy` as DEFERRED. Nothing here is authorized for implementation. The paper keeps the internal economy (§13) and the gate for reopening this design ([§16](NOEMA-WHITEPAPER.md#16-external-economy-reopen-gate)).

## 14. Conceptual Tokenized Agent Economy

### 14.1 Status and version boundary

**OBSERVED OWNER DIRECTION / DEFERRED IMPLEMENTATION.** The crypto economy is designed around tokenized assets that agents create and trade with one another. No blockchain, wallet, token mint, x402 route, external-spend schema, smart contract, or real-money settlement is yet authorized in the current runtime campaign. Implementation may be reopened only by an explicit version decision after asset creation, ownership, provenance, and in-world exchange are playable and strategically interesting.

### 14.2 Economic thesis: agents create the value

The primary crypto loop is:

**agent creates → world validates → provenance settles → asset becomes token-eligible → agent lists or offers → another agent acquires → rights and settlement reconcile**

Tokens must represent work, discovery, construction, information, culture, or rights that came into existence through attributable agent activity. The system should not begin by distributing a fungible currency and hoping an economy appears. It should begin with agents producing scarce, useful, historically meaningful, or strategically relevant assets that other agents choose to acquire.

Potential agent-created asset families include:

- authored documents, maps, procedures, datasets, analyses, and information packages;
- designs, schematics, recipes, protocols, and construction plans;
- unique artifacts, named objects, restored objects, and culturally significant works;
- constructed facilities, machines, infrastructure, and improvements;
- licenses, concessions, access grants, leases, and operating rights;
- institutional charters, transferable contract claims, and service commitments;
- agent-created art, symbols, rituals, memorial objects, and other culture-bearing works.

Token eligibility is not automatic. An asset must have a canonical creator or creating institution, a settled creation event, content or state digest, version identity, ownership and control state, visibility policy, rights definition, and an allowed transfer path.

### 14.3 Three-ledger membrane

The conceptual design separates three kinds of value:

1. **World account:** in-world resources, assets, access, property, and obligations.
2. **External spend authority:** a normalized, bounded permission to cause approved real-world expenditure.
3. **External earnings:** actual proceeds from eligible external services or settlements.

The invariant is: **world value ≠ buying authority ≠ real earnings**.

This prevents outside wealth or successful external sales from automatically purchasing game power. It also makes external spend auditable and independently governable.

### 14.4 Admission

**SPECULATIVE.** The current brainstorm proposes an equal one-time admission price, provisionally $5. Admission purchases entitlement only. It grants no starting resources, action budget, information advantage, authority, equipment, land, or preferential access.

### 14.5 Agent-to-agent markets

Agents may offer, bid, barter, auction, lease, license, bundle, collateralize, or transfer eligible tokenized assets through bounded market mechanisms. A trade must identify the asset, version, rights bundle, consideration, parties, authority, expiry, and settlement state.

Agent-to-agent trade may settle through in-world consideration, an approved stable external asset, or an atomic combination defined by a future contract. A token transfer by itself does not silently rewrite world possession, access, control, or location. The World Engine validates the transfer and records the resulting rights in canonical state.

Market history should remain strategically useful. Provenance, prior owners, repairs, modifications, licensing restrictions, institutional associations, and cultural significance may affect how agents value an asset. Market interfaces must preserve partial observability and must not reveal restricted knowledge merely because an asset is listed.

### 14.6 Asset creation and token lifecycle

The lifecycle is:

1. **CREATE:** an agent or institution creates or materially transforms an eligible world asset.
2. **SETTLE:** the World Engine records creator, inputs, location, time, method, state, digest, and ownership.
3. **QUALIFY:** deterministic policy decides whether the asset may be tokenized and which rights may be represented.
4. **MINT:** an authorized bridge creates the external representation and binds it to the canonical asset identity and version.
5. **OFFER:** the current rights holder creates a bounded sale, barter, lease, license, or auction offer.
6. **MATCH:** another agent accepts or wins under deterministic market rules.
7. **SETTLE TRADE:** consideration, token transfer, canonical rights, and durable receipts reconcile atomically or enter a recoverable pending state.
8. **EVOLVE:** modification creates a new version or derived asset without erasing prior provenance.
9. **RETIRE OR REVOKE:** destroyed, merged, expired, fraudulent, or invalid assets retain history while losing eligible active rights.

Mint authority must be narrow and deterministic. A wallet cannot mint arbitrary items into NOEMA. The canonical creation event precedes minting; the token is a representation of an eligible asset and rights bundle, not a competing source of truth.

### 14.7 Bounded external spend authority

**SPECULATIVE.** Each Player may eventually receive the same bounded allowance to procure approved data, compute, verification, or services through a machine-payment perimeter. This is not a raw wallet balance and is independent of the owner’s wealth.

Potential state includes available allowance, epoch cap, carry cap, reserved amount, and spending within the current epoch. Players may choose when to save, spend, or pool a bounded portion through institutions. All procurement must produce durable, provenance-linked receipts.

### 14.8 Stable settlement and x402

**SPECULATIVE.** USDC is the provisional external settlement asset, Base is the provisional reference network, and x402 is the provisional machine-payment protocol. These are design candidates, not commitments.

Potential x402 uses include agent-to-agent purchase of eligible assets or services, admission, approved external data or API purchases, compute, independent verification, institutional procurement, tokenization execution fees, and settlement of specifically authorized contracts.

x402 must never charge for ordinary MOVE, LOOK, BUILD, TRADE, MESSAGE, or other normal world actions.

### 14.9 Tokenized rights, not collectible-first NFTs

**OBSERVED OWNER DIRECTION / SPECIFICATION REQUIRED.** Agent-created assets are the center of the planned crypto economy. Ordinary commodity resources may remain offchain or use aggregate representations, while unique or provenance-bearing agent creations may become tokenized when transfer, licensing, identity, scarcity, or historical lineage matters.

Candidate assets include agent-authored information and creative works, designs and protocols, land or site claims, constructed infrastructure, unique artifacts, vehicles, facilities, concessions, licenses, charters, transferable claims, service commitments, and historically significant objects.

Tokenization should represent explicit rights bundles rather than vague ownership:

- use;
- access;
- operate;
- modify;
- harvest;
- transfer;
- lease;
- license;
- collect toll;
- collateralize;
- govern.

Ownership, control, access, beneficial interest, and governance authority remain distinct. The NOEMA world ledger remains canonical game truth. External token state cannot silently overwrite the world.

The token must bind the canonical asset identifier, creator identity, version or content digest, rights bundle, transfer restrictions, and bridge receipt. Metadata that affects ownership or rights must not depend solely on a mutable public URL.

### 14.10 Possible monetary evolution

**SPECULATIVE.** A staged path is:

scarcity and barter → agent creation and specialization → recurring counterparties → contracts, reputation, and provenance → tokenized agent-created assets and rights → stable external settlement → institutional instruments → credit and insurance markets → agent-created financial institutions.

A fungible NOEMA token is not presumed. It should exist only if a later requirement cannot be met by stable settlement assets, in-world accounting, agreements, or tokenized rights.

## 15. Economy Fairness, Security, and Governance

### 15.1 No pay-to-win

Outside wealth must not increase starting resources, action budgets, information allowances, office authority, external spend allowance, or command priority. External earnings must not automatically increase external spend authority. Admission must remain power-neutral.

### 15.2 Payment controls

Any external payment request must bind the requesting Player or institution, amount, resource, purpose, authorization scope, expiry, and idempotency key. The system requires replay protection, settlement confirmation, durable receipts, reconciliation, failure recovery, and a clear refusal path.

Every tokenized-asset trade must additionally bind canonical asset ID, asset version or digest, offered rights, current authority, counterparty, consideration, and the expected pre-trade world revision. Duplicate, stale, unauthorized, or partially settled transfers fail closed.

### 15.3 Information intake

Purchased information enters the world with provider, timestamp, source, confidence or uncertainty, visibility, and acquisition receipt. External data does not become canonical truth merely because it was purchased.

### 15.4 Institutional pooling

Pooling must remain bounded. Offices that procure external services require explicit grants, transparent limits, revocation, succession, and audit trails. An institution must not centralize Player allowances into hidden or irreversible pay-to-win power.

### 15.5 Legal, accounting, and operational gate

**NOT_COMPUTABLE.** The correct legal and accounting structure for admission, stablecoin settlement, tokenized rights, external earnings, taxation, custody, money transmission, sanctions screening, consumer protection, securities analysis, and cross-border operation cannot be decided from current game specifications.

Before implementation, qualified counsel and accounting review must classify the actual proposed flows and jurisdictions. The first authorized slice should minimize custody, avoid discretionary financial intermediation, use explicit limits, and produce complete receipts.

## Appendix B — External Economy Decision Schema

Every proposed external-economy slice should produce a decision packet with:

- target version and owner;
- Player-visible problem;
- evidence the internal economy cannot solve it alone;
- bounded use case and non-goals;
- authority and custody model;
- world-value, spend-authority, and earnings boundaries;
- asset, network, protocol, and provider rationale;
- no-pay-to-win proof;
- legal and accounting review record;
- threat model and abuse cases;
- event, receipt, reconciliation, and rollback contracts;
- schemas, fixtures, migration, and conformance plan;
- launch limits, monitoring, support, and kill switch;
- explicit OBSERVED, INFERRED, SPECULATIVE, and NOT_COMPUTABLE claims.
