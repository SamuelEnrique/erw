"""Chain 910, 14:31 UTC: the third twenty of near neighbours in the notes; row C910-7; the landing branch's sixth commit
(34f340a92) in the evidence file's branch line.

    .venv\\Scripts\\python.exe runs\\c910\\notes_patch_1431.py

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

ROW7 = (
    "| C910-7 | `wip/c910-research-land` at `34f340a92`, the sixth commit, on top of C910-6's `615f0e542` (from `wip/c910-research` `9ecc2a927`). "
    "Every earlier row can land without it | Mends only, from a third twenty of near neighbours (`twenty_c_c910.json`, written and committed "
    "before any was asked; its two outcome files). `q_queue_fuel_shares` refuses a pairing of two technologies (\"solar paired with storage\" "
    "was given each fuel's share) and, with `q_queue_mw` (an answer older than this chain), a comparison with an earlier day (\"compared with a "
    "year ago\" was given the report as it stands). `q_flat_load_dollars_tons` refuses real-time prices (they were given day-ahead dollars) and "
    "its first sentence says \"at day-ahead prices\" whenever it gives dollars. `q_battery_spread_hubs` leads with the hubs the question names, "
    "then where they stand among the four (it led with the widest and the narrowest whatever was asked); no number changes. "
    "`q_premium_years_count` lists Houston as a place, so a question about ERCOT's Houston hub reaches it. "
    "`tests/test_session23017_research_third_twenty.py` (8 tests); one paragraph of the method note | On the tree of that commit: the 18 new "
    "test files and the 9 earlier ones: 339 passed, 4 skipped, 0 failed. `scripts/scv_freeze.py check` exit 0. No em dash in the 15 files. "
    "`runs/c910/pick_regress.py`: 0 of 192. Asked again with no model after the mends: the thirty (24 answered, 6 refused), the two earlier "
    "twenties and the ten: no outcome, answer or number moved; chain 840's five twenties: the same lines as before. The battery spread card "
    "for the North and South hubs recomputed by hand, all 12 figures (`docs/state/c910/modules/third_twenty/k12_handcheck.txt`); the Houston "
    "hub's count read from the table's five rows | As C910-1: no table, no `site/` file, no page a visitor sees. In the internal Research page: "
    "a flat load card's first sentence gains three words (\"at day-ahead prices\"); four kinds of question that got a neighbouring answer are "
    "refused by name or answered as asked. Stored cards are not rebuilt by landing | requested, after C910-6 |\n"
)

THIRD = (
    "## A third twenty of near neighbours (14:13 UTC), and what they caught\n\n"
    "Twenty more, written and committed before the engine was run on any (`docs/state/c910/twenty_c_c910.json`, `3d5a3c37a`), aimed at the two "
    "answers written after the second twenty, at the answers that read the large tables, at the premium count now that it reads a hub, and at "
    "side by side.\n\n"
    "| | First asking (`docs/state/c910/twenty_c_results.txt`) | After the mends (`twenty_c_results_after.txt`) |\n"
    "|---|---:|---:|\n"
    "| Answered, the question asked | 7 | 9 |\n"
    "| Answered with a neighbouring answer | 3 | 0 |\n"
    "| Answered with the figures asked in the second paragraph, not the first | 1 | 0 |\n"
    "| Refused by name | 2 | 5 |\n"
    "| Taken by no written answer (left for the planner, not asked) | 7 | 6 |\n\n"
    "What it caught, each pinned by `tests/test_session23017_research_third_twenty.py` on `wip/c910-research`:\n\n"
    "- **\"solar projects paired with storage\"** was given solar's share and battery storage's share of ERCOT's queue (`queue_fuel_shares`, "
    "written an hour before). A pairing of two technologies is now refused by name.\n"
    "- **\"is wind, compared with a year ago\"** was given the share as the report stands, with no comparison (`queue_fuel_shares`); the queue "
    "card, an answer older than this chain, did the same with its MW. Both now refuse a comparison with an earlier day: a queue is held as its "
    "report stood on one day.\n"
    "- **\"real-time energy\"** was given a flat load's day-ahead dollars, in a first sentence that did not name the price "
    "(`flat_load_dollars_tons`). Real-time is now refused by name, and the first sentence says \"at day-ahead prices\" whenever it gives dollars.\n"
    "- **\"at ERCOT's North hub, against the South hub\"** was led by the West and Houston hubs, the widest and the narrowest "
    "(`battery_spread_hubs`); the two asked were in the second paragraph. The hubs named now lead: the daily gap between the two dearest and the "
    "two cheapest real-time hours, December 2025 to November 2026, was USD 67.47 per MWh at the North hub and USD 57.53 at the South hub "
    "(widest West, USD 73.55; narrowest Houston, USD 53.88). All 12 figures of that card were recomputed by hand by another route.\n"
    "- **One question went to no answer that an answer should take:** the evening premium \"at ERCOT's Houston hub\" (the word was not among the "
    "places the premium count lists). It is now answered: at or below USD 5.00 per MWh in 2 of the 5 whole years 2021 to 2025 (2021 and 2023; "
    "USD 1.75 and 4.78, read from the table's rows).\n\n"
    "Three rounds of twenty, and in each four were given a neighbouring answer or the figure asked outside the first sentence. The rate did not "
    "fall from one round to the next, and the third round caught an answer written and tested the same hour. A fourth round would be expected "
    "to find more. After this round's mends the thirty, the two earlier twenties, the ten and chain 840's five twenties were asked again: no "
    "outcome, answer or number moved.\n\n"
)

EDITS = {
    EVID: [
        ("(`wip/c910-research-land`, `615f0e542`, written today on the code machine)", "(`wip/c910-research-land`, `34f340a92`, written today on the code machine)"),
        ("two sets of twenty near neighbours written afterwards each found four of twenty given an answer to a question that was not asked, since mended.",
         "three sets of twenty near neighbours written afterwards each found four of twenty given a neighbouring answer, or the figure asked outside "
         "the first sentence, since mended; the rate did not fall from one set to the next."),
    ],
    LAND: [("__APPEND__", ROW7)],
    THIRTY: [
        ("## Decisions made without you, each undone by leaving its commit off\n", THIRD + "## Decisions made without you, each undone by leaving its commit off\n"),
        ("The fairer measure of the same answers is the two twenties of near neighbours: four of twenty, twice, given an answer to a question that was "
         "not asked, before their mends.",
         "The fairer measure of the same answers is the twenties of near neighbours (three by 14:30 UTC): four of twenty each time given a "
         "neighbouring answer, or the figure asked outside the first sentence, before their mends."),
        ("asked twenty near neighbours, twice, the same answers gave four of twenty an answer to a question that was not asked, before their mends.",
         "asked twenty near neighbours, three times, the same answers gave four of twenty a neighbouring answer, or the figure asked outside the first "
         "sentence, before their mends."),
    ],
    PAGE: [
        ("Read the count with the next bullet but one: two twenties of near neighbours each found four of twenty answered with a neighbouring answer "
         "before their mends.",
         "Read the count with the three bullets on near neighbours below: three twenties each found four of twenty given a neighbouring answer, or "
         "the figure asked outside the first sentence, before their mends."),
        ("- **Three refusals now say why:** Northern Virginia is in PJM;",
         "- **A third twenty, at 14:13 UTC, caught four more and one missed answer** (the same review, its own section): \"solar paired with "
         "storage\" given each fuel's share; \"compared with a year ago\" given the queue as it stands (also by the older queue card); \"real-time "
         "energy\" given day-ahead dollars; \"at the North hub, against the South hub\" led by West and Houston; the Houston hub's premium not "
         "picked at all. Each is mended with a test. **The rate has not fallen in three rounds,** and the third caught an answer written the same "
         "hour: a fourth round would be expected to find more.\n"
         "  - For your read: the daily gap between the two dearest and the two cheapest real-time hours, December 2025 to November 2026: West USD "
         "73.55 per MWh, North 67.47, South 57.53, Houston 53.88.\n"
         "- **Three refusals now say why:** Northern Virginia is in PJM;"),
        ("- **C910-6, requested after C910-5:** one commit further (`615f0e542`):",
         "- **C910-7, requested after C910-6:** one commit further (`34f340a92`): the third twenty's mends. 339 tests passed, 4 skipped; the freeze "
         "check 0.\n"
         "- **C910-6, requested after C910-5:** one commit further (`615f0e542`):"),
    ],
    PROG: [
        ("- If this window stops here, what is left: nothing half done on any branch;",
         "- 14:31 A third twenty of near neighbours (`twenty_c_c910.json`, committed `3d5a3c37a` before it was asked): eleven answered, four of "
         "them a neighbouring answer or led by figures not asked, one missed; all mended with `tests/test_session23017_research_third_twenty.py` "
         "(8 tests). `wip/c910-research` `9ecc2a927`; the landing branch `34f340a92` (six commits; gated on its own tree: 339 passed, 4 skipped, "
         "`scv_freeze.py check` 0, no em dash); row C910-7 asks for the sixth. Every question set asked again after the mends: nothing else moved.\n"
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
