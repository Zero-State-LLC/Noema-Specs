# WATCH progressive inspection

**Status:** Proposed presentation amendment, 2026-12-03. [Intent](../intent/2026-12-03-watch-progressive-inspection.md). Source review only. No release claim.

**Scope.** On adoption, this narrows the filtering and timeline deferrals in [Lightweight §14](../docs/WATCH-LIGHTWEIGHT-SPECTATOR.md) for a selected subject and bounded public events. It permits detailed place-specific materials, relief and silhouettes under [Visual Direction §§5 and 8](../docs/WATCH-VISUAL-DIRECTION.md) where labels and routes remain legible. [Chamber D1–D8 and WS3](watch-single-3d-stage.md), [ADR-0012](../docs/adr/0012-watch-live-agent-activity-and-deed-priority.md) and existing exposure rules still control. No changes to schemas, protocols, version domains, replay, claims, or access. New exposure requires a separate decision.

## Journeys

A first-time spectator sees the world, freshness, public census, headline and recent deeds. A returning spectator can follow an inhabitant, inspect a public consequence and trace its evidence. A researcher can leave for [STUDY](../docs/STUDY.md) under its existing access rules.

## Workflows

| ID | Spectator action | Required behavior |
|---|---|---|
| WI-1 | Open the overview | Show the existing deed-first headline with incident, maintenance and MAJOR precedence. Keep unknown or withheld details explicit. No inspector opens automatically. |
| WI-2 | Explore the world | Share selection between stage and TEXT. Allow bounded orbit, pan, zoom and reset. A manual camera move suspends the director per D4. |
| WI-3 | Enter a Place | Use its public exits and occupancy. Distinguish its function by silhouette and material at the default framing. Reflect only projected bands. Back returns to the selected site. |
| WI-4 | Follow a public handle | Show public office and observed deeds when unambiguous. If visibility lapses, show absence and stop tracking position. Never fill a gap with a guessed path. Keep system residents outside the Player census. |
| WI-5 | Inspect a public institution | Show only explicitly projected notices, offices, agreements or relationships. A relationship diagram requires public endpoints, an explicit link and an equivalent text row identifying its evidence. Otherwise show the available summaries alone. |
| WI-6 | Inspect a past deed | Step or scrub within bounded public events. State the observation window and reconstruction limits. Only explicit projected causal links with public endpoints may connect events. |
| WI-7 | Seek research detail | Offer a separate STUDY handoff where available. Otherwise explain unavailability. WATCH never fetches protected research data, even for signed-in visitors. |

## State transitions

| Trigger | Result |
|---|---|
| Select, switch or close an inspector | One contextual detail surface at a time. Preserve world identity, follow and camera. Restore focus to the invoker or a stable fallback if removed. |
| Pause live updates | Freeze the displayed head, motion and captions. Distinguish spectator pause from world maintenance. |
| Select a historical event | Pin its world and event identity. Label the selection HISTORICAL. An event-only page MUST NOT relabel live geometry as a historical reconstruction. Keep any current context separately identified. |
| Play or step through history | Advance only through observed events in order. Stop at the boundary or on pause. A newer live head MUST NOT move the selection. An unavailable page preserves the last valid selection. |
| Return to live | Discard pending historical responses. Resume from a validated same-world head. Show stale or unavailable status if refresh fails. |
| World identity changes | Clear prior selections, pending responses, in-memory pages and spatial targets before displaying the new world. Never join histories across worlds. |

Freshness and world status remain independent of viewing mode. A historical selection cannot hide a known incident. Unknown status stays unknown. Simulated qualification fixtures MUST be visibly separate from live evidence.

## Contracts

- Read the same permissioned public projection for every representation. Follow, camera and local filtering MUST NOT issue world actions or trigger settlement reads. Older pages use only the bounded public cursor under ADR-0012. Ignore mismatched responses and stop on exhausted or non-advancing cursors.
- A site prop cannot suggest an exit, occupant or operational state absent from the projection. A coarse band stays coarse. Do not infer relationships from co-location, proximity or sequence. Silence and withheld evidence remain intact.
- Keep the live feed and headline independent of inspector filters. TEXT provides all facts and actions without WebGL. Low noise unmounts graphics. Retain WS3 budgets, keyboard access, motion limits and hidden-tab behavior.

## Acceptance tests

| Test | Requirements | Reproducible check |
|---|---|---|
| A | WI-1–3 | Compare the same populated, quiet and incident heads at 1440×900 and 375×812. Verify legible site names, directed routes, headline precedence and no horizontal scroll. Compare stage with TEXT and Low noise after a forced context loss. |
| B | WI-3–5 | Select by keyboard, then remove the subject. Check focus recovery, absent position, no fabricated travel and unchanged census for system activity. Omit a relationship endpoint, hide a room and include only redacted bands. Inspect visual and semantic output for omissions. |
| C | WI-5–6 | Supply adjacent unrelated events, then an explicit public cause. Only the latter may link. Pin an event while a newer head arrives. Pause and resume playback, exhaust the cursor, return live, then deliver a delayed page and a different world. Verify every transition above. |
| D | WI-7 | Exercise unavailable and signed-out STUDY entry. Verify zero research requests on WATCH, no private payloads and no claim of research qualification. |
| E | All | Record source revision, public fixture identity, screenshots, keyboard results, reduced-motion and hidden-tab observations, requests and D5 transfer sizes. Record untested devices or assistive technology as outstanding. |

## Implementation tasks

1. Capture the baseline and reuse the runtime's existing world stage, Place view and semantic list for WI-1–4. Run A and B.
2. Bind WI-5–6 to public summaries and the existing cursor. Test B and C with delayed responses.
3. Check the separate WI-7 boundary and run D and E. Retain visual review and unresolved failures alongside the exact tested revision.
