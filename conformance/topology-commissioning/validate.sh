#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
PYTHON="${NOEMA_VALIDATION_VENV:-$ROOT/.venv}/bin/python"
if [[ ! -x "$PYTHON" ]]; then PYTHON="$(command -v python3)"; fi
"$PYTHON" - "$ROOT" <<'PY'
import copy
import hashlib
import json
import math
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource


def strict_json_loads(text):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("duplicate JSON member: " + key)
            result[key] = value
        return result
    def invalid_constant(value):
        raise ValueError("non-I-JSON numeric constant: " + value)
    value = json.loads(text, object_pairs_hook=pairs, parse_constant=invalid_constant)
    def check(value):
        if isinstance(value, str):
            value.encode("utf-8", errors="strict")
        elif isinstance(value, int) and not isinstance(value, bool):
            if abs(value) > 9007199254740991:
                raise ValueError("integer outside interoperable I-JSON range")
        elif isinstance(value, float):
            if not math.isfinite(value):
                raise ValueError("non-finite I-JSON number")
        elif isinstance(value, dict):
            for key, child in value.items():
                check(key)
                check(child)
        elif isinstance(value, list):
            for child in value:
                check(child)
    check(value)
    return value


root = Path(sys.argv[1])
examples = root / "conformance/topology-commissioning/examples"
catalog_examples = root / "examples/catalog"
schema = strict_json_loads((root / "specs/resident-built-topology.schema.json").read_text())
world_event_schema = strict_json_loads((root / "specs/world-event.schema.json").read_text())
base_main_02_path = root / "conformance/topology-commissioning/baseline/event-types.0.2.base-main.json"
base_main_02_bytes = base_main_02_path.read_bytes()
base_main_02_blob_sha = hashlib.sha1(
    b"blob " + str(len(base_main_02_bytes)).encode("ascii") + b"\0" + base_main_02_bytes
).hexdigest()
if base_main_02_blob_sha != "e1cf6a4b49fa1266864f3a21d513ff110094fdbf":
    raise SystemExit("CLEAN_BASE_MAIN_0_2_BLOB_MISMATCH")
event_types_02 = strict_json_loads(base_main_02_bytes.decode("utf-8"))
event_types_04 = strict_json_loads((root / "specs/event-types.0.4.json").read_text())
template_catalog_schema = strict_json_loads((root / "specs/topology-template-catalog-1.schema.json").read_text())
cost_catalog_schema = strict_json_loads((root / "specs/topology-cost-catalog-1.schema.json").read_text())
template_catalog = strict_json_loads((root / "specs/topology-template-catalog-1.json").read_text())
cost_catalog = strict_json_loads((root / "specs/topology-cost-catalog-1.json").read_text())
catalog_02 = strict_json_loads((root / "specs/event-catalog-0.2.schema.json").read_text())
catalog_04 = strict_json_loads((root / "specs/event-catalog-0.4.schema.json").read_text())
catalog_registry = strict_json_loads((root / "specs/event-catalog-registry.json").read_text())
service_registry = strict_json_loads((root / "specs/facility-service-registry.json").read_text())
service_contract_path = root / "specs/facility-services/portable-item-repair-1.0.json"
service_contract = strict_json_loads(service_contract_path.read_text())
service_digest = hashlib.sha256(service_contract_path.read_bytes()).hexdigest()
admitted_services = {
    row["service_contract_id"]: row["service_contract_digest"]
    for row in service_registry["admitted"]
}
for document in (schema, world_event_schema, event_types_02, event_types_04, catalog_02, catalog_04, template_catalog_schema, cost_catalog_schema):
    Draft202012Validator.check_schema(document)
registry = Registry()
for document in (world_event_schema, event_types_02, event_types_04, catalog_02, catalog_04, template_catalog_schema, cost_catalog_schema, schema):
    registry = registry.with_resource(document["$id"], Resource.from_contents(document))
validator = Draft202012Validator(schema, registry=registry, format_checker=FormatChecker())
catalog_validator_02 = Draft202012Validator(catalog_02, registry=registry, format_checker=FormatChecker())
catalog_validator_04 = Draft202012Validator(catalog_04, registry=registry, format_checker=FormatChecker())



class ConformanceError(Exception):
    def __init__(self, code):
        super().__init__(code)
        self.code = code


def require(condition, code):
    if not condition:
        raise ConformanceError(code)


def jcs_bytes(value):
    # RFC 8785 JCS for Noema's replay subset (fixed-point integer quantities).
    # JCS orders names by UTF-16 code units, which differs from Unicode scalar
    # ordering for some supplementary-plane keys.
    def encode(v):
        if v is None:
            return "null"
        if v is True:
            return "true"
        if v is False:
            return "false"
        if isinstance(v, str):
            return json.dumps(v, ensure_ascii=False, separators=(",", ":"))
        if isinstance(v, int):
            require(abs(v) <= 9007199254740991, "JCS_UNSAFE_INTEGER")
            return str(v)
        if isinstance(v, float):
            raise ConformanceError("JCS_NON_INTEGER_REPLAY_NUMBER")
        if isinstance(v, list):
            return "[" + ",".join(encode(child) for child in v) + "]"
        if isinstance(v, dict):
            require(all(isinstance(key, str) for key in v), "JCS_NON_STRING_OBJECT_KEY")
            ordered = sorted(v, key=lambda key: key.encode("utf-16-be", errors="strict"))
            return "{" + ",".join(
                json.dumps(key, ensure_ascii=False) + ":" + encode(v[key])
                for key in ordered
            ) + "}"
        raise ConformanceError("JCS_UNSUPPORTED_I_JSON_VALUE")
    try:
        return encode(value).encode("utf-8", errors="strict")
    except UnicodeError as error:
        raise ConformanceError("JCS_INVALID_UNICODE") from error


def jcs_sha256(value):
    return "sha256:" + hashlib.sha256(jcs_bytes(value)).hexdigest()


def refresh_project_content_binding(data):
    project = data["project"]
    payload = data["event"]["payload"]
    for subject in (project, payload, payload.get("project_after", {})):
        for kind in ("proposal", "design"):
            if kind in subject:
                subject[kind + "_digest"] = jcs_sha256(subject[kind])
    if "proposal" in payload and "design" in payload:
        for kind in ("proposal", "design"):
            canonical = jcs_bytes(payload[kind])
            payload[kind + "_canonical_json"] = canonical.decode("utf-8")
            payload[kind + "_canonical_bytes"] = len(canonical)
    data["event"]["digest"] = jcs_sha256(
        {key: value for key, value in data["event"].items() if key != "digest"}
    )


SCHEMA_BUNDLE_DIGEST = jcs_sha256({
    "canonicalization_version": "noema-cjson-jcs-digest/v1",
    "hash_algorithm": "sha256",
    "contract_schema": schema,
    "event_types_schema": event_types_04,
    "template_catalog_schema": template_catalog_schema,
    "cost_catalog_schema": cost_catalog_schema,
    "template_catalog": template_catalog,
    "cost_catalog": cost_catalog,
})

template_validator = Draft202012Validator(template_catalog_schema)
cost_validator = Draft202012Validator(cost_catalog_schema)
template_validator.validate(template_catalog)
cost_validator.validate(cost_catalog)
template_by_id = {p["template_id"]: p for p in template_catalog["profiles"]}
cost_by_id = {p["cost_profile_id"]: p for p in cost_catalog["profiles"]}
require(len(template_by_id) == len(template_catalog["profiles"]), "DUPLICATE_TEMPLATE_PROFILE_ID")
require(len(cost_by_id) == len(cost_catalog["profiles"]), "DUPLICATE_COST_PROFILE_ID")

def verify_template_profile(profile):
    subject = {key: value for key, value in profile.items() if key != "digest"}
    require(profile["digest"] == jcs_sha256(subject), "TEMPLATE_PROFILE_DIGEST_MISMATCH")
    return profile

def verify_cost_profile(profile):
    subject = {key: value for key, value in profile.items() if key != "digest"}
    require(profile["digest"] == jcs_sha256(subject), "COST_PROFILE_DIGEST_MISMATCH")
    lines = profile["lines"]
    require(len(lines) <= profile["max_lines"], "COST_PROFILE_MAX_LINES_EXCEEDED")
    keys = [(line["task_id"], line["resource_id"]) for line in lines]
    require(len(keys) == len(set(keys)), "DUPLICATE_COST_TASK_RESOURCE_LINE")
    totals = {}
    resource_totals = {}
    for line in lines:
        key = (line["task_id"], line["resource_id"])
        totals[key] = totals.get(key, 0) + line["amount"]
        require(totals[key] <= 1_000_000, "COST_TASK_AGGREGATE_EXCEEDS_RESERVED_CAP")
        resource_totals[line["resource_id"]] = resource_totals.get(line["resource_id"], 0) + line["amount"]
        require(resource_totals[line["resource_id"]] <= 1_000_000,
                "COST_PROFILE_RESOURCE_RESERVATION_CAP_EXCEEDED")
    return profile

for profile in template_by_id.values(): verify_template_profile(profile)
for profile in cost_by_id.values(): verify_cost_profile(profile)

