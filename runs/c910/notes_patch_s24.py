"""Chain 910: one year against another (session 23024) in the notes: row C910-15, the review, the review page, the
evidence file's branch line and progress.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_s24.py <HH:MM, read from the clock by the caller>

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

ROW15 = (
    "| C910-15 | `wip/c910-research-land` at `242218a04`, the fourteenth commit, on top of C910-14's `c18f0bf39` (from `wip/c910-research` "
    "`4e3ab57c2`). Every earlier row can land without it; it needs C910-4 (side by side) | One year against another. `engine.sides_named` "
    "tries the answer's own entity sides as before and, only when they give none and the answer says `YEAR_SIDES = True`, the years the "
    "question names (17 lines of `engine.py`: `_sides_from`, the prefix y2025, the label's year replaced by \"the year\"). Six answers that "
    "read one year at a time say so: `q_ercot_hub_price`, `q_spp_hub_year`, `q_hub_price_year`, `q_battery_capacity`, "
    "`q_capacity_by_technology`, `q_retail_power`. `tests/test_session23024_research_year_sides.py` (9 tests); one paragraph of the method "
    "note | On the tree of that commit: the 25 new test files and the 9 earlier ones: 407 passed, 4 skipped, 0 failed. "
    "`scripts/scv_freeze.py check` exit 0. No em dash in the 13 files. `runs/c910/pick_regress.py`: 0 of 192. Asked again with no model: the "
    "three thirties, the five twenties, the ten, chain 840's five twenties, the twelve stored questions: no outcome or answer moved but three "
    "questions that set 2025 against 2024, refused before and answered now. Two of them recomputed by hand "
    "(`docs/state/c910/modules/year_sides/handcheck.txt`). Fourteen probe questions, the refusals among them by name | As C910-1: no table, "
    "no `site/` file, no page a visitor sees. A question that sets one year against another of one of the six answers gets one card of two or "
    "three years where main refuses it or sends it to the planner | requested, after C910-14 |\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `c18f0bf39`, written today on the code machine)", "(`wip/c910-research-land`, `242218a04`, written today on the code machine)"),
    ],
    THIRTY: [
        ("`tests/test_session23023_research_third_thirty.py`, 8 tests. After the mends the branch answers 19 of the 24, each as asked.",
         "`tests/test_session23023_research_third_thirty.py`, 8 tests. After the mends the branch answers 19 of the 24, each as asked.\n"
         "- **One of the three standing refusals was then answered in general** (session 23024, committed 16:57 UTC): one year against another. "
         "An answer that reads one year at a time is asked once a year, as side by side asks it once a hub or a state. ERCOT's hub average: USD "
         "33.50 per MWh day-ahead in 2025 against USD 28.09 in 2024, recomputed by hand. That makes 20 of the 24; two questions of the fifth "
         "twenty that set 2025 against 2024 are answered by the same change."),
    ],
    PAGE: [
        ("`wip/c910-research-land`, thirteen commits, head `c18f0bf39`.", "`wip/c910-research-land`, fourteen commits, head `242218a04`."),
        ("On its tree: 398 tests passed, 4 skipped; the freeze check 0.", "On its tree: 407 tests passed, 4 skipped; the freeze check 0."),
        ("the freeze check 0. The landing branch's head.\n- **C910-3, not requested:**",
         "the freeze check 0.\n"
         "- **C910-15, requested after C910-14:** one commit further (`242218a04`): one year against another (\"in 2025, against 2024\"), for six "
         "answers that read one year. 407 tests passed, 4 skipped; the freeze check 0. The landing branch's head.\n"
         "- **C910-3, not requested:**"),
        ("- **A fourth twenty, at 14:34 UTC, was aimed at the answers already on main, and it is the finding of this part.**",
         "- **One year against another (16:57 UTC).** \"In 2025, against 2024\" was refused by every answer that reads one year. Six answers are "
         "now asked once a year, as side by side asks them once a hub. Nothing else changed in any question set.\n"
         "  - For your read: ERCOT's hub average, day-ahead: USD 33.50 per MWh in 2025 against USD 28.09 in 2024. Batteries that began operating "
         "in Texas: 5,816 MW in 2025, 4,120 MW in 2024, 2,044 MW in 2023 (those still operating in October 2026).\n"
         "- **A fourth twenty, at 14:34 UTC, was aimed at the answers already on main, and it is the finding of this part.**"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         f"- {now} One year against another (session 23024): `YEAR_SIDES` on six answers, the engine asks once a year after its entity sides; "
         "three refused questions answered, the third thirty at 20 of 24 (its first asking, 17, is the figure to quote). `wip/c910-research` "
         "`4e3ab57c2`; the landing branch `242218a04` (fourteen commits; gated on its own tree: 407 passed, 4 skipped, `scv_freeze.py check` 0, "
         "no em dash); row C910-15.\n"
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
if "| C910-15 |" in s or DASH in ROW15:
    raise SystemExit("the landing file: the row is already there: nothing written")
out[p] = (s.rstrip("\n") + "\n" + ROW15, nl)
for p, (s, nl) in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
    print("written:", os.path.relpath(p, ROOT))
