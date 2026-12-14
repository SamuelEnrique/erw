"""Chain 910: the later cards read by the editor's standard, added to the thirty's review after the read of the first eleven.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_editor_later.py

The anchor must be there exactly once; the file is worked on as LF text and written back with its own ending.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "reviews", "research-thirty-2026-12-14.md")
ANCHOR = "## Twenty near neighbours, and what they caught\n"
TEXT = (
    "## The later cards, read by the same standard\n\n"
    "The cards written after that read: the two for the first thirty's last questions (i03, b04) and the twenty the second thirty got "
    "(`docs/state/c910/thirty_b_results_after.txt` holds each first sentence).\n\n"
    "- **Three first sentences pass \"one breath\",** which none of the first eleven did. \"ERCOT's news releases and operations messages list no "
    "Energy Emergency Alert in 2025\" (g03). The two retail cards set side by side: three prices in a unit a buyer uses (b04: Texas 6.69 cents "
    "per kWh, Arizona 7.81, Ohio 9.95; g02 likewise).\n"
    "- **Three could be said aloud and would move what a reader believes.** None of the 77 solar projects that entered CAISO's queue in 2019 "
    "had reached operation six years on (d05). By the MW of the projects that name it, battery storage is 35 percent of ERCOT's queue and 95 "
    "percent of CAISO's, where most projects are hybrids (i03). Texas added five times the solar it added wind in 2025 (d02: 8,280 MW against "
    "1,667). The card states the two figures and not the ratio or the years; the sentence a person would say is not the card's.\n"
    "- **A side-by-side card of two sides leads with both sides' whole sentences.** CAISO's NP15 against SP15 (n05) runs to 399 characters and "
    "sixteen numbers where the question asked for two means; the card of three sides gets one short line (\"Hours of 2025 with a day-ahead "
    "price below zero: SP15 976 hours; NP15 288 hours; ZP26 952 hours\"). The rule is length: the short line is used only past 420 characters "
    "(`SUBTITLE_MAX` in `engine.py`). Using the short line whenever a question sets sides against each other would be a change to every "
    "two-side card's first sentence. Not made here.\n"
    "- **One card prints cents to three decimals.** g02: \"Georgia 11.534 cents per kWh\". The engine adds a decimal when the difference of two "
    "printed figures would not equal the printed difference. A buyer's unit has two decimals at most. Not mended.\n"
    "- **A caveat that changes the reading is in the first sentence, not below it,** on the cards where it matters most: \"153 of 258 projects "
    "name two technologies and each is counted with its whole MW\" (i03); \"modeled\" and \"with perfect foresight\" (d07, n01); \"the twelve "
    "months to September 2026\" (b04: the span ends with the latest month held, not today).\n"
    "- **None has a comparison from the reader's world or a person in it,** as before. They answer a question a person in the trade asked.\n"
    "- **A refusal is sometimes the better card.** \"No grid named holds a day-ahead price and an hourly CO2 rate in the same hour in at least "
    "95 percent of the hours in 2025: SPP 7,679 of 8,760 hours\" (g01) tells a buyer exactly what is missing; the dollars alone could have been "
    "given and were not, because the question asked for both.\n\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if s.count(ANCHOR) != 1 or "## The later cards, read by the same standard" in s or chr(0x2014) in TEXT:
    raise SystemExit(f"not written: the anchor is there {s.count(ANCHOR)} times, or the section is already there")
open(P, "w", encoding="utf-8", newline="").write(s.replace(ANCHOR, TEXT + ANCHOR).replace("\n", nl))
print("written")
