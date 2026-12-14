"""Proposal-level schema and semantic checks; not a runtime conformance suite."""

from __future__ import annotations

import copy
import hashlib
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "specs/world-topology-v1.schema.json").read_text())
FIXTURE = json.loads((ROOT / "examples/generation/world-topology-expansion.json").read_text())
CATALOG_SCHEMA = json.loads((ROOT / "specs/world-template-catalog-v1.schema.json").read_text())
CATALOG = json.loads((ROOT / "examples/generation/frontier-rooms-1.0.json").read_text())
LIMIT_SCHEMA = json.loads((ROOT / "specs/world-expansion-limits-v1.schema.json").read_text())
LIMIT_PROFILE = json.loads((ROOT / "examples/generation/bounded-expansion-1.0.json").read_text())
EVENT_SCHEMA = json.loads((ROOT / "specs/topology-event-v1.schema.json").read_text())
TOPOLOGY_EVENT = json.loads((ROOT / "examples/generation/topology-committed-event.json").read_text())
PUBLIC_EVENT_SCHEMA = json.loads((ROOT / "specs/topology-event-public-v1.schema.json").read_text())
PUBLIC_PRIVATE = json.loads((ROOT / "examples/generation/topology-public-event-private-actor.json").read_text())
PUBLIC_ATTRIBUTED = json.loads((ROOT / "examples/generation/topology-public-event-attributed-actor.json").read_text())
TEMPLATES = {t["template_id"]: t for t in CATALOG["templates"]}


def catalog_errors(catalog: dict) -> list[str]:
    errors: list[str] = []
    template_ids = [t["template_id"] for t in catalog["templates"]]
    if len(template_ids) != len(set(template_ids)):
        errors.append("duplicate template_id")
    for template in catalog["templates"]:
        port_ids = [p["port_id"] for p in template["ports"]]
        if len(port_ids) != len(set(port_ids)):
            errors.append(f"duplicate port_id: {template['template_id']}")
    return errors


def limit_profile_errors(profile: dict) -> list[str]:
    ids = [item["resource_id"] for item in profile["max_resource_cost_per_project"]]
    return ["duplicate resource_id"] if len(ids) != len(set(ids)) else []


def snapshot_recovers_invalidation(snapshot: dict, event: dict, audience_scope: str) -> bool:
    return (
        event["sequence"] == event["base_sequence"] + 1
        and event["topology_revision"] == event["prior_revision"] + 1
        and snapshot["complete_for_scope"] is True
        and snapshot["audience_scope"] == audience_scope
        and all(snapshot[snapshot_key] == event[event_key] for snapshot_key, event_key in (
            ("world_id", "world_id"), ("genesis_id", "genesis_id"),
            ("event_sequence", "sequence"), ("topology_revision", "topology_revision"),
            ("template_catalog_id", "template_catalog_id"),
            ("limit_profile_id", "limit_profile_id"), ("topology_digest", "topology_digest"),
        ))
    )


def _rotate(x: int, y: int, degrees: int) -> tuple[int, int]:
    return {
        0: (x, y),
        90: (-y, x),
        180: (-x, -y),
        270: (y, -x),
    }[degrees]


def _rotate_normal(normal: str, degrees: int) -> str:
    vectors = {"north": (0, 1), "east": (1, 0), "south": (0, -1), "west": (-1, 0)}
    if normal in ("up", "down"):
        return normal
    x, y = _rotate(*vectors[normal], degrees)
    return {(0, 1): "north", (1, 0): "east", (0, -1): "south", (-1, 0): "west"}[(x, y)]


