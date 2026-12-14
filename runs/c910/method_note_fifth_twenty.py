"""Chain 910 (session 23021): one paragraph appended to docs/methods/research_typed_questions.md (the fifth twenty).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_fifth_twenty.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**A fifth twenty of near neighbours** (session 23021; `twenty_e_c910.json`, written and committed before any was asked, aimed at what "
    "sessions 23019 and 23020 had added in the hour before). Eight were answered, two of them the question asked "
    "(`twenty_e_c910_results.json`). The ERCOT hub price answer, which had just been let through to questions with \"highest\" in them, gave "
    "the year's highest price to \"in each month of 2025\" and to \"the second-highest\", and the year's means to \"how many times did the price "
    "reach the price cap\": a part of a period, a rank, and a count with no level in USD per MWh are now refused by name, before any table is "
    "read, and a price cap is not taken. The battery month answer counted \"from energy alone\" on energy and ancillary services together (not "
    "taken now). The queue outcomes answer gave the MW of the projects that had left to a question about the MW that entered in a year: by MW "
    "too, it now gives the shares of all that entered (CAISO, 2020: 64,099 MW entered; 0.2 percent had reached operation by the end of 2025, "
    "72.8 percent had withdrawn, 27.0 percent were still active). The interconnection time answer, older than this chain, gave the projects "
    "that reached operation in 2019 to \"the projects that entered the queue in 2019 and withdrew\" (not taken now: the year it reads is the "
    "year of operation). One question went to no answer that an answer should take: the share still active of a year's entrants, now the queue "
    "outcomes answer's (ERCOT's battery requests of 2021: 159; 9.4 percent operating, 10.7 percent withdrawn, 79.9 percent still active or "
    "suspended). Both cohorts were recounted by hand (`docs/state/c910/modules/fifth_twenty/handcheck.txt`); "
    "`tests/test_session23021_research_fifth_twenty.py` (8 tests). After the mends four of the twenty are answered, each as asked "
    "(`twenty_e_c910_results_after.json`), and every earlier question set gives the outcomes it gave. Five rounds: four, four, four, nine and "
    "six answers that were not the question asked. The last two rounds were the highest, and each was aimed where no round had yet looked: at "
    "the answers on main, and at an hour's new code. The count does not show the answers converging; it shows that each new reading of a "
    "question needs its own round.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**A fifth twenty of near neighbours**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
