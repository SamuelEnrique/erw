"""Chain 910, 15:37 UTC: session 23020's two answers in the notes (the second thirty at 20 of 25), row C910-10.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_1537.py

Each old text must be there exactly once; every file is worked on as LF text and written back with its own ending. It
writes nothing unless every change of every file can be made.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DASH = chr(0x2014)
EVID = "docs/accelerator/evidence_2026-12-14.md"
LAND = "docs/state/landing_request_window1.md"
THIRTY = "docs/reviews/research-thirty-2026-12-14.md"
PAGE = "docs/reviews/review-2026-12-14-oldlaptop.md"
PROG = "docs/state/progress_c910.md"

ROW10 = (
    "| C910-10 | `wip/c910-research-land` at `d6982f9a0`, the ninth commit, on top of C910-9's `c5d6b7454` (from `wip/c910-research` "
    "`e6e485e3c`). Every earlier row can land without it | Two of the second thirty's questions that no answer took, each held by a card "
    "already. `q_capacity_by_technology` reads the generators that began operating in a year named and still operate, as the battery card "
    "does (`ANY_YEAR`; a year named any other way is refused by name: EIA-860M is held for its latest month only), and declares its "
    "technologies as `SIDES`. `q_ercot_hub_price` leads with the highest price when that is asked: the highest real-time 15-minute interval "
    "and the highest day-ahead hour (a new number, `dam_max_usd`, with `dam_max_hour_utc`), each with its time on the Central clock; "
    "\"highest\", \"maximum\", \"which day\" and \"what day\" leave its `AVOID`, and a day asked for any other reason is refused by name; the "
    "lowest, a peak and a spike are still not taken. `tests/test_session23020_research_capacity_began.py` (10 tests); the sides test's list; "
    "one paragraph of the method note | On the tree of that commit: the 21 new test files and the 9 earlier ones: 376 passed, 4 skipped, 0 "
    "failed. `scripts/scv_freeze.py check` exit 0. No em dash in the 11 files. `runs/c910/pick_regress.py`: 0 of 192. Asked again with no "
    "model: both thirties, the four twenties, the ten, chain 840's five twenties, the twelve stored questions: no outcome or answer moved "
    "but the two now answered; every ERCOT hub price card gains the new number. Both figures recomputed by hand with the `csv` module "
    "(`docs/state/c910/modules/capacity_began/handcheck.txt`, `ercot_highest/handcheck.txt`) | As C910-1: no table, no `site/` file, no page a "
    "visitor sees. A question with \"highest\" and an ERCOT hub now reaches this answer where main sends it to the planner (a model call "
    "saved, on the data machine) | requested, after C910-9 |\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `c5d6b7454`, written today on the code machine)", "(`wip/c910-research-land`, `d6982f9a0`, written today on the code machine)"),
        ("the branch answered 18 of the 25 the tables could answer, none with a neighbouring answer, and none of the 5 it must refuse.",
         "the branch answered 20 of the 25 the tables could answer, none with a neighbouring answer, and none of the 5 it must refuse."),
    ],
    THIRTY: [
        ("Still not answered of the 25, each a table the warehouse holds: a price over hours of the day; solar or wind that began operating in a "
         "year; a hub's highest price and its day; large loads still waiting for approval; a county; the MW of one fuel in two grids' queues. Each "
         "would take an answer of its own, and none was written here.",
         "Two of those not answered were held by a card already and kept from the question, and each was then let through (session 23020, 15:35 "
         "UTC; `tests/test_session23020_research_capacity_began.py`; both recomputed by hand): solar against wind that began operating in a year "
         "(Texas, 2025: 8,280 MW of solar in 50 generators, 1,667 MW of wind in 8, still operating in October 2026), and a hub's highest price "
         "and its day (ERCOT's hub average, 2025: USD 3,553.10 per MWh in the 15-minute interval beginning 7 April 2025, 06:45 Central; the "
         "highest day-ahead hour USD 813.12, on 20 February 2025). That makes 20 of the 25. Still not answered, each from a table the warehouse "
         "holds: a price over hours of the day; large loads still waiting for approval; a county; the MW of one fuel in two grids' queues; and "
         "the tons of a load in SPP in 2025, where the hourly rate is held for too few hours."),
        ("the branch gives the question asked 18 times of 25 and, after three rounds of its own mends, no neighbouring answer on these thirty.",
         "the branch gives the question asked 20 times of 25 and, after its own mends, no neighbouring answer on these thirty."),
    ],
    PAGE: [
        ("the branch gave 12 and 3 as it stood, and 18 and 0 after its mends.", "the branch gave 12 and 3 as it stood, and 20 and 0 after its mends."),
        ("  - Not answered still: a price over hours of the day; solar or wind that began operating in a year; a hub's highest price and its "
         "day; large loads still waiting; a county.\n",
         "  - For your read: in Texas, 8,280 MW of solar and 1,667 MW of wind began operating in 2025 and still ran in October 2026 (EIA-860M).\n"
         "  - For your read: the highest real-time price at ERCOT's hub average in 2025 was USD 3,553.10 per MWh, in the 15 minutes from 06:45 "
         "Central on 7 April.\n"
         "  - Not answered still: a price over hours of the day; large loads still waiting; a county; one fuel's MW in two grids' queues.\n"),
        ("- **C910-9, requested after C910-8:**",
         "- **C910-10, requested after C910-9:** one commit further (`d6982f9a0`): two answers the cards already held (generators that began "
         "operating in a year; a hub's highest price). 376 tests passed, 4 skipped; the freeze check 0.\n"
         "- **C910-9, requested after C910-8:**"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         "- 15:37 Two of the second thirty that no answer took are answered by cards that held the figure (session 23020: generators that began "
         "operating in a year, side by side by technology; an ERCOT hub's highest price and its time): the second thirty at 20 of 25. "
         "`wip/c910-research` `e6e485e3c`; the landing branch `d6982f9a0` (nine commits; gated on its own tree: 376 passed, 4 skipped, "
         "`scv_freeze.py check` 0, no em dash); row C910-10.\n"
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
    out[p] = (s, nl)
p = os.path.join(ROOT, LAND)
raw = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
if "| C910-10 |" in s or DASH in ROW10:
    raise SystemExit("the landing file: the row is already there: nothing written")
out[p] = (s.rstrip("\n") + "\n" + ROW10, nl)
for p, (s, nl) in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
    print("written:", os.path.relpath(p, ROOT))