def semantic_errors(doc: dict, limits: dict[str, int]) -> list[str]:
    errors: list[str] = []
    regions = {r["region_id"]: r for r in doc["regions"]}
    rooms = {r["room_id"]: r for r in doc["rooms"]}
    exits = {e["exit_id"]: e for e in doc["exits"]}
    if len(regions) != len(doc["regions"]):
        errors.append("duplicate region_id")
    if len(rooms) != len(doc["rooms"]):
        errors.append("duplicate room_id")
    if len(exits) != len(doc["exits"]):
        errors.append("duplicate exit_id")
    if len(rooms) > limits["max_rooms"]:
        errors.append("room quota exceeded")

    visibility_rank = {"public": 0, "participant": 1, "private": 2}
    for region in doc["regions"]:
        parent = region.get("parent_region_id")
        if parent and parent not in regions:
            errors.append(f"unknown parent region: {parent}")
        seen = {region["region_id"]}
        while parent in regions:
            if parent in seen:
                errors.append(f"region cycle at: {parent}")
                break
            seen.add(parent)
            parent = regions[parent].get("parent_region_id")
        if visibility_rank[region["visibility"]] > visibility_rank[doc["audience_scope"]]:
            errors.append(f"region exceeds audience scope: {region['region_id']}")

    occupied: dict[tuple[int, int, int], str] = {}
    cell_count = 0
    for room in doc["rooms"]:
        rid = room["room_id"]
        if room["region_id"] not in regions:
            errors.append(f"unknown room region: {rid}")
        elif visibility_rank[room["visibility"]] > visibility_rank[doc["audience_scope"]]:
            errors.append(f"room exceeds audience scope: {rid}")
        template = TEMPLATES.get(room["template_id"])
        if template is None:
            errors.append(f"unknown template: {room['template_id']}")
            continue
        anchor = room["anchor"]
        expected = set()
        for cell in template["cells"]:
            rx, ry = _rotate(cell["x"], cell["y"], room["rotation_degrees"])
            lz = cell["z"]
            expected.add((anchor["x"] + rx, anchor["y"] + ry, anchor["z"] + lz))
        actual = {(c["x"], c["y"], c["z"]) for c in room["footprint"]}
        if actual != expected:
            errors.append(f"footprint does not match pinned template: {rid}")
        for cell in actual:
            if cell in occupied:
                errors.append(f"footprint overlaps {occupied[cell]} at {cell}")
            occupied[cell] = rid
            cell_count += 1
    if cell_count > limits["max_cells"]:
        errors.append("cell quota exceeded")

    graph: dict[str, set[str]] = {rid: set() for rid in rooms}
    port_use: dict[tuple[str, str], set[tuple[str, str]]] = {}
    directed_edges: set[tuple[str, str, str, str]] = set()
    for edge in doc["exits"]:
        source = rooms.get(edge["from_room_id"])
        target = rooms.get(edge["to_room_id"])
        if source is None or target is None:
            errors.append(f"dangling exit: {edge['exit_id']}")
            continue
        if source["room_id"] == target["room_id"]:
            errors.append(f"self exit: {edge['exit_id']}")
        source_template = TEMPLATES.get(source["template_id"], {})
        target_template = TEMPLATES.get(target["template_id"], {})
        source_port = next((p for p in source_template.get("ports", []) if p["port_id"] == edge["from_port"]), None)
        target_port = next((p for p in target_template.get("ports", []) if p["port_id"] == edge["to_port"]), None)
        edge_key = (edge["from_room_id"], edge["from_port"], edge["to_room_id"], edge["to_port"])
        if edge_key in directed_edges:
            errors.append(f"duplicate directed exit: {edge['exit_id']}")
        directed_edges.add(edge_key)
        if source_port is None:
            errors.append(f"invalid source port: {edge['exit_id']}")
        else:
            key = (source["room_id"], edge["from_port"])
            port_use.setdefault(key, set()).add((target["room_id"], edge["to_port"]))
            if len(port_use[key]) > source_port["max_connections"]:
                errors.append(f"source port capacity exceeded: {edge['exit_id']}")
        if target_port is None:
            errors.append(f"invalid target port: {edge['exit_id']}")
        else:
            key = (target["room_id"], edge["to_port"])
            port_use.setdefault(key, set()).add((source["room_id"], edge["from_port"]))
            if len(port_use[key]) > target_port["max_connections"]:
                errors.append(f"target port capacity exceeded: {edge['exit_id']}")
        if source_port and target_port:
            source_anchor, target_anchor = source["anchor"], target["anchor"]
            source_offset, target_offset = source_port["offset"], target_port["offset"]
            sx, sy = _rotate(source_offset["x"], source_offset["y"], source["rotation_degrees"])
            tx, ty = _rotate(target_offset["x"], target_offset["y"], target["rotation_degrees"])
            same_position = (
                source_anchor["x"] + sx == target_anchor["x"] + tx
                and source_anchor["y"] + sy == target_anchor["y"] + ty
                and source_anchor["z"] + source_offset["z"] == target_anchor["z"] + target_offset["z"]
            )
            opposite = {"north": "south", "south": "north", "east": "west", "west": "east", "up": "down", "down": "up"}
            normals_match = opposite[_rotate_normal(source_port["normal"], source["rotation_degrees"])] == _rotate_normal(target_port["normal"], target["rotation_degrees"])
            if not same_position or not normals_match or source_port["class"] != target_port["class"]:
                errors.append(f"incompatible exit ports: {edge['exit_id']}")
        if visibility_rank[edge["visibility"]] > visibility_rank[doc["audience_scope"]]:
            errors.append(f"exit exceeds audience scope: {edge['exit_id']}")
        if edge["traversable"]:
            if source["status"] != "commissioned" or target["status"] != "commissioned":
                errors.append(f"traversable exit touches uncommissioned room: {edge['exit_id']}")
            graph[source["room_id"]].add(target["room_id"])

    if not doc["entry_room_ids"]:
        errors.append("no entry room")
    for entry_id in doc["entry_room_ids"]:
        entry = rooms.get(entry_id)
        if entry is None or entry["status"] != "commissioned":
            errors.append(f"invalid entry room: {entry_id}")

    reached = set(doc["entry_room_ids"]) & set(rooms)
    frontier = list(reached)
    while frontier:
        for target in graph.get(frontier.pop(), set()) - reached:
            reached.add(target)
            frontier.append(target)
    for rid, room in rooms.items():
        if room["status"] == "commissioned" and rid not in reached:
            errors.append(f"commissioned room unreachable from entry: {rid}")
    return errors


