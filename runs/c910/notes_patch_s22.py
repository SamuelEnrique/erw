"""Chain 910: the county answer (session 23022) in the notes: row C910-13, the second thirty at 21 of 24, twelve new answers.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_s22.py <HH:MM, read from the clock by the caller>

Each old text must be there exactly once; every file is worked on as LF text and written back with its own ending. It
writes nothing unless every change of every file can be made.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DASH = chr(0x2014)
now = sys.argv[1]
h, m = now.split(":")
pst = f"{(int(h) - 8) % 24:02d}:{m}"
EVID = "docs/accelerator/evidence_2026-12-14.md"
LAND = "docs/state/landing_request_window1.md"
THIRTY = "docs/reviews/research-thirty-2026-12-14.md"
PAGE = "docs/reviews/review-2026-12-14-oldlaptop.md"
PROG = "docs/state/progress_c910.md"

ROW13 = (
    "| C910-13 | `wip/c910-research-land` at `641ab113b`, the twelfth commit, on top of C910-12's `44d238d5c` (from `wip/c910-research` "
    "`eeca4b9ad`). Every earlier row can land without it | A new written answer, `q_battery_counties` (session 23022; the second thirty's d08 "
    "and the fifth twenty's e20): one state's operating batteries in EIA-860M's latest month, its counties ranked by nameplate MW (a tie by "
    "the county's name), or the one county named with its rank and its share of the state's MW. One line of `engine.MODULES`. "
    "`tests/test_session23022_research_battery_counties.py` (6 tests on a made-up table); one paragraph of the method note; the stored CSV, "
    "Python and Stata files of d08 (32 KB) and the hand check | On the tree of that commit: the 23 new test files and the 9 earlier ones: 390 "
    "passed, 4 skipped, 0 failed. `scripts/scv_freeze.py check` exit 0. No em dash in the 12 files. `runs/c910/pick_regress.py`: 0 of 192. "
    "Asked again with no model: both thirties, the five twenties, the ten, chain 840's five twenties, the twelve stored questions: no outcome "
    "or answer moved but the two now answered. Every figure of the Texas and California cards recounted by hand with the `csv` module "
    "(`docs/state/c910/modules/battery_counties/handcheck.txt`). The Stata do-file is written and not run | As C910-1: no table, no `site/` "
    "file, no page a visitor sees | requested, after C910-12 |\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `44d238d5c`, written today on the code machine): eleven more written answers,",
         "(`wip/c910-research-land`, `641ab113b`, written today on the code machine): twelve more written answers,"),
        ("the branch answered 20 of the 24 the tables could answer,", "the branch answered 21 of the 24 the tables could answer,"),
        ("One of the eleven gives a flat load's day-ahead cost", "One of the twelve gives a flat load's day-ahead cost"),
        ("- **\"48 written answers\", or the thirty's count, as the product's.** Main holds 37 written answers. The eleven of today",
         "- **\"49 written answers\", or the thirty's count, as the product's.** Main holds 37 written answers. The twelve of today"),
    ],
    THIRTY: [
        ("| Answered, the question asked | 6 | 12 | 20 |", "| Answered, the question asked | 6 | 12 | 21 |"),
        ("| Taken by no written answer | 7 | 3 | 2 |", "| Taken by no written answer | 7 | 3 | 1 |"),
        ("The branch at 15:34, after its mends and two more answers", "The branch at 16:14, after its mends and three more answers"),
        ("That makes 20 of the 24. Still not answered, each from a table the warehouse holds: a price over hours of the day; a county; the MW of "
         "one fuel in two grids' queues;",
         "That makes 20 of the 24, and a county answer written after it (session 23022, committed 16:14 UTC: Texas's operating battery storage "
         "by county, Brazoria first with 2,010 MW of the state's 19,805 MW in 93 counties, recounted by hand) makes 21. Still not answered, each "
         "from a table the warehouse holds: a price over hours of the day; the MW of one fuel in two grids' queues;"),
        ("the branch gives the question asked 20 times of 24", "the branch gives the question asked 21 times of 24"),
    ],
    PAGE: [
        ("the branch 20 of 24 and none.", "the branch 21 of 24 and none."),
        ("`wip/c910-research-land`, eleven commits, head `44d238d5c`.", "`wip/c910-research-land`, twelve commits, head `641ab113b`."),
        ("On its tree: 384 tests passed, 4 skipped; the freeze check 0.", "On its tree: 390 tests passed, 4 skipped; the freeze check 0."),
        ("the branch gave 12 and 3 as it stood, and 20 and 0 after its mends.",
         "the branch gave 12 and 3 as it stood, and 21 and 0 after its mends and three more answers."),
        ("  - Not answered still: a price over hours of the day; a county; one fuel's MW in two grids' queues.\n",
         "  - For your read: the most battery storage operating in Texas in October 2026 was in Brazoria County, 2,010 MW, then Pecos (1,010), "
         "Fort Bend (850), Harris (776) and Hidalgo (758), of 19,805 MW in 93 counties (EIA-860M).\n"
         "  - Not answered still: a price over hours of the day; one fuel's MW in two grids' queues.\n"),
        ("- **Eleven new written answers on `wip/c910-research`** (ten, then `queue_fuel_shares`),",
         "- **Twelve new written answers on `wip/c910-research`** (ten, then `queue_fuel_shares` and `battery_counties`),"),
        ("three of them to what C910-10 added. 384 tests passed, 4 skipped; the freeze check 0. The landing branch's head.\n",
         "three of them to what C910-10 added. 384 tests passed, 4 skipped; the freeze check 0.\n"
         "- **C910-13, requested after C910-12:** one commit further (`641ab113b`): a new answer, batteries by county. 390 tests passed, 4 "
         "skipped; the freeze check 0. The landing branch's head.\n"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         f"- {now} A twelfth new answer, `q_battery_counties` (session 23022; the second thirty's d08, the fifth twenty's e20), recounted by hand: "
         "the second thirty at 21 of 24. `wip/c910-research` `2346daea0`; the landing branch `641ab113b` (twelve commits; gated on its own tree: "
         "390 passed, 4 skipped, `scv_freeze.py check` 0, no em dash); row C910-13.\n"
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
        if DASH in new:
            raise SystemExit(f"{rel}: an em dash in the new text: nothing written")
        if s.count(old) != 1:
            raise SystemExit(f"{rel}: old text is there {s.count(old)} times: nothing written: {old[:90]}")
        s = s.replace(old, new)
    if rel == PAGE:
        s, k = re.subn(r"## The state now \(\d\d:\d\d UTC, \d\d:\d\d PST\)", f"## The state now ({now} UTC, {pst} PST)", s)
        if k != 1:
            raise SystemExit("the review page's state heading is not there once: nothing written")
    out[p] = (s, nl)
p = os.path.join(ROOT, LAND)
raw = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "| C910-13 |" in s or DASH in ROW13:
    raise SystemExit("the landing file: the row is already there: nothing written")
out[p] = (s.rstrip("\n") + "\n" + ROW13, nl)
for p, (s, nl) in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
    print("written:", os.path.relpath(p, ROOT))