require(template_catalog["status"] == "DRAFT_UNACCEPTED"
        and cost_catalog["status"] == "DRAFT_UNACCEPTED",
        "DRAFT_CATALOG_ADMITTED")

# Negative catalog vectors: structural bounds, canonical content identity,
# duplicate task/resource lines, and settlement beyond the funded reservation.
bad_template = copy.deepcopy(template_catalog["profiles"][0])
bad_template["footprint"]["max_width"] = 65
require(bool(list(template_validator.iter_errors({"catalog_version": "topology-template-catalog/1",
    "status": "DRAFT_UNACCEPTED", "profiles": [bad_template]}))),
    "TEMPLATE_FOOTPRINT_BOUND_NOT_ENFORCED")
bad_template_digest = copy.deepcopy(template_catalog["profiles"][0])
bad_template_digest["limits"]["areas"] += 1
try:
    verify_template_profile(bad_template_digest)
except ConformanceError as error:
    require(error.code == "TEMPLATE_PROFILE_DIGEST_MISMATCH", "TEMPLATE_DIGEST_VECTOR_MISMATCH")
else:
    raise SystemExit("tampered template profile digest accepted")
bad_cost_duplicate = copy.deepcopy(cost_catalog["profiles"][0])
bad_cost_duplicate["lines"].append(copy.deepcopy(bad_cost_duplicate["lines"][0]))
bad_cost_duplicate["digest"] = jcs_sha256({k:v for k,v in bad_cost_duplicate.items() if k != "digest"})
try:
    verify_cost_profile(bad_cost_duplicate)
except ConformanceError as error:
    require(error.code == "DUPLICATE_COST_TASK_RESOURCE_LINE", "DUPLICATE_COST_LINE_VECTOR_MISMATCH")
else:
    raise SystemExit("duplicate cost task/resource line accepted")
bad_cost_digest = copy.deepcopy(cost_catalog["profiles"][0])
bad_cost_digest["lines"][0]["amount"] += 1
try:
    verify_cost_profile(bad_cost_digest)
except ConformanceError as error:
    require(error.code == "COST_PROFILE_DIGEST_MISMATCH", "COST_DIGEST_VECTOR_MISMATCH")
else:
    raise SystemExit("tampered cost profile digest accepted")

bad_cost_line_limit = copy.deepcopy(cost_catalog["profiles"][0])
bad_cost_line_limit["lines"].append({
    "resource_id": "resource.wood", "amount": 1, "task_id": "task.roof"
})
bad_cost_line_limit["max_lines"] = 1
bad_cost_line_limit["digest"] = jcs_sha256({k:v for k,v in bad_cost_line_limit.items() if k != "digest"})
cost_validator.validate({"catalog_version": "topology-cost-catalog/1",
                         "status": "DRAFT_UNACCEPTED", "profiles": [bad_cost_line_limit]})
try:
    verify_cost_profile(bad_cost_line_limit)
except ConformanceError as error:
    require(error.code == "COST_PROFILE_MAX_LINES_EXCEEDED", "COST_MAX_LINES_VECTOR_MISMATCH")
else:
    raise SystemExit("cost profile max_lines lower than line count accepted")

# Deterministic contract oracle for reservation lifecycle conservation. This is
# fixture-level semantics, not evidence of an implemented runtime reducer.
def settle_reservation(initial, consume, retries=0, terminal=False):
    state = {resource: {"reserved": amount, "remaining": amount, "consumed": 0, "released": 0}
             for resource, amount in initial.items()}
    applied = set()
    for action_id, resource, amount in consume:
        if action_id in applied:
            continue
        require(resource in state, "UNKNOWN_RESERVED_RESOURCE")
        item = state[resource]
        require(amount >= 0 and item["consumed"] + amount <= item["reserved"],
                "TASK_CONSUMPTION_EXCEEDS_RESERVED_AMOUNT")
        require(amount <= item["remaining"], "RESERVATION_REMAINING_UNDERFLOW")
        item["consumed"] += amount
        item["remaining"] -= amount
        applied.add(action_id)
    for _ in range(retries):
        for action_id, resource, amount in consume:
            if action_id in applied:
                continue
            state[resource]["consumed"] += amount
            applied.add(action_id)
    if terminal:
        for item in state.values():
            item["released"] = item["reserved"] - item["consumed"]
            item["remaining"] = 0
    for item in state.values():
        require(item["reserved"] == item["consumed"] + item["released"] + item["remaining"],
                "RESERVATION_CONSERVATION_FAILED")
    return state

partial = settle_reservation({"resource.steel": 5}, [("settle-1", "resource.steel", 2)])
require(partial["resource.steel"] == {"reserved": 5, "remaining": 3, "consumed": 2, "released": 0},
        "PARTIAL_SETTLEMENT_VECTOR_FAILED")
retry = settle_reservation({"resource.steel": 5}, [("settle-1", "resource.steel", 2)], retries=2)
require(retry == partial, "IDEMPOTENT_SETTLEMENT_RETRY_VECTOR_FAILED")
cancelled = settle_reservation({"resource.steel": 5}, [("settle-1", "resource.steel", 2)], terminal=True)
require(cancelled["resource.steel"] == {"reserved": 5, "remaining": 0, "consumed": 2, "released": 3},
        "TERMINAL_RELEASE_VECTOR_FAILED")
failed = settle_reservation({"resource.steel": 5}, [], terminal=True)
require(failed["resource.steel"] == {"reserved": 5, "remaining": 0, "consumed": 0, "released": 5},
        "FAILURE_RELEASE_VECTOR_FAILED")
def validate_consumption(reserved, consumed):
    require(0 <= consumed <= reserved, "TASK_CONSUMPTION_EXCEEDS_RESERVED_AMOUNT")
validate_consumption(2, 2)
try:
    validate_consumption(2, 3)
except ConformanceError as error:
    require(error.code == "TASK_CONSUMPTION_EXCEEDS_RESERVED_AMOUNT", "OVER_RESERVED_CONSUMPTION_VECTOR_MISMATCH")
else:
    raise SystemExit("task consumption above reservation accepted")

require(jcs_bytes({"\ue000": 1, "\U00010000": 2})
        == '{"\U00010000":2,"\ue000":1}'.encode("utf-8"),
        "JCS_UTF16_KEY_ORDER_VECTOR_FAILED")
require(jcs_bytes({"n": [-9007199254740991, 0, 9007199254740991]})
        == b'{"n":[-9007199254740991,0,9007199254740991]}',
        "JCS_INTEGER_SERIALIZATION_VECTOR_FAILED")
require(jcs_bytes({"s": "quote\\\" slash/ line\\n"})
        == b'{"s":"quote\\\\\\\" slash/ line\\\\n"}',
        "JCS_STRING_ESCAPE_VECTOR_FAILED")
try:
    strict_json_loads('{"key":1,"key":2}')
except ValueError:
    pass
else:
    raise SystemExit("duplicate JSON member accepted by I-JSON parser")
try:
    strict_json_loads('{"key":NaN}')
except ValueError:
    pass
else:
    raise SystemExit("non-finite JSON number accepted by I-JSON parser")

case_table = (root / "conformance/topology-commissioning/README.md").read_text()
case_ids = re.findall(r"^\|\s*(T[0-9]{2})\s*\|", case_table, re.MULTILINE)
require(len(case_ids) == len(set(case_ids)), "DUPLICATE_CONFORMANCE_CASE_ID")
require(case_ids == [f"T{i:02d}" for i in range(1, 35)],
        "NONCONTIGUOUS_CONFORMANCE_CASE_IDS")


require(set(service_registry) == {"schema_version", "status", "admitted", "proposals"}
        and service_registry["schema_version"] == "noema.facility-service-registry/1"
        and service_registry["status"] == "DRAFT_UNACCEPTED"
        and service_registry["admitted"] == [],
        "FACILITY_SERVICE_CATALOG_UNEXPECTEDLY_ADMITTED")
require(service_contract["status"] == "DRAFT_UNACCEPTED"
        and service_contract["service_contract_id"] == "service.portable-item-repair:1"
        and service_contract["effect"]["condition_delta"] == 35,
        "FACILITY_SERVICE_PROPOSAL_INVALID")
proposal_rows = {row["service_contract_id"]: row for row in service_registry["proposals"]}
catalog_proposal = next(row for row in catalog_registry["proposals"] if row["catalog_version"] == "event-catalog/0.4")
require(catalog_proposal["type_count"] == 38, "CANDIDATE_0_4_REGISTRY_TYPE_COUNT")
proposal_row = proposal_rows.get(service_contract["service_contract_id"])
require(proposal_row is not None, "FACILITY_SERVICE_PROPOSAL_MISSING")
require(proposal_row.get("service_contract_id") == service_contract["service_contract_id"], "FACILITY_SERVICE_PROPOSAL_ID_MISMATCH")
if proposal_row.get("service_contract_digest") != service_digest:
    print(f"facility proposal digest mismatch: registered={proposal_row.get('service_contract_digest')} computed={service_digest} bytes={len(service_contract_path.read_bytes())}", file=sys.stderr)
    raise ConformanceError("FACILITY_SERVICE_PROPOSAL_DIGEST_MISMATCH")
