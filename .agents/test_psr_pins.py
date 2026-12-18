"""Offline regression tests for the PSR-1 operator instructions."""
import unittest
from copy import deepcopy
from pathlib import Path

import psr_pins as pins


class OperatorPins(unittest.TestCase):
    def setUp(self):
        self.worker = "12345678-1234-4234-8234-123456789abc"
        self.client = "noema-client==1.2.3"
        self.state = {
            "runtimes": {"production_alpha": {
                "live_worker_version_id": self.worker,
                "official_client_pin": self.client,
                "world": "world.example",
                "live_source_commit": "abc12345",
            }},
            "evidence_commits": {
                "live_worker_version_id": self.worker,
                "production_implements_specs": "2" * 40,
            },
            "active_campaign": {"psr1_client_version": self.client},
        }
        self.live = {
            "official_client": self.client, "world_id": "world.example",
            "worker_version_id": self.worker, "specs_git": "2" * 40,
            "source_commit": "abc12345" + "1" * 32,
        }

    def test_replaces_only_the_generated_block_and_is_idempotent(self):
        doc = "before\n" + pins.START + "\nold\n" + pins.END + "\nafter"
        result = pins.render(doc, self.state)
        self.assertTrue(result.startswith("before\n"))
        self.assertTrue(result.endswith("\nafter"))
        self.assertIn("pipx install " + self.client, result)
        self.assertIn(self.worker, result)
        self.assertIn("world.example", result)
        self.assertEqual(result, pins.render(result, self.state))

    def test_rejects_missing_duplicated_or_reversed_markers(self):
        for doc in ("", pins.START, pins.END + pins.START, pins.START * 2 + pins.END):
            with self.subTest(doc=doc), self.assertRaises(ValueError):
                pins.render(doc, self.state)

    def test_rejects_campaign_and_evidence_drift(self):
        for group, key in [("active_campaign", "psr1_client_version"),
                           ("evidence_commits", "live_worker_version_id")]:
            bad = deepcopy(self.state)
            bad[group][key] = "old"
            with self.subTest(key=key), self.assertRaises(ValueError):
                pins.verify(bad)

    def test_cannot_emit_arbitrary_install_arguments(self):
        self.state["active_campaign"]["psr1_client_version"] = self.client + " extra"
        self.state["runtimes"]["production_alpha"]["official_client_pin"] = self.client + " extra"
        with self.assertRaises(ValueError):
            pins.verify(self.state)

    def test_checks_all_live_fields_and_full_commit_prefix(self):
        pins.verify(self.state, self.live)
        for key in self.live:
            for value in ("", "0" * 40, self.live[key][:8]):
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    pins.verify(self.state, {**self.live, key: value})

    def test_rejects_manual_pins_in_linked_instructions(self):
        for text in [self.client, self.worker]:
            with self.assertRaises(ValueError):
                pins.check_references(Path("README.md"), text)
