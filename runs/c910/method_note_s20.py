"""Chain 910 (session 23020): one paragraph appended to docs/methods/research_typed_questions.md (two of the second
thirty's questions that no answer took).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_s20.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**Two of the second thirty that no answer took** (session 23020). Both were held by a card already and kept from the question. The "
    "generator card (`q_capacity_by_technology`) reads EIA-860M's operating generators, each with the year it began operating; like the battery "
    "card it now reads the generators that began operating in a year named and still operate, and its technologies can be set side by side "
    "(d02: in Texas, 8,280 MW of solar against 1,667 MW of wind began operating in 2025 and still ran in October 2026). A year named any other "
    "way is refused by name: the table holds its latest month only. The ERCOT hub price answer (`q_ercot_hub_price`) held the period's highest "
    "real-time interval in its second paragraph and was kept from every question with \"highest\" in it (row BW30); it now leads with the highest "
    "price when that is asked, the real-time 15-minute interval and the day-ahead hour (a new number, `dam_max_usd`), each with its time on the "
    "Central clock (n02: at the hub average in 2025, USD 3,553.10 per MWh in the interval beginning 7 April 2025, 06:45; day-ahead USD 813.12 "
    "in the hour beginning 20 February 2025, 07:00). The lowest price, a peak and a spike are still not taken, and a day asked for any other "
    "reason is refused by name. Both were recomputed by hand with the `csv` module (`docs/state/c910/modules/capacity_began/handcheck.txt`, "
    "`ercot_highest/handcheck.txt`); `tests/test_session23020_research_capacity_began.py` (10 tests). With them the second thirty give 20 of the "
    "25 the tables could answer. Not answered still: a price over hours of the day, large loads still waiting, a county, the MW of one fuel in "
    "two grids' queues, and the tons of a load in SPP in 2025.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**Two of the second thirty that no answer took**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
