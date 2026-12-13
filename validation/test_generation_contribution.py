"""Validate isolated contribution evidence. No authentication or runtime mutation."""
import json
from pathlib import Path
import sys
import unittest

from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parents[1] / "specify" / "generation"


def unique_keys(pairs):
    record = dict(pairs)
    if len(record) != len(pairs):
        raise ValueError("duplicate JSON key")
    return record


def read(path):
    with path.open("rb") as source:
        raw = source.read(4097)
    if len(raw) > 4096:
        raise ValueError("evidence exceeds 4096 bytes")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_keys)


SCHEMA = read(ROOT / "contribution.schema.json")
Draft202012Validator.check_schema(SCHEMA)
VALIDATOR = Draft202012Validator(SCHEMA)


def validate(record):
    VALIDATOR.validate(record)
    if record["after_sequence"] <= record["before_sequence"]:
        raise ValueError("sequence did not advance")


class ContributionTest(unittest.TestCase):
    def setUp(self):
        self.effect = read(ROOT / "contribution.json")

    def test_partial_and_complete(self):
        validate(self.effect)
        validate({**self.effect, "completed": False})

    def test_missing_fields(self):
        for key in self.effect:
            with self.subTest(key=key), self.assertRaises(ValidationError):
                validate({k: v for k, v in self.effect.items() if k != key})

    def test_invalid_evidence(self):
        for key, value in (
            ("schema", "generation.contribution/2.0"), ("settled", False),
            ("ok", False), ("ok", 1), ("completed", "true"),
            ("player_id", ""), ("request_id", "req\n"), ("room_id", "room public"),
            ("genesis_id", "x" * 129), ("operation", "CONSTRUCT"),
            ("before_sequence", True), ("before_sequence", -1),
            ("after_sequence", 9007199254740992), ("token", "unexpected"),
            ("cost_paid", {**self.effect["cost_paid"], "storage": 0}),
            ("cost_paid", {**self.effect["cost_paid"], "other": 1}),
        ):
            with self.subTest(key=key, value=value), self.assertRaises(ValidationError):
                validate({**self.effect, key: value})

    def test_non_advancing(self):
        for step in (0, -1):
            with self.assertRaises(ValueError):
                validate({**self.effect, "after_sequence": self.effect["before_sequence"] + step})

    def test_duplicate_fields(self):
        with self.assertRaises(ValueError):
            json.loads('{"settled":false,"settled":true}', object_pairs_hook=unique_keys)


if __name__ == "__main__":
    if len(sys.argv) == 2 and not sys.argv[1].startswith("-"):
        try:
            validate(read(Path(sys.argv[1])))
        except (ValidationError, ValueError, OSError, RecursionError):
            sys.exit("Invalid contribution evidence")
        print("Contribution shape and sequence valid. Origin and settlement require separate checks.")
    else:
        unittest.main()
