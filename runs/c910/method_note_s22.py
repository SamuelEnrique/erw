"""Chain 910 (session 23022): one paragraph appended to docs/methods/research_typed_questions.md (battery_counties).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_s22.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**Batteries by county** (`q_battery_counties`, session 23022; the second thirty's d08 and the fifth twenty's e20). EIA-860M lists a county "
    "for each generator's plant. The answer reads one state's operating batteries in the table's latest month and ranks its counties by "
    "nameplate MW (a tie by the county's name), or gives the one county the question names with its rank and its share of the state's MW. In "
    "October 2026 the most in Texas was in Brazoria County, 2,010 MW in 20 generators, then Pecos (1,010 MW), Fort Bend (850), Harris (776) and "
    "Hidalgo (758), of 19,805 MW in 93 counties; every figure was recounted by hand with the `csv` module "
    "(`docs/state/c910/modules/battery_counties/handcheck.txt`). A county's MW is where the plants stand, not where their power is used or "
    "where they settle. No state named, a county the state's rows do not hold, a past year, what was added, planned or least, and a count of "
    "counties are refused or not taken (`tests/test_session23022_research_battery_counties.py`, 6 tests; fifteen probe questions in "
    "`runs/c910/battery_counties_probe.txt`). With it the second thirty give 21 of the 24 the tables could answer. Not answered still: a price "
    "over hours of the day, the MW of one fuel in two grids' queues, and the tons of a load in SPP in 2025.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**Batteries by county**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
