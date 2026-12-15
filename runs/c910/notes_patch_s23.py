"""Chain 910: the third thirty of decision questions in the notes: row C910-14, the review, the review page's state block,
the evidence file (main's count on new questions is a fact of main today) and progress.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_s23.py <HH:MM, read from the clock by the caller>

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

ROW14 = (
    "| C910-14 | `wip/c910-research-land` at `c18f0bf39`, the thirteenth commit, on top of C910-13's `641ab113b` (from `wip/c910-research` "
    "`942c50a22`). Every earlier row can land without it | Mends from a third thirty of decision questions (`thirty_c_c910.json`, written "
    "before any table was opened for them and with no answer built for them; its two outcome files). `q_capacity_by_technology` does not take "
    "a ranking of states (the country's total was given). `q_battery_month_revenue` leads with the sum of the months when the total is asked "
    "(it led with the lowest and highest month). `q_ercot_as_price_year`, asked one year whose year before is not held whole, gives the year "
    "alone and says why, where it refused (ECRS in 2024); two years named with one not whole are still refused. "
    "`tests/test_session23023_research_third_thirty.py` (8 tests); one paragraph of the method note | On the tree of that commit: the 24 new "
    "test files and the 9 earlier ones: 398 passed, 4 skipped, 0 failed. `scripts/scv_freeze.py check` exit 0. No em dash in the 11 files. "
    "`runs/c910/pick_regress.py`: 0 of 192. Asked again with no model: the three thirties, the five twenties, the ten, chain 840's five "
    "twenties, the twelve stored questions: no outcome or answer moved but the two this row mends. Both new figures recomputed by hand with the "
    "`csv` module (`docs/state/c910/modules/third_thirty/handcheck.txt`) | As C910-1: no table, no `site/` file, no page a visitor sees | "
    "requested, after C910-13 |\n"
)

THIRD = (
    "## A third thirty, with nothing built for it (16:18 UTC): the figure to quote\n\n"
    "By 16:00 UTC the second thirty had been built for as the first had. A third thirty of new questions in the same four voices was written "
    "before any table was opened for them and committed before any was asked (`docs/state/c910/thirty_c_c910.json`, `f77d8d7a3`). Read against "
    "the tables: 24 the warehouse's tables could answer and 6 it must refuse (a forward price; NYISO; a load's wait in Georgia; reactor "
    "restarts; batteries in every US queue, which needs the rows of grids held under a license the ERW does not have; and ERCOT's curtailment, "
    "which no table holds).\n\n"
    "| Of the 24 the tables could answer, at first asking | Main's engine (`thirty_c_main.txt`) | The branch (`thirty_c_results.txt`) |\n"
    "|---|---:|---:|\n"
    "| Answered, the question asked | 13 | 17 |\n"
    "| Answered with a neighbouring answer | 1 | 1 |\n"
    "| Answered with the figure asked in the second paragraph | 0 | 1 |\n"
    "| Refused by name though the tables hold it | 4 | 4 |\n"
    "| Refused by name, rightly: fewer than five battery projects reached operation in SPP in 2021 to 2025 | 1 | 1 |\n"
    "| Taken by no written answer | 5 | 0 |\n"
    "| Of the 6 it must refuse: answered | 0 | 0 |\n\n"
    "- **The neighbouring answer is main's and the branch's alike:** \"Which three states have the most solar generating capacity operating?\" "
    "was given the country's total by the generator card, an answer older than this chain. Not taken now.\n"
    "- **The figure in the second paragraph:** a 4-hour battery's twelve months \"in total\" was led by its lowest and highest month. The sum "
    "now leads: USD 81,402 per MW over the twelve months to September 2026 at ERCOT's hub average, modeled with perfect foresight.\n"
    "- **One of the four refusals was false:** \"What did ECRS pay on average in ERCOT's day-ahead market in 2024?\" was refused because 2023, "
    "the year the answer sets beside it, is held from 10 June only. The question named one year. It is now given alone: USD 8.23 per MW per "
    "hour, and the card says why no year stands beside it.\n"
    "- **The other three refusals stand:** wind in Oklahoma against Kansas (the generator card sets technologies side by side, not states); "
    "ERCOT's hub average in 2025 against 2024 (the answer reads one year); and a load's tons at the marginal rate (EPA AVERT's table was "
    "registered today and is not read).\n"
    "- Both new figures were recomputed by hand (`docs/state/c910/modules/third_thirty/handcheck.txt` on `wip/c910-research`); "
    "`tests/test_session23023_research_third_thirty.py`, 8 tests. After the mends the branch answers 19 of the 24, each as asked.\n\n"
    "The count to carry is the first asking, not the count after mending: on thirty new decision questions that nothing was built for, with no "
    "model, main's engine answers 13 of 24 as asked and gives 1 of its 14 answers to another question; the branch answers 17 of 24 as asked "
    "and gives 2 of its 19 answers to another question, or with the asked figure below the first sentence. The day's work moved the first "
    "number from 13 to 17. It did not make an answer safe to trust unread.\n\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `641ab113b`, written today on the code machine)", "(`wip/c910-research-land`, `c18f0bf39`, written today on the code machine)"),
        ("the branch answered 21 of the 24 the tables could answer, none with a neighbouring answer, and none of the 6 it must refuse.",
         "the branch answered 21 of the 24 the tables could answer, none with a neighbouring answer, and none of the 6 it must refuse. Answers "
         "had by then been written or mended for that thirty too. On a third thirty, for which none had, the branch at first asking answered 17 "
         "of 24 as asked and gave 2 of its 19 answers to another question or below the first sentence; main's count on the same thirty is two "
         "lines above."),
        ("- None of the ten stored answers gives the dollars and tons of two options [P].",
         "- A third thirty, written the same way at 16:18 UTC and with no answer built for it (`docs/state/c910/thirty_c_c910.json`, "
         "`thirty_c_main.txt`): of the 24 the tables could answer, main answered 14, 13 of them the question asked and 1 a neighbouring one; it "
         "refused 5 by name and took 5 to no written answer. Of the 6 it must refuse it answered none.\n"
         "- None of the ten stored answers gives the dollars and tons of two options [P]."),
    ],
    THIRTY: [
        ("## A fourth twenty, for the answers on main (14:34 UTC), and what they caught\n",
         THIRD + "## A fourth twenty, for the answers on main (14:34 UTC), and what they caught\n"),
    ],
    PAGE: [
        ("  - A second thirty of new questions, the fairer count: main's engine gives the question asked 6 times of 24 and a neighbouring answer 4 times; "
         "the branch 21 of 24 and none.",
         "  - A second thirty of new questions: main's engine gives the question asked 6 times of 24 and a neighbouring answer 4 times; the branch 12 "
         "at first asking, 21 after being built for.\n"
         "  - **A third thirty, with nothing built for it: the figure to quote.** At first asking main's engine answers 13 of 24 as asked and gives 1 "
         "of its 14 answers to another question; the branch answers 17 of 24 as asked and gives 2 of its 19 to another question or below the first "
         "sentence."),
        ("`wip/c910-research-land`, twelve commits, head `641ab113b`.", "`wip/c910-research-land`, thirteen commits, head `c18f0bf39`."),
        ("On its tree: 390 tests passed, 4 skipped; the freeze check 0.", "On its tree: 398 tests passed, 4 skipped; the freeze check 0."),
        ("- **A fourth twenty, at 14:34 UTC, was aimed at the answers already on main, and it is the finding of this part.**",
         "- **A third thirty (16:18 UTC), for which no answer was built, is the fairest count of the day** (the same review, its own section). "
         "First asking, no model: main's engine 13 of 24 as asked, 1 neighbouring; the branch 17 of 24 as asked, 1 neighbouring, 1 with the "
         "figure asked below the first sentence, and one false refusal. The three are mended (C910-14); the first asking is what to quote.\n"
         "  - For your read: ECRS cleared at USD 8.23 per MW per hour on average in ERCOT's day-ahead market in 2024, USD 2.46 in 2025.\n"
         "  - For your read: a modeled 4-hour battery at ERCOT's hub average earned USD 81,402 per MW over the twelve months to September 2026 "
         "(perfect foresight, an upper bound).\n"
         "- **A fourth twenty, at 14:34 UTC, was aimed at the answers already on main, and it is the finding of this part.**"),
        ("a new answer, batteries by county. 390 tests passed, 4 skipped; the freeze check 0. The landing branch's head.\n",
         "a new answer, batteries by county. 390 tests passed, 4 skipped; the freeze check 0.\n"
         "- **C910-14, requested after C910-13:** one commit further (`c18f0bf39`): the third thirty's three mends. 398 tests passed, 4 skipped; "
         "the freeze check 0. The landing branch's head.\n"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         f"- {now} A third thirty of decision questions with nothing built for it (`thirty_c_c910.json`, committed `f77d8d7a3` before it was "
         "asked): at first asking main's engine 13 of 24 as asked and 1 neighbouring; the branch 17 of 24 as asked, 1 neighbouring, 1 below the "
         "first sentence, 1 false refusal; the three mended with `tests/test_session23023_research_third_thirty.py` (8 tests). "
         "`wip/c910-research` `942c50a22`; the landing branch `c18f0bf39` (thirteen commits; gated on its own tree: 398 passed, 4 skipped, "
         "`scv_freeze.py check` 0, no em dash); row C910-14.\n"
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
if "| C910-14 |" in s or DASH in ROW14:
    raise SystemExit("the landing file: the row is already there: nothing written")
out[p] = (s.rstrip("\n") + "\n" + ROW14, nl)
for p, (s, nl) in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
    print("written:", os.path.relpath(p, ROOT))
