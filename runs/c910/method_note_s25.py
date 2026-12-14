"""Chain 910 (session 23025): one paragraph appended to docs/methods/research_typed_questions.md (capacity_states).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_s25.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**A technology's capacity by state** (`q_capacity_states`, session 23025; the third thirty's x07). The generator card's technologies, "
    "ranked by state: EIA-860M's operating generators of one technology in the table's latest month, nameplate MW summed by state, the largest "
    "first (a tie by the state's code), for the number of states asked (two to ten; five when none is named). In October 2026 the most solar "
    "was in Texas, 35,079 MW, then California (26,016 MW) and Florida (13,494 MW), 43 percent of the country's 175,075 MW between the three; "
    "every figure was recounted by hand with the `csv` module (`docs/state/c910/modules/capacity_states/handcheck.txt`). Battery storage keeps "
    "its own answer. Its fifteen probe questions, written before it was run (`runs/c910/capacity_states_probe.txt`), found two faults, both "
    "mended: \"which twenty states\" was given five (a count worded beyond ten is now refused by name), and \"which state generated the most "
    "electricity from solar\" was given the country's total by the generation mix answer, older than this chain (a ranking of states is not "
    "taken by it now). `tests/test_session23025_research_capacity_states.py` (7 tests). With it the third thirty give 21 of the 24 the tables "
    "could answer; the first asking, 17 of 24, remains the figure to quote.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**A technology's capacity by state**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