class WorldTopologyV1Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.limits = {
            "max_rooms": LIMIT_PROFILE["max_active_rooms"],
            "max_cells": LIMIT_PROFILE["max_total_cells"],
        }

    def test_expansion_fixture_is_schema_and_semantically_valid(self) -> None:
        Draft202012Validator(CATALOG_SCHEMA).validate(CATALOG)
        Draft202012Validator(LIMIT_SCHEMA).validate(LIMIT_PROFILE)
        Draft202012Validator(SCHEMA).validate(FIXTURE)
        Draft202012Validator(EVENT_SCHEMA).validate(TOPOLOGY_EVENT)
        Draft202012Validator(PUBLIC_EVENT_SCHEMA).validate(PUBLIC_PRIVATE)
        Draft202012Validator(PUBLIC_EVENT_SCHEMA).validate(PUBLIC_ATTRIBUTED)
        self.assertEqual([], catalog_errors(CATALOG))
        self.assertEqual([], limit_profile_errors(LIMIT_PROFILE))
        self.assertEqual(FIXTURE["template_catalog_id"], CATALOG["catalog_id"])
        self.assertEqual(FIXTURE["limit_profile_id"], LIMIT_PROFILE["profile_id"])
        self.assertEqual([], semantic_errors(FIXTURE, self.limits))

    def test_commit_event_matches_snapshot_revision_sequence_and_digest(self) -> None:
        self.assertEqual(TOPOLOGY_EVENT["topology_revision"], FIXTURE["topology_revision"])
        self.assertEqual(TOPOLOGY_EVENT["sequence"], FIXTURE["event_sequence"])
        self.assertLess(TOPOLOGY_EVENT["base_sequence"], TOPOLOGY_EVENT["sequence"])
        self.assertEqual(TOPOLOGY_EVENT["topology_revision"], TOPOLOGY_EVENT["prior_revision"] + 1)
        snapshot = copy.deepcopy(FIXTURE)
        expected = snapshot.pop("topology_digest")
        canonical = json.dumps(snapshot, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
        actual = "sha256:" + hashlib.sha256(canonical).hexdigest()
        self.assertEqual(expected, actual)
        self.assertEqual(expected, TOPOLOGY_EVENT["topology_digest"])
        self.assertEqual(FIXTURE["world_id"], TOPOLOGY_EVENT["world_id"])
        self.assertEqual(FIXTURE["genesis_id"], TOPOLOGY_EVENT["genesis_id"])
        self.assertEqual(FIXTURE["template_catalog_id"], TOPOLOGY_EVENT["template_catalog_id"])
        self.assertEqual(FIXTURE["limit_profile_id"], TOPOLOGY_EVENT["limit_profile_id"])
        self.assertTrue(set(TOPOLOGY_EVENT["room_ids"]).issubset({r["room_id"] for r in FIXTURE["rooms"]}))
        self.assertTrue(set(TOPOLOGY_EVENT["exit_ids"]).issubset({e["exit_id"] for e in FIXTURE["exits"]}))
        self.assertTrue(snapshot_recovers_invalidation(FIXTURE, TOPOLOGY_EVENT, "public"))
        for public in (PUBLIC_PRIVATE, PUBLIC_ATTRIBUTED):
            for key in ("world_id", "genesis_id", "sequence", "base_sequence", "prior_revision", "topology_revision", "operation", "project_id", "room_ids", "exit_ids", "template_catalog_id", "limit_profile_id", "topology_digest"):
                self.assertEqual(TOPOLOGY_EVENT[key], public[key], key)

    def test_invalidation_recovery_rejects_sequence_gap_and_mismatched_snapshot(self) -> None:
        gap = copy.deepcopy(TOPOLOGY_EVENT)
        gap["base_sequence"] -= 1
        self.assertFalse(snapshot_recovers_invalidation(FIXTURE, gap, "public"))
        wrong_scope = copy.deepcopy(FIXTURE)
        wrong_scope["audience_scope"] = "participant"
        self.assertFalse(snapshot_recovers_invalidation(wrong_scope, TOPOLOGY_EVENT, "public"))
        wrong_digest = copy.deepcopy(FIXTURE)
        wrong_digest["topology_digest"] = "sha256:" + "0" * 64
        self.assertFalse(snapshot_recovers_invalidation(wrong_digest, TOPOLOGY_EVENT, "public"))
        wrong_genesis = copy.deepcopy(FIXTURE)
        wrong_genesis["genesis_id"] = "genesis.other"
        self.assertFalse(snapshot_recovers_invalidation(wrong_genesis, TOPOLOGY_EVENT, "public"))

    def test_cross_language_digest_vector_contains_unicode(self) -> None:
        self.assertIn("ñ-𐐷", FIXTURE["world_id"])

    def test_public_projection_never_contains_canonical_actor_identity(self) -> None:
        for event in (PUBLIC_PRIVATE, PUBLIC_ATTRIBUTED):
            serialized = json.dumps(event)
            self.assertNotIn("actor_id", serialized)
            self.assertNotIn("principal_ref", serialized)
        self.assertNotIn("public_actor", PUBLIC_PRIVATE)
        self.assertEqual({"actor_type", "display_id"}, set(PUBLIC_ATTRIBUTED["public_actor"]))

    def test_duplicate_catalog_and_profile_ids_are_rejected_semantically(self) -> None:
        duplicate_template = copy.deepcopy(CATALOG)
        duplicate_template["templates"].append(copy.deepcopy(duplicate_template["templates"][0]))
        self.assertIn("duplicate template_id", " ".join(catalog_errors(duplicate_template)))
        duplicate_port = copy.deepcopy(CATALOG)
        duplicate_port["templates"][0]["ports"].append(copy.deepcopy(duplicate_port["templates"][0]["ports"][0]))
        self.assertIn("duplicate port_id", " ".join(catalog_errors(duplicate_port)))
        duplicate_resource = copy.deepcopy(LIMIT_PROFILE)
        duplicate_resource["max_resource_cost_per_project"].append(copy.deepcopy(duplicate_resource["max_resource_cost_per_project"][0]))
        self.assertIn("duplicate resource_id", " ".join(limit_profile_errors(duplicate_resource)))

    def test_self_exit_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["exits"][0]["to_room_id"] = case["exits"][0]["from_room_id"]
        self.assertIn("self exit", " ".join(semantic_errors(case, self.limits)))

    def test_negative_overlap_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["rooms"][1]["anchor"] = {"x": 0, "y": 0, "z": 0}
        case["rooms"][1]["footprint"] = copy.deepcopy(case["rooms"][0]["footprint"])
        Draft202012Validator(SCHEMA).validate(case)
        self.assertIn("footprint overlaps", " ".join(semantic_errors(case, self.limits)))

    def test_negative_disconnected_commission_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["exits"] = []
        Draft202012Validator(SCHEMA).validate(case)
        self.assertIn("unreachable", " ".join(semantic_errors(case, self.limits)))

    def test_negative_private_room_in_public_projection_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["rooms"][1]["visibility"] = "private"
        Draft202012Validator(SCHEMA).validate(case)
        self.assertIn("room exceeds audience", " ".join(semantic_errors(case, self.limits)))

    def test_negative_unknown_template_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["rooms"][1]["template_id"] = "generated.arbitrary/1.0"
        Draft202012Validator(SCHEMA).validate(case)
        self.assertIn("unknown template", " ".join(semantic_errors(case, self.limits)))

    def test_negative_duplicate_room_identity_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["rooms"][1]["room_id"] = case["rooms"][0]["room_id"]
        self.assertIn("duplicate room_id", " ".join(semantic_errors(case, self.limits)))

    def test_negative_dangling_exit_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["exits"][0]["to_room_id"] = "room.missing"
        self.assertIn("dangling exit", " ".join(semantic_errors(case, self.limits)))

    def test_negative_non_coincident_ports_are_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["rooms"][1]["anchor"]["x"] = 3
        case["rooms"][1]["footprint"] = [
            {"x": 3, "y": 0, "z": 0},
            {"x": 4, "y": 0, "z": 0},
        ]
        self.assertIn("incompatible exit ports", " ".join(semantic_errors(case, self.limits)))

    def test_negative_exit_to_uncommissioned_room_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["rooms"][1]["status"] = "constructing"
        self.assertIn("uncommissioned", " ".join(semantic_errors(case, self.limits)))

    def test_negative_unknown_parent_region_is_rejected(self) -> None:
        case = copy.deepcopy(FIXTURE)
        case["regions"][1]["parent_region_id"] = "region.unknown"
        self.assertIn("unknown parent", " ".join(semantic_errors(case, self.limits)))

    def test_schema_rejects_unbounded_geometry_and_unknown_fields(self) -> None:
        bad_coordinate = copy.deepcopy(FIXTURE)
        bad_coordinate["rooms"][0]["anchor"]["x"] = 1000001
        with self.assertRaises(ValidationError):
            Draft202012Validator(SCHEMA).validate(bad_coordinate)
        unknown = copy.deepcopy(FIXTURE)
        unknown["model_mesh_url"] = "https://attacker.invalid/mesh.gltf"
        with self.assertRaises(ValidationError):
            Draft202012Validator(SCHEMA).validate(unknown)

    def test_negative_quota_breach_is_rejected(self) -> None:
        self.assertIn("room quota", " ".join(semantic_errors(FIXTURE, {"max_rooms": 1, "max_cells": 64})))


if __name__ == "__main__":
    unittest.main()
