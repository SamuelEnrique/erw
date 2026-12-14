"""Chain 910: the fifth twenty of near neighbours in the notes; row C910-12; the review page's state block.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_fifth.py <HH:MM, read from the clock by the caller>

Each old text must be there exactly once; every file is worked on as LF text and written back with its own ending. It
writes nothing unless every change of every file can be made.
"""
import os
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

ROW12 = (
    "| C910-12 | `wip/c910-research-land` at `44d238d5c`, the eleventh commit, on top of C910-11's `cb9b2d30b` (from `wip/c910-research` "
    "`9b0068fbc`). C910-10 should not land without it: it mends three neighbouring answers that C910-10's reading of \"highest\" let in | "
    "Mends from a fifth twenty of near neighbours (`twenty_e_c910.json`, written and committed before any was asked; its two outcome files). "
    "`q_ercot_hub_price` refuses, before any table is read, a figure for each part of a period (\"in each month of 2025\" was given the year's "
    "highest price), a rank (\"the second-highest\" was given the highest) and a count with no level in USD per MWh (\"how many times did the "
    "price reach the price cap\" was given the year's means); a price cap leaves its picks. `q_battery_month_revenue` leaves \"from energy "
    "alone\". `q_queue_outcomes` gives the shares of all that entered in a year by MW too (four new numbers) and takes \"still active\". "
    "`q_interconnection_time`, an answer older than this chain, leaves projects that withdrew and a year of entry (it gave the projects that "
    "reached operation in that year). `tests/test_session23021_research_fifth_twenty.py` (8 tests); one paragraph of the method note | On the "
    "tree of that commit: the 22 new test files and the 9 earlier ones: 384 passed, 4 skipped, 0 failed. `scripts/scv_freeze.py check` exit 0. "
    "No em dash in the 13 files. `runs/c910/pick_regress.py`: 0 of 192. Asked again with no model: both thirties, the four earlier twenties, "
    "the ten, chain 840's five twenties, the twelve stored questions: no outcome or answer moved; queue outcomes cards gain the new numbers. "
    "The two cohorts recounted by hand with the `csv` module (`docs/state/c910/modules/fifth_twenty/handcheck.txt`) | As C910-1: no table, no "
    "`site/` file, no page a visitor sees | requested, with C910-10 |\n"
)

