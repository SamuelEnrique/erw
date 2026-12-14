"""Chain 910 (session 23024): one paragraph appended to docs/methods/research_typed_questions.md (years as sides).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_year_sides.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**One year against another** (session 23024). Three of the day's question sets left \"in 2025, against 2024\" refused by an answer that "
    "reads one year (the third thirty's y02; the fifth twenty's e03 and e17). Side by side already asks an answer once a side for its "
    "interchangeable entities, and for an answer that reads one year at a time a year is such a side. An answer says so with `YEAR_SIDES = "
    "True` (six do: `q_ercot_hub_price`, `q_spp_hub_year`, `q_hub_price_year`, `q_battery_capacity`, `q_capacity_by_technology`, "
    "`q_retail_power`); the engine tries the answer's own entities first, as before, and the years only when those give no sides, so no card of "
    "today changes. The pattern is the same exact one: a comparison word; one year before it; after it one or two other years and nothing the "
    "part before does not hold (a later side cannot bring a hub and a year of its own). The sides' numbers carry the prefixes y2025, y2024; "
    "the one label has its year replaced by \"the year\"; a year not held whole refuses the whole by name (SPP's North hub in 2024: 2,929 of "
    "its hours held). An answer that already sets a year beside the year before (curtailment, LNG, the reserve prices, the premium) does not "
    "say `YEAR_SIDES` and is as it was. ERCOT's hub average: USD 33.50 per MWh day-ahead in 2025 against USD 28.09 in 2024, both recomputed by "
    "hand (`docs/state/c910/modules/year_sides/handcheck.txt`); `tests/test_session23024_research_year_sides.py` (9 tests); fourteen probe "
    "questions in `runs/c910/year_sides_probe.txt`. With it the third thirty give 20 of the 24 the tables could answer; the first asking, 17 "
    "of 24, remains the figure to quote.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**One year against another**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