require(proposal_row.get("status") == "DRAFT_UNACCEPTED", "FACILITY_SERVICE_PROPOSAL_STATUS_MISMATCH")
require(proposal_row.get("spec_path") == "specs/facility-services/portable-item-repair-1.0.json", "FACILITY_SERVICE_PROPOSAL_PATH_MISMATCH")
service_effect = strict_json_loads((examples / "valid-portable-item-repair-effect.json").read_text())
expected_effect, request = service_effect["expected"], service_effect["request"]
require(service_effect["service_contract_id"] == service_contract["service_contract_id"]
        and service_effect["service_contract_digest"] == service_digest,
        "SERVICE_EFFECT_CONTRACT_PIN_MISMATCH")
require(request["condition_before"] < request["max_condition"]
        and expected_effect["condition_after"] == min(
            request["max_condition"],
            request["condition_before"] + service_contract["effect"]["condition_delta"],
        ),
        "SERVICE_EFFECT_CONDITION_MISMATCH")
cost = service_contract["cost"]
storage_after = min(
    request["effective_storage_capacity"],
    max(0, int(request["budget_before"]["storage"]))
    + cost["generic_cargo_lots_consumed"],
)
require(expected_effect["budget_after"] == {
    "energy": request["budget_before"]["energy"] - cost["energy"],
    "compute": request["budget_before"]["compute"] - cost["compute"],
    "storage": storage_after,
} and expected_effect["generic_cargo_lots_after"]
        == request["generic_cargo_lots_before"] - cost["generic_cargo_lots_consumed"],
        "SERVICE_EFFECT_RESOURCE_MISMATCH")
require(request["principal_id"] == request["item_owner"], "SERVICE_ACTOR_MUST_OWN_TARGET")
bindings = {
    "$principal_id": request["principal_id"],
    "$target_item_id": request["target_item_id"],
    "$condition_after": expected_effect["condition_after"],
}
def resolve_service_template(value):
    if isinstance(value, dict):
        return {key: resolve_service_template(item) for key, item in value.items()}
    if isinstance(value, list):
        return [resolve_service_template(item) for item in value]
    if isinstance(value, str) and value in bindings:
        return bindings[value]
    return value

contract_events = [
    {
        "sequence": index,
        "event_type": event["event_type"],
        "payload": resolve_service_template(event["payload"]),
    }
    for index, event in enumerate(service_contract["event_sequence"], start=1)
]
require(expected_effect["events"] == contract_events, "SERVICE_EFFECT_EVENT_MISMATCH")

# Catalog proposal admission and compatibility checks. Candidate schemas are
# validated directly for review, but the live negotiation registry remains closed.
def registered_catalog(version):
    for row in catalog_registry["registered"]:
        if row["catalog_version"] == version and row["status"] == "REGISTERED":
            return row
    return None


class CatalogAdmissionError(Exception):
    pass


def resolve_live_catalog(version):
    if registered_catalog(version):
        return version
    if any(row["catalog_version"] == version for row in catalog_registry["reserved"]):
        raise CatalogAdmissionError("RESERVED_UNREGISTERED")
    if any(row["catalog_version"] == version for row in catalog_registry["proposals"]):
        raise CatalogAdmissionError("DRAFT_UNACCEPTED")
    raise CatalogAdmissionError("UNKNOWN_CATALOG")


require(len(event_types_02["allOf"][1]["oneOf"]) == 32, "BASELINE_0_2_TYPE_COUNT_CHANGED")
require(len(event_types_04["allOf"][1]["oneOf"]) == 38, "CANDIDATE_0_4_TYPE_COUNT")
require(len(event_types_04["x-noema-event-types"]) == 38,
        "CANDIDATE_0_4_REDUCER_METADATA_COUNT")
require(event_types_04["allOf"][0] == event_types_02["allOf"][0],
        "V0_2_ENVELOPE_BINDING_CHANGED")
require(event_types_04["allOf"][1]["oneOf"][:32] == event_types_02["allOf"][1]["oneOf"],
        "V0_2_EVENT_BINDING_ORDER_OR_BYTES_CHANGED")
for variant in event_types_02["allOf"][1]["oneOf"]:
    require(variant in event_types_04["allOf"][1]["oneOf"], "V0_2_EVENT_BINDING_CHANGED:" + variant.get("title", "unknown"))
for name, definition in event_types_02["$defs"].items():
    require(event_types_04["$defs"].get(name) == definition, "V0_2_PAYLOAD_DEFINITION_CHANGED:" + name)
require(
    event_types_04["x-noema-event-types"][:32] == event_types_02["x-noema-event-types"],
    "V0_2_EVENT_METADATA_CHANGED",
)
require(
    {row["eventType"] for row in event_types_04["x-noema-event-types"][32:]}
    == {"TOPOLOGY_PROJECT_PROPOSED", "TOPOLOGY_PROJECT_STATE_CHANGED",
        "TOPOLOGY_PROJECT_REVISED", "TOPOLOGY_RESERVATION_SETTLED",
        "TOPOLOGY_VALIDATION_RECORDED", "TOPOLOGY_COMMISSIONED"},
    "CANDIDATE_0_4_TOPOLOGY_REDUCER_METADATA_SET",
)
for name in ("id", "digest"):
    require(event_types_04["$defs"][name] == schema["$defs"][name],
            "SHARED_TOPOLOGY_SCALAR_DEFINITION_MISMATCH:" + name)
require(
    schema["$defs"]["event"]["allOf"][1].get("$ref")
    == "https://specs.noema.dev/event-types.0.4.json#/$defs/topology_event",
    "TOPOLOGY_CONTRACT_BINDINGS_NOT_SHARED",
)
registry_candidate = next(
    row for row in catalog_registry["proposals"]
    if row["catalog_version"] == "event-catalog/0.4"
)
require(
    registry_candidate["status"] == "DRAFT_UNACCEPTED"
    and registry_candidate["live_negotiation_allowed"] is False,
    "DRAFT_CATALOG_ADMITTED_FOR_LIVE_NEGOTIATION",
)
unsupported_case = strict_json_loads(
    (catalog_examples / "unsupported-event-catalog-0.3.json").read_text()
)
try:
    resolve_live_catalog(unsupported_case["requested_catalog"])
except CatalogAdmissionError as error:
    require(error.args[0] == unsupported_case["expected_admission"].removeprefix("REJECT_"),
            "RESERVED_0_3_REJECTION_REASON_MISMATCH")
else:
    raise SystemExit("reserved event-catalog/0.3 was admitted")
try:
    resolve_live_catalog("event-catalog/0.4")
except CatalogAdmissionError as error:
    require(error.args[0] == "DRAFT_UNACCEPTED", "DRAFT_0_4_REJECTION_REASON_MISMATCH")
else:
    raise SystemExit("draft event-catalog/0.4 was admitted for live negotiation")

candidate_events_fixture = strict_json_loads(
    (catalog_examples / "valid-event-catalog-0.4-topology-events.json").read_text()
)
require(
    candidate_events_fixture["candidate_catalog"] == "event-catalog/0.4"
    and candidate_events_fixture["status"] == "DRAFT_UNACCEPTED",
    "CATALOG_FIXTURE_NOT_MARKED_DRAFT",
)
catalog_event_count = 0
topology_event_types = {
    "TOPOLOGY_PROJECT_PROPOSED",
    "TOPOLOGY_PROJECT_STATE_CHANGED",
    "TOPOLOGY_PROJECT_REVISED",
    "TOPOLOGY_RESERVATION_SETTLED",
    "TOPOLOGY_VALIDATION_RECORDED",
    "TOPOLOGY_COMMISSIONED",
}
observed_types = [event["event_type"] for event in candidate_events_fixture["validation_samples"]]
expected_types = [
    "TRADE_CANCELLED",
    "TOPOLOGY_PROJECT_PROPOSED",
    "TOPOLOGY_PROJECT_STATE_CHANGED",
    "TOPOLOGY_RESERVATION_SETTLED",
    "TOPOLOGY_VALIDATION_RECORDED",
    "TOPOLOGY_COMMISSIONED",
    "TOPOLOGY_PROJECT_REVISED",
]
require(observed_types == expected_types, "CATALOG_FIXTURE_EVENT_SET_MISMATCH")
require(
    [event_type for event_type in observed_types if event_type not in topology_event_types]
    == ["TRADE_CANCELLED"],
    "CATALOG_FIXTURE_LEGACY_EVENT_MISMATCH",
)
require(
    [event_type for event_type in observed_types if event_type in topology_event_types]
    == expected_types[1:],
    "CATALOG_FIXTURE_TOPOLOGY_EVENT_SET_MISMATCH",
)
legacy_event_count = 0
for catalog_event in candidate_events_fixture["validation_samples"]:
    catalog_validator_04.validate(catalog_event)
    require(catalog_event["digest"] == jcs_sha256(
                {key: value for key, value in catalog_event.items() if key != "digest"}),
            "CANDIDATE_EVENT_DIGEST_MISMATCH")
    catalog_event_count += 1
    if catalog_event["event_type"] in topology_event_types:
        require(catalog_event["payload"]["schema_digest"] == SCHEMA_BUNDLE_DIGEST,
                "CANDIDATE_SCHEMA_DIGEST_MISMATCH")
        require(bool(list(catalog_validator_02.iter_errors(catalog_event))),
                "0_2_ACCEPTED_TOPOLOGY_EVENT:" + catalog_event["event_type"])
    else:
        catalog_validator_02.validate(catalog_event)
        legacy_event_count += 1
