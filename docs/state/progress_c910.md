# Chain 910 progress (samueloldlaptop, code machine, sessions 23000 to 23999)

One line a step, newest last. Times UTC. Model spend: USD 0 (no model API called).

Branches: `wip/c910-notes` (documents: parts A, B, D, the review page, this note), `wip/c910-research` (part C's answer modules). Nothing is pushed to `main`. What must land is a row in `docs/state/landing_request_window1.md` on `wip/c910-notes`, for chain 900.

## Start (session 23000)

- 10:58 `git fetch` then a fast-forward of `main` from `40a4ee3bd` (29 November) to `origin/main` at `1337b9875` (1,841 commits). The fetch printed five "failed to delete .git/worktrees/..." lines (erw-1600, erw-c770-a to d: stale worktree records, permission denied); the pull itself was clean.
- 11:00 Stray files in the main copy, all from before this chain and left as they are (rule 3): seven `CHAIN_OCT*_PROMPT.md`, `archive/sessions/SESSION_1800_SECONDREAD_REPORT.md`, `docs/reviews/findings-second-read-2026-11-06.md`, `package/build/`, `warehouse/output/iso_zone_prices_history.csv.restore`. None is added to a commit of this chain.
- 11:02 `scripts/precheck.py --what "chain 910"`: exit 0 (code machine, on duty until 2026-12-15 03:07 UTC, USD 0.00 spent today). `scripts/freeze.py status`: exit 0, no `REVIEW_FREEZE` file. `scripts/scv_freeze.py check`: exit 0. The freeze of chain 820 (to the end of 20 December UTC) is honoured by pushing branches only.
- 11:03 Session numbers 23000 on: no test file, session report or branch carries one. Free.
- 11:05 Disk: 42 GB free. One Claude session on this machine.
- 11:08 `scripts/sync.py --check` on the model-extracted tables: `energy_deals` and `energy_deals_evidence` missing, `deal_counterparties` and `policy_actions` behind. Restored by `scripts/sync.py --no-git --tables ...` (11:18, 4 restored, 0 failed): `energy_deals` 590 rows, `energy_deals_evidence` 660, `deal_counterparties` 532, `policy_actions` 2,230.
- 11:20 Read the rules: chains 840, 820 and 800 in `queue/done/`. Chain 900's progress note read from `origin/wip/c900-notes` (its part A is `docs/accelerator/impact_pathway.md`; this chain's part A is a separate file, `docs/accelerator/evidence_2026-12-14.md`).

- Correction to the times above: the fetch ended at 11:04 UTC (`.git/FETCH_HEAD`), so the start's lines run about six minutes later than written; the order is right.
- 11:25 `origin/main` moved to `861a10f0f` at 11:18 UTC: chain 900's `task/c900-daily-mend` merged (the daily run's mend). This chain's branches are cut from `1337b9875` and take main again before part A is closed.

## Part A: `docs/accelerator/evidence_2026-12-14.md` (due 16:00 UTC, 08:00 PST)

- 11:10 Readers started in the background (subagents of this session, no model API, no spend): the six other projects' public pages (robots file and terms first, a hosts table), into `docs/state/c910/others_read.md`; the phase 3 facts with a count script, into `docs/state/c910/phase3_facts.md`.
- 11:20 `docs/architecture/three_phases_count.py` (chain 895) run again: against 11 December only the tests (1,823 files, 13,245 functions) and the connectors (483) moved. `coverage.csv` is unchanged since commit `864637d5c` of 11 December 17:17 UTC: no daily run has committed on 12, 13 or 14 December.
- 11:22 `docs/accelerator/evidence_2026-12-14_counts.py` written and run (labels C, R, L, K, V): being current counted to today and to the register's day (44 and 68 of 159 public daily-or-finer tables within a week), license verdicts by publisher (281: 130 may be public, 150 need written permission, 1 a paid license) and by table (542 public, 117 internal, 59 unsettled, as `docs/licenses.md` of 5 December gives it), the package (0.1.0, not on PyPI, 8 test files, 76 functions).
- 11:25 First draft pushed (`88abd536d`): phases 1 and 2, "what is true today" and "what must not be said". Sections 1.3, 2.3, 3 and 4 wait for the two readers.

