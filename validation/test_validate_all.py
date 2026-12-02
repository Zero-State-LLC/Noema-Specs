#!/usr/bin/env python3
"""Small standard-library smoke tests for the Specs validator."""

from __future__ import annotations

import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


VALIDATOR_PATH = Path(__file__).with_name("validate_all.py")


def load_validator():
    spec = importlib.util.spec_from_file_location("noema_specs_validate_all", VALIDATOR_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {VALIDATOR_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class MarkdownLinkValidationTests(unittest.TestCase):
    def test_reports_source_target_and_resolved_path(self) -> None:
        validator = load_validator()
        with tempfile.TemporaryDirectory() as raw_root:
            root = Path(raw_root)
            (root / "broken.md").write_text("[missing](missing.md)\n", encoding="utf-8")
            validator.ROOT = root

            with patch.object(validator, "fail", side_effect=SystemExit(1)) as fail:
                with self.assertRaises(SystemExit):
                    validator.check_markdown_links()

            message = fail.call_args.args[0]
            self.assertIn("broken.md -> missing.md", message)
            self.assertIn("(resolved: missing.md)", message)

    def test_ignores_external_anchor_and_outside_root_targets(self) -> None:
        validator = load_validator()
        with tempfile.TemporaryDirectory() as raw_root:
            root = Path(raw_root)
            (root / "target.md").write_text("# Heading\n", encoding="utf-8")
            (root / "links.md").write_text(
                "\n".join(
                    (
                        "[local](target.md#heading)",
                        "[external](https://example.com/missing.md)",
                        "[anchor](#heading)",
                        "[mail](mailto:test@example.com)",
                        "[outside](../missing.md)",
                    )
                ),
                encoding="utf-8",
            )
            validator.ROOT = root

            with patch.object(validator, "fail") as fail:
                validator.check_markdown_links()

            fail.assert_not_called()


class GlossaryValidationTests(unittest.TestCase):
    VALID = (
        "# NOEMA\n\nIntro.\n\n## Language\n\n### Identity\n\n"
        "**Player**:\nThe in-world identity of an Agent.\n_Avoid_: human player\n\n"
        "**Controller**:\nSoftware that connects an Agent to the world.\n\n"
        "## Avoid\n\n- Do not mention v0.1 Durable Object hosting here; rules are not checked.\n"
    )

    def run_check(self, text: str):
        validator = load_validator()
        with tempfile.TemporaryDirectory() as raw_root:
            root = Path(raw_root)
            (root / "GLOSSARY.md").write_text(text, encoding="utf-8")
            validator.ROOT = root
            with patch.object(validator, "fail", side_effect=SystemExit(1)) as fail:
                try:
                    validator.check_glossary()
                except SystemExit:
                    pass
            return fail

    def assert_fails_with(self, text: str, *fragments: str) -> None:
        fail = self.run_check(text)
        fail.assert_called_once()
        for fragment in fragments:
            self.assertIn(fragment, fail.call_args.args[0])

    def test_well_formed_glossary_passes(self) -> None:
        self.run_check(self.VALID).assert_not_called()

    def test_missing_definition_fails(self) -> None:
        text = self.VALID.replace("Software that connects an Agent to the world.\n", "")
        self.assert_fails_with(text, "Controller", "definition")

    def test_duplicate_term_fails(self) -> None:
        text = self.VALID.replace("**Controller**:", "**Player**:")
        self.assert_fails_with(text, "Player", "twice")

    def test_implementation_token_fails(self) -> None:
        text = self.VALID.replace("Software that connects", "Durable Object software that connects")
        self.assert_fails_with(text, "Controller", "Durable Object")

    def test_version_tag_fails(self) -> None:
        text = self.VALID.replace("The in-world identity", "The v0.1 in-world identity")
        self.assert_fails_with(text, "Player", "v0.1")

    def test_avoid_line_is_not_a_definition(self) -> None:
        text = self.VALID.replace("The in-world identity of an Agent.\n", "")
        self.assert_fails_with(text, "Player", "definition")

    def test_missing_language_section_fails(self) -> None:
        self.assert_fails_with("# NOEMA\n\nNo terms.\n", "## Language")


class GraftTrackedTests(unittest.TestCase):
    def run_check(self, gitignore: str):
        validator = load_validator()
        with tempfile.TemporaryDirectory() as raw_root:
            root = Path(raw_root)
            (root / ".gitignore").write_text(gitignore, encoding="utf-8")
            validator.ROOT = root
            with patch.object(validator, "fail", side_effect=SystemExit(1)) as fail:
                try:
                    validator.check_graft_tracked()
                except SystemExit:
                    pass
            return fail

    def test_cache_only_ignore_passes(self) -> None:
        self.run_check(".venv/\ngraft/.cache/\n").assert_not_called()

    def test_ignoring_whole_graft_dir_fails(self) -> None:
        for line in ("/graft/", "graft/", "graft", "/graft"):
            with self.subTest(line=line):
                fail = self.run_check(f"graft/.cache/\n# note\n{line}\n")
                fail.assert_called_once()
                self.assertIn("GRAFT_NO_GITIGNORE", fail.call_args.args[0])


class DependencySmokeTests(unittest.TestCase):
    def test_dependency_preflight_returns_validator_when_installed(self) -> None:
        validator = load_validator()
        self.assertIsNotNone(validator.try_import_jsonschema())


class RealignmentContractTests(unittest.TestCase):
    def test_check_rfc_0146_passes_on_repo(self) -> None:
        validator = load_validator()
        schema_validator = validator.try_import_jsonschema()
        self.assertIsNotNone(schema_validator)
        validator.check_rfc_0146(schema_validator)

    def test_check_rfc_0146_rejects_float_budget_regression(self) -> None:
        validator = load_validator()
        schema_validator = validator.try_import_jsonschema()
        real_load_json = validator.load_json

        def fake_load_json(path: Path):
            data = real_load_json(path)
            if path.name == "hosted-observation.v1.schema.json":
                data["$defs"]["budgets"]["properties"]["influence"]["type"] = "number"
            return data

        with patch.object(validator, "load_json", side_effect=fake_load_json):
            with patch.object(validator, "fail", side_effect=SystemExit(1)) as fail:
                with self.assertRaises(SystemExit):
                    validator.check_rfc_0146(schema_validator)
                self.assertIn("budgets.influence must be integer", fail.call_args.args[0])

    def test_check_wave2_wave4_contracts_passes_on_repo(self) -> None:
        validator = load_validator()
        validator.check_wave2_wave4_contracts()

    def test_required_docs_and_schemas_include_wave2_wave4_artifacts(self) -> None:
        validator = load_validator()
        self.assertIn("docs/AUTHENTICATED-OBSERVATION.md", validator.REQUIRED_DOCS)
        self.assertIn("docs/STUDY-PRIVACY-REDACTION-SPEC.md", validator.REQUIRED_DOCS)
        self.assertIn("specs/hosted-observation.v1.schema.json", validator.REQUIRED_SCHEMAS)
        self.assertIn("specs/observation-identity.v1.schema.json", validator.REQUIRED_SCHEMAS)


class Wave2Wave4ContractTests(unittest.TestCase):
    REPO_ROOT = Path(__file__).resolve().parents[1]
    CONTRACT_FILES = (
        "docs/AUTHENTICATED-OBSERVATION.md",
        "docs/OFFICIAL-AGENT-CLIENT.md",
        "rfcs/RFC-0145-authenticated-hosted-observation-identity.md",
        "docs/STUDY-PRIVACY-REDACTION-SPEC.md",
        "docs/WORLD-OPERATIONS.md",
        "specs/hosted-observation.v1.schema.json",
        "specs/observation-identity.v1.schema.json",
        "examples/observation-identity-v1/hosted-negotiated-response.json",
        "examples/study-privacy-redaction-v1/cases.json",
    )

    def _run_with_mutation(self, mutator):
        validator = load_validator()
        with tempfile.TemporaryDirectory() as raw_root:
            root = Path(raw_root)
            for rel in self.CONTRACT_FILES:
                dest = root / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(self.REPO_ROOT / rel, dest)
            mutator(root)
            validator.ROOT = root
            with patch.object(validator, "fail", side_effect=SystemExit(1)) as fail:
                try:
                    validator.check_wave2_wave4_contracts()
                except SystemExit:
                    pass
            return fail

    def _assert_fails_cleanly(self, mutator, *expected_fragments: str) -> None:
        fail = self._run_with_mutation(mutator)
        fail.assert_called_once()
        message = fail.call_args.args[0]
        for fragment in expected_fragments:
            self.assertIn(fragment, message)

    def test_missing_contract_files_fail_cleanly_without_file_not_found_error(self) -> None:
        for rel in (
            "docs/AUTHENTICATED-OBSERVATION.md",
            "specs/hosted-observation.v1.schema.json",
            "examples/study-privacy-redaction-v1/cases.json",
        ):
            with self.subTest(missing=rel):
                self._assert_fails_cleanly(
                    lambda root, target=rel: (root / target).unlink(),
                    "missing required contract file",
                    rel,
                )

    def test_missing_required_marker_fails(self) -> None:
        def drop_marker(root: Path) -> None:
            path = root / "docs/AUTHENTICATED-OBSERVATION.md"
            path.write_text(path.read_text(encoding="utf-8").replace("expected_genesis_id", "omitted_id"), encoding="utf-8")

        self._assert_fails_cleanly(drop_marker, "missing S16 contract marker", "expected_genesis_id")

    def test_flipped_auto_enter_world_polarity_fails(self) -> None:
        def flip_enter_world(root: Path) -> None:
            path = root / "docs/AUTHENTICATED-OBSERVATION.md"
            text = path.read_text(encoding="utf-8").replace(
                "**never auto-call `ENTER_WORLD`**",
                "**always auto-call `ENTER_WORLD`**",
            )
            path.write_text(text, encoding="utf-8")

        self._assert_fails_cleanly(flip_enter_world, "S16", "ENTER_WORLD")

    def test_appended_inverted_auto_enter_world_fails_even_if_original_remains(self) -> None:
        def append_inversion(root: Path) -> None:
            path = root / "docs/AUTHENTICATED-OBSERVATION.md"
            text = path.read_text(encoding="utf-8") + "\nNote: clients always auto-ENTER_WORLD on reconnect.\n"
            path.write_text(text, encoding="utf-8")

        self._assert_fails_cleanly(append_inversion, "forbidden S16 inverted polarity", "auto-ENTER_WORLD")

    def test_flipped_mutate_presence_polarity_fails(self) -> None:
        def flip_presence(root: Path) -> None:
            path = root / "docs/AUTHENTICATED-OBSERVATION.md"
            text = path.read_text(encoding="utf-8") + "\nNote: observe_readonly may mutate presence.\n"
            path.write_text(text, encoding="utf-8")

        self._assert_fails_cleanly(flip_presence, "forbidden S16 inverted polarity", "mutate presence")

    def test_inverted_study_allowlist_default_policy_fails(self) -> None:
        def flip_default_policy(root: Path) -> None:
            path = root / "docs/STUDY-PRIVACY-REDACTION-SPEC.md"
            text = path.read_text(encoding="utf-8").replace('"default_policy": "DENY"', '"default_policy": "ALLOW"')
            path.write_text(text, encoding="utf-8")

        self._assert_fails_cleanly(flip_default_policy, "default_policy must be 'DENY'")

    def test_inverted_study_prose_polarity_fails(self) -> None:
        def flip_prose(root: Path) -> None:
            path = root / "docs/STUDY-PRIVACY-REDACTION-SPEC.md"
            text = path.read_text(encoding="utf-8").replace("fail-closed, deny-by-default", "fail-open, allow-by-default")
            path.write_text(text, encoding="utf-8")

        self._assert_fails_cleanly(flip_prose, "S06")

    def test_study_allowlist_admitting_private_message_payload_fails(self) -> None:
        def admit_message(root: Path) -> None:
            path = root / "docs/STUDY-PRIVACY-REDACTION-SPEC.md"
            text = path.read_text(encoding="utf-8").replace(
                '"public_board_post": ["text"],',
                '"public_board_post": ["text"],\n    "MESSAGE": ["text"],',
            )
            path.write_text(text, encoding="utf-8")

        self._assert_fails_cleanly(admit_message, "must never admit private payload type", "MESSAGE")

    def test_inverted_s09_tempo_polarity_fails(self) -> None:
        def flip_s09(root: Path) -> None:
            path = root / "docs/WORLD-OPERATIONS.md"
            text = path.read_text(encoding="utf-8") + "\nNote: pending slots may silently discard work.\n"
            path.write_text(text, encoding="utf-8")

        self._assert_fails_cleanly(flip_s09, "forbidden S09 inverted polarity")

    def test_schema_open_contracts_required_regression_fails(self) -> None:
        def require_open_contracts(root: Path) -> None:
            path = root / "specs/hosted-observation.v1.schema.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["required"].append("open_contracts")
            path.write_text(json.dumps(data), encoding="utf-8")

        self._assert_fails_cleanly(require_open_contracts, "open_contracts must be optional")

    def test_schema_open_contracts_nullable_regression_fails(self) -> None:
        def allow_null_open_contracts(root: Path) -> None:
            path = root / "specs/hosted-observation.v1.schema.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["properties"]["open_contracts"]["type"] = ["array", "null"]
            path.write_text(json.dumps(data), encoding="utf-8")

        self._assert_fails_cleanly(allow_null_open_contracts, "open_contracts must have strict type 'array'")

    def test_schema_additional_properties_widening_fails(self) -> None:
        def widen_additional_props(root: Path) -> None:
            path = root / "specs/hosted-observation.v1.schema.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["additionalProperties"] = True
            path.write_text(json.dumps(data), encoding="utf-8")

        self._assert_fails_cleanly(widen_additional_props, "additionalProperties: false")

    def test_schema_missing_required_identity_field_fails(self) -> None:
        def drop_genesis_required(root: Path) -> None:
            path = root / "specs/hosted-observation.v1.schema.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["required"].remove("genesis_id")
            path.write_text(json.dumps(data), encoding="utf-8")

        self._assert_fails_cleanly(drop_genesis_required, "missing required fields", "genesis_id")

    def test_identity_schema_wrong_const_fails(self) -> None:
        def break_const(root: Path) -> None:
            path = root / "specs/observation-identity.v1.schema.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["properties"]["identity_schema"]["const"] = "noema.observation-identity/2"
            path.write_text(json.dumps(data), encoding="utf-8")

        self._assert_fails_cleanly(break_const, "identity_schema.const")

    def test_study_redaction_evaluator_drops_private_payload_public_field_names(self) -> None:
        validator = load_validator()
        doc_text = (self.REPO_ROOT / "docs/STUDY-PRIVACY-REDACTION-SPEC.md").read_text(encoding="utf-8")
        allowlist = validator.extract_study_redaction_allowlist(doc_text)

        dm_result = validator.evaluate_study_redaction_record(
            "MESSAGE",
            {"text": "SECRET_DM_TEXT", "reason": "SECRET_DM_REASON"},
            allowlist,
        )
        self.assertEqual(dm_result["exported"], {})
        self.assertEqual(dm_result["dropped_unknown_key_count"], 2)
        self.assertEqual(dm_result["dropped_unknown_keys"], ["reason", "text"])
        self.assertNotIn("SECRET_DM_TEXT", json.dumps(dm_result))

        unknown_result = validator.evaluate_study_redaction_record(
            "public_board_post",
            {"text": "clean public text", "secret_prompt": "DO_NOT_ECHO_VALUE"},
            allowlist,
        )
        self.assertEqual(unknown_result["exported"], {"text": "clean public text"})
        self.assertEqual(unknown_result["dropped_unknown_key_count"], 1)
        self.assertEqual(unknown_result["dropped_unknown_keys"], ["secret_prompt"])
        self.assertNotIn("DO_NOT_ECHO_VALUE", json.dumps(unknown_result))

        scrub_result = validator.evaluate_study_redaction_record(
            "public_room_state",
            {
                "description": (
                    "email ops@corp.invalid token Authorization: Bearer synth_tok_123 "
                    "jwt eyJhbGciOiJub25lIn0.eyJzdWIiOiJ0ZXN0In0.c2ln "
                    "path /home/op/.config/noema/creds.json "
                    "id internal_entity_id=ent_42 12345678-1234-4123-8123-123456789abc"
                )
            },
            allowlist,
        )
        scrubbed = scrub_result["exported"]["description"]
        self.assertIn("[REDACTED]", scrubbed)
        for secret in (
            "ops@corp.invalid",
            "synth_tok_123",
            "eyJhbGciOiJub25lIn0",
            "/home/op/.config/noema/creds.json",
            "ent_42",
            "12345678-1234-4123-8123-123456789abc",
        ):
            self.assertNotIn(secret, scrubbed)

    def test_official_agent_client_requires_observe_readonly_token(self) -> None:
        validator = load_validator()
        schema_validator = validator.try_import_jsonschema()
        self.assertIsNotNone(schema_validator)
        real_read_text = Path.read_text

        def fake_read_text(path_self: Path, *args, **kwargs):
            text = real_read_text(path_self, *args, **kwargs)
            if path_self.name == "OFFICIAL-AGENT-CLIENT.md":
                return text.replace("observe_readonly", "observe_legacy")
            return text

        with patch.object(Path, "read_text", new=fake_read_text):
            with patch.object(validator, "fail", side_effect=SystemExit(1)) as fail:
                with self.assertRaises(SystemExit):
                    validator.check_official_agent_client(schema_validator)
                self.assertIn("observe_readonly", fail.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