require(len(topology_event_types) == 6 and catalog_event_count == 7 and legacy_event_count >= 1,
        "CATALOG_FIXTURE_COVERAGE")

PROJECT_STATE_TRANSITIONS = {
    "PROPOSED": {"AUTHORIZED", "REJECTED", "CANCELLED", "BLOCKED", "FAILED"},
    "AUTHORIZED": {"FUNDED", "REJECTED", "CANCELLED", "BLOCKED", "FAILED"},
    "FUNDED": {"IN_PROGRESS", "CANCELLED", "BLOCKED", "FAILED"},
    "IN_PROGRESS": {"VALIDATING", "CANCELLED", "BLOCKED", "FAILED"},
    "VALIDATING": {"IN_PROGRESS", "CANCELLED", "BLOCKED", "FAILED"},
    "BLOCKED": {"PROPOSED", "AUTHORIZED", "FUNDED", "IN_PROGRESS", "VALIDATING",
                "REJECTED", "CANCELLED", "FAILED"},
}
PROJECT_TERMINAL_STATES = {"COMMISSIONED", "REJECTED", "CANCELLED", "FAILED"}
PROJECT_RESUMABLE_STATES = {"PROPOSED", "AUTHORIZED", "FUNDED", "IN_PROGRESS", "VALIDATING"}


def validate_project_transition(payload, project):
    source, target = payload["from_state"], payload["to_state"]
    require(target in PROJECT_STATE_TRANSITIONS.get(source, set()),
            "ILLEGAL_PROJECT_STATE_TRANSITION")
    blocked_from = payload.get("blocked_from_state")
    if target == "BLOCKED":
        require(source != "BLOCKED" and blocked_from == source,
                "BLOCKED_SOURCE_STAGE_MISMATCH")
    elif source == "BLOCKED":
        require(blocked_from in PROJECT_RESUMABLE_STATES,
                "BLOCKED_RESUME_STAGE_MISSING")
        if target in PROJECT_RESUMABLE_STATES:
            require(target == blocked_from, "BLOCKED_RESUME_STAGE_MISMATCH")
        else:
            require(target in {"REJECTED", "CANCELLED", "FAILED"},
                    "INVALID_BLOCKED_RESOLUTION")
    else:
        require(blocked_from is None, "UNEXPECTED_BLOCKED_SOURCE_STAGE")
    require(payload["topology_revision_before"] == payload["topology_revision_after"],
            "STATE_TRANSITION_CHANGED_TOPOLOGY")
    require(payload["project_revision"] == payload["project_revision_before"] + 1
            and payload["project_revision"] == payload["transition_revision"],
            "TRANSITION_REVISION_MISMATCH")
    require(project["revision"] == payload["project_revision"]
            and project["state"] == target,
            "PROJECT_TRANSITION_RESULT_MISMATCH")
    require(project["expected_topology_revision"] == payload["topology_revision_after"],
            "PROJECT_TRANSITION_TOPOLOGY_MISMATCH")
    if target == "BLOCKED":
        require(project.get("blocked_from_state") == source,
                "BLOCKED_PROJECT_STAGE_MISMATCH")
    else:
        require("blocked_from_state" not in project,
                "BLOCKED_STAGE_NOT_CLEARED")


def verify_project_transition_matrix():
    def payload(source, target, blocked_from=None):
        value = {
            "from_state": source, "to_state": target,
            "project_revision_before": 1, "project_revision": 2, "transition_revision": 2,
            "topology_revision_before": 4, "topology_revision_after": 4,
        }
        if blocked_from is not None:
            value["blocked_from_state"] = blocked_from
        return value

    def project(target, blocked_from=None):
        value = {"revision": 2, "state": target, "expected_topology_revision": 4}
        if blocked_from is not None:
            value["blocked_from_state"] = blocked_from
        return value

    def accepted(source, target, blocked_from=None):
        validate_project_transition(payload(source, target, blocked_from),
                                    project(target, source if target == "BLOCKED" else None))
    def rejected(source, target, code, blocked_from=None):
        try:
            validate_project_transition(payload(source, target, blocked_from), project(target))
        except ConformanceError as error:
            require(error.code == code, "TRANSITION_WRONG_REJECTION:" + error.code)
        else:
            raise SystemExit("invalid project transition accepted: " + source + " -> " + target)

    accepted("PROPOSED", "AUTHORIZED")
    accepted("AUTHORIZED", "BLOCKED", "AUTHORIZED")
    accepted("BLOCKED", "AUTHORIZED", "AUTHORIZED")
    rejected("PROPOSED", "IN_PROGRESS", "ILLEGAL_PROJECT_STATE_TRANSITION")
    rejected("PROPOSED", "COMMISSIONED", "ILLEGAL_PROJECT_STATE_TRANSITION")
    rejected("BLOCKED", "IN_PROGRESS", "BLOCKED_RESUME_STAGE_MISMATCH", "AUTHORIZED")
    rejected("COMMISSIONED", "FAILED", "ILLEGAL_PROJECT_STATE_TRANSITION")
    return 7


for catalog_event in candidate_events_fixture["validation_samples"]:
    if catalog_event["event_type"] == "TOPOLOGY_PROJECT_STATE_CHANGED":
        transition = catalog_event["payload"]
        transition_project = {
            "revision": transition["project_revision"],
            "state": transition["to_state"],
            "expected_topology_revision": transition["topology_revision_after"],
        }
        validate_project_transition(transition, transition_project)


