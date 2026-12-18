"""Check links between committed external receipts after individual validation.

This read-only audit checks the ADR-0009 dependency order. It neither promotes a
gate nor infers consent, Steward independence or cycle provenance from a path.
"""
import json
import re
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = PurePosixPath("evidence/psr1-study")
COHORT = DIRECTORY / "psr1_cohort_summary.json"
COMMIT = re.compile(r"[0-9a-fA-F]{4,40}")
INTERNAL = {
    "receipt_type": "internal_cohort_acceptance",
    "world_scope": "isolated_test_world",
    "provenance": "internal_test_world",
    "evidence_class": "INTERNAL_HETEROGENEOUS_COHORT",
    "external_tier3_claimed": False,
}


def at_commit(revision):
    if not isinstance(revision, str) or not COMMIT.fullmatch(revision):
        raise ValueError("expected a commit SHA")
    try:
        return json.loads(subprocess.check_output(
            ["git", "cat-file", "blob", revision + "^{commit}:" + str(COHORT)],
            cwd=ROOT, stderr=subprocess.DEVNULL,
        ))
    except (subprocess.CalledProcessError, ValueError) as exc:
        raise ValueError("cannot read the external cohort at the cited commit") from exc


def assess(enrollment, cohort, study, snapshot=None):
    """Classify a snapshot without reading Git, contacting a host or changing state."""
    for receipt in (enrollment, cohort, study):
        if receipt is None:
            continue
        if not isinstance(receipt, dict):
            raise ValueError("expected a receipt object")
        if any(receipt.get(key) == value for key, value in INTERNAL.items()):
            raise ValueError("internal evidence cannot satisfy an external milestone")
    if cohort is not None and enrollment is None:
        raise ValueError("external cohort lacks its enrollment receipt")
    if study is None:
        if cohort is not None:
            return "COHORT"
        return "PENDING" if enrollment is None else "ENROLLMENT"
    if study.get("verdict") == "HOLD":
        return "HOLD"
    if study.get("verdict") != "PROMOTE_HOSTED_STUDY":
        raise ValueError("unrecognized STUDY verdict")
    if cohort is None:
        raise ValueError("STUDY promotion lacks its external cohort")

    ref = study.get("psr1_receipt_ref")
    if not isinstance(ref, str):
        raise ValueError("missing cohort reference")
    if COMMIT.fullmatch(ref):
        if snapshot != cohort:
            raise ValueError("cited commit does not contain the same cohort summary")
    elif PurePosixPath(ref) not in (COHORT, PurePosixPath(COHORT.name)):
        raise ValueError("reference does not identify the external cohort summary")

    # Older summaries carry counts only. Preserve that format and report its limit.
    missing = False
    for field in ("worker_version_id", "world_id"):
        if not cohort.get(field):
            missing = True
        elif cohort[field] != study.get(field):
            raise ValueError(f"cohort and STUDY disagree on {field}")
    return "UNVERIFIED" if missing else "LINKED"


def audit(directory):
    def read(name):
        path = directory / name
        if not path.exists():
            return None
        doc = json.loads(path.read_bytes())
        if not isinstance(doc, dict):
            raise ValueError("expected a receipt object")
        return doc

    enrollment = read("psr1_tier3_enrollment.json")
    cohort = read(COHORT.name)
    study = read("hosted_study_promotion.json")
    snapshot = None
    if study and study.get("verdict") == "PROMOTE_HOSTED_STUDY":
        ref = study.get("psr1_receipt_ref")
        if isinstance(ref, str) and COMMIT.fullmatch(ref):
            snapshot = at_commit(ref)
    return assess(enrollment, cohort, study, snapshot)


if __name__ == "__main__":
    try:
        state = audit(ROOT / DIRECTORY)
    except (ValueError, OSError) as error:
        raise SystemExit(f"OBSERVED Receipt custody check failed. {error}") from error
    print(f"OBSERVED External receipt custody is {state}.")
    if state != "LINKED":
        print("NOT_COMPUTABLE A complete external cohort link has not been established.")
    print("NOT_COMPUTABLE Promotion requires separate evidence and Steward review.")
