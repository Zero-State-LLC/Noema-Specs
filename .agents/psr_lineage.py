"""Join existing PSR-2 rehearsal artifacts after their individual validation.

This comparison is for an isolated, event-only Observatory input with one
settled parent per eligible Observation. The Worker owns eligibility, digest
verification and replay. No external receipt or promotion verdict is produced.
"""
from collections import Counter

SUBJECT = ("world_id", "player_id", "controller_id")
POINT = ("player_id", "sequence", "cycle")


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _identifier(item):
    _require(isinstance(item, str) and item.strip() and item != "NOT_COMPUTABLE", "missing reference")
    return item


def _index(rows, field):
    index = {}
    for row in rows:
        key = _identifier(row[field])
        _require(key not in index, "duplicate " + field)
        index[key] = row
    return index


def _match(left, right, fields):
    for key in fields:
        _require(type(left[key]) is type(right[key]) and left[key] == right[key], "different " + key)


def _check_receipts(row, opt_ins, consents, genesis):
    opt = opt_ins[row["connect_opt_in_receipt_id"]]
    consent = consents[row["steward_consent_receipt_id"]]
    for receipt in (opt, consent):
        _match(row, receipt, SUBJECT)
        _require(type(receipt["effective_cycle"]) is int and receipt["effective_cycle"] <= row["cycle"],
                 "consent starts after observation")
    _require(opt["explicit_opt_in"] is True and opt["retroactive"] is False, "invalid opt-in")
    _require(consent["status"] == "ACTIVE" and consent["adr002_redaction_bound"] is True,
             "inactive consent")
    _require(consent["genesis_id"] == genesis and consent["connect_opt_in_receipt_id"] == opt["receipt_id"],
             "unrelated consent")


def _check_counts(ledger, eligible, excluded, observed):
    _require(set(eligible).isdisjoint(excluded) and set(eligible) | set(excluded) == set(observed),
             "observations do not have exactly one disposition")
    observed_k = Counter(row["player_id"] for row in eligible.values())
    players = {o["player_id"] for o in observed.values()}
    _match(ledger["totals"], dict(input_observations=len(observed), accounted_observations=len(observed),
                                  eligible_k=len(eligible), excluded_observations=len(excluded), silent_drops=0),
           ("input_observations", "accounted_observations", "eligible_k", "excluded_observations", "silent_drops"))
    reported = ledger["per_player_k"]
    _require(players.issubset(reported) and all(type(n) is int and observed_k[p] == n
                                               for p, n in reported.items()), "per-Player total mismatch")
    return len(observed_k)


def _check_candidate(ledger, analysis, candidate, lab, manifest):
    linkage = manifest["linkage"]
    _match(ledger, manifest, ("world_id",))
    _match(ledger, linkage, ("world_id",))
    _require(_identifier(ledger["ledger_digest"]) == analysis["input_digests"]["eligibility_ledger"]
             == linkage["eligibility_ledger_digest"], "different eligibility ledger")
    _require(_identifier(analysis["analysis_run_id"]) == linkage["observatory_analysis_run_id"],
             "different Observatory run")
    paths = candidate["trajectory_refs"]
    _require(isinstance(paths, list) and len(paths) == 1 and [_identifier(paths[0])] == analysis["trajectory_ids"],
             "expected the same single trajectory")
    sources = lab["source_candidate_ids"]
    _require(isinstance(sources, list) and sources.count(_identifier(candidate["candidate_id"])) == 1,
             "missing or repeated Lab parent")
    _require(_identifier(lab["lab_result_id"]) == linkage["lab_result_id"]
             and _identifier(lab["digest"]) == linkage["lab_result_digest"], "different Lab parent")


def audit(source, events, ledger, analysis, candidate, lab, manifest):
    """Count joins in one isolated replay. Raise ValueError for inconsistent or incomplete links."""
    try:
        world = _identifier(source["world_id"])
        _require(world.startswith("test.hosted-canonical."), "isolated rehearsal only")
        _match(source, ledger, ("world_id", "genesis_id"))
        genesis = _identifier(source["genesis_id"])
        window = source["window"]
        for unit in ("cycle", "sequence"):
            start, end = "start_" + unit, "end_" + unit
            _match(window, ledger["window"], (start, end))
            _require(type(window[start]) is int and type(window[end]) is int and window[start] <= window[end],
                     "invalid window")
        _require(ledger["window"]["delta_cycle"] == window["end_cycle"] - window["start_cycle"],
                 "different cycle span")
        observed = _index(source["observations"], "observation_id")
        parents = _index(events, "event_id")
        opt_ins = _index(source["connect_opt_in_receipts"], "receipt_id")
        consents = _index(source["steward_consent_receipts"], "receipt_id")
        eligible = _index(ledger["eligible_observations"], "observation_id")
        excluded = _index(ledger["excluded_observations"], "observation_id")
        players = _check_counts(ledger, eligible, excluded, observed)
        for key, row in excluded.items():
            _match(row, observed[key], SUBJECT + ("cycle", "sequence"))
            _require(isinstance(row["exclusion_reasons"], list) and row["exclusion_reasons"],
                     "missing exclusion reasons")
        used = set()
        for key, row in eligible.items():
            obs = observed[key]
            _match(row, obs, SUBJECT + ("cycle", "sequence", "consent_basis"))
            _require(row["world_id"] == world, "different world")
            for field in ("player_id", "controller_id", "consent_basis"):
                _identifier(row[field])
            for coordinate in ("cycle", "sequence"):
                _require(type(row[coordinate]) is int and
                         window["start_" + coordinate] <= row[coordinate] <= window["end_" + coordinate],
                         "observation outside window")
            provenance = obs["provenance"]
            for claim in (row, obs, provenance):
                _require(claim["research_eligible"] is True and claim["exclusions"] == [],
                         "conflicting eligibility")
            _match(row, provenance, ("consent_basis",))
            references = provenance["source_event_ids"]
            _require(isinstance(references, list) and len(references) == 1, "expected a single settled parent")
            parent = _identifier(references[0])
            _require(parent not in used, "repeated settled parent")
            used.add(parent)
            _match(row, parents[parent], POINT)
            _require(parents[parent].get("world_id", world) == world, "different event world")
            _check_receipts(row, opt_ins, consents, genesis)
        _require(used and used == set(parents), "unmatched Observatory inputs")
        _check_candidate(ledger, analysis, candidate, lab, manifest)
        return dict(eligible=len(eligible), excluded=len(excluded), players=players, source_events=len(used))
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError("missing or malformed rehearsal link") from exc
