"""Chain 910: one sentence added to the method note's "Mends after it" paragraph (the second twenty's m14).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\method_note_m14.py

Worked on as LF text and written back with the file's own ending. The old text must be there exactly once.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "methods", "research_typed_questions.md")
OLD = "the latest-month capacity card (`q_capacity_by_technology`) does not take a run of year-ends. "
NEW = (OLD + "A fourth (m14) had the right figures in the wrong order: asked what share of the MW reached operation, the queue outcomes answer "
       "(`q_queue_outcomes`) led with the share of the projects and gave the MW in its second paragraph; its first sentence now gives the measure "
       "asked and the other beside it (the Southwest Power Pool: 10.5 percent of 427,953 MW, 13.9 percent of 2,145 projects; read by hand with the "
       "`csv` module, `runs/c910/handcheck_m14.py`). ")
raw = open(P, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if s.count(OLD) != 1 or chr(0x2014) in NEW:
    raise SystemExit(f"not written: the old text is there {s.count(OLD)} times")
open(P, "w", encoding="utf-8", newline="").write(s.replace(OLD, NEW).replace("\n", nl))
print("written;", "CRLF" if nl == "\r\n" else "LF", "endings kept")
