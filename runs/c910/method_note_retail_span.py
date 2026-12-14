"""Chain 910 (session 23016): the method note brought up to the thirty's last question (retail power, a span of months).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_retail_span.py

One sentence replaced (it said one question was left) and one paragraph appended. Worked on as LF text and written back
with the file's own ending. Each old text must be there exactly once; it refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
OLD = ("With it the thirty give 23 of the 24 the "
       "warehouse can answer (`docs/state/c910/thirty_after_fuel_shares.json`); the one left asks for retail prices over the last twelve months.")
NEW = ("With it the thirty give 23 of the 24 the "
       "warehouse can answer (`docs/state/c910/thirty_after_fuel_shares.json`); the one left asked for retail prices over the last twelve months "
       "(next paragraph).")
TEXT = (
    "**A span of months ending with the latest month held** (`q_retail_power`, session 23016; the thirty's b04). \"Over the last twelve months\" "
    "was given the latest month alone until session 23014, which refused it by name. It is now read: the last N months the tables hold for the "
    "place and sector (N from 2 to 36), which must be consecutive (a month not held is not filled), summed as the answer sums a year: sales "
    "added, the price as the months' revenue over their sales, customers the monthly mean. The first sentence names the span's last month, and "
    "the card says the span ends with the latest month held, not with today. A span beside a year or a month named, and a figure for each month, "
    "are refused by name; \"over the last year\" with no year named stays refused. Set side by side, each state is asked alone and the engine "
    "refuses the whole when the sides' periods differ (`tests/test_session23016_research_retail_months_back.py`, 7 tests; "
    "`docs/state/c910/modules/retail_months_back.md`; hand check `runs/c910/handcheck_b04.py`). With it the thirty give 24 of the 24 the "
    "warehouse can answer, each reprinted by its Python file and checked by hand by another route, and refuse the 6 it must "
    "(`docs/state/c910/thirty_after_retail_span.json`). That count is of thirty questions the answers were then written or mended for: the two "
    "twenties of near neighbours, asked of the same answers, each found four of twenty given an answer to a question that was not asked.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if s.count(OLD) != 1 or "**A span of months ending with the latest month held**" in s:
    raise SystemExit(f"not written: the old text is there {s.count(OLD)} times, or the paragraph is already there")
if chr(0x2014) in TEXT + NEW:
    raise SystemExit("an em dash in the text: nothing written")
s = s.replace(OLD, NEW).rstrip("\n") + "\n\n" + TEXT
open(P, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("written;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
