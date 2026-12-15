"""Chain 910: the states answer (session 23025) in the notes: row C910-16, thirteen new answers, the third thirty at 21 of 24.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_s25.py <HH:MM, read from the clock by the caller>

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

ROW16 = (
    "| C910-16 | `wip/c910-research-land` at `87724ba06`, the fifteenth commit, on top of C910-15's `242218a04` (from `wip/c910-research` "
    "`af0039511`). Every earlier row can land without it | A new written answer, `q_capacity_states` (session 23025; the third thirty's x07): "
    "the states with the most operating capacity of one technology in EIA-860M's latest month, the technologies read as the generator card "
    "reads them, for the number of states asked (two to ten; five when none is named). One line of `engine.MODULES`. Its probe questions found "
    "two faults, both mended here: a count worded beyond ten is refused by name (it was given five), and `q_generation_mix`, an answer older "
    "than this chain, does not take a ranking of states (it gave the country's total to \"which state generated the most\"). "
    "`tests/test_session23025_research_capacity_states.py` (7 tests on a made-up table); one paragraph of the method note | On the tree of that "
    "commit: the 26 new test files and the 9 earlier ones: 414 passed, 4 skipped, 0 failed. `scripts/scv_freeze.py check` exit 0. No em dash "
    "in the 8 files. `runs/c910/pick_regress.py`: 0 of 192. Asked again with no model: the three thirties, the five twenties, the ten, chain "
    "840's five twenties, the twelve stored questions: no outcome or answer moved but the one now answered. Every figure of the solar, wind "
    "and nuclear cards recounted by hand with the `csv` module (`docs/state/c910/modules/capacity_states/handcheck.txt`). The Stata do-file is "
    "written and not run | As C910-1: no table, no `site/` file, no page a visitor sees | requested, after C910-15 |\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `242218a04`, written today on the code machine): twelve more written answers,",
         "(`wip/c910-research-land`, `87724ba06`, written today on the code machine): thirteen more written answers,"),
        ("One of the twelve gives a flat load's day-ahead cost", "One of the thirteen gives a flat load's day-ahead cost"),
        ("- **\"49 written answers\", or the thirty's count, as the product's.** Main holds 37 written answers. The twelve of today",
         "- **\"50 written answers\", or the thirty's count, as the product's.** Main holds 37 written answers. The thirteen of today"),
    ],
    THIRTY: [
        ("That makes 20 of the 24; two questions of the fifth twenty that set 2025 against 2024 are answered by the same change.",
         "That makes 20 of the 24; two questions of the fifth twenty that set 2025 against 2024 are answered by the same change.\n"
         "- **The ranking the generator card had mistaken was then given an answer of its own** (`capacity_states`, session 23025, committed "
         "17:20 UTC): the most solar capacity operating in October 2026 was in Texas, 35,079 MW, then California (26,016 MW) and Florida "
         "(13,494 MW), 43 percent of the country's 175,075 MW between them, recounted by hand. That makes 21 of the 24."),
    ],
    PAGE: [
        ("`wip/c910-research-land`, fourteen commits, head `242218a04`.", "`wip/c910-research-land`, fifteen commits, head `87724ba06`."),
        ("On its tree: 407 tests passed, 4 skipped; the freeze check 0.", "On its tree: 414 tests passed, 4 skipped; the freeze check 0."),
        ("- **Twelve new written answers on `wip/c910-research`** (ten, then `queue_fuel_shares` and `battery_counties`),",
         "- **Thirteen new written answers on `wip/c910-research`** (ten, then `queue_fuel_shares`, `battery_counties` and `capacity_states`),"),
        ("for six answers that read one year. 407 tests passed, 4 skipped; the freeze check 0. The landing branch's head.\n",
         "for six answers that read one year. 407 tests passed, 4 skipped; the freeze check 0.\n"
         "- **C910-16, requested after C910-15:** one commit further (`87724ba06`): a new answer, a technology's capacity by state. 414 tests "
         "passed, 4 skipped; the freeze check 0. The landing branch's head.\n"),
        ("- **One year against another (16:57 UTC).**",
         "- **A thirteenth answer (17:20 UTC): a technology's capacity by state.** For your read: the most solar capacity operating in October "
         "2026 was in Texas, 35,079 MW, then California (26,016 MW) and Florida (13,494 MW); the most wind in Texas, 44,706 MW, then Oklahoma "
         "(13,742 MW) and Iowa (13,411 MW) (EIA-860M, generators of 1 MW or more).\n"
         "- **One year against another (16:57 UTC).**"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         f"- {now} A thirteenth new answer, `q_capacity_states` (session 23025; the third thirty's x07), recounted by hand; its probes found two "
         "faults, both mended (a count beyond ten; the generation mix answer and a ranking of states): the third thirty at 21 of 24. "
         "`wip/c910-research` `af0039511`; the landing branch `87724ba06` (fifteen commits; gated on its own tree: 414 passed, 4 skipped, "
         "`scv_freeze.py check` 0, no em dash); row C910-16. EPA AVERT's marginal table tried again at 17:00 UTC: still nothing archived.\n"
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
if "| C910-16 |" in s or DASH in ROW16:
    raise SystemExit("the landing file: the row is already there: nothing written")
out[p] = (s.rstrip("\n") + "\n" + ROW16, nl)
for p, (s, nl) in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
    print("written:", os.path.relpath(p, ROOT))
