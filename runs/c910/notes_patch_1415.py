"""Chain 910, 14:15 UTC: the evidence file brought to main as of 13:44 UTC (fa96d89a0: chain 905's Thesis fit check and
chain 900's second landing merged) and to the landing branch's fifth commit (615f0e542); the thirty's review, the review
page, the landing rows and the progress note brought to 24 of 24.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_1415.py

Each old text must be there exactly once; every file is worked on as LF text and written back with its own ending. It
writes nothing unless every replacement of every file can be made.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DASH = chr(0x2014)
EVID = "docs/accelerator/evidence_2026-12-14.md"
LAND = "docs/state/landing_request_window1.md"
THIRTY = "docs/reviews/research-thirty-2026-12-14.md"
PAGE = "docs/reviews/review-2026-12-14-oldlaptop.md"
PROG = "docs/state/progress_c910.md"

ROW6 = (
    "| C910-6 | `wip/c910-research-land` at `615f0e542`, the fifth commit, on top of C910-5's `dae187457` (from `wip/c910-research` `70910982b`). "
    "C910-1, C910-4 and C910-5 can land without it | Answers for the last two of the thirty's 24 answerable questions. **A new written answer, "
    "`q_queue_fuel_shares`** (session 23015): the share of a queue's active MW, or of its projects, in the projects that name battery storage, "
    "solar, wind, gas or nuclear, for one to three of the queues the queue card reads; it asks `q_queue_mw` once for all and once a fuel and "
    "divides; where a queue's report gives a hybrid one MW figure the first sentence says how many projects are counted under each fuel they name "
    "(153 of CAISO's 258). **`q_retail_power` reads a span of months ending with the latest month held** (session 23016): the last N months held "
    "(2 to 36), consecutive, summed as it sums a year; a figure for each month and a span beside a year are refused by name. "
    "`q_queue_outcomes` refuses a fuel's part of what left a queue (it gave the share of that fuel's projects that withdrew). One line of "
    "`engine.MODULES`. `tests/test_session23015_research_queue_fuel_shares.py` (12 tests), `tests/test_session23016_research_retail_months_back.py` "
    "(7 tests); one test of session 23014 that pinned the refusal now pins the span; two paragraphs of the method note; the two reports "
    "`docs/state/c910/modules/queue_fuel_shares.md` and `retail_months_back.md` with the stored CSV, Python and Stata files of i03 (567 KB) | On "
    "the tree of that commit: the 17 new test files and the 9 earlier ones: 331 passed, 4 skipped, 0 failed. `scripts/scv_freeze.py check` exit "
    "0. No em dash in the 23 files. `runs/c910/pick_regress.py`: 0 of 192. The thirty: 24 answered, each reprinted by its Python file, and 6 "
    "refused; the other 28 unchanged in outcome, answer and number. The two twenties and the ten: 0 of 50 differ. Chain 840's five twenties: "
    "the same lines as before the change. i03 and b04 checked by hand with the `csv` module. Not tried: the Stata files (no Stata); the nine "
    "chain 840 questions whose tables are not on this machine | As C910-1: no table, no `site/` file, no page a visitor sees. In the internal "
    "Research page a question about the last twelve months of retail prices gets twelve months where main gives the latest month alone, and a "
    "share of a queue by fuel gets a card where main gives the queue card's projects and MW | requested, after C910-5 |\n"
)

LAST_TWO = (
    "## The last two: i03 and b04 (sessions 23015 and 23016, 13:40 to 14:05 UTC)\n\n"
    "After side by side, two of the 24 were still refused. Each now has an answer, built and checked the same way (three wordings; a hand check "
    "by another route; near neighbours written before the answer was run on any).\n\n"
    "- **i03, \"What share of the MW in ERCOT's and CAISO's interconnection queues is battery storage, against solar and against gas?\"** A new "
    "written answer, `queue_fuel_shares`. ERCOT (430,233 MW active, its report read on 7 December 2026): battery storage 35.4 percent, solar 32.8, "
    "gas 20.5. CAISO (73,700 MW, the same day): battery storage 95.1 percent, solar 57.8, gas 0.4. The two are not alike: 153 of CAISO's 258 "
    "active projects name two technologies, its report gives such a project one MW figure, and it is counted under each fuel it names; the first "
    "sentence says so, and the second paragraph gives the projects that name battery storage alone, 31.6 percent of CAISO's MW. ERCOT's report "
    "as held lists none. The report: `docs/state/c910/modules/queue_fuel_shares.md` on `wip/c910-research`.\n"
    "- **b04, \"What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against Arizona and against "
    "Ohio?\"** The retail power answer now reads a span of months ending with the latest month held. October 2025 to September 2026 (EIA-861M): "
    "Texas 6.69 cents per kWh, Arizona 7.81, Ohio 9.95; Ohio less Texas 3.26 cents. The span ends with September 2026, the latest month held, "
    "not with today, and the first sentence says so. The report: `docs/state/c910/modules/retail_months_back.md`.\n"
    "- **What their near neighbours caught, each now a named refusal with a test:** \"what share of the MW withdrawn from CAISO's queue was "
    "solar\" was given the share of the solar projects that withdrew (`queue_outcomes`); \"in each of the last twelve months\" was given the "
    "twelve months' one mean (`retail_power`); \"renewable\" is a group of fuels and is not added up.\n\n"
    "| | Main's engine | The ten answers | After side by side | After the last two |\n"
    "|---|---:|---:|---:|---:|\n"
    "| Of the 24 the warehouse can answer: answered, the question asked | 6 | 17 | 22 | 24 |\n"
    "| Of the 6 it must refuse: refused by name | | 6 | 6 | 6 |\n\n"
    "`docs/state/c910/thirty_after_retail_span.json` on `wip/c910-research` holds the last asking: 24 answered, each reprinted by its Python "
    "file, 6 refused, no model. The 24 is a count on the thirty questions the answers were then written or mended for. The fairer measure of the "
    "same answers is the two twenties of near neighbours: four of twenty, twice, given an answer to a question that was not asked, before their "
    "mends.\n\n"
)

EDITS = {
    EVID: [
        ("No table was rebuilt, no connector, loader or test was run, and no model was called.",
         "No table was rebuilt, no connector, loader or test was run, and no model was called. At 14:12 UTC the three scripts were run again with "
         "`origin/main` `fa96d89a0` merged (13:44 UTC: chain 905's Thesis Builder fit check and chain 900's second landing). The register had not "
         "changed since 12:28 UTC. Two things had: the count of tests, and Thesis Builder's stages and stored verdicts on main; those lines below "
         "carry the later figures (`docs/state/c910/phase3_counts_1410.txt` for [P])."),
        ("| Tests | 1,825 files with 13,252 test functions in `tests/`;", "| Tests | 1,829 files with 13,424 test functions in `tests/`;"),
        ("- Tests in `tests/`: 1,825 files with 13,252 test functions [T].", "- Tests in `tests/`: 1,829 files with 13,424 test functions [T]."),
        ('- **"13,252 tests pass."**', '- **"13,424 tests pass."**'),
        ("(`wip/c910-research-land`, `dae187457`, written today on the code machine): ten more written answers,",
         "(`wip/c910-research-land`, `615f0e542`, written today on the code machine): eleven more written answers,"),
        ("Of the 24 the warehouse can answer, 22 were answered (17 by a written answer alone, 5 side by side), each reprinted by its Python file and "
         "checked by hand by another route, and 2 refused; the 6 it must refuse",
         "Of the 24 the warehouse can answer, 24 were answered (18 by a written answer alone, 6 side by side), each reprinted by its Python file and "
         "checked by hand by another route, after three rounds of building and mending for these thirty; two sets of twenty near neighbours written "
         "afterwards each found four of twenty given an answer to a question that was not asked, since mended. The 6 it must refuse"),
        ("One of the ten gives a flat load's day-ahead cost", "One of the eleven gives a flat load's day-ahead cost"),
        ("23 reports and 46 second readers' verdicts under `docs/state/` [P].",
         "33 reports and 66 second readers' verdicts under `docs/state/` [P] (23 and 46 until chain 905's of today reached main)."),
        ("Of 46 verdicts, 45 open with \"NOT YET\"; one scores 7 and its pair 6 [P].",
         "Of 66 verdicts, 65 open with \"NOT YET\"; one scores 7 and its pair 6 [P]. Chain 905, 14 December: \"Part C ends with no report cleared.\" "
         "(`docs/reviews/review-2026-12-14-thesis.md`)."),
        ("- **Its newest stages are not on main.** The year's-events stage and the fit check (which refuses a niche with fewer than two fitting series "
         "before any paid call) are on `wip/c875-thesis` and `wip/c905-thesis` [P].",
         "- **Its newest stages reached main today, and no run can be started with them this month.** The year's-events stage and the fit check (which "
         "refuses a niche with fewer than two fitting series before any paid call) were merged at 13:14 UTC on 14 December (`de46523a1`, chain 905's "
         "row C905-1; the two method notes kept as main had them until 20 December) [P]. \"The Anthropic API key reached its usage limit at 13:34 "
         "UTC; access returns on 1 January 2027.\" (`docs/reviews/review-2026-12-14-thesis.md`)."),
        ("- **\"47 written answers\", or the thirty's count, as the product's.** Main holds 37 written answers. The ten of today and the thirty's "
         "outcome are on a branch that has not landed,",
         "- **\"48 written answers\", or the thirty's count, as the product's.** Main holds 37 written answers. The eleven of today and the thirty's "
         "outcome are on a branch that has not landed,"),
    ],
    LAND: [("__APPEND__", ROW6)],
    THIRTY: [
        ("## A second twenty of near neighbours (13:12 UTC), and what they caught\n", LAST_TWO + "## A second twenty of near neighbours (13:12 UTC), and what they caught\n"),
    ],
    PAGE: [
        ("- **Ten new written answers on `wip/c910-research`,**",
         "- **The last two were then built (13:40 to 14:05 UTC): 24 of the 24 are answered with no model,** each reprinted by its Python file and "
         "checked by hand; the 6 it must refuse are refused. Read the count with the next bullet but one: two twenties of near neighbours each "
         "found four of twenty answered with a neighbouring answer before their mends.\n"
         "  - For your read: the share of the MW active in the queue in projects that name battery storage: ERCOT 35.4 percent of 430 GW; CAISO "
         "95.1 percent of 74 GW, where 153 of 258 projects name two technologies and are counted under each (battery storage alone: 31.6 percent).\n"
         "  - For your read: industrial retail price, October 2025 to September 2026: Texas 6.69 cents per kWh, Arizona 7.81, Ohio 9.95.\n"
         "- **Eleven new written answers on `wip/c910-research`** (ten, then `queue_fuel_shares`)**,**"),
        ("- **C910-5, requested after C910-4:** two commits further (`dae187457`): mends only.",
         "- **C910-6, requested after C910-5:** one commit further (`615f0e542`): the answers for the thirty's last two questions. 331 tests passed, "
         "4 skipped; the freeze check 0.\n"
         "- **C910-5, requested after C910-4:** two commits further (`dae187457`): mends only."),
        ("- The evidence file's counts once more if main's register moves before 16:00 UTC (08:00 PST): it has not moved since 12:28 UTC.\n",
         "- The evidence file's counts once more if main's register moves before 16:00 UTC (08:00 PST): it has not moved since 12:28 UTC. Main "
         "itself moved at 13:14 and 13:44 UTC (chain 905's Thesis fit check, chain 900's second landing); the file's test count and its Thesis "
         "Builder lines were recounted at 14:12 UTC (1,829 test files, 13,424 test functions; 33 reports and 66 verdicts, 65 \"NOT YET\"; the newest "
         "stages now on main).\n"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         "- 14:15 The thirty's last two are answered: `queue_fuel_shares` (new, session 23015, i03) and the retail power answer's span of months "
         "(session 23016, b04): 24 of the 24 answerable with no model, the 6 refused. `wip/c910-research` `70910982b`; the landing branch "
         "`wip/c910-research-land` `615f0e542` (five commits on `origin/main` `01950e859`; gated on its own tree: 331 passed, 4 skipped, "
         "`scv_freeze.py check` 0, no em dash); row C910-6 asks for the fifth. `origin/main` `fa96d89a0` (13:44 UTC) is merged into "
         "`wip/c910-notes` (`d34087c04`; the one conflict, main's rewritten row C905-1 above this chain's rows, resolved by "
         "`runs/c910/resolve_landing_2.py`). The evidence file recounted at 14:12 UTC: the register unchanged; tests 1,829 files and 13,424 "
         "functions; Thesis Builder's stages now on main, 33 reports and 66 verdicts.\n"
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
        if old == "__APPEND__":
            if new[:10] in s:
                raise SystemExit(f"{rel}: already appended: nothing written")
            s = s.rstrip("\n") + "\n" + new
            continue
        if s.count(old) != 1:
            raise SystemExit(f"{rel}: old text is there {s.count(old)} times: nothing written: {old[:90]}")
        s = s.replace(old, new)
    out[p] = s.replace("\n", nl)
for p, s in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s)
    print("written:", os.path.relpath(p, ROOT))
