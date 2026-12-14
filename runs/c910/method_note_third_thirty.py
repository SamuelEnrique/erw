"""Chain 910 (session 23023): one paragraph appended to docs/methods/research_typed_questions.md (the third thirty).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_third_thirty.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**A third thirty of decision questions** (session 23023; `thirty_c_c910.json`, written before any table was opened for them and committed "
    "before any was asked). The first two thirties each had answers written or mended for them; the third's first asking is the measure of "
    "what a new decision question gets after the day's work. Read against the tables, 24 are questions the warehouse's tables could answer and "
    "6 it must refuse (a forward price, NYISO, a load's wait in Georgia, reactor restarts, batteries in every US queue, which needs the held "
    "grids' rows, and ERCOT's curtailment, which no table holds). Main's engine, with no model, answered 14: 13 the question asked and 1 a "
    "neighbouring one. This branch answered 19 at first asking: 17 the question asked, 1 a neighbouring one (a ranking of states given the "
    "country's total, by an answer older than the chain), 1 with the figure asked in its second paragraph (a battery's twelve months \"in "
    "total\"); it refused 4 it could answer, one of them falsely, and 1 rightly for thin data (`thirty_c_c910_results.json`; main's in "
    "`docs/state/c910/thirty_c_main.json` on `wip/c910-notes`). The three faults are mended "
    "(`tests/test_session23023_research_third_thirty.py`, 8 tests): the generator card does not take a ranking of states; the battery month "
    "answer leads with the sum when the total is asked (the 4-hour battery at ERCOT's hub average: USD 81,402 per MW over the twelve months to "
    "September 2026, modeled with perfect foresight); and the reserve price answer, asked one year whose year before is not held whole, gives "
    "the year alone and says why (ECRS in 2024: USD 8.23 per MW per hour; 2023 is held from 10 June) where it had refused. Both figures were "
    "recomputed by hand (`docs/state/c910/modules/third_thirty/handcheck.txt`). After the mends: 19 of the 24, each as asked "
    "(`thirty_c_c910_results_after.json`). The first asking is the figure to quote: on new questions, 17 of 24 answered as asked and 2 of the "
    "19 answers given not the question asked.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**A third thirty of decision questions**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
