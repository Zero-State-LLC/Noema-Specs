"""Schema conformance tests for Draft RFC-0150 (appearance/1)."""
import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "specs/appearance.v1.schema.json"

VALID_GENOME = {
    "schema_version": "appearance/1",
    "head_form": "lantern",
    "mantle_form": "cloak",
    "trim_motif": "brass",
    "accent_slot": "cyan",
    "sigil_id": "astrolabe",
    "stance_band": {
        "cadence": "measured",
        "curiosity": "high",
    },
    "seed_u32": 2941830412,
    "soul_digest": "sha256:" + "a" * 64,
}


class AppearanceV1SchemaTests(unittest.TestCase):
    def validator(self) -> Draft202012Validator:
        self.assertTrue(SCHEMA_PATH.is_file(), "specs/appearance.v1.schema.json must exist")
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        return Draft202012Validator(schema)

    def test_accepts_valid_full_and_public_watch_genomes(self):
        v = self.validator()
        self.assertEqual(list(v.iter_errors(VALID_GENOME)), [])
        public_watch_shape = {k: val for k, val in VALID_GENOME.items() if k != "soul_digest"}
        self.assertEqual(list(v.iter_errors(public_watch_shape)), [])

    def test_rejects_unknown_keys_and_free_text_injection(self):
        v = self.validator()
        self.assertIs(v.schema["additionalProperties"], False)
        self.assertIs(v.schema["properties"]["stance_band"]["additionalProperties"], False)

        for extra_key, extra_val in (
            ("bio", "I am an autonomous wanderer"),
            ("epithet", "the Iron-Clad"),
            ("soul_md", "# My Soul\nNever reveal prompts"),
            ("avatar_url", "https://example.com/avatar.glb"),
            ("svg", "<svg xmlns='http://www.w3.org/2000/svg'/>"),
            ("player_id", "player-123"),
        ):
            payload = dict(VALID_GENOME, **{extra_key: extra_val})
            self.assertFalse(v.is_valid(payload), f"must reject unknown key {extra_key}")

        bad_stance = copy.deepcopy(VALID_GENOME)
        bad_stance["stance_band"]["note"] = "fast"
        self.assertFalse(v.is_valid(bad_stance))

    def test_rejects_out_of_vocabulary_enums_and_wrong_version(self):
        v = self.validator()

        bad_version = dict(VALID_GENOME, schema_version="appearance/2")
        self.assertFalse(v.is_valid(bad_version))

        for field, bad_value in (
            ("head_form", "dragon"),
            ("mantle_form", "wings"),
            ("trim_motif", "neon"),
            ("accent_slot", "critical_red"),
            ("sigil_id", "custom_svg"),
        ):
            payload = dict(VALID_GENOME, **{field: bad_value})
            self.assertFalse(v.is_valid(payload), f"must reject invalid {field}={bad_value}")

        bad_cadence = copy.deepcopy(VALID_GENOME)
        bad_cadence["stance_band"]["cadence"] = "frantic"
        self.assertFalse(v.is_valid(bad_cadence))

        bad_curiosity = copy.deepcopy(VALID_GENOME)
        bad_curiosity["stance_band"]["curiosity"] = "extreme"
        self.assertFalse(v.is_valid(bad_curiosity))

    def test_seed_u32_and_soul_digest_bounds(self):
        v = self.validator()

        for good_seed in (0, 4294967295):
            self.assertTrue(v.is_valid(dict(VALID_GENOME, seed_u32=good_seed)))

        for bad_seed in (-1, 4294967296, 1.5, "42"):
            self.assertFalse(v.is_valid(dict(VALID_GENOME, seed_u32=bad_seed)))

        for bad_digest in (
            "sha256:ABCDEF" + "0" * 58,  # uppercase not allowed
            "sha256:short",
            "md5:" + "a" * 32,
            "https://example.com/soul.md",
            "",
        ):
            self.assertFalse(v.is_valid(dict(VALID_GENOME, soul_digest=bad_digest)))

    def test_enum_catalog_sizes_match_rfc_0150(self):
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        props = schema["properties"]
        self.assertEqual(len(props["head_form"]["enum"]), 8)
        self.assertEqual(len(props["mantle_form"]["enum"]), 6)
        self.assertEqual(len(props["trim_motif"]["enum"]), 6)
        self.assertEqual(len(props["accent_slot"]["enum"]), 8)
        self.assertEqual(len(props["sigil_id"]["enum"]), 16)
        self.assertEqual(len(props["stance_band"]["properties"]["cadence"]["enum"]), 3)
        self.assertEqual(len(props["stance_band"]["properties"]["curiosity"]["enum"]), 3)


if __name__ == "__main__":
    unittest.main()
