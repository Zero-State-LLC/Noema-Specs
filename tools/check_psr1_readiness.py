#!/usr/bin/env python3
"""Check readiness of operator-supplied PSR-1 (#421/#422) and STUDY (#423) receipts."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from validate_locked_contracts import (
    validate_internal_cohort_receipt,
    validate_psr1_cohort_summary,
    validate_psr1_enrollment_receipt,
    validate_study_promotion_receipt,
)


def check_receipt_file(kind: str, path: Path) -> list[str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if kind == "enrollment":
        return validate_psr1_enrollment_receipt(data)
    if kind == "cohort":
        return validate_psr1_cohort_summary(data)
    if kind == "study":
        return validate_study_promotion_receipt(data)
    if kind == "internal_cohort":
        return validate_internal_cohort_receipt(data)
    return [f"unknown receipt kind: {kind}"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate PSR-1 / STUDY / ADR-015 internal cohort receipt JSON files.")
    parser.add_argument("--dir", type=Path, default=None, help="Directory to auto-discover committed receipt JSON files (e.g. evidence/psr1-study)")
    parser.add_argument("--enrollment", type=Path, default=None, help="Path to psr1_tier3_enrollment receipt JSON (#421)")
    parser.add_argument("--cohort", type=Path, default=None, help="Path to psr1_cohort_summary receipt JSON (#422)")
    parser.add_argument("--study", type=Path, default=None, help="Path to hosted_study_promotion receipt JSON (#423)")
    parser.add_argument("--internal-cohort", type=Path, default=None, help="Path to internal_cohort_acceptance receipt JSON (ADR-015 M2)")
    args = parser.parse_args(argv)

    enrollment = args.enrollment
    cohort = args.cohort
    study = args.study
    internal_cohort = args.internal_cohort
    if args.dir is not None:
        if enrollment is None and (args.dir / "psr1_tier3_enrollment.json").is_file():
            enrollment = args.dir / "psr1_tier3_enrollment.json"
        if cohort is None and (args.dir / "psr1_cohort_summary.json").is_file():
            cohort = args.dir / "psr1_cohort_summary.json"
        if study is None and (args.dir / "hosted_study_promotion.json").is_file():
            study = args.dir / "hosted_study_promotion.json"
        if internal_cohort is None and (args.dir / "internal_cohort_acceptance.json").is_file():
            internal_cohort = args.dir / "internal_cohort_acceptance.json"

    checks = [
        ("enrollment", "#421", enrollment),
        ("cohort", "#422", cohort),
        ("study", "#423", study),
        ("internal_cohort", "ADR-015/M2", internal_cohort),
    ]
    failed = False
    for kind, ticket, path in checks:
        if path is None:
            print(f"[PENDING] {ticket} ({kind}): awaiting operator-supplied receipt")
            continue
        errors = check_receipt_file(kind, path)
        if errors:
            failed = True
            print(f"[FAIL] {ticket} ({kind}): " + "; ".join(errors))
        else:
            print(f"[PASS] {ticket} ({kind}): schema-valid receipt")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
