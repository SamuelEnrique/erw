"""Chain 910, 14:52 UTC: the fourth twenty of near neighbours (the older answers, which are main's) in the notes: the
find C910-F8 and the request C910-8 for chain 900, the thirty's review, the review page, the evidence file and progress.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_1452.py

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

F8 = (
    "| C910-F8 | The written Research answers on main (`warehouse/analysis/research/q_*.py` and `engine.CONDITION`), the internal page "
    "`/internal/research` | Twenty questions that put a condition beside an older answer's own question, written before any was asked "
    "(`docs/state/c910/twenty_d_c910.json`), asked through main's engine with no model (`docs/state/c910/twenty_d_main.json`) | 13 answered. "
    "8 with the condition dropped and the whole period or population given: \"during the solar hours\" (the year), \"in the summer of 2025\" (the "
    "year), \"on how many days above 100 dollars\" (the year's hours below zero), \"the largest industrial customers\" (all industrial), \"have "
    "posted financial security\" (every active project), \"in each of the last three years\" (the latest twelve months), \"is data centers\" (the "
    "share drawing power), \"at ERCOT's West hub\" (the bus average's premium, USD 2.98 to 13.65 where the West hub's is 4.88 to 18.64). 1 with "
    "the two fuels asked added into one figure. Every number shown is a true figure of the table; the sentence does not say the condition was "
    "not applied | A refusal that names the condition, or the figure asked | Can wait: the page is internal only and no stored card is among "
    "them (the twelve stored questions give the same cards after the mend). The mend is request C910-8 | open |\n"
)
ROW8 = (
    "| C910-8 | `wip/c910-research-land` at `9465a5808`, the seventh commit, on top of C910-7's `34f340a92` (from `wip/c910-research` "
    "`a09ea672e`). Every earlier row can land without it | The mend of find C910-F8, from a fourth twenty of near neighbours "
    "(`twenty_d_c910.json` and its two outcome files). **`engine.CONDITION` gains five kinds of condition** no card applies (hours of the day, "
    "a season, a count of days, a size of customer or project, a stage of the queue): a question that carries one is not given a card's figure "
    "for the whole period or population, and with the general path on it goes to the planner as other conditions do. Six answers declare the "
    "condition they do read (`CONDITIONS_READ`: `q_reserve_margin`, `q_grid_notices`, `q_capacity_by_technology`, `q_nuclear_outage_day`, "
    "`q_spot_price_years`, `q_flat_load_dollars_tons`). `q_premium_years` reads the hub named, as the count answer does (with none named its "
    "words and numbers are as before). `q_generation_mix` gives each fuel named and then their sum. `q_datacenter_construction` and "
    "`q_large_loads_texas` leave one wording each. `tests/test_session23018_research_fourth_twenty.py` (11 tests, one of them that every "
    "answer's own example question is still its own); one paragraph of the method note | On the tree of that commit: the 19 new test files and "
    "the 9 earlier ones: 350 passed, 4 skipped, 0 failed. `scripts/scv_freeze.py check` exit 0. No em dash in the 18 files. "
    "`runs/c910/pick_regress.py`: 0 of 192 (one, a count of notice-days, moved until `q_grid_notices` declared it). Asked again with no model: "
    "the thirty (24 answered, 6 refused), the three earlier twenties, the ten, chain 840's five twenties, and the twelve stored cards' "
    "questions (`docs/state/c910/stored_after_mends.txt` on `wip/c910-research`): no outcome, answer or number moved. Not tried: the general "
    "path with the real planner on these questions (no model was called), so what the planner then answers to \"in the summer of 2025\" is not "
    "known here | As C910-1: no table, no `site/` file, no page a visitor sees. In the internal Research page, with the general path on, a "
    "question carrying one of the five kinds of condition reaches the planner (a model call, inside the day's cap) where main gives a written "
    "answer at no cost: on the data machine that is a change in spend, small and capped, and the reason this row is its own. The list is a "
    "list: a condition worded another way is still dropped | requested, after C910-7; it can also be left out and the rest landed |\n"
)

FOURTH = (
    "## A fourth twenty, for the answers on main (14:34 UTC), and what they caught\n\n"
    "The first three twenties were aimed at this chain's answers. The fourth (`docs/state/c910/twenty_d_c910.json`, `270036813`, written and "
    "committed before any was asked) put a condition, a measure or a place beside the question of an answer older than this chain, in the four "
    "personas' words. Main's own engine was asked the same twenty and gave the same thirteen answers and numbers "
    "(`docs/state/c910/twenty_d_main.json`).\n\n"
    "| | First asking, the branch and main alike (`twenty_d_results.txt`) | After the mends (`twenty_d_results_after.txt`) |\n"
    "|---|---:|---:|\n"
    "| Answered, the question asked | 4 | 6 |\n"
    "| Answered with a condition of the question dropped | 8 | 0 |\n"
    "| Answered with the two fuels asked added into one figure | 1 | 0 |\n"
    "| Refused by name | 0 | 0 |\n"
    "| Taken by no written answer (left for the planner, not asked) | 7 | 14 |\n\n"
    "The eight, each a true figure of the table for a question that was not the one asked:\n\n"
    "| Asked | Given |\n"
    "|---|---|\n"
    "| SP15's day-ahead price in 2025 \"during the solar hours\" | The whole year's mean, USD 32.22 per MWh |\n"
    "| ERCOT West's day-ahead price \"in the summer of 2025\" | The year 2025's mean, USD 33.74 |\n"
    "| \"On how many days\" of 2025 SPP North was above USD 100 | The year's mean, highest hour and hours below zero |\n"
    "| What \"the largest industrial customers\" paid in Texas in 2025 | All industrial customers, 6.35 cents per kWh |\n"
    "| Gas projects in ERCOT's queue that \"have posted financial security\" | Every active gas project, 139 and 88.2 GW |\n"
    "| Data center construction spending \"in each of the last three years\" | The latest twelve months against the twelve before |\n"
    "| How much of ERCOT's approved large load \"is data centers\" | The share drawing power at the joint peak, 41.2 percent |\n"
    "| The evening premium \"at ERCOT's West hub\", 2021 to 2025 | The bus average's, USD 2.98 to 13.65 (the West hub's is 4.88 to 18.64) |\n\n"
    "The mends, pinned by `tests/test_session23018_research_fourth_twenty.py` on `wip/c910-research`:\n\n"
    "- **Five are conditions no card applies,** so they join the engine's own list (the rule chain 840 wrote for \"excluding\", \"per capita\", "
    "\"on-peak\" and the like): hours of the day, a season, a count of days, a size of customer or project, a stage of the queue. A question "
    "that carries one is no longer given a card. The six answers that do read one (a reserve margin's season, the days a notice stood, net "
    "summer capacity, the V C Summer plant, two that refuse a season in their own words) declare it and keep their questions.\n"
    "- **The premium from one year to another reads the hub named,** as the count answer does. With no hub named its words are as before.\n"
    "- **The generation mix gives each fuel named, then their sum:** Texas, 2025: wind 130.1 TWh (21.7 percent) and utility-scale solar 66.1 TWh "
    "(11.0 percent), together 196.2 TWh.\n"
    "- **Two answers leave one wording each** (\"in each of the last three years\"; \"is data centers\").\n\n"
    "What this round says that the first three did not: the answers on main were each tested, by chain 840, with twenties of their own, and "
    "still gave eight of thirteen a whole-period figure for a conditioned question. The cause is one of form. An answer is picked by the words "
    "it knows and is silent about the words it does not, and the engine's list of conditions was short. The list is now longer and is still a "
    "list: a condition worded another way is still dropped. Asked again after the mends, the thirty, the three earlier twenties, the ten, chain "
    "840's five twenties and the twelve stored cards' questions give the same outcomes and numbers.\n\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `34f340a92`, written today on the code machine)", "(`wip/c910-research-land`, `9465a5808`, written today on the code machine)"),
        ("three sets of twenty near neighbours written afterwards each found four of twenty given a neighbouring answer, or the figure asked outside the "
         "first sentence, since mended; the rate did not fall from one set to the next.",
         "three sets of twenty near neighbours written afterwards each found four of twenty given a neighbouring answer, or the figure asked outside the "
         "first sentence, since mended; the rate did not fall from one set to the next. A fourth set, aimed at the answers on main, is the last line "
         "of section 3.2."),
        ("asked again today, one changed sign against a year before (`docs/reviews/research-editor-read-2026-12-14.md`).",
         "asked again today, one changed sign against a year before (`docs/reviews/research-editor-read-2026-12-14.md`).\n"
         "- **\"A written answer answers the question typed.\"** (Added at 14:52 UTC; not in the list of 25.) Twenty questions that put a condition "
         "beside an answer's own question (hours of the day, a season, a size of customer, a stage of the queue, a hub) were asked of main's engine "
         "today with no model: of the 13 it answered, 8 were given the figure for the whole period or population, with no word that the condition "
         "was not applied, and 1 was given two fuels added into one. Every figure shown was a true figure of its table. The mend is on a branch "
         "(`docs/reviews/research-thirty-2026-12-14.md`, the fourth twenty; `docs/state/c910/twenty_d_main.json`)."),
    ],
    THIRTY: [
        ("## Decisions made without you, each undone by leaving its commit off\n", FOURTH + "## Decisions made without you, each undone by leaving its commit off\n"),
    ],
    PAGE: [
        ("- **Three refusals now say why:** Northern Virginia is in PJM;",
         "- **A fourth twenty, at 14:34 UTC, was aimed at the answers already on main, and it is the finding of this part.** Each question put a "
         "condition beside an older answer's own question. Main's engine answered 13 of the 20: 4 as asked, 8 with the condition dropped and the "
         "whole period or population given, 1 with two fuels added into one. Every number shown was true of its table; no sentence said the "
         "condition was not applied.\n"
         "  - Three of the eight: SP15's price \"during the solar hours\" given the whole year's mean; what \"the largest industrial customers\" "
         "paid given all industrial customers; the evening premium \"at ERCOT's West hub\" given the bus average's (USD 2.98 to 13.65, where the "
         "West hub's is 4.88 to 18.64).\n"
         "  - The page is internal only, and none of the twelve stored cards is among them.\n"
         "  - Mended on the branch (C910-8): five kinds of condition join the engine's list; four answers mended one by one. After it, 6 of the 20 "
         "are answered, none with a neighbouring answer; 14 go to no written answer.\n"
         "  - The list of conditions is longer and is still a list. A condition worded another way is still dropped.\n"
         "- **Three refusals now say why:** Northern Virginia is in PJM;"),
        ("- **C910-7, requested after C910-6:** one commit further (`34f340a92`):",
         "- **C910-8, requested after C910-7, and it can be left out:** one commit further (`9465a5808`): the mend of find C910-F8. 350 tests "
         "passed, 4 skipped; the freeze check 0. With the general path on, a question carrying one of the five kinds of condition reaches the "
         "planner (a model call inside the day's cap) where main answers it from a written answer at no cost.\n"
         "- **C910-7, requested after C910-6:** one commit further (`34f340a92`):"),
        ("- **Seven finds for window 1** (C910-F1 to F7), none mended here:",
         "- **An eighth find, C910-F8:** the written answers on main give a whole-period figure to a question that carries a condition (the fourth "
         "twenty, above). Mended on the branch, not on main.\n"
         "- **Seven finds for window 1** (C910-F1 to F7), none mended here:"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         "- 14:52 A fourth twenty, aimed at the answers on main (`twenty_d_c910.json`, committed `270036813` before it was asked): main's engine "
         "answered 13, 8 of them with a condition of the question dropped and 1 with two fuels added (`docs/state/c910/twenty_d_main.json`): find "
         "C910-F8. Mended on `wip/c910-research` `a09ea672e` (five kinds of condition in `engine.CONDITION`; four answers one by one; "
         "`tests/test_session23018_research_fourth_twenty.py`, 11 tests); the landing branch `9465a5808` (seven commits; gated on its own tree: "
         "350 passed, 4 skipped, `scv_freeze.py check` 0, no em dash); row C910-8 asks for the seventh and says it can be left out. Every "
         "question set and the twelve stored questions asked again: nothing else moved.\n"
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
# the landing file: the find goes after the row C910-F7, the request at the end
p = os.path.join(ROOT, LAND)
raw = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
lines = raw.replace("\r\n", "\n").split("\n")
at = [i for i, x in enumerate(lines) if x.startswith("| C910-F7 |")]
if len(at) != 1 or any(x.startswith("| C910-F8 |") or x.startswith("| C910-8 |") for x in lines) or DASH in F8 + ROW8:
    raise SystemExit("the landing file: the row C910-F7 is not there once, or the new rows are already there: nothing written")
lines.insert(at[0] + 1, F8.rstrip("\n"))
out[p] = ("\n".join(lines).rstrip("\n") + "\n" + ROW8, nl)
for p, (s, nl) in out.items():
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
    print("written:", os.path.relpath(p, ROOT))