- 11:30 The reader of the other projects' pages returned: `docs/state/c910/others_read.md` (83 logged requests, 19 robots files, 8 searches). **One fault of this chain, reported at the top of the review page:** it made eleven requests to `halcyon.io` and one to `app.halcyon.io` before it read Halcyon's terms of use, which forbid access by any tool but a browser; none after. Nothing of those copies is quoted. Three more terms lines wait for a ruling (Grid Status, Modo Energy, Ask the Grid).
- 11:36 The phase 3 facts returned: `docs/state/c910/phase3_facts.md`, counts in `docs/state/c910/phase3_counts.txt` (four worked records, not three; 37 answer modules; 12 stored cards; Thesis Builder: 45 of 46 verdicts "NOT YET").
- 11:40 `origin/main` (`861a10f0f`) merged into the branch: chain 900's replay of the data machine's records of 12 December changed 55 lines of `coverage.csv`. Both count scripts run again: rows 201,347,059; within a week 70 of 159 (44 on the register of 11 December); tests 1,825 files, 13,252 functions.
- 11:42 **Part A pushed whole** (`16996d493`): three phases, each with what is true today, what must not be said, what the six projects' pages said today and where each is ahead; section 4 lists the pages and the four terms questions. To do before 16:00 UTC: a cold read, and the counts once more if a daily run commits.

## Part B: `docs/reviews/extraction-read-2026-12-14.md`

