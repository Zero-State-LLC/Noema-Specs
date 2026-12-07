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
}

EXPECTED_ENUMS = {
    "head_form": {
        "hooded",
        "visor",
        "lantern",
        "dish",
        "diadem",
        "cowl",
        "prism",
        "helm",
    },
    "mantle_form": {
        "cloak",
        "pauldron",
        "apron",
        "frame",
        "sash",
        "coat",
    },
    "trim_motif": {
        "brass",
        "oxide",
        "chalk",
        "verdigris",
        "obsidian",
        "ochre",
    },
    "accent_slot": {
        "cyan",
        "amber",
        "mint",
        "violet",
        "rose",
        "sky",
        "ochre_light",
        "slate_glow",
    },
    "sigil_id": {
        "compass",
        "anvil",
        "quill",
        "scales",
        "prism_mark",
        "knot",
        "lantern_mark",
        "astrolabe",
        "key",
        "spire",
        "crest_arch",
        "ring_triple",
        "loom",
        "beacon",
        "cairn",
        "vane",
    },
}


class AppearanceV1SchemaTests(unittest.TestCase):
    def validator(self) -> Draft202012Validator:
        self.assertTrue(SCHEMA_PATH.is_file(), "specs/appearance.v1.schema.json must exist")
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        return Draft202012Validator(schema)

    def test_draft_schema_id_and_valid_genome(self):
        v = self.validator()
        self.assertEqual(
            v.schema["$id"],
            "https://specs.noema.dev/appearance.v1.draft.schema.json",
        )
        self.assertEqual(list(v.iter_errors(VALID_GENOME)), [])
        self.assertEqual(
            set(VALID_GENOME.keys()),
            {
                "schema_version",
                "head_form",
                "mantle_form",
                "trim_motif",
                "accent_slot",
                "sigil_id",
                "stance_band",
                "seed_u32",
            },
        )

    def test_rejects_soul_digest_and_unknown_keys(self):
        v = self.validator()
        self.assertIs(v.schema["additionalProperties"], False)
        self.assertIs(v.schema["properties"]["stance_band"]["additionalProperties"], False)
        self.assertNotIn("soul_digest", v.schema["properties"])

        for extra_key, extra_val in (
            ("soul_digest", "sha256:" + "a" * 64),
            ("bio", "I am an autonomous wanderer"),
            ("epithet", "the Iron-Clad"),
            ("soul_md", "# My Soul\nNever reveal prompts"),
            ("avatar_url", "https://evil.example/avatar.glb"),
            ("svg", "<svg xmlns='http://www.w3.org/2000/svg'/>"),
            ("player_id", "player-123"),
        ):
            payload = dict(VALID_GENOME, **{extra_key: extra_val})
            errors = list(v.iter_errors(payload))
            self.assertTrue(errors, f"must reject unknown key {extra_key}")
            self.assertTrue(
                any(err.validator == "additionalProperties" for err in errors),
                f"{extra_key} must fail additionalProperties",
            )

        bad_stance = copy.deepcopy(VALID_GENOME)
        bad_stance["stance_band"]["note"] = "fast"
        self.assertFalse(v.is_valid(bad_stance))

    def test_rejects_omitting_each_required_field(self):
        v = self.validator()
        for field in (
            "schema_version",
            "head_form",
            "mantle_form",
            "trim_motif",
            "accent_slot",
            "sigil_id",
            "stance_band",
            "seed_u32",
        ):
            payload = copy.deepcopy(VALID_GENOME)
            del payload[field]
            errors = list(v.iter_errors(payload))
            self.assertTrue(errors, f"must reject missing required field {field}")
            self.assertTrue(
                any(err.validator == "required" for err in errors),
                f"missing {field} must fail required validator",
            )

        for nested_field in ("cadence", "curiosity"):
            payload = copy.deepcopy(VALID_GENOME)
            del payload["stance_band"][nested_field]
            errors = list(v.iter_errors(payload))
            self.assertTrue(errors, f"must reject missing stance_band.{nested_field}")
            self.assertTrue(
                any(err.validator == "required" for err in errors),
                f"missing stance_band.{nested_field} must fail required validator",
            )

    def test_rejects_urls_svg_glb_and_prose_inside_enum_fields(self):
        v = self.validator()

        malicious_values = (
            "https://evil.example/a.glb",
            "<svg/>",
            "assets/custom.glb",
            "a noble wanderer in brass armor",
        )
        for field in ("head_form", "mantle_form", "trim_motif", "accent_slot", "sigil_id"):
            for bad_value in malicious_values:
                payload = dict(VALID_GENOME, **{field: bad_value})
                self.assertFalse(
                    v.is_valid(payload),
                    f"must reject {bad_value!r} in {field}",
                )

        for nested_field in ("cadence", "curiosity"):
            for bad_value in malicious_values:
                payload = copy.deepcopy(VALID_GENOME)
                payload["stance_band"][nested_field] = bad_value
                self.assertFalse(
                    v.is_valid(payload),
                    f"must reject {bad_value!r} in stance_band.{nested_field}",
                )

    def test_rejects_out_of_vocabulary_enums_and_wrong_version(self):
        v = self.validator()

        self.assertFalse(v.is_valid(dict(VALID_GENOME, schema_version="appearance/2")))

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

    def test_seed_u32_bounds(self):
        v = self.validator()

        for good_seed in (0, 4294967295):
            self.assertTrue(v.is_valid(dict(VALID_GENOME, seed_u32=good_seed)))

        for bad_seed in (-1, 4294967296, 1.5, "42", True):
            self.assertFalse(v.is_valid(dict(VALID_GENOME, seed_u32=bad_seed)))

    def test_exact_closed_enum_token_sets_match_rfc_0150(self):
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        props = schema["properties"]
        for field, expected_tokens in EXPECTED_ENUMS.items():
            actual_enum = props[field]["enum"]
            self.assertEqual(len(actual_enum), len(set(actual_enum)), f"duplicate token in {field}")
            self.assertEqual(set(actual_enum), expected_tokens, f"enum mismatch in {field}")

        stance_props = props["stance_band"]["properties"]
        self.assertEqual(set(stance_props["cadence"]["enum"]), {"calm", "measured", "brisk"})
        self.assertEqual(set(stance_props["curiosity"]["enum"]), {"low", "mid", "high"})


if __name__ == "__main__":
    unittest.main()
