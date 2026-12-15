#!/usr/bin/env python3
"""Dependency-free semantic checks for RFC-0153 draft topology fixtures.

This is a contract example validator, not a runtime reducer or complete JSON Schema
implementation. It checks graph invariants that JSON Schema cannot express.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).parent / "examples"


def fail(message):
    raise ValueError(message)


def validate_proposal(data):
    if data.get("contract_version") != "resident-built-topology/1":
        fail("missing candidate contract pin")
    if data.get("event_catalog_version") != "event-catalog/0.3":
        fail("missing candidate event catalog pin")
    if not isinstance(data.get("event"), dict):
        fail("proposal event missing")
    delta = data.get("topology_delta")
    if not isinstance(delta, dict):
        fail("topology_delta missing")
    areas = delta.get("areas", [])
    ports = delta.get("ports", [])
    edges = delta.get("edges", [])
    ids = []
    for key, rows in (("area_id", areas), ("port_id", ports), ("edge_id", edges),
                      ("facility_id", delta.get("facilities", []))):
        ids.extend(row.get(key) for row in rows)
    if None in ids or len(ids) != len(set(ids)):
        fail("missing or duplicate canonical entity id")

    existing = set(delta.get("existing_area_ids", []))
    area_by_id = {a["area_id"]: a for a in areas}
    if not existing:
        fail("base topology has no existing area")
    if any(a.get("parent_area_id") not in existing | set(area_by_id) for a in areas):
        fail("area has unknown parent")
    if any(a.get("state") != "PROPOSED" for a in areas):
        fail("proposal contains an already-active area")

    port_by_id = {p["port_id"]: p for p in ports}
    if any(p.get("area_id") not in existing | set(area_by_id) for p in ports):
        fail("port references unknown area")
    edge_by_id = {e["edge_id"]: e for e in edges}
    adjacency = {area_id: set() for area_id in existing | set(area_by_id)}
    for edge in edges:
        source = port_by_id.get(edge.get("source_port_id"))
        target = port_by_id.get(edge.get("destination_port_id"))
        if not source or not target:
            fail("edge has dangling port")
        source_area, target_area = source["area_id"], target["area_id"]
        if source_area == target_area:
            fail("self edge")
        adjacency[source_area].add(target_area)
        reciprocal_id = edge.get("reciprocal_edge_id")
        if reciprocal_id:
            reverse = edge_by_id.get(reciprocal_id)
            if (not reverse or reverse.get("reciprocal_edge_id") != edge["edge_id"]
                or reverse.get("source_port_id") != edge["destination_port_id"]
                or reverse.get("destination_port_id") != edge["source_port_id"]):
                fail("invalid reciprocal edge pair")
    reached = set(existing)
    pending = list(existing)
    while pending:
        node = pending.pop()
        for neighbor in adjacency[node] - reached:
            reached.add(neighbor)
            pending.append(neighbor)
    if set(area_by_id) - reached:
        fail("new area disconnected from existing topology")
    return True


def main():
    valid = json.loads((ROOT / "valid-one-room-annex.json").read_text())
    validate_proposal(valid)
    for name in ("invalid-dangling-edge.json", "invalid-human-mutation.json"):
        invalid = json.loads((ROOT / name).read_text())
        try:
            validate_proposal(invalid)
        except (ValueError, KeyError, TypeError):
            continue
        raise SystemExit(f"expected rejection: {name}")
    print("RFC-0153 draft conformance examples: 1 valid, 2 rejected")


if __name__ == "__main__":
    main()
