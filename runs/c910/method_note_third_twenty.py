"""Chain 910 (session 23017): one paragraph appended to docs/methods/research_typed_questions.md (the third twenty).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_third_twenty.py

Worked on as LF text and written back with the file's own ending. It refuses to run twice.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
TEXT = (
    "**A third twenty of near neighbours** (session 23017; `twenty_c_c910.json`, written and committed before any was asked, aimed at the two "
    "newest answers, the answers that read the large tables, and side by side). Eleven were answered, four of them with an answer to a question "
    "that was not asked, and one question an answer should take went to none (`twenty_c_c910_results.json`). Each is mended and pinned "
    "(`tests/test_session23017_research_third_twenty.py`, 8 tests): the queue's shares by fuel refuse a pairing of two technologies (\"solar "
    "paired with storage\" was given each fuel's share) and, with the queue card (`q_queue_mw`), a comparison with an earlier day (\"compared "
    "with a year ago\" was given the report as it stands); the flat load's dollars refuse real-time prices (they were given day-ahead dollars), "
    "and the first sentence now says \"at day-ahead prices\" whenever it gives dollars; the battery spread at hubs leads with the hubs the "
    "question names and then says where they stand among the four (it led with the widest and the narrowest whatever was asked; all twelve "
    "figures of that card were recomputed by hand, `docs/state/c910/modules/third_twenty/k12_handcheck.txt`); the premium count is picked for "
    "ERCOT's Houston hub. After the mends nine of the twenty are answered, each reprinted, and none with a neighbouring answer "
    "(`twenty_c_c910_results_after.json`). The thirty, the two earlier twenties, the ten and chain 840's five twenties were asked again: no "
    "outcome, answer or number moved. Three twenties, four neighbouring answers found in each: the rate did not fall from one round to the "
    "next, so a fourth would be expected to find more.\n"
)
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "**A third twenty of near neighbours**" in s:
    raise SystemExit("already appended: nothing written")
if chr(0x2014) in TEXT:
    raise SystemExit("an em dash in the text: nothing written")
open(P, "w", encoding="utf-8", newline="").write((s.rstrip("\n") + "\n\n" + TEXT).replace("\n", nl))
print("appended;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