def validate_semantics(data):
    principal = data["principal"]
    require(principal["principal_type"] == "AgentPlayer", "NO_PLAYER_MUTATION_SCOPE")
    event = data["event"]
    project = data["project"]
    payload = event["payload"]
    require(event["digest"] == jcs_sha256(
                {key: value for key, value in event.items() if key != "digest"}),
            "EVENT_DIGEST_MISMATCH")
    if event["event_type"].startswith("TOPOLOGY_"):
        require(payload["schema_digest"] == SCHEMA_BUNDLE_DIGEST,
                "SCHEMA_DIGEST_MISMATCH")
    if event["event_type"] == "TOPOLOGY_PROJECT_PROPOSED":
        for kind in ("proposal", "design"):
            value = payload[kind]
            canonical = jcs_bytes(value).decode("utf-8")
            require(payload[kind + "_canonical_json"] == canonical,
                    kind.upper() + "_CANONICAL_BYTES_MISMATCH")
            require(payload[kind + "_canonical_bytes"] == len(canonical.encode("utf-8")),
                    kind.upper() + "_CANONICAL_LENGTH_MISMATCH")
            require(payload[kind + "_digest"] == jcs_sha256(value)
                    and project[kind + "_digest"] == payload[kind + "_digest"],
                    kind.upper() + "_DIGEST_MISMATCH")
    require(
        payload["project_id"] == project["project_id"]
        and payload["project_revision"] == project["revision"],
        "PROJECT_EVENT_BINDING_MISMATCH",
    )
    require(event["world_id"] == project["world_id"], "PROJECT_WORLD_MISMATCH")
    require(
        payload["template_id"] == project["template_id"]
        and payload["template_version"] == project["template_version"]
        and payload["template_digest"] == project["template_digest"],
        "PROJECT_TEMPLATE_PIN_MISMATCH",
    )
    require(
        payload["cost_profile_id"] == project["cost_profile_id"]
        and payload["cost_profile_digest"] == project["cost_profile_digest"],
        "PROJECT_COST_PIN_MISMATCH",
    )
    template_profile = template_by_id.get(project["template_id"])
    cost_profile = cost_by_id.get(project["cost_profile_id"])
    require(template_profile is not None
            and template_profile["version"] == project["template_version"]
            and template_profile["digest"] == project["template_digest"],
            "TEMPLATE_CATALOG_REFERENCE_MISMATCH")
    require(cost_profile is not None
            and cost_profile["version"] == "1.0.0"
            and cost_profile["digest"] == project["cost_profile_digest"],
            "COST_CATALOG_REFERENCE_MISMATCH")
    design = project["design"]
    limits = template_profile["limits"]
    require(len(design["areas"]) <= limits["areas"]
            and len(design["edges"]) <= limits["edges"]
            and len(design["ports"]) <= limits["ports"],
            "TEMPLATE_CATALOG_TOPOLOGY_LIMIT_EXCEEDED")
    for item in design["areas"]:
        place = item["placement"]
        width, depth = place["footprint_width"], place["footprint_depth"]
        if place["rotation_quarters"] % 2:
            width, depth = depth, width
        require(width <= template_profile["footprint"]["max_width"]
                and depth <= template_profile["footprint"]["max_depth"],
                "TEMPLATE_CATALOG_FOOTPRINT_EXCEEDED")
    for entity in data.get("topology_delta", {}).get("areas", []) + data.get("topology_delta", {}).get("facilities", []):
        ref = template_by_id.get(entity.get("template_id"))
        require(ref is not None and entity.get("template_version") == ref["version"]
                and entity.get("template_digest") == ref["digest"],
                "TEMPLATE_ENTITY_CATALOG_REFERENCE_MISMATCH")
        if "capacity" in entity:
            require(entity["capacity"] <= ref["limits"]["capacity"],
                    "TEMPLATE_CATALOG_CAPACITY_EXCEEDED")
        if "strategic_roles" in entity:
            require(set(entity["strategic_roles"]) <= set(ref["allowed_roles"]),
                    "TEMPLATE_CATALOG_ROLE_NOT_ALLOWED")
    for edge in data.get("topology_delta", {}).get("edges", []):
        ref = cost_by_id.get(edge.get("cost_profile_id"))
        require(ref is not None and edge.get("cost_profile_digest") == ref["digest"],
                "EDGE_COST_CATALOG_REFERENCE_MISMATCH")
    if event["event_type"] == "TOPOLOGY_PROJECT_STATE_CHANGED":
        validate_project_transition(payload, project)
    if event["event_type"] == "TOPOLOGY_COMMISSIONED":
        require(payload["from_project_state"] == "VALIDATING",
                "COMMISSION_NOT_FROM_VALIDATING")
        require(payload["project_revision"] == payload["project_revision_before"] + 1,
                "COMMISSION_PROJECT_REVISION_NOT_INCREMENTED")
    if event["event_type"] == "TOPOLOGY_PROJECT_PROPOSED":
        require(payload["proposal_digest"] == project["proposal_digest"],
                "PROPOSAL_DIGEST_MISMATCH")
    delta = data["topology_delta"]
    require(
        all(area["world_id"] == project["world_id"] for area in delta["areas"]),
        "AREA_WORLD_MISMATCH",
    )
    for root_key, delta_key, id_key in (
        ("area", "areas", "area_id"),
        ("port", "ports", "port_id"),
        ("edge", "edges", "edge_id"),
        ("facility", "facilities", "facility_id"),
    ):
        if root_key in data:
            matches = [
                entity for entity in delta[delta_key]
                if entity.get(id_key) == data[root_key].get(id_key)
            ]
            require(len(matches) == 1 and matches[0] == data[root_key],
                    "TOPOLOGY_BUNDLE_DUPLICATE_MISMATCH")
    require(
        delta["base_topology_revision"] == payload["topology_revision_before"]
        and project["expected_topology_revision"] == delta["base_topology_revision"],
        "TOPOLOGY_REVISION_BINDING_MISMATCH",
    )
    if event["event_type"] == "TOPOLOGY_PROJECT_PROPOSED":
        require(payload["topology_revision_after"] == payload["topology_revision_before"],
                "PROPOSAL_CHANGED_TOPOLOGY_REVISION")
        require(event["actor_id"] == principal["principal_id"] == project["owner_player_id"],
                "ACTOR_OWNER_MISMATCH")
        require(project["state"] == "PROPOSED", "PROJECT_EVENT_STATE_MISMATCH")
    if event["event_type"] == "TOPOLOGY_COMMISSIONED":
        require(payload["project_after"] == project, "PROJECT_EVENT_SNAPSHOT_MISMATCH")
        require(project["state"] == "COMMISSIONED", "PROJECT_EVENT_STATE_MISMATCH")
        require(
            payload["topology_revision_after"] == payload["topology_revision_before"] + 1
            and payload["topology_revision"] == payload["topology_revision_after"],
            "TOPOLOGY_REVISION_NOT_INCREMENTED",
        )
        for area in delta["areas"]:
            require(area["state"] == "COMMISSIONED", "COMMISSION_ENTITY_STATE_MISMATCH")
        for edge in delta["edges"]:
            require(edge["state"] == "COMMISSIONED" and edge["traversal_state"] == "OPEN",
                    "COMMISSION_ENTITY_STATE_MISMATCH")
        for port in delta["ports"]:
            require(port["state"] == "COMMISSIONED", "COMMISSION_ENTITY_STATE_MISMATCH")
        for facility in delta["facilities"]:
            require(facility["state"] == "COMMISSIONED", "COMMISSION_ENTITY_STATE_MISMATCH")
    existing_areas = delta["existing_area_ids"]
    anchors = delta["accessible_anchor_area_ids"]
    require(len(existing_areas) == len(set(existing_areas)), "DUPLICATE_EXISTING_AREA_ID")
    require(set(anchors) <= set(existing_areas) and bool(anchors), "INVALID_ACCESSIBLE_ANCHOR")
    new_areas = delta["areas"]
    new_ids = [area["area_id"] for area in new_areas]
    require(not (set(new_ids) & set(existing_areas)), "EXISTING_AREA_ID_COLLISION")

    # Bind spatial projection to the immutable authoritative source snapshot.
    frame = delta["spatial_frame"]
    source = frame["source_snapshot"]
    if event["event_type"] == "TOPOLOGY_PROJECT_PROPOSED":
        require(payload["source_snapshot_id"] == source["snapshot_id"]
                and payload["source_snapshot_digest"] == source["snapshot_digest"],
                "SPATIAL_SNAPSHOT_DIGEST_MISMATCH")
        require(payload["spatial_frame_id"] == frame["frame_id"]
                and payload["spatial_frame_digest"] == frame["frame_digest"],
                "SPATIAL_FRAME_DIGEST_MISMATCH")
    snapshot_subject = {key: source[key] for key in (
        "snapshot_id", "world_id", "topology_revision", "area_placements"
    )}
    require(source["world_id"] == project["world_id"]
            and source["topology_revision"] == delta["base_topology_revision"],
            "SPATIAL_SNAPSHOT_REVISION_MISMATCH")
    require(source["snapshot_canonical_json"] == jcs_bytes(snapshot_subject).decode("utf-8"),
            "SPATIAL_SNAPSHOT_BYTES_MISMATCH")
    require(source["snapshot_digest"] == jcs_sha256(snapshot_subject),
            "SPATIAL_SNAPSHOT_DIGEST_MISMATCH")
    require(frame["frame_digest"] == jcs_sha256(
                {key: value for key, value in frame.items() if key != "frame_digest"}),
            "SPATIAL_FRAME_DIGEST_MISMATCH")
    source_rows = source["area_placements"]
    require({row["area_id"] for row in source_rows} == set(existing_areas),
            "SPATIAL_FRAME_AREA_SET_MISMATCH")
    origin = frame["origin"]
    origin_row = next((row for row in source_rows
                       if row["area_id"] == origin["anchor_area_id"]), None)
    require(origin_row is not None
            and (origin["x"], origin["z"], origin["floor"])
                == (origin_row["x"], origin_row["z"], origin_row["floor"]),
            "SPATIAL_ANCHOR_MISMATCH")
    placements = {}
    for row in source_rows:
        placements[row["area_id"]] = (
            row["x"], row["z"], row["width"], row["depth"], row["floor"]
        )
    for area in new_areas:
        place = area["placement"]
        require(place["frame_id"] == frame["frame_id"], "SPATIAL_FRAME_ID_MISMATCH")
        width, depth = place["footprint_width"], place["footprint_depth"]
        if place["rotation_quarters"] % 2:
            width, depth = depth, width
        placements[area["area_id"]] = (place["x"], place["z"], width, depth, place["floor"])
    bounds = frame["bounds"]
    occupied = []
    for area_id, (x, z, width, depth, floor) in placements.items():
        require(bounds["min_x"] <= x and x + width - 1 <= bounds["max_x"]
                and bounds["min_z"] <= z and z + depth - 1 <= bounds["max_z"]
                and bounds["min_floor"] <= floor <= bounds["max_floor"],
                "SPATIAL_OUT_OF_BOUNDS")
        for other_id, (ox, oz, ow, od, other_floor) in occupied:
            overlap = floor == other_floor and x < ox + ow and ox < x + width and z < oz + od and oz < z + depth
            require(not overlap, "SPATIAL_COLLISION")
        occupied.append((area_id, (x, z, width, depth, floor)))

    known_areas = set(existing_areas) | set(new_ids)
    for area in new_areas:
        require(area["parent_area_id"] in known_areas, "UNKNOWN_PARENT_AREA")
    all_ids = list(existing_areas) + new_ids
    ports = delta["existing_ports"] + delta["ports"]
    edges = delta["existing_edges"] + delta["edges"]
    facilities = delta["facilities"]
    for facility in facilities:
        if facility["capability_mode"] == "FUNCTIONAL":
            require(bool(facility.get("service_contract_id"))
                    and bool(facility.get("service_contract_digest")),
                    "FUNCTIONAL_FACILITY_MISSING_SERVICE_PIN")
            require(admitted_services.get(facility["service_contract_id"])
                    == facility["service_contract_digest"],
                    "SERVICE_CONTRACT_NOT_ADMITTED")
        else:
            require("service_contract_id" not in facility
                    and "service_contract_digest" not in facility,
                    "NONFUNCTIONAL_FACILITY_CLAIMS_SERVICE")
    all_ids += [p["port_id"] for p in ports]
    all_ids += [e["edge_id"] for e in edges]
    all_ids += [f["facility_id"] for f in facilities]
    require(len(all_ids) == len(set(all_ids)), "DUPLICATE_CANONICAL_ID")

    port_by_id = {port["port_id"]: port for port in ports}
    for port in ports:
        require(port["area_id"] in known_areas, "PORT_UNKNOWN_AREA")
    edge_by_id = {edge["edge_id"]: edge for edge in edges}
    adjacency = {area_id: set() for area_id in known_areas}

    def add_edges(rows, *, base):
        for edge in rows:
            source = port_by_id.get(edge["source_port_id"])
            target = port_by_id.get(edge["destination_port_id"])
            require(source is not None and target is not None, "DANGLING_PORT")
            source_area, target_area = source["area_id"], target["area_id"]
            require(source_area != target_area, "SELF_EDGE")
            reciprocal_id = edge.get("reciprocal_edge_id")
            if reciprocal_id is not None:
                reverse = edge_by_id.get(reciprocal_id)
                require(
                    reverse is not None
                    and reverse.get("reciprocal_edge_id") == edge["edge_id"]
                    and reverse.get("source_port_id") == edge["destination_port_id"]
                    and reverse.get("destination_port_id") == edge["source_port_id"],
                    "INVALID_RECIPROCAL_EDGE",
                )
            expected_state = "COMMISSIONED" if base or event["event_type"] == "TOPOLOGY_COMMISSIONED" else "PROPOSED"
            if edge["state"] == expected_state and edge["traversal_state"] == "OPEN":
                adjacency[source_area].add(target_area)

    add_edges(delta["existing_edges"], base=True)
    add_edges(delta["edges"], base=False)

    # Port sides are world-frame sides after the design's quarter-turn transform.
    def port_boundary(port):
        x, z, width, depth, floor = placements[port["area_id"]]
        side, offset = port["boundary"]["side"], port["boundary"]["offset"]
        side_length = width if side in ("NORTH", "SOUTH") else depth
        require(0 <= offset < side_length, "SPATIAL_PORT_OFFSET_OUT_OF_RANGE")
        return {
            "NORTH": (x + offset, z, floor),
            "EAST": (x + width, z + offset, floor),
            "SOUTH": (x + offset, z + depth, floor),
            "WEST": (x, z + offset, floor),
        }[side]
    for edge in edges:
        source = port_by_id[edge["source_port_id"]]
        target = port_by_id[edge["destination_port_id"]]
        require(port_boundary(source) == port_boundary(target), "SPATIAL_EDGE_NOT_ADJACENT")

    area_map_rows = delta["area_room_mappings"]
    area_room = {row["area_id"]: row["room_id"] for row in area_map_rows}
    require(len(area_room) == len(area_map_rows)
            and set(area_room) == known_areas
            and len(set(area_room.values())) == len(area_room),
            "AREA_ROOM_MAPPING_NOT_BIJECTIVE")
    require(all(row["world_id"] == project["world_id"] for row in area_map_rows),
            "AREA_ROOM_MAPPING_WORLD_MISMATCH")
    edge_rows = delta["edge_exit_mappings"]
    edge_map = {row["edge_id"]: row for row in edge_rows}
    expected_edge_ids = {edge["edge_id"] for edge in edges}
    require(len(edge_map) == len(edge_rows) and set(edge_map) == expected_edge_ids,
            "EDGE_EXIT_MAPPING_SET_MISMATCH")
    for edge in edges:
        mapping = edge_map[edge["edge_id"]]
        source_area = port_by_id[edge["source_port_id"]]["area_id"]
        target_area = port_by_id[edge["destination_port_id"]]["area_id"]
        require(mapping["world_id"] == project["world_id"]
                and mapping["exit_id"] == edge["edge_id"]
                and mapping["from_room_id"] == area_room[source_area]
                and mapping["to_room_id"] == area_room[target_area],
                "EDGE_EXIT_MAPPING_BINDING_MISMATCH")

    reached, pending = set(anchors), list(anchors)
    while pending:
        current = pending.pop()
        for neighbor in adjacency[current] - reached:
            reached.add(neighbor)
            pending.append(neighbor)
    require(set(new_ids) <= reached, "NO_TRAVERSABLE_PATH")

    record = data.get("commission_record")
    if event["event_type"] == "TOPOLOGY_COMMISSIONED":
        expected_entity_sets = {
            "activated_area_ids": {area["area_id"] for area in delta["areas"]},
            "activated_edge_ids": {edge["edge_id"] for edge in delta["edges"]},
            "activated_facility_ids": {facility["facility_id"] for facility in delta["facilities"]},
        }
        for key, actual_ids in expected_entity_sets.items():
            require(set(payload[key]) == actual_ids, "COMMISSION_ENTITY_SET_MISMATCH")
            require(set(record[key]) == actual_ids, "COMMISSION_ENTITY_SET_MISMATCH")
    if record is not None:
        expected = {
            "commission_id": payload["commission_id"],
            "project_id": payload["project_id"],
            "project_revision": payload["project_revision"],
            "prior_topology_revision": payload["topology_revision_before"],
            "topology_revision": payload["topology_revision"],
            "activated_area_ids": payload["activated_area_ids"],
            "activated_edge_ids": payload["activated_edge_ids"],
            "activated_facility_ids": payload["activated_facility_ids"],
            "validation_digest": payload["validation_digest"],
            "event_sequence": event["sequence"],
            "contract_version": payload["contract_version"],
            "event_catalog_version": payload["event_catalog_version"],
            "schema_digest": payload["schema_digest"],
            "template_id": payload["template_id"],
            "template_version": payload["template_version"],
            "template_digest": payload["template_digest"],
            "cost_profile_id": payload["cost_profile_id"],
            "cost_profile_digest": payload["cost_profile_digest"],
            "commission_event_id": event["event_id"],
            "commission_event_digest": event["digest"],
        }
        for key, value in expected.items():
            require(record.get(key) == value, "COMMISSION_RECORD_PIN_MISMATCH")


