#!/usr/bin/env bash
set -euo pipefail
python3 - <<'PY'
import json
from pathlib import Path

root = Path("conformance/topology-commissioning/examples")

def reject(message):
    raise ValueError(message)

def validate(data):
    if data.get("contract_version") != "resident-built-topology/1":
        reject("missing candidate contract pin")
    if data.get("event_catalog_version") != "event-catalog/0.3":
        reject("missing candidate event catalog pin")
    if not isinstance(data.get("event"), dict):
        reject("proposal event missing")
    delta = data.get("topology_delta")
    if not isinstance(delta, dict):
        reject("topology_delta missing")
    areas, ports, edges = delta.get("areas", []), delta.get("ports", []), delta.get("edges", [])
    facilities = delta.get("facilities", [])
    ids = []
    for key, rows in (("area_id", areas), ("port_id", ports), ("edge_id", edges), ("facility_id", facilities)):
        ids.extend(row.get(key) for row in rows)
    if None in ids or len(ids) != len(set(ids)):
        reject("missing or duplicate canonical entity id")

    existing = set(delta.get("existing_area_ids", []))
    area_by_id = {a["area_id"]: a for a in areas}
    known_areas = existing | set(area_by_id)
    if not existing:
        reject("base topology has no existing area")
    if any(a.get("parent_area_id") not in known_areas for a in areas):
        reject("area has unknown parent")
    if any(a.get("state") != "PROPOSED" for a in areas):
        reject("proposal contains an already-active area")

    port_by_id = {p["port_id"]: p for p in ports}
    if any(p.get("area_id") not in known_areas for p in ports):
        reject("port references unknown area")
    edge_by_id = {e["edge_id"]: e for e in edges}
    adjacency = {area_id: set() for area_id in known_areas}
    for edge in edges:
        source = port_by_id.get(edge.get("source_port_id"))
        target = port_by_id.get(edge.get("destination_port_id"))
        if not source or not target:
            reject("edge has dangling port")
        source_area, target_area = source["area_id"], target["area_id"]
        if source_area == target_area:
            reject("self edge")
        adjacency[source_area].add(target_area)
        reciprocal_id = edge.get("reciprocal_edge_id")
        if reciprocal_id:
            reverse = edge_by_id.get(reciprocal_id)
            if (not reverse or reverse.get("reciprocal_edge_id") != edge["edge_id"]
                or reverse.get("source_port_id") != edge["destination_port_id"]
                or reverse.get("destination_port_id") != edge["source_port_id"]):
                reject("invalid reciprocal edge pair")
    reached, pending = set(existing), list(existing)
    while pending:
        node = pending.pop()
        for neighbor in adjacency[node] - reached:
            reached.add(neighbor)
            pending.append(neighbor)
    if set(area_by_id) - reached:
        reject("new area disconnected from existing topology")

validate(json.loads((root / "valid-one-room-annex.json").read_text()))
for name in ("invalid-dangling-edge.json", "invalid-human-mutation.json"):
    data = json.loads((root / name).read_text())
    try:
        validate(data)
    except (ValueError, KeyError, TypeError):
        continue
    raise SystemExit(f"expected rejection: {name}")
print("RFC-0153 draft conformance examples: 1 valid, 2 rejected")
PY
