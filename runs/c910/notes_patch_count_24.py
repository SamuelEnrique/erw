"""Chain 910: a count of this chain's own corrected. The second thirty were said to hold 25 questions the tables could
answer and 5 the warehouse must refuse. One of the 25, "How many MW of large loads were still waiting for ERCOT's approval
to energize in its latest report?", is held by no public table (ercot_large_load_status holds the MW approved and the
peaks; large_load_waits is internal). It is a question the warehouse must refuse: 24 and 6.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_count_24.py

Each old text must be there exactly once; every file is worked on as LF text and written back with its own ending. It
writes nothing unless every change of every file can be made.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DASH = chr(0x2014)
EDITS = {
    "docs/reviews/research-thirty-2026-12-14.md": [
        ("Read by hand against the tables: 25 are questions the warehouse's tables could answer and 5 it must refuse (a capacity price in ERCOT, which "
         "has no such market; ISO-NE; MISO; a delivered price in Phoenix; data centers announced, which only the tracker built from news text holds).",
         "Read by hand against the tables: 24 are questions the warehouse's tables could answer and 6 it must refuse (a capacity price in ERCOT, which "
         "has no such market; ISO-NE; MISO; a delivered price in Phoenix; data centers announced, which only the tracker built from news text holds; "
         "and the large loads still waiting for ERCOT's approval, which its status report as held does not give and the one table of waits holds "
         "as internal). This page said 25 and 5 until 15:45 UTC: the large-load question had been counted as answerable before its table was read."),
        ("| Of the 25 the tables could answer |", "| Of the 24 the tables could answer |"),
        ("| Taken by no written answer | 8 | 4 | 3 |", "| Taken by no written answer | 7 | 3 | 2 |"),
        ("| Of the 5 it must refuse: answered | 0 | 0 | 0 |", "| Of the 6 it must refuse: answered | 0 | 0 | 0 |"),
        ("That makes 20 of the 25. Still not answered, each from a table the warehouse holds: a price over hours of the day; large loads still waiting "
         "for approval; a county; the MW of one fuel in two grids' queues;",
         "That makes 20 of the 24. Still not answered, each from a table the warehouse holds: a price over hours of the day; a county; the MW of "
         "one fuel in two grids' queues;"),
        ("main's engine gives the question asked 6 times of 25 and a neighbouring answer 4 times; the branch gives the question asked 20 times of 25",
         "main's engine gives the question asked 6 times of 24 and a neighbouring answer 4 times; the branch gives the question asked 20 times of 24"),
    ],
    "docs/reviews/review-2026-12-14-oldlaptop.md": [
        ("Of 25 new questions the tables could answer, with no model:", "Of 24 new questions the tables could answer, with no model:"),
        ("Of the 5 it must refuse, none was answered by either.",
         "Of the 6 it must refuse, none was answered by either. (This bullet said 25 and 5 until 15:45 UTC: one question, large loads still "
         "waiting for ERCOT's approval, is held by no public table.)"),
        ("  - Not answered still: a price over hours of the day; large loads still waiting; a county; one fuel's MW in two grids' queues.\n",
         "  - Not answered still: a price over hours of the day; a county; one fuel's MW in two grids' queues.\n"),
    ],
    "docs/accelerator/evidence_2026-12-14.md": [
        ("of the 25 the warehouse's tables could answer, main answered 10, 6 of them the question asked and 4 a neighbouring one; it refused 7 by name "
         "and took 8 to no written answer. Of the 5 it must refuse it answered none",
         "of the 24 the warehouse's tables could answer, main answered 10, 6 of them the question asked and 4 a neighbouring one; it refused 7 by name "
         "and took 7 to no written answer. Of the 6 it must refuse it answered none"),
        ("the branch answered 20 of the 25 the tables could answer, none with a neighbouring answer, and none of the 5 it must refuse.",
         "the branch answered 20 of the 24 the tables could answer, none with a neighbouring answer, and none of the 6 it must refuse."),
    ],
    "docs/state/progress_c910.md": [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         "- 15:45 A count of this chain's own corrected: the second thirty hold 24 questions the tables could answer and 6 the warehouse must "
         "refuse, not 25 and 5 as the two entries above say. \"Large loads still waiting for ERCOT's approval\" is in no public table "
         "(`ercot_large_load_status` holds the MW approved and the peaks; `large_load_waits` is internal). Main's engine: 6 asked and 4 "
         "neighbouring of 24; the branch 20 of 24. Corrected in the review, the review page, the evidence file and the method note.\n"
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
        if DASH in new or s.count(old) != 1:
            raise SystemExit(f"{rel}: old text is there {s.count(old)} times: nothing written: {old[:90]}")
        s = s.replace(old, new)
    out[p] = s.replace("\n", nl)
for p, s in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s)
    print("written:", os.path.relpath(p, ROOT))