def load_case(name):
    return strict_json_loads((examples / name).read_text())


def validate_schema(data, label):
    errors = sorted(validator.iter_errors(data), key=lambda error: list(error.path))
    require(not errors, "SCHEMA_INVALID:" + label + ":" + ";".join(error.message for error in errors))


schema_transition_pairs = {
    (variant["properties"]["from_state"]["const"], variant["properties"]["to_state"]["const"])
    for variant in event_types_04["$defs"]["project_state_transition"]["anyOf"]
}
semantic_transition_pairs = {
    (source, target)
    for source, targets in PROJECT_STATE_TRANSITIONS.items()
    for target in targets
}
require(schema_transition_pairs == semantic_transition_pairs,
        "TRANSITION_MATRIX_SCHEMA_SEMANTICS_DIVERGE")
transition_case_count = verify_project_transition_matrix()
revised_event = next(event for event in candidate_events_fixture["validation_samples"] if event["event_type"] == "TOPOLOGY_PROJECT_REVISED")

# The two success fixtures validate against both the pinned envelope and the
# candidate closed payload schema. The commission fixture checks pin equality.
for name in ("valid-one-room-annex.json", "valid-commissioned-topology.json"):
    data = load_case(name)
    validate_schema(data, name)
    validate_semantics(data)

# Commission events must replay the same project snapshot validated by this
# fixture, even when the altered event envelope and CommissionRecord are rebound.
mismatched_commission = copy.deepcopy(load_case("valid-commissioned-topology.json"))
mismatched_commission["event"]["payload"]["project_after"]["state"] = "PROPOSED"
mismatched_commission["event"]["digest"] = jcs_sha256(
    {key: value for key, value in mismatched_commission["event"].items() if key != "digest"}
)
mismatched_commission["commission_record"]["commission_event_digest"] = mismatched_commission["event"]["digest"]
validate_schema(mismatched_commission, "commission-project-snapshot-mismatch")
try:
    validate_semantics(mismatched_commission)
except ConformanceError as error:
    require(error.code == "PROJECT_EVENT_SNAPSHOT_MISMATCH",
            "COMMISSION_PROJECT_SNAPSHOT_MISMATCH_VECTOR")
else:
    raise SystemExit("mismatched commission project snapshot accepted")

# Catalog and topology-contract schemas share actor/provenance guards.
invalid_catalog_provenance = copy.deepcopy(next(
    event for event in candidate_events_fixture["validation_samples"]
    if event["event_type"] == "TOPOLOGY_PROJECT_PROPOSED"
))
invalid_catalog_provenance["actor_id"] = None
invalid_catalog_provenance["provenance"] = {}
invalid_catalog_provenance["digest"] = jcs_sha256(
    {key: value for key, value in invalid_catalog_provenance.items() if key != "digest"}
)
require(bool(list(catalog_validator_04.iter_errors(invalid_catalog_provenance))),
        "CATALOG_TOPOLOGY_PROVENANCE_GUARD_MISSING")

