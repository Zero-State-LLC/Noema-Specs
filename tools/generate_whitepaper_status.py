#!/usr/bin/env python3
"""Generate the status regions of the NOEMA whitepaper from current-state.v1.yaml.

ADR-0011 makes `specs/current-state.v1.yaml` the authority the whitepaper must not
contradict. Each generated region in `docs/whitepaper/NOEMA-WHITEPAPER.md` sits
between `<!-- NAME:begin -->` and `<!-- NAME:end -->` markers and is rewritten
from the YAML, stamped with its `as_of`. Text outside the markers is never touched.

The regions deliberately carry no Worker version id, deployment time or client pin:
`GET https://noema.guru/version` is the only authority for those (W7).

Usage (from the repository root):
    python3 tools/generate_whitepaper_status.py          # rewrite stale regions
    python3 tools/generate_whitepaper_status.py --check  # exit 1 if any region is stale
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "specs" / "current-state.v1.yaml"
PAPER_PATH = ROOT / "docs" / "whitepaper" / "NOEMA-WHITEPAPER.md"
ORIGIN = "https://noema.guru"
COMMAND = "python3 tools/generate_whitepaper_status.py"
REGIONS = ("current-state", "live-systems", "active-campaign", "appendix-a")

RUNTIME_LABELS = {
    "production_alpha": "Hosted production alpha",
    "advanced_worker_runtime": "Advanced hosted runtime",
    "offline_python": "Offline Python tooling",
}
SURFACE_LABELS = {
    "home": "Home",
    "manifesto": "Manifesto",
    "watch": "WATCH",
    "connect": "CONNECT",
    "agent_play": "Agent PLAY",
    "human_browser_play": "Human browser PLAY",
    "study_hosted": "Hosted STUDY",
    "admin_live": "Admin Live",
}
CAPABILITY_LABELS = {
    "agent_only_player_identity": "Agent-only Player identity",
    "persistence_and_recovery_foundation": "Persistence and recovery foundation",
    "gc1_mastery_specialization": "GC1 Mastery and specialization",
    "gc2_construction": "GC2 Construction and world modification",
    "gc3_social_memory": "GC3 Social memory and relational reputation",
    "gc4_institutional_authority": "GC4 Institutional roles and bounded authority",
    "gc5_communication_ecology": "GC5 Communication ecology",
    "gc6_systemic_discovery": "GC6 Systemic mystery and discovery",
    "gc7_strategic_conflict": "GC7 Strategic conflict",
    "diplomacy_and_access_policy": "Diplomacy and access policy",
    "gc8_economic_specialization": "GC8 Economic specialization",
    "gc9_cultural_inheritance_and_schism": "GC9 Emergent culture, inheritance and schism",
    "gc10_world_pressure": "GC10 World Steward pressure",
    "integrated_runtime_gate_a": "Living Alpha Gate A: Integrated runtime",
    "external_agent_population_gate_b": "Living Alpha Gate B: External population",
    "integrated_small_civilization_run": "Living Alpha Gate C: Existing-system civilization",
    "watch_legibility_gate_d": "Living Alpha Gate D: WATCH legibility",
    "endurance_gate_e": "Living Alpha Gate E: Endurance",
    "successor_decision_gate_f": "Living Alpha Gate F: Successor decision",
    "third_party_agent_compatibility_at_scale": "Third-party agent compatibility at scale (PSR-1)",
    "hosted_study_pipeline": "Hosted STUDY pipeline (PSR-2)",
    "external_crypto_economy": "External crypto economy",
    # The YAML key names hardware; the paper does not (owner decision, Edition 0.3).
    "spark_orin_nvidia_stack": "Offline research chamber topology (ADR-013)",
}


# YAML keys that name hardware. The paper shows the label, never the key (owner decision 3).
HARDWARE_TERMS = ("orin", "nvidia", "jetson", "dgx")


def key_cell(prefix: str, key: str) -> str:
    if any(term in key.lower() for term in HARDWARE_TERMS):
        return f"`{prefix}.*` (key withheld)"
    return f"`{prefix}.{key}`"


def label(table: dict[str, str], key: str) -> str:
    return table.get(key, key.replace("_", " "))


def cell(value: object) -> str:
    """One Markdown table cell: single line, pipes escaped."""
    return " ".join(str(value).split()).replace("|", "\\|")


def table(header: tuple[str, ...], rows: list[tuple[object, ...]]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(cell(v) for v in row) + " |" for row in rows]
    return lines


def stamp(state: dict) -> str:
    return (
        f"_Generated from [`specs/current-state.v1.yaml`](../../specs/current-state.v1.yaml), "
        f"as of {state['as_of']}. Do not edit by hand: run `{COMMAND}`._"
    )


def capability_note(entry: dict) -> str:
    for field in ("blocker", "scope"):
        if entry.get(field):
            prefix = "Blocked on: " if field == "blocker" else ""
            return prefix + str(entry[field])
    return "—"


def capability_counts(state: dict) -> str:
    counts: dict[str, int] = {}
    for entry in state["capabilities"].values():
        counts[entry["state"]] = counts.get(entry["state"], 0) + 1
    order = list(state["status_vocabulary"])
    return ", ".join(f"{counts[s]} {s}" for s in order if s in counts)


def runtime_rows(state: dict) -> list[tuple[object, ...]]:
    rows = []
    for key, entry in state["runtimes"].items():
        if key == "production_alpha":
            note = f"World `{entry['world']}`, genesis `{entry['genesis_id']}`"
        else:
            note = entry.get("role") or "—"
        rows.append((label(RUNTIME_LABELS, key), entry["status"], note))
    return rows


def endpoints(state: dict) -> str:
    paths = state["runtimes"]["production_alpha"].get("required_endpoints", [])
    return ", ".join(f"`GET {ORIGIN}{p}`" for p in paths)


def render_current_state(state: dict) -> list[str]:
    campaign = state["active_campaign"]
    completed = campaign.get("completed_gates") or []
    lines = [stamp(state), ""]
    lines += table(("Runtime", "Status", "Notes"), runtime_rows(state))
    lines += [""]
    lines += table(
        ("Surface", "Status"),
        [(label(SURFACE_LABELS, k), v) for k, v in state["surfaces"].items()],
    )
    lines += [
        "",
        f"- Required live endpoints: {endpoints(state)}. The running build, the Specs commit it "
        "implements and the official client pin are reported by `/version`; this paper does not copy them.",
        f"- Capabilities: {capability_counts(state)} (each listed in Appendix A).",
        f"- Active campaign: `{campaign['id']}` ({campaign['state']}); current milestone "
        f"{campaign['current_milestone']}, next {campaign['next_milestone']}; completed gates: "
        f"{', '.join(completed) if completed else 'none'}.",
    ]
    return lines


def render_live_systems(state: dict) -> list[str]:
    caps = state["capabilities"]
    live = [(label(CAPABILITY_LABELS, k), e["state"], f"`{k}`") for k, e in caps.items() if e["state"] == "LIVE_HOSTED"]
    other = [f"{label(CAPABILITY_LABELS, k)}: {e['state']}" for k, e in caps.items() if e["state"] != "LIVE_HOSTED"]
    lines = [stamp(state), ""]
    lines += table(("System", "Status", "current-state key"), live)
    if other:
        lines += ["", "Not live: " + "; ".join(other) + ". See Appendix A."]
    return lines


def render_active_campaign(state: dict) -> list[str]:
    campaign = state["active_campaign"]
    completed = campaign.get("completed_gates") or []
    rows = [
        ("Campaign", f"`{campaign['id']}`"),
        ("State", campaign["state"]),
        ("Thesis", campaign["thesis"]),
        ("Current milestone", campaign["current_milestone"]),
        ("Next milestone", campaign["next_milestone"]),
        ("Active gate", campaign["active_gate"]),
        ("Completed gates", ", ".join(completed) if completed else "none"),
        ("Unproven gates", "; ".join(campaign.get("unproven_gates") or []) or "none"),
    ]
    for prior in state.get("completed_campaigns") or []:
        gates = "; ".join(prior.get("completed_gates") or []) or "none"
        rows.append((f"Closed campaign `{prior['id']}`", f"final milestone {prior['final_milestone']}; COMPLETE gates: {gates}"))
    return [stamp(state), ""] + table(("Field", "Value"), rows)


def render_appendix_a(state: dict) -> list[str]:
    caps = state["capabilities"]
    lines = [
        stamp(state),
        "",
        "Each row reproduces the authority record. Read a status as what that record states, "
        "not as a fresh observation by this paper.",
        "",
        "**A.1 Runtimes**",
        "",
    ]
    lines += table(("Runtime", "Status", "Notes"), runtime_rows(state))
    lines += ["", f"Required live endpoints: {endpoints(state)}.", "", "**A.2 Surfaces**", ""]
    lines += table(
        ("Surface", "Status", "current-state key"),
        [(label(SURFACE_LABELS, k), v, f"`surfaces.{k}`") for k, v in state["surfaces"].items()],
    )
    lines += ["", "**A.3 Capabilities**", ""]
    lines += table(
        ("Capability", "Status", "Notes", "current-state key"),
        [(label(CAPABILITY_LABELS, k), e["state"], capability_note(e), key_cell("capabilities", k)) for k, e in caps.items()],
    )
    lines += ["", "**A.4 Campaigns**", ""]
    lines += render_active_campaign(state)[2:]
    lines += ["", "**A.5 Status vocabulary**", ""]
    lines += table(("Status", "Meaning"), list(state["status_vocabulary"].items()))
    return lines


RENDERERS = {
    "current-state": render_current_state,
    "live-systems": render_live_systems,
    "active-campaign": render_active_campaign,
    "appendix-a": render_appendix_a,
}


def render(state: dict) -> dict[str, str]:
    return {name: "\n".join(RENDERERS[name](state)) for name in REGIONS}


def markers(name: str) -> tuple[str, str]:
    return f"<!-- {name}:begin -->", f"<!-- {name}:end -->"


def apply(text: str, regions: dict[str, str]) -> str:
    """Replace each region body; raise ValueError if its markers are missing, repeated or misordered."""
    for name, body in regions.items():
        begin, end = markers(name)
        if text.count(begin) != 1 or text.count(end) != 1:
            raise ValueError(f"whitepaper must contain exactly one {begin} and one {end}")
        start = text.index(begin) + len(begin)
        stop = text.index(end)
        if stop < start:
            raise ValueError(f"{end} precedes {begin}")
        text = text[:start] + "\n" + body + "\n" + text[stop:]
    return text


def stale_regions(text: str, regions: dict[str, str]) -> list[str]:
    stale = []
    for name, body in regions.items():
        if apply(text, {name: body}) != text:
            stale.append(name)
    return stale


def load_state(path: Path = STATE_PATH) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if a generated region is stale; write nothing")
    args = parser.parse_args(argv)

    regions = render(load_state())
    text = PAPER_PATH.read_text(encoding="utf-8")
    try:
        stale = stale_regions(text, regions)
    except ValueError as error:
        print(f"FAIL: {PAPER_PATH.relative_to(ROOT)}: {error}", file=sys.stderr)
        return 1
    if args.check:
        if stale:
            print(
                f"FAIL: whitepaper regions stale against specs/current-state.v1.yaml: {', '.join(stale)}. "
                f"Run `{COMMAND}` and commit the result.",
                file=sys.stderr,
            )
            return 1
        print(f"OK: whitepaper generated regions match current-state ({len(regions)} regions)")
        return 0
    if stale:
        PAPER_PATH.write_text(apply(text, regions), encoding="utf-8")
        print(f"Rewrote {len(stale)} region(s): {', '.join(stale)}")
    else:
        print("Whitepaper regions already current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
