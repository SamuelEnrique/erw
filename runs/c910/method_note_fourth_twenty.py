"""Chain 910 (session 23018): one paragraph appended to docs/methods/research_typed_questions.md (the fourth twenty).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_fourth_twenty.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**A fourth twenty, for the older answers** (session 23018; `twenty_d_c910.json`, written and committed before any was asked). The first "
    "three twenties were aimed at chain 910's own answers. This one put a condition, a measure or a place beside the question of an answer older "
    "than the chain, in a developer's, a lender's, a large-load buyer's and a venture investor's words. Thirteen were answered, by this branch "
    "and by main's engine alike (`docs/state/c910/twenty_d_main.json` on `wip/c910-notes`): four the question asked; eight with the condition "
    "dropped and the whole period or population given (\"during the solar hours\", \"in the summer of 2025\", \"on how many days\", \"the largest "
    "industrial customers\", \"have posted financial security\", \"in each of the last three years\", \"is data centers\", \"at ERCOT's West "
    "hub\"); one with the two fuels asked added into one figure. Five of the eight are conditions no card applies, and they join the engine's "
    "list (`engine.CONDITION`, the rule of row BW58): hours of the day, a season, a count of days, a size of customer or project, a stage of "
    "the queue. A card that reads one declares it (`CONDITIONS_READ`: the reserve margin's season, the notices' days, net summer capacity, the "
    "V C Summer plant, and the two answers that refuse a season in their own words). The other four are the answers' own: the premium from one "
    "year to another reads the hub named, as the count answer does; the generation mix gives each fuel named and then their sum; the data center "
    "construction answer does not take \"in each of the last three years\"; the large-load answer does not take \"is data centers\" "
    "(`tests/test_session23018_research_fourth_twenty.py`, 11 tests, one of them that every answer's own example question is still its own). "
    "After the mends six of the twenty are answered, none with a neighbouring answer, and fourteen go to no written answer "
    "(`twenty_d_c910_results_after.json`). None of the 192 earlier test questions is picked by a different answer (one, a count of notice-days, "
    "moved until its answer declared the condition); the thirty, the three earlier twenties, the ten, chain 840's five twenties and the twelve "
    "stored cards' questions give the same outcomes and numbers as before (`docs/state/c910/stored_after_mends.txt`). The longer list is a list: "
    "a condition worded another way is still dropped, and each further twenty should be expected to find some.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**A fourth twenty, for the older answers**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