- 11:12 Three readers started, one a table, each with the rubric of the audits of 6 November: the same 106 deals again (`docs/reviews/deals-audit-2026-11-06/sample_deals.csv`), 60 policy actions (a fixed sample across publishers), 60 datacenter facilities (the 6 November sample's rows still present, filled with rows first seen since). Each reads against the row's own stored text only: no web request, no model API. Their files go to `docs/reviews/extraction-read-2026-12-14/`.

- 11:27 The facilities read returned: all 60 rows of the 6 November sample are still present and unchanged since their extraction of 5 November, so no class fell by a mend; 30 rows the mended extractor wrote on 12 and 13 November were read beside them (status missed 10 of 60 against 0 of 30; status wrong 3 and 3).
- 11:38 The deals read returned: all 106 present; fault marks 86 on 6 November, 89 today (82 with the first reader's calls kept); a dry run of today's model-free rules removes 32 of the 89. `energy_deals` and `datacenter_projects` were last extracted on 13 November (the register).
- 11:44 The policy read returned: a model fills three columns only (`significance`, `sector`, `why`); the instrument, status, dates, figure and docket ids are written rules. 25 of 60 rows clean; all 53 checkable evidence spans stand word for word; 24 rows of the table were never derived.
- 11:45 **Part B pushed whole** (`f1d9b010f`): `docs/reviews/extraction-read-2026-12-14.md` with the three reads, their grades and tallies, and each mend's trial ("after" is a trial, no table was changed).
- 12:10 The three mends are on `wip/c910-extraction` (`2c53ebb29`, session 23006), each with a test: `fields.reread` for deals (no caller: landing changes no table), the policy rules patch (landing changes `policy_actions` at the connector's next run: the changed rows must be read first), the narrowed status word for facilities. 45 new tests pass; 93 other test files that name or import a changed module: 1,371 passed, 0 failed, 29 skipped. The readers' counts are confirmed from the branch. Not requested for landing: it waits on a ruling (review page, question 4).

## Part C: Research

- 11:28 Thirty decision questions written before any table was opened or the engine run, and pushed (`97b046881`): `docs/state/c910/thirty_c910.json`. Eight a developer, eight a lender, eight a large-load buyer, six a venture investor; four expected to be refused (advice, PJM twice, New York), seven marked unsure.
- 11:30 Worktree `C:\Users\lossa\Documents\erw-c910-research` on `wip/c910-research` from `origin/main`. The engine is run with `RESEARCH_GENERAL=off` throughout: the general path calls a model, and the spend is USD 0.
- 11:32 `runs/c910/module_tables.py`: the 37 answer modules read 50 tables; 18 are not on this machine (EIA-930's hourly tables, the nuclear outage tables, crude by state, the construction table, the reserve margins, the interconnection durations). `scripts/sync.py --check` started on the tables the thirty need.

- 11:32 Every stored answer read as a research editor: `docs/reviews/research-editor-read-2026-12-14.md` (`dc9ac2556`). Ten answers, two refusals: all ten reproduced by their Python file, none run in Stata; two with one or two numbers in the sentence; none with a comparison from the reader's world; two cards give a read day false on its face ("read 2026-09-26" of a table whose rows run to December); three rest on a table not read since October.
- 11:33 On `wip/c910-research`: the thirty (`8c8096ca3`) and the first mend, a card's read day is the newest read its table's header records (`db94d3b1b`, `tests/test_session23000_research_read_day.py`, 7 passed).
- 11:34 `runs/c910/thirty_pick.py` (no table read): 18 of the thirty are taken by a written answer and 12 by none (`docs/state/c910/thirty_pick.txt`). Several of the 18 are taken by an answer to a neighbouring question (v01, l02, i01, b06): the full run will show which.
- 11:42 `scripts/sync.py` restored 20 tables that were behind (the archive, then Redivis); a second pass is restoring the tables held in the archive only, and `carbon_intensity_hourly`, which had diverged.

- 11:50 Tables for the answers: `runs/c910/in`, a folder of hard links to `warehouse/output` and to `runs/archive_restore` (five tables rebuilt by `warehouse/archive/restore.py --from-bucket`: the ERCOT hub price history to the run of 12 December, the construction table, crude by state, the reserve margins, the interconnection durations). Nothing written under `warehouse/`.
- 11:58 to 12:25 Ten written answers on `wip/c910-research`, each with its test on a made-up table, three wordings that agree, refusals, and a hand check with the `csv` module: `flat_load_dollars_tons` (dollars, tons or both for a flat load, grid against grid), `battery_spread_hubs`, `premium_years_count`, `interconnection_time_grids` (session 23013, the main session); `battery_month_revenue`, `ercot_as_price_year`, `battery_fleet_years` (session 23011); `queue_outcomes`, `caiso_curtailment_hours`, `spot_price_years` (session 23012). `engine_places.NOT_HELD` names Northern Virginia as PJM and the two trackers as held. `runs/c910/pick_regress.py`: of 192 earlier test questions, 0 changed hands.
- 12:27 **The thirty asked, no model** (`thirty_c910_results.json`, `cbf964ee2`): 17 answered, each reproduced by its Python file; 13 refused. Of the 24 the warehouse can answer, 17 answered and 7 refused, every one of the 7 because it sets one place, hub, fuel or grid against another. All 6 it must refuse are refused by name. On main's engine the same thirty give 9 answers, 6 to the question asked and 3 to a neighbouring one (`docs/state/c910/thirty_before.json`). Read one by one in `docs/reviews/research-thirty-2026-12-14.md` (`f82df3aee`).
- 12:30 The method note's section for this chain is on the research branch (`be84607ee`).
- 12:30 Running: "side by side" in the engine (session 23014): a comparison question asked once a side of the same answer and set in one card, for the 7 refused; and a cold read of the evidence file by a reader who saw none of the work (session 23015).
- A decision made without a human, in the flat-load answer: a grid is kept at 95 percent of the period's hours, not 99 (the hourly CO2 rate is held for 98.9 percent of 2025 in ERCOT and 98.4 in CAISO; at 99 every grid's tons for 2025 would be refused). The card gives the hours counted and their share in its first sentence. Undone by changing `FLOOR` in `q_flat_load_dollars_tons.py`.

## Part D: license request drafts

- 11:26 A drafter started: PJM, ISO-NE and NYISO, each draft appended to the earlier one in `docs/reviews/` (nothing overwritten), the contact only as the publisher's own page names it, robots file first, at most six page requests a publisher, no request to MISO. Nothing is sent.

- 11:44 **Part D pushed** (`9676df3a6`, session 23005): a draft of 14 December appended to each of `docs/reviews/pjm-permission-email.md`, `isone-permission-email.md` and `nyiso-permission-email.md`, the earlier drafts untouched; the contact as each publisher's own page names it today (PJM: no contact for permission named, the General Counsel by post; ISO-NE: `info@iso-ne.com`; NYISO: none named, Stakeholder Services); a pointer line added to the two later letters in `docs/reviews/licenses/`. Nothing sent. Found: the daily run still requests PJM's RPM workbook once a day; no file records any letter as sent.

## Open at the last line written

- Nothing landed. Rows for chain 900 are being written into `docs/state/landing_request_window1.md` on `wip/c910-notes`.
