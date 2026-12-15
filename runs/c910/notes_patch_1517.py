"""Chain 910, 15:17 UTC: the second thirty of decision questions in the notes: the thirty's review, the review page, the
evidence file (main's count on new questions is a fact of main today), row C910-9 and progress.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_1517.py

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

ROW9 = (
    "| C910-9 | `wip/c910-research-land` at `c5d6b7454`, the eighth commit, on top of C910-8's `9465a5808` (from `wip/c910-research` "
    "`cc55a5e54`). It does not need C910-8's engine change, but it is cut on top of it | Mends from a second thirty of decision questions "
    "(`thirty_b_c910.json`, written before any table was opened for them; its two outcome files). `q_lng_exports` reads \"in 2025, against "
    "2024\" as the later year against the year before (a false refusal). `q_battery_capacity` and `q_capacity_by_technology` do not take a "
    "county, a city or a utility (the state's total was given). `q_hub_price_year` (CAISO's three hubs) and `q_battery_fleet_years` (the "
    "balancing areas) declare `SIDES`. `q_curtailment_year`, asked for each month, leads with the range of the twelve and lists them (new "
    "numbers `low_month`, `low_month_mwh`). `q_battery_month_revenue` counts the months against a level in dollars (`months_counted`). "
    "`q_queue_outcomes`, asked of the projects that entered in a year and not of those that left, gives the shares of all that entered (new "
    "numbers `entered` and three shares). `tests/test_session23019_research_second_thirty.py` (16 tests); one line of the sides test; one "
    "paragraph of the method note | On the tree of that commit: the 20 new test files and the 9 earlier ones: 366 passed, 4 skipped, 0 failed. "
    "`scripts/scv_freeze.py check` exit 0. No em dash in the 17 files. `runs/c910/pick_regress.py`: 0 of 192. Asked again with no model: the "
    "first thirty, the four twenties, the ten, chain 840's five twenties and the twelve stored questions: no outcome or answer moved, and no "
    "number moved; cards of the curtailment and queue outcomes answers gain the new numbers. Three new figures recomputed by hand with the "
    "`csv` module (`docs/state/c910/modules/second_thirty/handcheck.txt`) | As C910-1: no table, no `site/` file, no page a visitor sees. A "
    "stored card of `curtailment_year` or `queue_outcomes`, when next rebuilt, carries more numbers than main's; none is stored today | "
    "requested, after C910-8, or after C910-7 if C910-8 is left out (the cut then needs redoing: say so and it is done here) |\n"
)

SECOND = (
    "## A second thirty of decision questions (14:56 UTC): the fairer count\n\n"
    "The first thirty are answered 24 of 24 by answers written or mended for them. A second thirty of new questions in the same four voices, "
    "written before any table was opened for them and committed before any was asked (`docs/state/c910/thirty_b_c910.json`, `500153d06`), is "
    "the fairer measure of what a decision question gets today. Read by hand against the tables: 25 are questions the warehouse's tables could "
    "answer and 5 it must refuse (a capacity price in ERCOT, which has no such market; ISO-NE; MISO; a delivered price in Phoenix; data centers "
    "announced, which only the tracker built from news text holds).\n\n"
    "| Of the 25 the tables could answer | Main's engine (`thirty_b_main.txt`) | The branch at 14:56 (`thirty_b_results.txt`) | The branch after "
    "its mends (`thirty_b_c910_results_after.json` on `wip/c910-research`) |\n"
    "|---|---:|---:|---:|\n"
    "| Answered, the question asked | 6 | 12 | 18 |\n"
    "| Answered with a neighbouring answer | 4 | 3 | 0 |\n"
    "| Answered with another denominator than the one asked, said in the sentence | 0 | 1 | 0 |\n"
    "| Refused by name though the tables hold it | 7 | 4 | 1 |\n"
    "| Refused by name, rightly in part (the tons of a load in SPP in 2025: the hourly rate is held for 7,679 of 8,760 hours) | 0 | 1 | 1 |\n"
    "| Taken by no written answer | 8 | 4 | 5 |\n"
    "| Of the 5 it must refuse: answered | 0 | 0 | 0 |\n\n"
    "What the second thirty found in the branch as it stood, each mended and pinned by `tests/test_session23019_research_second_thirty.py`:\n\n"
    "- **A false refusal.** \"How much LNG did the United States export in 2025, against 2024?\" was refused as two years by an answer whose "
    "figure is a year against the year before. Now answered: 5,509 billion cubic feet in 2025, up 26.1 percent on 2024.\n"
    "- **Three neighbouring answers.** \"Which county in Texas has the most battery storage\" was given the state's total (not taken now). "
    "CAISO's solar curtailment \"in each month of 2025\" was given the year's total (now the range first: from 22,747 MWh in November to "
    "857,177 MWh in March, 3,482,323 MWh over the year, and the twelve listed). \"In how many of the last twelve months did a 2-hour battery in "
    "ERCOT earn less than 3,000 dollars per MW\" was given the lowest and highest month (now counted: 3 of the 12 to September 2026, February, "
    "June and July 2026, modeled with perfect foresight).\n"
    "- **Another denominator.** \"What share of the solar projects that entered CAISO's queue in 2019 have reached operation\" was given the "
    "share of the 56 that had left. Asked of those that entered, it now gives all 77: none had reached operation by the end of 2025, 72.7 "
    "percent had withdrawn, 27.3 percent were still active or suspended.\n"
    "- **Two refusals that side by side now answers.** CAISO's NP15 against SP15 in 2025 (mean day-ahead price USD 38.23 against 32.22 per "
    "MWh), and the battery fleet of ERCOT against CAISO at year-ends (13,909 MW against 15,777 MW at the end of 2025; 19,605 against 17,266 in "
    "October 2026).\n"
    "- The three new figures that are counts or sums were recomputed by hand with the `csv` module "
    "(`docs/state/c910/modules/second_thirty/handcheck.txt` on `wip/c910-research`).\n\n"
    "Still not answered of the 25, each a table the warehouse holds: a price over hours of the day; solar or wind that began operating in a "
    "year; a hub's highest price and its day; large loads still waiting for approval; a county; the MW of one fuel in two grids' queues. Each "
    "would take an answer of its own, and none was written here.\n\n"
    "The count to carry: on thirty new decision questions, with no model, main's engine gives the question asked 6 times of 25 and a "
    "neighbouring answer 4 times; the branch gives the question asked 18 times of 25 and, after three rounds of its own mends, no neighbouring "
    "answer on these thirty. The four twenties say that a fifth set of questions would find some.\n\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `9465a5808`, written today on the code machine)", "(`wip/c910-research-land`, `c5d6b7454`, written today on the code machine)"),
        ("A fourth set, aimed at the answers on main, is the last line of section 3.2.",
         "A fourth set, aimed at the answers on main, is the last line of section 3.2. On a second thirty of new decision questions the branch "
         "answered 18 of the 25 the tables could answer, none with a neighbouring answer."),
        ("- None of the ten stored answers gives the dollars and tons of two options [P].",
         "- A second thirty of decision questions, written today before any table was opened for them and asked of main's engine with no model "
         "(`docs/state/c910/thirty_b_c910.json`, `thirty_b_main.txt`): of the 25 the warehouse's tables could answer, main answered 10, 6 of them "
         "the question asked and 4 a neighbouring one; it refused 7 by name and took 8 to no written answer. Of the 5 it must refuse it answered "
         "none ([`docs/reviews/research-thirty-2026-12-14.md`](../reviews/research-thirty-2026-12-14.md), its section on the second thirty).\n"
         "- None of the ten stored answers gives the dollars and tons of two options [P]."),
    ],
    THIRTY: [
        ("## A fourth twenty, for the answers on main (14:34 UTC), and what they caught\n",
         SECOND + "## A fourth twenty, for the answers on main (14:34 UTC), and what they caught\n"),
    ],
    PAGE: [
        ("- **A fourth twenty, at 14:34 UTC, was aimed at the answers already on main, and it is the finding of this part.**",
         "- **A second thirty of new decision questions (14:56 UTC) is the fairer count.** The first thirty are 24 of 24 because answers were "
         "built for them. Of 25 new questions the tables could answer, with no model: main's engine gives the question asked 6 times and a "
         "neighbouring answer 4 times; the branch gave 12 and 3 as it stood, and 18 and 0 after its mends. Of the 5 it must refuse, none was "
         "answered by either.\n"
         "  - For your read: none of the 77 solar projects that entered CAISO's queue in 2019 had reached operation by the end of 2025; 72.7 "
         "percent had withdrawn, 27.3 percent were still waiting.\n"
         "  - For your read: a modeled 2-hour battery at ERCOT's hub average earned under USD 3,000 per MW in 3 of the 12 months to September "
         "2026 (perfect foresight, an upper bound).\n"
         "  - Not answered still: a price over hours of the day; solar or wind that began operating in a year; a hub's highest price and its "
         "day; large loads still waiting; a county.\n"
         "- **A fourth twenty, at 14:34 UTC, was aimed at the answers already on main, and it is the finding of this part.**"),
        ("- **C910-8, requested after C910-7, and it can be left out:**",
         "- **C910-9, requested after C910-8:** one commit further (`c5d6b7454`): the second thirty's mends. 366 tests passed, 4 skipped; the "
         "freeze check 0.\n"
         "- **C910-8, requested after C910-7, and it can be left out:**"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         "- 15:17 A second thirty of new decision questions (`thirty_b_c910.json`, committed `500153d06` before it was asked): of 25 the tables "
         "could answer, main's engine gave the question asked 6 times and a neighbouring answer 4 times; the branch 12 and 3 as it stood, 18 and "
         "0 after the mends of session 23019 (`tests/test_session23019_research_second_thirty.py`, 16 tests). `wip/c910-research` `cc55a5e54`; "
         "the landing branch `c5d6b7454` (eight commits; gated on its own tree: 366 passed, 4 skipped, `scv_freeze.py check` 0, no em dash); "
         "row C910-9. EPA AVERT's marginal table was tried again at 14:55 UTC: still nothing archived in the bucket.\n"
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
if "| C910-9 |" in s or DASH in ROW9:
    raise SystemExit("the landing file: the row is already there: nothing written")
out[p] = (s.rstrip("\n") + "\n" + ROW9, nl)
for p, (s, nl) in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
    print("written:", os.path.relpath(p, ROOT))
