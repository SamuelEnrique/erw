"""Chain 910, 13:35 UTC: the notes brought up to the landing branch's fourth commit (dae187457).

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_1335.py

Each old text must be there exactly once; every file is worked on as LF text and written back with its own ending.
It writes nothing unless every replacement of every file can be made.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DASH = chr(0x2014)

LAND = "docs/state/landing_request_window1.md"
THIRTY = "docs/reviews/research-thirty-2026-12-14.md"
PAGE = "docs/reviews/review-2026-12-14-oldlaptop.md"
PROG = "docs/state/progress_c910.md"
EVID = "docs/accelerator/evidence_2026-12-14.md"

ROW5 = (
    "| C910-5 | `wip/c910-research-land` at `dae187457`, the third and fourth commits (`191fe6a3d`, `dae187457`) on top of C910-4's `6e830f023` "
    "(from `wip/c910-research` `6d358551d`). C910-1 and C910-4 can land without them | Mends only, no new answer. **Three refusals in answers older "
    "than this chain** (found by the side-by-side build): `q_queue_mw` refuses a question that asks for a share, a percent or a proportion (it gave "
    "projects and MW); `q_retail_power` refuses \"last year\", \"the past year\" and \"this year\" with no year named (it gave the latest month) and a "
    "part of a state such as West Texas (it read Texas). **A second twenty of near neighbours** (`twenty_b_c910.json`, written and committed before "
    "the engine was run on any; its two outcome files) and its four mends: `q_premium_years_count` reads the hub the question names (it gave the "
    "bus average to \"at ERCOT's West hub\"; the table holds six) and refuses a zone, a node or a region; `q_spot_price_years` refuses a season, a "
    "quarter or a month (it gave calendar years to \"winters\"); `q_capacity_by_technology` does not take a run of year-ends (it gave the latest "
    "month); `q_queue_outcomes` leads with the MW shares when the question asks the share of the MW (it led with the share of the projects; no "
    "number changes). `tests/test_session23013_research_three_refusals.py` (6 tests) and `tests/test_session23013_research_second_twenty.py` "
    "(11 tests); one paragraph of the method note | On the tree of that commit: the 15 new test files and the 9 earlier ones: 312 passed, 4 "
    "skipped, 0 failed. `scripts/scv_freeze.py check` exit 0. `runs/c910/pick_regress.py`: 0 of 192 earlier questions change hands. The thirty, "
    "the first twenty and the ten side-by-side neighbours asked again on `191fe6a3d`'s code: 0 of 60 differ in outcome, answer or number "
    "(`docs/state/c910/thirty_final.json` and the two beside it). Chain 840's five twenties asked again one set at a time "
    "(`docs/state/c910/earlier_twenties_today.txt`): of 82 recorded as answered, 73 are answered by the same answer and reprinted, 9 are refused "
    "because their table is not on this machine (EIA-930's hourly demand, wind and solar, the interchange of 2025, nuclear outages by generator: "
    "`earlier_twenties_lost.txt`), none goes to a different answer. Not tried: those nine on a machine that holds the tables; the thirty after "
    "the fourth commit (it changes one sentence of one answer) | As C910-1: no table, no `site/` file, no page a visitor sees. In the internal "
    "Research page, six kinds of question that were given a neighbouring answer are refused by name or answered as asked, and the premium count's "
    "first sentence names its hub in every case (\"at ERCOT's bus average\" when none is named). Stored cards are not rebuilt by landing | "
    "requested, after C910-4 |\n"
)

SECOND = (
    "## A second twenty of near neighbours (13:12 UTC), and what they caught\n\n"
    "Twenty more, written and committed before the engine was run on any (`docs/state/c910/twenty_b_c910.json`, `a17b8ca0c`), aimed at the new "
    "answers that read small tables: the laptop was short of memory at that hour.\n\n"
    "| | First asking (`docs/state/c910/twenty_b_results.txt`) | After the mends (`twenty_b_results_after.txt`) |\n"
    "|---|---:|---:|\n"
    "| Answered, the question asked | 11 | 13 |\n"
    "| Answered with a neighbouring answer | 3 | 0 |\n"
    "| Answered with the measure asked in the second paragraph, not the first | 1 | 0 |\n"
    "| Refused by name | 2 | 3 |\n"
    "| Taken by no written answer (left for the planner, not asked) | 3 | 4 |\n\n"
    "The four it caught, each pinned by `tests/test_session23013_research_second_twenty.py`:\n\n"
    "- **\"at ERCOT's West hub\"** was given the bus average's premium (`premium_years_count`): 2 of the 5 whole years 2021 to 2025 above USD 10.00. "
    "The table holds the four trading hubs, the hub average and the bus average, so the hub named is now read: at the West hub, 3 of the 5 (2022, "
    "2024, 2025; USD 18.25, 11.57 and 18.65 per MWh, read by hand from the table's five rows). With no hub named the card says \"at ERCOT's bus "
    "average\". A zone, a node or a region of Texas is refused.\n"
    "- **\"each of the last five winters\"** was given five calendar years (`spot_price_years`). A season, a quarter or a month is now refused: "
    "\"this answer reads whole calendar years\".\n"
    "- **\"MW of solar ... at the end of each of the last five years\"** was given October 2026 alone (`capacity_by_technology`, an answer older "
    "than this chain). It no longer takes a run of year-ends.\n"
    "- **\"what share of the MW reached operation\"** was led by the share of the projects (`queue_outcomes`); the MW shares sat in the second "
    "paragraph. The first sentence now gives the measure asked: of the 427,953 MW that had left the Southwest Power Pool's queue by the end of "
    "2025, 10.5 percent had reached operation; by count, 13.9 percent of 2,145 projects (checked with the `csv` module, "
    "`runs/c910/handcheck_m14.py` on `wip/c910-research`). No number changed.\n\n"
    "Four of twenty again: the same rate as the first twenty, on questions aimed at the same ten answers after their first mends.\n\n"
    "After all the mends, asked again with no model: the thirty, the first twenty and the ten side-by-side neighbours give the same outcome, answer "
    "and numbers on every one of the 60 (`docs/state/c910/thirty_final.json` and the two beside it, on `wip/c910-research`); none of the 192 "
    "earlier test questions is picked by a different answer; the example question of each of the six mended answers is answered by its own answer "
    "and reprinted (`docs/state/c910/examples_after_mends.txt`). Chain 840's five twenties, asked again one set at a time "
    "(`docs/state/c910/earlier_twenties_today.txt`): of 82 recorded as answered, 73 are answered by the same answer and reprinted and 9 are "
    "refused because their table is not on this machine (`earlier_twenties_lost.txt` names each); none goes to a different answer. Those nine are "
    "not checked here.\n\n"
)

EDITS = {
    LAND: [("__APPEND__", ROW5)],
    THIRTY: [
        ("- **Found on the way and not mended** (answers that existed before today): `queue_mw` answers a question that asks for a share with projects "
         "and MW; `retail_power` gives the latest month to \"last year\"; it reads \"West Texas\" as Texas.",
         "- **Found on the way and mended after** (answers that existed before today; session 23013, "
         "`tests/test_session23013_research_three_refusals.py`): `queue_mw` gave projects and MW to a question that asks for a share, and now refuses "
         "a share, a percent or a proportion by name; `retail_power` gave the latest month to \"last year\" and read \"West Texas\" as Texas, and now "
         "refuses a year not named and a part of a state."),
        ("## Decisions made without you, each undone by leaving its commit off\n", SECOND + "## Decisions made without you, each undone by leaving its commit off\n"),
    ],
    PAGE: [
        ("What it guards, the three refusals of 13:06, is kept out of the landing request until it has run.",
         "The same questions were then asked in the foreground, one set at a time, and the three refusals are in the landing request (C910-5): "
         "every Research test file, 312 passed and 4 skipped; none of 192 earlier test questions picked by a different answer; the thirty, the "
         "first twenty and the ten asked again, 0 of 60 differ; chain 840's five twenties: of 82 recorded as answered, 73 answered by the same "
         "answer, 9 refused because their table is not on this laptop (EIA-930's hourly demand, wind and solar, the interchange of 2025, nuclear "
         "outages by generator), none by a different answer. Those nine are the part not checked."),
        ("- **Three refusals now say why:** Northern Virginia is in PJM;",
         "- **A second twenty, at 13:12 UTC, caught four more** (`docs/reviews/research-thirty-2026-12-14.md`, its own section): \"at ERCOT's West "
         "hub\" given the bus average's premium; \"each of the last five winters\" given calendar years; solar \"at the end of each of the last five "
         "years\" given October 2026 alone; \"what share of the MW\" led by the share of the projects. Each is mended with a test. Two twenties, "
         "four caught in each: a new answer still takes about one question in five it was not asked.\n"
         "  - For your read: the evening premium above USD 10 per MWh in the whole years 2021 to 2025: 2 of 5 at ERCOT's bus average, 3 of 5 at "
         "the West hub.\n"
         "  - For your read: of the MW that had left the Southwest Power Pool's queue by the end of 2025, 10.5 percent reached operation; by "
         "count of projects, 13.9 percent.\n"
         "- **Three refusals now say why:** Northern Virginia is in PJM;"),
        ("- **C910-4, requested after C910-1:** the same branch one commit further (`6e830f023`): side by side. 295 tests passed, 4 skipped. C910-1 can land without it.\n",
         "- **C910-4, requested after C910-1:** the same branch one commit further (`6e830f023`): side by side. 295 tests passed, 4 skipped. C910-1 can land without it.\n"
         "- **C910-5, requested after C910-4:** two commits further (`dae187457`): mends only. Three refusals in older answers and the second "
         "twenty's four mends. 312 tests passed, 4 skipped; the freeze check 0. C910-1 and C910-4 can land without it.\n"),
        ("- A cold second read of the evidence file by a reader who saw none of the work (running), and its counts once more: main moved at 12:28 UTC "
         "(EPA AVERT's two tables registered: 720 tables).\n"
         "- Three faults in answers that existed before today, found by the side-by-side build: the queue answer gave MW to a question that asks for a "
         "share; the retail power answer gave the latest month to \"last year\", and read \"West Texas\" as Texas. Each is now a named refusal with a "
         "test on `wip/c910-research` (`6c499df89`). They are not in the landing request yet: the regression that asks every earlier test question "
         "again was stopped for low memory (above) and has not run on that commit.\n",
         "- The evidence file's counts once more if main's register moves before 16:00 UTC (08:00 PST): it has not moved since 12:28 UTC.\n"
         "- Nine questions chain 840's files record as answered could not be asked here: their tables are not on this laptop "
         "(`docs/state/c910/earlier_twenties_lost.txt`). The pick of each is unchanged; the answers themselves are unchecked after today's mends, "
         "and none of today's mends touches the four answers they go to.\n"),
    ],
    PROG: [
        ("- If this window stops here, what is left: the regression above and, after it, the three refusals as a third commit of the landing branch;",
         "- 13:35 The stopped regression's questions were asked in the foreground instead, one set at a time, and nothing was lost to a different "
         "answer: every Research test file 312 passed, 4 skipped; `pick_regress.py` 0 of 192; the thirty, the first twenty and the ten 0 of 60 "
         "differ; chain 840's five twenties 73 of 82 answered by the same answer, 9 refused for a table not on this machine "
         "(`docs/state/c910/earlier_twenties_lost.txt`). A second twenty of near neighbours (`twenty_b_c910.json`, committed `a17b8ca0c` before "
         "it was asked) caught four more, each mended with a test (`docs/reviews/research-thirty-2026-12-14.md`, its section). The landing branch "
         "`wip/c910-research-land` is at `dae187457` (four commits on `origin/main` `01950e859`; gated on its own tree: 312 passed, "
         "`scv_freeze.py check` 0, no em dash); row C910-5 asks for the last two. `wip/c910-research` is at `b11a9a2a9`.\n"
         "- If this window stops here, what is left: nothing half done on any branch;"),
    ],
    EVID: [
        ("(`wip/c910-research-land`, `6e830f023`, written today on the code machine)", "(`wip/c910-research-land`, `dae187457`, written today on the code machine)"),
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
        if old == "__APPEND__":
            if new[:10] in s:
                raise SystemExit(f"{rel}: already appended: nothing written")
            s = s.rstrip("\n") + "\n" + new
            continue
        old1 = " ".join(old.split()) if False else old
        if s.count(old1) != 1:
            raise SystemExit(f"{rel}: old text is there {s.count(old1)} times: nothing written: {old1[:90]}")
        s = s.replace(old1, new)
    out[p] = s.replace("\n", nl)
for p, s in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s)
    print("written:", os.path.relpath(p, ROOT))