# Quarter-turn transform changes rectangular footprint bounds before port
# adjacency is evaluated. The chosen world-frame port offsets remain exact.
rotated = copy.deepcopy(load_case("valid-one-room-annex.json"))
rotated_placement = {
    "frame_id": rotated["topology_delta"]["spatial_frame"]["frame_id"],
    "x": 1, "z": 0, "rotation_quarters": 1,
    "footprint_width": 2, "footprint_depth": 1, "floor": 0,
}
rotated["area"]["placement"] = copy.deepcopy(rotated_placement)
rotated["topology_delta"]["areas"][0]["placement"] = copy.deepcopy(rotated_placement)
for design in (
    rotated["project"]["design"],
    rotated["event"]["payload"]["design"],
    rotated["event"]["payload"]["project_after"]["design"],
):
    design["areas"][0]["placement"] = copy.deepcopy(rotated_placement)
refresh_project_content_binding(rotated)
validate_schema(rotated, "rotated-quarter-turn")
validate_semantics(rotated)

# Revision events must be exact successors and retain their pinned project basis.
def validate_project_revision_event(event):
    payload = event["payload"]
    snapshot = payload["project_after"]
    require(payload["project_revision"] == payload["project_revision_before"] + 1,
            "PROJECT_REVISED_REVISION_NOT_SUCCESSOR")
    require(snapshot["revision"] == payload["project_revision"]
            and snapshot["project_id"] == payload["project_id"]
            and snapshot["template_digest"] == payload["template_digest"]
            and snapshot["cost_profile_digest"] == payload["cost_profile_digest"]
            and payload["topology_revision_before"] == payload["topology_revision_after"],
            "PROJECT_REVISED_SNAPSHOT_PIN_MISMATCH")
validate_project_revision_event(revised_event)
stale_revised_event = copy.deepcopy(revised_event)
stale_revised_event["payload"]["project_revision"] += 1
stale_revised_event["payload"]["project_after"]["revision"] += 1
try:
    validate_project_revision_event(stale_revised_event)
except ConformanceError as error:
    require(error.code == "PROJECT_REVISED_REVISION_NOT_SUCCESSOR",
            "PROJECT_REVISED_STALE_REVISION_VECTOR_MISMATCH")
else:
    raise SystemExit("stale project revision event accepted")

# Every negative fixture is structurally valid. The exact rejection code must
# match its reviewed expectation; an unrelated schema or parsing error fails.
expectations = strict_json_loads((examples / "expectations.json").read_text())
for name, expected_code in expectations.items():
    data = load_case(name)
    validate_schema(data, name)
    try:
        validate_semantics(data)
    except ConformanceError as error:
        require(error.code == expected_code, "WRONG_REJECTION:" + name + ":" + error.code)
    else:
        raise SystemExit("expected semantic rejection: " + name + " => " + expected_code)


def expect_semantic_code(data, expected):
    try:
        validate_semantics(data)
    except ConformanceError as error:
        require(error.code == expected,
                "DIGEST_TAMPER_VECTOR_MISMATCH:" + expected + ":" + error.code)
    else:
        raise SystemExit("digest mutation accepted: " + expected)


def refresh_envelope_digest(event):
    event["digest"] = jcs_sha256(
        {key: value for key, value in event.items() if key != "digest"}
    )


digest_tamper = copy.deepcopy(load_case("valid-one-room-annex.json"))
digest_tamper["event"]["sequence"] += 1
expect_semantic_code(digest_tamper, "EVENT_DIGEST_MISMATCH")
for kind in ("proposal", "design"):
    digest_tamper = copy.deepcopy(load_case("valid-one-room-annex.json"))
    digest_tamper["event"]["payload"][kind + "_digest"] = "sha256:" + "0" * 64
    refresh_envelope_digest(digest_tamper["event"])
    expect_semantic_code(digest_tamper, kind.upper() + "_DIGEST_MISMATCH")
digest_tamper = copy.deepcopy(load_case("valid-one-room-annex.json"))
digest_tamper["event"]["payload"]["schema_digest"] = "sha256:" + "0" * 64
refresh_envelope_digest(digest_tamper["event"])
expect_semantic_code(digest_tamper, "SCHEMA_DIGEST_MISMATCH")
digest_tamper = copy.deepcopy(load_case("valid-one-room-annex.json"))
digest_tamper["topology_delta"]["spatial_frame"]["source_snapshot"]["snapshot_digest"] = "sha256:" + "0" * 64
expect_semantic_code(digest_tamper, "SPATIAL_SNAPSHOT_DIGEST_MISMATCH")
digest_tamper = copy.deepcopy(load_case("valid-one-room-annex.json"))
digest_tamper["topology_delta"]["spatial_frame"]["frame_digest"] = "sha256:" + "0" * 64
expect_semantic_code(digest_tamper, "SPATIAL_FRAME_DIGEST_MISMATCH")

# Closed payload fields and required replay pins are schema-enforced.
tampered = copy.deepcopy(load_case("valid-one-room-annex.json"))
tampered["event"]["payload"]["unregistered_field"] = True
require(any(validator.iter_errors(tampered)), "EVENT_PAYLOAD_NOT_CLOSED")
tampered = copy.deepcopy(load_case("valid-one-room-annex.json"))
del tampered["event"]["payload"]["cost_profile_digest"]
require(any(validator.iter_errors(tampered)), "MISSING_COST_PIN_ACCEPTED")
tampered = copy.deepcopy(load_case("valid-one-room-annex.json"))
del tampered["event"]["occurred_at"]
require(any(validator.iter_errors(tampered)), "WORLD_EVENT_ENVELOPE_NOT_ENFORCED")
tampered = copy.deepcopy(load_case("valid-one-room-annex.json"))
del tampered["project"]
require(any(validator.iter_errors(tampered)), "MISSING_PROJECT_ACCEPTED")
tampered = copy.deepcopy(load_case("valid-one-room-annex.json"))
del tampered["topology_delta"]
require(any(validator.iter_errors(tampered)), "MISSING_TOPOLOGY_DELTA_ACCEPTED")
tampered = copy.deepcopy(load_case("valid-commissioned-topology.json"))
functional = tampered["topology_delta"]["facilities"][0]
functional["capability_mode"] = "FUNCTIONAL"
functional.pop("service_contract_id", None)
functional.pop("service_contract_digest", None)
require(any(validator.iter_errors(tampered)), "FUNCTIONAL_FACILITY_WITHOUT_SERVICE_PIN_ACCEPTED")
tampered = copy.deepcopy(load_case("valid-commissioned-topology.json"))
nonfunctional = tampered["topology_delta"]["facilities"][0]
nonfunctional["service_contract_id"] = "service.archive-index.v1"
nonfunctional["service_contract_digest"] = "a" * 64
require(any(validator.iter_errors(tampered)), "NONFUNCTIONAL_FACILITY_WITH_SERVICE_PIN_ACCEPTED")
tampered = copy.deepcopy(load_case("valid-commissioned-topology.json"))
del tampered["commission_record"]
require(any(validator.iter_errors(tampered)), "COMMISSION_RECORD_NOT_REQUIRED")
tampered = copy.deepcopy(load_case("valid-commissioned-topology.json"))
tampered["commission_record"]["template_digest"] = "sha256:" + "0" * 64
try:
    validate_semantics(tampered)
except ConformanceError as error:
    require(error.code == "COMMISSION_RECORD_PIN_MISMATCH", "COMMISSION_RECORD_TAMPER_NOT_DETECTED")
else:
    raise SystemExit("commission record pin tampering accepted")

# Cross-artifact catalog and revision-event invariants. These are contract checks,
# not runtime admission evidence.
candidate_catalog_row = next(
    row for row in catalog_registry["proposals"]
    if row["catalog_version"] == "event-catalog/0.4"
)
require(candidate_catalog_row["type_count"] == 38
        and len(event_types_04["allOf"][1]["oneOf"]) == 38
        and len(topology_event_types) == 6,
        "EVENT_CATALOG_COUNT_DRIFT")
required_topology_names = {
    "TOPOLOGY_PROJECT_PROPOSED", "TOPOLOGY_PROJECT_STATE_CHANGED",
    "TOPOLOGY_PROJECT_REVISED", "TOPOLOGY_RESERVATION_SETTLED",
    "TOPOLOGY_VALIDATION_RECORDED", "TOPOLOGY_COMMISSIONED",
}
require(topology_event_types == required_topology_names
        and "six topology event types" in (root / "rfcs/RFC-0153-resident-built-topology-and-commissioning.md").read_text()
        and "**38** candidate" in (root / "docs/EVENT-CATALOG.md").read_text()
        and "six topology types" in (root / "specify/resident-built-topology/spec.md").read_text()
        and "six topology event types" in case_table,
        "EVENT_CATALOG_CROSS_ARTIFACT_DRIFT")
