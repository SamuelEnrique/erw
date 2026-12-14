"""Chain 910: one paragraph appended to docs/methods/research_typed_questions.md (the mends after side by side).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_mends.py

The file is read with its own line endings, worked on as LF text, and written back with the ending it had (memory:
a doubled carriage return made git store the whole note as changed on 14 December). It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**Mends after it** (sessions 23013 and 23014, the same day). Three faults of answers older than this chain, found while side by side was built, "
    "are refusals that name what was asked (`tests/test_session23013_research_three_refusals.py`): the queue answer (`q_queue_mw`) does not take a "
    "question that asks for a share, a percent or a proportion (it gave projects and MW); the retail power answer (`q_retail_power`) does not take "
    "\"last year\", \"the past year\" or \"this year\" with no year named (it gave the latest month), nor a part of a state such as West Texas (it read "
    "Texas). A second twenty of near neighbours, written and committed before the engine was run on any (`twenty_b_c910.json`), had fifteen "
    "answered, three of them by a neighbouring answer (`twenty_b_c910_results.json`). Each is mended and pinned "
    "(`tests/test_session23013_research_second_twenty.py`): the premium count (`q_premium_years_count`) reads the hub the question names, since "
    "`ercot_peak_premium_annual` holds the four trading hubs, the hub average and the bus average, says so when no hub is named (the bus average), "
    "and refuses a zone, a node or a region of Texas; the spot price by year (`q_spot_price_years`) refuses a season, a quarter or a month; the "
    "latest-month capacity card (`q_capacity_by_technology`) does not take a run of year-ends. After the mends thirteen of the second twenty are "
    "answered, each reprinted by its Python file, and none by a neighbouring answer (`twenty_b_c910_results_after.json`); the West hub's count "
    "(three of the five whole years 2021 to 2025 above USD 10.00) was read by hand from the table's five rows. The thirty, the first twenty and the "
    "ten side-by-side neighbours were asked again on the final code: every outcome, answer and number is as before "
    "(`docs/state/c910/thirty_final.json`, `twenty_c910_final.json`, `ten_sides_c910_final.json`; `runs/c910/results_compare.py`), and none of "
    "the 192 earlier test questions is picked by a different answer.\n"
)

raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**Mends after it**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
s = s.rstrip("\n") + "\n\n" + TEXT
open(P, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
