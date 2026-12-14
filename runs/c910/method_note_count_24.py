"""Chain 910: the method note's count of the second thirty corrected: 24 questions the tables could answer and 6 the
warehouse must refuse, not 25 and 5 ("large loads still waiting for ERCOT's approval" is held by no public table).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_count_24.py

Worked on as LF text and written back with the file's own ending. Each old text must be there exactly once.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
PAIRS = [
    ("Of the thirty, 25 are questions the warehouse's tables could answer and 5 it must refuse (a market ERCOT does not have, ISO-NE, MISO, a "
     "delivered price, the tracker built from news text).",
     "Of the thirty, 24 are questions the warehouse's tables could answer and 6 it must refuse (a market ERCOT does not have, ISO-NE, MISO, a "
     "delivered price, the tracker built from news text, and the large loads still waiting for ERCOT's approval, which no public table holds; "
     "this note counted that one as answerable, 25 and 5, until its table was read)."),
    ("After the mends it answers 18 of the 25, each reprinted by its Python file, none with a neighbouring answer, and none of the 5",
     "After the mends it answers 18 of the 24, each reprinted by its Python file, none with a neighbouring answer, and none of the 6"),
    ("Still not answered of the 25: a price over hours of the day, solar or wind that began operating in a year, a hub's highest price and its day, "
     "large loads still waiting, a county,",
     "Still not answered of the 24: a price over hours of the day, solar or wind that began operating in a year, a hub's highest price and its day, "
     "a county,"),
    ("With them the second thirty give 20 of the 25 the tables could answer. Not answered still: a price over hours of the day, large loads still "
     "waiting, a county,",
     "With them the second thirty give 20 of the 24 the tables could answer. Not answered still: a price over hours of the day, a county,"),
]
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
bad = [(o[:70], s.count(o)) for o, _ in PAIRS if s.count(o) != 1]
if bad:
    raise SystemExit(f"not written: {bad}")
for o, n in PAIRS:
    if chr(0x2014) in n:
        raise SystemExit("an em dash in the text: nothing written")
    s = s.replace(o, n)
open(P, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("written:", len(PAIRS), "|", "CRLF" if nl == "\r\n" else "LF", "endings kept")