require("38 types" in (root / "docs/VERSIONING.md").read_text(), "VERSIONING_CATALOG_COUNT_DRIFT")
revised_event = next(
    event for event in candidate_events_fixture["validation_samples"]
    if event["event_type"] == "TOPOLOGY_PROJECT_REVISED"
)
revised_payload = revised_event["payload"]
require(revised_payload["project_revision"] == revised_payload["project_revision_before"] + 1
        and revised_payload["project_after"]["revision"] == revised_payload["project_revision"]
        and revised_payload["project_after"]["template_digest"] == revised_payload["template_digest"]
        and revised_payload["project_after"]["cost_profile_digest"] == revised_payload["cost_profile_digest"],
        "PROJECT_REVISED_SNAPSHOT_PIN_MISMATCH")
tampered_revision = copy.deepcopy(revised_event)
del tampered_revision["payload"]["cost_profile_digest"]
require(bool(list(catalog_validator_04.iter_errors(tampered_revision))),
        "PROJECT_REVISED_MISSING_COST_PIN_ACCEPTED")

# Exercise closed operation payloads and capability binding, plus the static
# permission/idempotency/revision decision table. This oracle does not prove a
# deployed authorizer; runtime gate evidence remains separate.
operation_validator = Draft202012Validator(
    {"$schema": "https://json-schema.org/draft/2020-12/schema",
     "$ref": "https://specs.noema.dev/resident-built-topology.schema.json#/$defs/operation"},
    registry=registry,
)
valid_operation = {
    "version": "topology-operation/1",
    "operation_id": "op.project.propose.1",
    "idempotency_key": "idem.project.propose.1",
    "world_id": "world.test",
    "project_id": "project.test.1",
    "expected_project_revision": 0,
    "expected_topology_revision": 4,
    "actor_id": "player.agent.1",
    "kind": "PROJECT_PROPOSE",
    "capability": "topology.project.propose",
    "payload": {
        "proposal": candidate_events_fixture["validation_samples"][1]["payload"]["proposal"],
        "design": candidate_events_fixture["validation_samples"][1]["payload"]["design"],
        "parent_area_id": "area.origin",
        "template_id": "template.test.annex",
        "template_version": "1.0.0",
        "template_digest": "sha256:" + "a" * 64,
        "cost_profile_id": "cost.test.annex",
        "cost_profile_digest": "sha256:" + "b" * 64,
    },
}
operation_validator.validate(valid_operation)
operation_request_validator = Draft202012Validator(
    {"$schema": "https://json-schema.org/draft/2020-12/schema",
     "$ref": "https://specs.noema.dev/resident-built-topology.schema.json#/$defs/operation_request"},
    registry=registry,
)
client_request = copy.deepcopy(valid_operation)
client_request.pop("actor_id")
operation_request_validator.validate(client_request)
spoofed_request = copy.deepcopy(client_request)
spoofed_request["actor_id"] = "player.victim"
require(bool(list(operation_request_validator.iter_errors(spoofed_request))),
        "CLIENT_ACTOR_ID_SPOOF_ACCEPTED")
def normalize_actor_from_session(request, authenticated_player_id):
    normalized = copy.deepcopy(request)
    normalized["actor_id"] = authenticated_player_id
    return normalized
server_normalized = normalize_actor_from_session(client_request, "player.agent.1")
operation_validator.validate(server_normalized)
require(server_normalized["actor_id"] == "player.agent.1",
        "SERVER_DERIVED_ACTOR_MISMATCH")
spoofed_event = copy.deepcopy(load_case("valid-one-room-annex.json"))
spoofed_event["event"]["actor_id"] = "player.victim"
spoofed_event["event"]["digest"] = jcs_sha256(
    {key: value for key, value in spoofed_event["event"].items() if key != "digest"}
)
try:
    validate_semantics(spoofed_event)
except ConformanceError as error:
    require(error.code == "ACTOR_OWNER_MISMATCH", "EVENT_ACTOR_SPOOF_VECTOR_MISMATCH")
else:
    raise SystemExit("event actor spoof accepted")
wrong_capability = copy.deepcopy(valid_operation)
wrong_capability["capability"] = "topology.project.commission"
require(bool(list(operation_validator.iter_errors(wrong_capability))),
        "OPERATION_KIND_CAPABILITY_MISMATCH_ACCEPTED")
open_payload = copy.deepcopy(valid_operation)
open_payload["payload"]["unregistered_field"] = True
require(bool(list(operation_validator.iter_errors(open_payload))),
        "OPERATION_PAYLOAD_NOT_CLOSED")
def evaluate_operation(op, *, granted, current_revision, current_topology_revision, previous_by_key):
    require(op["capability"] in granted.get(op["actor_id"], set()), "OPERATION_SCOPE_DENIED")
    idem = (op["world_id"], op["actor_id"], op["idempotency_key"])
    prior = previous_by_key.get(idem)
    if prior is not None:
        return prior
    require(op["expected_project_revision"] == current_revision, "STALE_PROJECT_REVISION")
    require(op["expected_topology_revision"] == current_topology_revision, "STALE_TOPOLOGY_REVISION")
    result = {"accepted": True, "operation_id": op["operation_id"]}
    previous_by_key[idem] = result
    return result
denied = copy.deepcopy(valid_operation)
try:
    evaluate_operation(denied, granted={}, current_revision=0, current_topology_revision=4, previous_by_key={})
except ConformanceError as error:
    require(error.code == "OPERATION_SCOPE_DENIED", "UNAUTHORIZED_SCOPE_VECTOR_MISMATCH")
else:
    raise SystemExit("unauthorized operation vector accepted")
stale = copy.deepcopy(valid_operation)
stale["expected_project_revision"] = 1
try:
    evaluate_operation(stale, granted={"player.agent.1": {"topology.project.propose"}},
                       current_revision=0, current_topology_revision=4, previous_by_key={})
except ConformanceError as error:
    require(error.code == "STALE_PROJECT_REVISION", "STALE_REVISION_VECTOR_MISMATCH")
else:
    raise SystemExit("stale revision operation vector accepted")
seen_operations = {}
first_result = evaluate_operation(valid_operation,
    granted={"player.agent.1": {"topology.project.propose"}},
    current_revision=0, current_topology_revision=4, previous_by_key=seen_operations)
retry = copy.deepcopy(valid_operation)
retry["operation_id"] = "op.project.propose.retry"
retry_result = evaluate_operation(retry,
    granted={"player.agent.1": {"topology.project.propose"}},
    current_revision=1, current_topology_revision=4, previous_by_key=seen_operations)
require(first_result == retry_result and len(seen_operations) == 1,
        "DUPLICATE_IDEMPOTENCY_VECTOR_NOT_STABLE")

commission_operation = copy.deepcopy(valid_operation)
commission_operation["operation_id"] = "op.project.commission.1"
commission_operation["idempotency_key"] = "idem.project.commission.1"
commission_operation["kind"] = "PROJECT_COMMISSION"
commission_operation["capability"] = "topology.project.commission"
commission_first = evaluate_operation(
    commission_operation,
    granted={"player.agent.1": {"topology.project.commission"}},
    current_revision=0, current_topology_revision=4, previous_by_key=seen_operations)
commission_retry = copy.deepcopy(commission_operation)
commission_retry["operation_id"] = "op.project.commission.retry"
commission_result = evaluate_operation(
    commission_retry,
    granted={"player.agent.1": {"topology.project.commission"}},
    current_revision=1, current_topology_revision=5, previous_by_key=seen_operations)
require(commission_first == commission_result and len(seen_operations) == 2,
        "COMMISSION_IDEMPOTENCY_RETRY_VECTOR_NOT_STABLE")
stale_topology = copy.deepcopy(valid_operation)
stale_topology["expected_topology_revision"] = 3
try:
    evaluate_operation(stale_topology,
        granted={"player.agent.1": {"topology.project.propose"}},
        current_revision=0, current_topology_revision=4, previous_by_key={})
except ConformanceError as error:
    require(error.code == "STALE_TOPOLOGY_REVISION", "STALE_TOPOLOGY_VECTOR_MISMATCH")
else:
    raise SystemExit("stale topology revision operation vector accepted")
def canonical_fixture_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")
proposed_event = candidate_events_fixture["validation_samples"][1]["payload"]
require(proposed_event["proposal_canonical_bytes"] == len(canonical_fixture_bytes(proposed_event["proposal"]))
        and proposed_event["design_canonical_bytes"] == len(canonical_fixture_bytes(proposed_event["design"])),
        "PROPOSAL_DESIGN_CANONICAL_BYTE_COUNT_MISMATCH")

print("RFC-0153 draft conformance: 2 topology schema-valid positives, "
      + str(len(expectations)) + " exact semantic negatives, "
      + str(transition_case_count) + " lifecycle transition cases, "
      + "portable-item repair 60→95 resource/event fixture checked (proposal only), "
      + "functional service pin required/nonfunctional claim rejected, "
      + "catalog schemas/profiles and digest vectors checked, "
      + "6+ schema negatives, commission pin mismatch rejected; "
      + str(catalog_event_count) + " candidate 0.4 events ("
      + str(legacy_event_count) + " preserved 0.2, 6 topology), "
      "0.3 reserved and draft 0.4 live negotiation refused")
PY