FIFTH = (
    "## A fifth twenty, for the hour's new code (15:41 UTC), and what they caught\n\n"
    "Twenty more, written and committed before the engine was run on any (`docs/state/c910/twenty_e_c910.json`, `5601c3bf5`), aimed at what "
    "sessions 23019 and 23020 had added in the hour before.\n\n"
    "| | First asking (`docs/state/c910/twenty_e_results.txt`) | After the mends (`twenty_e_results_after.txt`) |\n"
    "|---|---:|---:|\n"
    "| Answered, the question asked | 2 | 4 |\n"
    "| Answered with a neighbouring answer, or another denominator than the one asked | 6 | 0 |\n"
    "| Refused by name | 4 | 6 |\n"
    "| Taken by no written answer (left for the planner, not asked) | 8 | 10 |\n\n"
    "What it caught, each pinned by `tests/test_session23021_research_fifth_twenty.py` on `wip/c910-research`:\n\n"
    "- **Three by the reading of \"highest\" added at 15:35 UTC** (`ercot_hub_price`): \"the highest real-time price in each month of 2025\" and "
    "\"the second-highest\" were each given the year's highest, and \"how many times did the price reach the price cap\" the year's means. A "
    "part of a period, a rank, and a count with no level in USD per MWh are now refused by name before any table is read.\n"
    "- **\"From energy alone\"** was counted on energy and ancillary services together (`battery_month_revenue`). Not taken now.\n"
    "- **\"What share of the MW that entered CAISO's queue in 2020 has reached operation\"** was given the MW of those that had left "
    "(`queue_outcomes`). By MW too it now gives all that entered: of 64,099 MW, 0.2 percent had reached operation by the end of 2025, 72.8 "
    "percent had withdrawn and 27.0 percent were still active.\n"
    "- **\"The projects that entered the queue in 2019 and withdrew\"** were given the projects that reached operation in 2019 "
    "(`interconnection_time`, an answer older than this chain). Not taken now.\n"
    "- **One question went to no answer that an answer should take:** the share still active of a year's entrants. Now answered: of the 159 "
    "battery projects that entered ERCOT's queue in 2021, 9.4 percent had reached operation by the end of 2025, 10.7 percent had withdrawn and "
    "79.9 percent were still active or suspended. Both cohorts were recounted by hand.\n\n"
    "Five rounds of twenty: four, four, four, nine and six answers that were not the question asked. The two highest counts came where no "
    "round had yet looked: the answers on main, and an hour's new code. Nothing here shows the answers converging. What it shows is that each "
    "new reading of a question needs a round of its own before it is trusted, and that the round is cheap: twenty questions, written first, "
    "about ten minutes to ask and compare.\n\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `d6982f9a0`, written today on the code machine)", "(`wip/c910-research-land`, `44d238d5c`, written today on the code machine)"),
        ("A fourth set, aimed at the answers on main, is the last line of section 3.2.",
         "A fourth set, aimed at the answers on main, is the last line of section 3.2. A fifth set, aimed at the answers added in the hour before "
         "it, found six of the eight it answered were not the question asked, since mended."),
    ],
    THIRTY: [
        ("## Decisions made without you, each undone by leaving its commit off\n", FIFTH + "## Decisions made without you, each undone by leaving its commit off\n"),
    ],
    PAGE: [
        ("## The state now (15:40 UTC, 07:40 PST)", f"## The state now ({now} UTC, {pst} PST)"),
        ("  - Four twenties of near neighbours: four caught each time among this chain's own answers, and the rate did not fall.",
         "  - Five twenties of near neighbours: four, four, four, nine and six answers that were not the question asked. The nine were main's older "
         "answers; the six were an hour's new code. Each is mended; the count does not show the answers converging."),
        ("`wip/c910-research-land`, ten commits, head `cb9b2d30b`. Each row can land without the later ones. On its tree: 376 tests passed, 4 skipped; "
         "the freeze check 0.",
         "`wip/c910-research-land`, eleven commits, head `44d238d5c`. Each row can land without the later ones, but for C910-10, which needs "
         "C910-12 with it. On its tree: 384 tests passed, 4 skipped; the freeze check 0."),
        ("- **Three refusals now say why:** Northern Virginia is in PJM;",
         "- **A fifth twenty, at 15:41 UTC, was aimed at the hour's new code and caught six of the eight it answered** (the same review, its own "
         "section). Three were by the reading of \"highest\" added twenty minutes before: \"in each month\" and \"the second-highest\" given the "
         "year's highest, a count of times at the price cap given the year's means. Each is mended with a test, and C910-12 carries them.\n"
         "  - For your read: of the 64,099 MW that entered CAISO's queue in 2020, 0.2 percent had reached operation by the end of 2025; 72.8 "
         "percent had withdrawn.\n"
         "- **Three refusals now say why:** Northern Virginia is in PJM;"),
        ("- **C910-3, not requested:**",
         "- **C910-12, requested with C910-10:** one commit further (`44d238d5c`): the fifth twenty's mends, three of them to what C910-10 "
         "added. 384 tests passed, 4 skipped; the freeze check 0. The landing branch's head.\n"
         "- **C910-3, not requested:**"),
        ("corrected (24 and 6, not 25 and 5). The landing branch's head.", "corrected (24 and 6, not 25 and 5)."),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         f"- {now} A fifth twenty of near neighbours (`twenty_e_c910.json`, committed `5601c3bf5` before it was asked), aimed at sessions 23019 "
         "and 23020: eight answered, six of them not the question asked (three by the \"highest\" reading of 15:35), one missed; all mended with "
         "`tests/test_session23021_research_fifth_twenty.py` (8 tests). `wip/c910-research` `9b0068fbc`; the landing branch `44d238d5c` (eleven "
         "commits; gated on its own tree: 384 passed, 4 skipped, `scv_freeze.py check` 0, no em dash); row C910-12, which C910-10 needs with it.\n"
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
if "| C910-12 |" in s or DASH in ROW12:
    raise SystemExit("the landing file: the row is already there: nothing written")
out[p] = (s.rstrip("\n") + "\n" + ROW12, nl)
for p, (s, nl) in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
    print("written:", os.path.relpath(p, ROOT))
