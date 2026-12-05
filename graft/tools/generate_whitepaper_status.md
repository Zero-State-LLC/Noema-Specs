# tools/generate_whitepaper_status.py

- label · function · L75-L76 — def label(table: dict[str, str], key: str) -> str
- cell · function · L79-L81 — def cell(value: object) -> str
- table · function · L84-L87 — def table(header: tuple[str, ...], rows: list[tuple[object, ...]]) -> list[str]
- stamp · function · L90-L94 — def stamp(state: dict) -> str
- capability_note · function · L97-L102 — def capability_note(entry: dict) -> str
- capability_counts · function · L105-L110 — def capability_counts(state: dict) -> str
- runtime_rows · function · L113-L121 — def runtime_rows(state: dict) -> list[tuple[object, ...]]
- endpoints · function · L124-L126 — def endpoints(state: dict) -> str
- render_current_state · function · L129-L148 — def render_current_state(state: dict) -> list[str]
- render_live_systems · function · L151-L159 — def render_live_systems(state: dict) -> list[str]
- render_active_campaign · function · L162-L178 — def render_active_campaign(state: dict) -> list[str]
- render_appendix_a · function · L181-L207 — def render_appendix_a(state: dict) -> list[str]
- render · function · L218-L219 — def render(state: dict) -> dict[str, str]
- markers · function · L222-L223 — def markers(name: str) -> tuple[str, str]
- apply · function · L226-L237 — def apply(text: str, regions: dict[str, str]) -> str
- stale_regions · function · L240-L245 — def stale_regions(text: str, regions: dict[str, str]) -> list[str]
- load_state · function · L248-L249 — def load_state(path: Path = STATE_PATH) -> dict
- main · function · L252-L279 — def main(argv: list[str] | None = None) -> int
