# validation/test_whitepaper_status.py

- load_generator · function · L17-L23 — def load_generator()
- WhitepaperStatusTests · class · L26-L85 — class WhitepaperStatusTests(unittest.TestCase)
- setUpClass · method · L28-L31 — def setUpClass(cls) -> None
- test_generated_regions_match_current_state · method · L33-L39 — def test_generated_regions_match_current_state(self) -> None
- test_regions_carry_the_yaml_as_of · method · L41-L43 — def test_regions_carry_the_yaml_as_of(self) -> None
- test_changed_yaml_makes_regions_stale · method · L45-L50 — def test_changed_yaml_makes_regions_stale(self) -> None
- test_apply_is_idempotent_and_keeps_text_outside_markers · method · L52-L56 — def test_apply_is_idempotent_and_keeps_text_outside_markers(self) -> None
- test_missing_repeated_or_misordered_markers_fail · method · L58-L62 — def test_missing_repeated_or_misordered_markers_fail(self) -> None
- test_paper_names_no_worker_version · method · L64-L70 — def test_paper_names_no_worker_version(self) -> None: # W7: GET /version is the only authority for the running build.
- test_paper_names_no_resident_hardware · method · L72-L76 — def test_paper_names_no_resident_hardware(self) -> None: # Owner decision for Edition 0.3: never name the hardware the residents run on.
- test_sources_cite_no_private_pages · method · L78-L81 — def test_sources_cite_no_private_pages(self) -> None: # W9: cite public repository files, not private Notion pages.
- test_economy_note_is_linked_from_the_paper · method · L83-L85 — def test_economy_note_is_linked_from_the_paper(self) -> None
