"""Chain 910 (session 23019): one paragraph appended to docs/methods/research_typed_questions.md (the second thirty).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_second_thirty.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**A second thirty of decision questions** (session 23019; `thirty_b_c910.json`, written before any table was opened for them and committed "
    "before any was asked). The first thirty are answered 24 of 24 by answers written or mended for them, so a second thirty of new questions in "
    "the same four voices is the fairer count. Of the thirty, 25 are questions the warehouse's tables could answer and 5 it must refuse (a market "
    "ERCOT does not have, ISO-NE, MISO, a delivered price, the tracker built from news text). Main's engine, with no model, answered 10: 6 the "
    "question asked and 4 a neighbouring one. This branch as it stood answered 16: 12 the question asked, 3 a neighbouring one, 1 with another "
    "denominator than the one asked, and it refused 4 it could answer, one of them falsely (`thirty_b_c910_results.json`; main's in "
    "`docs/state/c910/thirty_b_main.json` on `wip/c910-notes`). After the mends it answers 18 of the 25, each reprinted by its Python file, none "
    "with a neighbouring answer, and none of the 5 (`thirty_b_c910_results_after.json`). The mends "
    "(`tests/test_session23019_research_second_thirty.py`, 16 tests): LNG \"in 2025, against 2024\" is the later year against the year before "
    "(it was refused as two years); a county, a city or a utility is not given the state's battery or generator total; CAISO's hubs "
    "(`q_hub_price_year`) and the battery fleet's balancing areas (`q_battery_fleet_years`) can be set side by side; curtailment asked for each "
    "month leads with the range of the twelve and lists them; the modeled battery's months are counted against a level in dollars; and the queue "
    "outcomes answer, asked of the projects that entered in a year and not of those that left, gives the shares of all that entered, the still "
    "waiting among them. Three of the new figures were recomputed by hand with the `csv` module "
    "(`docs/state/c910/modules/second_thirty/handcheck.txt`). Still not answered of the 25: a price over hours of the day, solar or wind that "
    "began operating in a year, a hub's highest price and its day, large loads still waiting, a county, MW of one fuel in two grids' queues, "
    "and the tons of a load in SPP in 2025 (its hourly rate is held for 7,679 of 8,760 hours).\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**A second thirty of decision questions**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
