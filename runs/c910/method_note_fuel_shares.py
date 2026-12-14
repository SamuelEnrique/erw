"""Chain 910 (session 23015): one paragraph appended to docs/methods/research_typed_questions.md (queue_fuel_shares).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_fuel_shares.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**A queue's MW by fuel, as shares** (`q_queue_fuel_shares`, session 23015; the thirty's i03, refused until then). The answer asks the queue "
    "card (`q_queue_mw`) once for every active project of each grid named (one to three) and once for each fuel named (or all five), and divides: "
    "the share of a queue's active MW, or of its projects, in the projects that name battery storage, solar, wind, gas or nuclear. The denominator "
    "is every active project, whatever its technology. ERCOT's and CAISO's own reports give a project that names two technologies one MW figure, "
    "so such a project is counted under each fuel it names with its whole MW and two fuels' shares overlap: where a queue holds such projects the "
    "first sentence says how many (153 of CAISO's 258 active projects in its report read on 7 December 2026; none in ERCOT's), and the second "
    "paragraph gives the MW of the projects that name each fuel alone. A group of fuels (\"renewable\"), a past year, and what left a queue are "
    "refused by name. Its near neighbours caught the queue outcomes answer giving, to \"what share of the MW withdrawn was solar\", the share of "
    "the solar projects that withdrew; that wording is now refused (`tests/test_session23015_research_queue_fuel_shares.py`, 12 tests; "
    "`docs/state/c910/modules/queue_fuel_shares.md`; hand check `runs/c910/handcheck_fuel_shares.py`). With it the thirty give 23 of the 24 the "
    "warehouse can answer (`docs/state/c910/thirty_after_fuel_shares.json`); the one left asks for retail prices over the last twelve months.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**A queue's MW by fuel, as shares**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
