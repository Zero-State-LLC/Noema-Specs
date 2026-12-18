#!/usr/bin/env python3
"""The whitepaper's generated status regions must match specs/current-state.v1.yaml (ADR-0011)."""

from __future__ import annotations

import copy
import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATOR_PATH = ROOT / "tools" / "generate_whitepaper_status.py"
WHITEPAPER_DIR = ROOT / "docs" / "whitepaper"


def load_generator():
    spec = importlib.util.spec_from_file_location("noema_specs_whitepaper_status", GENERATOR_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {GENERATOR_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class WhitepaperStatusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.gen = load_generator()
        cls.state = cls.gen.load_state()
        cls.paper = cls.gen.PAPER_PATH.read_text(encoding="utf-8")

    def test_generated_regions_match_current_state(self) -> None:
        stale = self.gen.stale_regions(self.paper, self.gen.render(self.state))
        self.assertEqual(
            stale,
            [],
            f"whitepaper regions stale against current-state.v1.yaml: {stale}. Run `{self.gen.COMMAND}` and commit.",
        )

    def test_regions_carry_the_yaml_as_of(self) -> None:
        for name, body in self.gen.render(self.state).items():
            self.assertIn(f"as of {self.state['as_of']}", body, name)

    def test_changed_yaml_makes_regions_stale(self) -> None:
        changed = copy.deepcopy(self.state)
        changed["as_of"] = "1999-01-01"
        changed["surfaces"]["study_hosted"] = "LIVE_HOSTED"
        stale = self.gen.stale_regions(self.paper, self.gen.render(changed))
        self.assertEqual(stale, list(self.gen.REGIONS))

    def test_apply_is_idempotent_and_keeps_text_outside_markers(self) -> None:
        text = "before\n<!-- appendix-a:begin -->\nold\n<!-- appendix-a:end -->\nafter\n"
        once = self.gen.apply(text, {"appendix-a": "new"})
        self.assertEqual(once, "before\n<!-- appendix-a:begin -->\nnew\n<!-- appendix-a:end -->\nafter\n")
        self.assertEqual(self.gen.apply(once, {"appendix-a": "new"}), once)

    def test_missing_repeated_or_misordered_markers_fail(self) -> None:
        begin, end = self.gen.markers("appendix-a")
        for text in ("no markers", f"{begin}\n{begin}\n{end}", f"{end}\nx\n{begin}"):
            with self.assertRaises(ValueError):
                self.gen.apply(text, {"appendix-a": "body"})

    def test_paper_names_no_worker_version(self) -> None:
        # W7: GET /version is the only authority for the running build.
        self.assertIn("https://noema.guru/version", self.paper)
        live = self.state["runtimes"]["production_alpha"]["live_worker_version_id"]
        self.assertNotIn(live[:8], self.paper)
        uuid = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
        self.assertIsNone(uuid.search(self.paper), "the whitepaper must not carry a Worker version id")

    def test_paper_names_no_resident_hardware(self) -> None:
        # Owner decision for Edition 0.3: never name the hardware the residents run on.
        for path in WHITEPAPER_DIR.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            # Letter boundaries, not word boundaries: YAML keys such as
            # spark_orin_nvidia_stack hide the names behind underscores.
            # ADR-013's own identifiers (offline.spark., OFFLINE_SPARK_RESEARCH) name
            # the offline chamber, not the residents, and are quoted as written.
            hardware = re.compile(r"(?<![a-z])(?:orin|jetson|nvidia|dgx)(?![a-z])", re.IGNORECASE)
            self.assertIsNone(hardware.search(text), path.name)

    def test_sources_cite_no_private_pages(self) -> None:
        # W9: cite public repository files, not private Notion pages.
        self.assertNotIn("notion.so", self.paper.lower())
        self.assertNotIn("Notion", self.paper)

    def test_economy_note_is_linked_from_the_paper(self) -> None:
        self.assertTrue((WHITEPAPER_DIR / "ECONOMY-DESIGN-NOTE.md").is_file())
        self.assertIn("](ECONOMY-DESIGN-NOTE.md", self.paper)


if __name__ == "__main__":
    unittest.main()
