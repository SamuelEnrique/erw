"""Chain 910: the landing branch's tenth commit (documents only) in the notes: row C910-11.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_c910_11.py <HH:MM, read from the clock by the caller>
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
now = sys.argv[1]
ROW = (
    "| C910-11 | `wip/c910-research-land` at `cb9b2d30b`, the tenth commit, on top of C910-10's `d6982f9a0` (from `wip/c910-research` "
    "`c0135c7cd`) | Documents only: `docs/methods/research_typed_questions.md`, four sentences. The note's count of the second thirty "
    "corrected: 24 questions the tables could answer and 6 the warehouse must refuse, not 25 and 5 (large loads still waiting for ERCOT's "
    "approval are in no public table) | No code changed since `d6982f9a0`, whose gates stand (376 passed, 4 skipped). On this commit: "
    "`scripts/scv_freeze.py check` exit 0; no em dash in the file; the diff is 2 lines of the note | Nothing but the note | requested with "
    "C910-9 or C910-10, whichever lands last: without it the note on main would carry the wrong count |\n"
)
EDITS = {
    "docs/reviews/review-2026-12-14-oldlaptop.md": [
        ("- **C910-10, requested after C910-9:**",
         "- **C910-11, requested with C910-10:** one documents-only commit further (`cb9b2d30b`): the method note's count of the second thirty "
         "corrected (24 and 6, not 25 and 5). The landing branch's head.\n"
         "- **C910-10, requested after C910-9:**"),
    ],
    "docs/state/progress_c910.md": [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         f"- {now} The same count corrected in the method note: `wip/c910-research` `c0135c7cd`; the landing branch `cb9b2d30b` (ten commits, the "
         "tenth documents only; `scv_freeze.py check` 0); row C910-11.\n"
         "- If this window stops here, what is left: nothing half done on any branch;"),
    ],
}
out = {}
for rel, pairs in EDITS.items():
    p = os.path.join(ROOT, rel)
    raw = open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        if s.count(old) != 1 or chr(0x2014) in new:
            raise SystemExit(f"{rel}: old text is there {s.count(old)} times: nothing written")
        s = s.replace(old, new)
    out[p] = s.replace("\n", nl)
p = os.path.join(ROOT, "docs/state/landing_request_window1.md")
raw = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "| C910-11 |" in s:
    raise SystemExit("the landing file: the row is already there: nothing written")
out[p] = (s.rstrip("\n") + "\n" + ROW).replace("\n", nl)
for p, s in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s)
    print("written:", os.path.relpath(p, ROOT))
