# Chain 970 progress (lab-desktop window 1, data machine and landing desk, sessions 30000 to 30999)

One line a step, newest last. Times UTC. Model spend: USD 0 (no model API called). The review for Samuel:
`docs/reviews/review-2026-12-21-window1.md`.

## If this window stops here (kept current)

0. Live, each with 0 differences in 29 pages: landings 1 to 82 (the last on 25 December).
0a. **The driver** (`runs/c970/drive3.sh <in flight> <gate running> <last>` since 24 December, 19:20: a full drive holds back a gate, not a landing; log `runs/c970/drive.log`) does steps 1 by itself since 20:19 UTC on
   22 December and stops, with the reason, at the first thing not clean. It pushes nothing from 13:10 to 16:15 UTC. Start it again after a stop.
0b. **Samuel's word of 00:27 UTC, 26 December, governs:** finish the mended feeds and land them, then look for no more; then the rows C1003-131 to 133,
   C1003-65 and C1003-71 to 73 of `wip/c1003-numbers`, one landing at a time; `wip/c970-demos` is not landed; then stop and wait. Landing 83 is the feeds (session 30103,
   pushed 00:42 UTC). Then the staged tables are taken under the data lock (`runs/c970/take.sh` on the data machine, then the derived ones) and landing 84 carries that
   job's papers. 85 is C1003-131 to 133, 86 is C1003-65, 87 is C1003-71 to 73. Written and tested on `wip/c970-freshness` but **not on his list, so not landed:** C1003-12 (`scripts/sync.py`).
0c. **Landing 82's data step still waits**, and is not on that list either: under the data lock on the data machine: `curtailment.py --retotal`, `iso_curtailment_monthly.py`, coverage, `archive.py write --tables` for the two, `archive.py settle --tables spp_curtailment_daily --tables iso_curtailment_monthly --tables battery_stack_monthly` (read what it shows, then `--apply`), the load, `curtailment_shares.py`. December 2019 must read 3.3019, SPP's November 2026 wind 944,514.323 MWh. Then nothing waits except `wip/c970-opening` (only on Samuel's word, 4 January) and `wip/c970-demos` (question 5). The last: (81: 30100, California's December 2019 share stays on the fuller month; these notes; 80: C997-5, 30099, the curtailment files and records, these notes; 79: 30098, SPP's old total leaves the stored answers) (76: 30094, the siting files published each night, and 30097, the tests run by name; 77: 30095, the four queues weekly)**,** the launch audit's mends and small older rows, each stacked on the one before. `wip/c970-land75` holds the
   commits of all. A gate reads one tree, and GitHub's daily push changes main's, so a gate made before the push of a day is made again after
   it (18 to 27 were clean at midday on 22 December, on the tree before that day's push). One is gated while the one before it lands. Each is
   gated from its own branch (`task/c970-land-28` to `-75` on the data machine; the session numbers are below).
1. The steps are scripts (`runs/c970/` on the data machine): `cycle.sh <gated N>` lands N; `both.sh <N> - 560` waits, takes the after snapshot and
   compares; `next_gate.sh <gated N> <next X>` merges N into X, pushes X and starts its gate. Each stops at the first thing not clean.
2. After it, on the main that holds the daily run's push: the lines of `energy_projects` in `coverage.csv`, `docs/coverage.md`,
   `sources.csv` and `redivis_uploads.csv` (kept in `runs/c970/ep_meta/` on the data machine; the builders write them again).
3. **The health gate is open** since GitHub's run of 22 December (0 failed tables; `python warehouse/metadata/build_status.py --gate`
   exit 0 at 18:09 UTC). Look again after each day's push, about 18:10 UTC.
4. `warehouse/thesis/warehouse_catalog.csv.gz` (`runs/c905/dump_catalog.py`).
5. **Register the nightly task again after a run has ended** (session 30071, normal priority): from the data machine,
   `powershell -ExecutionPolicy Bypass -File <this branch's checkout>/scripts/register_data_machine_daily.ps1 -Root <the main checkout>`.
6. The oil reserve (Part 1, item 1): no fetch by hand is needed (below); read the table again before the post of 30 December.

## 21 December

- 21:36 Start. Every branch fetched. Freeze status 0, the data lock free, drive C 22 GB free. No commit, document or test
  names a session from 30000 to 30999.
- 21:40 **Part A done.** `wip/c900-notes` (at `3103345164`) and `wip/c940-large-load` (at `dce182420e`) deleted from GitHub.
  First read: no other branch on GitHub reaches the commits that hold SPP's file, the pictures or Part E's files; main
  holds a later version of every other file of the first; the second adds to main one progress note and three test
  outputs. Both stay on the data machine as local branches at the same commits.
- 21:41 The same held-file check over `wip/c925-extract` and `wip/c925-large-load`, every version of every file in their
  own commits (337 versions, 174 paths): **0 finds** (58 data files against 146 held tables). It compares figures and row
  ids, not sentences, so a second read looked for the quotes of `large_load_statements`: 33 files hold some (18 under
  `runs/c925/extract/`, 13 under `runs/c925/dev/` and `interim/`, the draft method note, one test). Each is a sentence
  of a public SEC filing. The six opened are on main too, since 18 December. Listed in the review page; neither branch deleted.
- 21:47 Drive C at 13.2 GB (three windows cut worktrees at once, and the search indexer read them). Chain 900's five
  finished landing worktrees (erw-land4 to erw-land8: clean, pushed) thinned to one tracked file, as on 16 December:
  27 GB free. Nothing git does not hold was removed; `git -C ../<name> sparse-checkout disable` brings one back.
- 21:50 **Part B, the four tables.** EIA: since 19 December www.eia.gov answers 403 on every address to the name the
  connector sent ("Mozilla/5.0 (ERW research warehouse)"), from here and from GitHub; its robots file allows the page, and
  it answers a client that says what it is. The name is taken out. PortWatch: ArcGIS's quota (6,000 units a
  minute) is shared by every reader. My first mend, longer waits, failed its live try: six tries over ten minutes, all
  refused, at 6,469 to 8,227 units, while one of our requests costs 3. So waiting does not mend it.
- 22:02 **PortWatch mended by its other door:** the CSV file it keeps ready for download (hub.arcgis.com; robots file
  read, a minute between the two requests). Against the held table: 121,968 of 121,968 rows, 145 values one unit apart in
  rounding. The query service is asked only when no file is ready. A newest day over 10 days old now reads as the
  publisher's lag, a skip, by the rule of session 271 (the IMF may rest over the holidays).
- 22:02 The gate's suite can run several batches at once (`--suite-jobs`): it was 33 of a gate's 46 minutes.
- 21:52 **The nightly page files.** The commits of 18, 19 and 20 December never reached main: both daily runs build the
  board and the data center years, and the resolver knew only the metadata. It now takes each of those builds whole from
  the side that built it later, and is asked again at each stop. The limit of the task is 20 hours in the script
  (ruling 24). Today's run was not taken: GitHub's daily held the data lock past the 60 minutes it waits.
- 21:53 **Why the run takes 15 hours:** on Sunday 20 December the forecast took about 12 of 16: `ahead --more` 4.4 h
  (Sundays), `ahead` 2.9 h, the long backtest 2.5 h (Sundays), `run.py` 2.1 h. Each reads its places one after another in one
  process, on a machine of 20 processors. Next landing.
- 22:20 **Part C built** (`wip/c970-land2`, on landing 1): `wip/c950-thesis` merged; a run now reads its niche's company
  list and is held against both lists in its log (`warehouse/thesis/run_lists.py`; 957 thesis tests passed).
- 22:24 **Why the nightly run takes 15 hours: 20 threads fighting over tiny sums.** Each least squares fit of the forecast
  took 1.08 ms on 20 threads and 0.29 ms on one, with the same coefficients to the last bit. The run now uses one.
  About 12 of Sunday's 15 hours were these steps. The next nightly run shows the true gain.
- 22:29 **Part D built** on the same branch: AF10, AF11, AF13, AF14 and AF15, as Part 2 decided; Alberta's megawatts are
  the sum of a request's phases (the table is rebuilt after the landing, under the data lock).
- 22:35 The trial rebuild of `large_load_waits` with phases summed, from the saved copies: 2 size classes move, 16
  megawatt figures change, nothing else. The table itself is rebuilt after landing 2, under the data lock.
- 22:36 **Row C980-3 mended** (landing 2): the held check now reads `analysis_internal/` and `runs/`. It found rows of the
  large-load table in 592 files already on main, all from SEC filings (the review's question 1).
- 22:36 Landing 3 waits on `wip/c970-land3`: the home page says the Digest is paused.
- 23:00 **Landing 1 pushed** as `task/c970-land-1` (`bc90fdac0`): gate 0, value comparison 0, hand checks 0; 15,041 of
  15,041 values match. The suite ran in 23 minutes, four batches at a time (81 minutes of tests).
- 22:50 Row C980-2 is built, on `wip/c970-land4` (session 30010). Rows BW13 and BW17 are being mended on landing 5.
- 23:04 Gate 2 started on `7397bb50b` (landing 2).
- 23:20 Waiting their gates, each on its own branch and holding the ones before it: `wip/c970-land3` (Digest block), `4` (row C980-2),
  `5` (BW11), `6` (BW13), `7` (BW17), `8` (BW18), `9` (BW12), `11` (BW26). `10` is row C975-2, whose tables are still to be
  written under the data lock: trials gave 3,703 pellet rows (2,090 held ones unchanged) and 1,917 queue rows, validator 0.
- Row C975-1 is not asked to land yet; C975-3 is held by its own window.
- 23:34 **Landing 1 is live**: merged `a4483b4f7`, deployed 23:33:36, 29 pages read before and after, **0 differences**.
- 23:36 **Regional demand** (session 30018, landing 12; reported with row C980-1): `eia930_region_hourly` held none for the
  Carolinas, the Northwest, the Southeast and the Southwest, because it waited for authorities that only generate. 263 of
  265 whole region-months now agree with EIA's daily demand within 0.5 percent. No page read those rows.
- 23:29 A slip of mine, put right: a read-only look at `region_files.py` started its builder, which rewrote 40 page files
  in the main checkout for two minutes. Stopped; the 40 files, all written by it, restored from the last commit.
- 23:47 **Gate 2 passed** (15,048 tests, 15,041 of 15,041 values, hand checks 0); landing 2 pushed 23:48.
- 23:50 The main checkout caught up: the new resolver replayed the three stuck nights by itself.
- 23:56 Every internal page read at 390 px (194) and for fault words. No page shows a broken value. Past the edge: the
  grid pages and `/mix` (one line, 7 to 23 px), one label on `/congestion`, one on `/shoulder`: mended, landing 13.
  Gate 3 started on `57c1106de`.

## 22 December

- 00:20 **Landing 2 is live**: merged `1172a8486`, 29 pages read before and after, **0 differences**.
- 00:12 Four python processes of chain 975 had stood at full speed for two hours, empty scripts of helpers that had ended.
  Told to that window, which stopped them itself.
- 00:24 Gate 3, first try, failed falsely: its copy came from a sparse checkout, so folders were missing. Stopped; the gate
  script now refuses one. One failure was real (a test holds the home page's source line word for word): mended.
- 00:36 The large-load waits and their summary rebuilt under the data lock: 2,819 and 150 rows as before; only megawatts
  and size classes differ, as in the trial.
- 00:43 Every test that names a file the ten waiting landings change: 4,097 passed, 0 failed.
- 00:54 Gate 3, second try: 3 failures, all from the nights' data. EIA held nothing for South Carolina's public service
  authority from 4 to 16 December, nor for Public Service Company of Colorado from 9 to 12 December. The pages say so; the
  tests knew only a filing that had stopped. Mended (session 30021), with one fault of the builder: a day ahead with one
  hour missing is now held back with its reason. Third try started 01:01 on `c4709bfe1`.
- 00:55 **Row C975-2** (landing 10) and **rows C975-4 and C975-5** (landing 14): six tables written under the data lock,
  validator 0, in the unreleased Redivis draft with equal counts.
- 01:14 **The cause of California's CO2 rate (Part 1 item 5, find C910-F9) is found**, from files already here, nothing fetched
  and nothing rebuilt: from 12 December 2023 to 16 December 2025 EIA counted geothermal, biomass and battery charging as gas.
  Written in `docs/methods/eia930_caiso_break.md`; the counts in `docs/state/c970/find_f9_cause.txt`, the scripts
  `runs/c970/f9_*.py`. Question 3 of the review page asks for the rebuild.
- 01:14 Row BW21 (a Research card's large number): mostly mended by chain 860; the rest needs a model call, so it waits for
  January. BW15 is a question of the menu. No other row of the value read is open.
- 01:18 **Stopped blocks looked for on all 194 pages of the live site** (`runs/c970/stale_scan.mjs`: every date said beside
  "newest", "latest", "as of" and the like). Four have stopped: the Digest (12 November), `/forecast` (4 December),
  `/congestion` for CAISO (29 November), `/conditions` for ERCOT (30 November). Landing 3 carries the mend of all four: the
  Digest block says it is paused, and the three others get the nights' files, which reach 20 and 21 December. The other old
  dates are of documents or past events. To do after landing 3: run the scan again.
- 01:38 Gate 3 passed (gate 0, values 0, hand checks 0). 02:17 **Landing 3 merged** (`59d2dd4599`, run 50946551966), Vercel
  `success` 02:20:47, after snapshot 02:20:55: **0 differences in 29 pages**. The scan for stopped blocks run again: the
  Digest says it is paused, `/forecast`, `/congestion` and `/conditions` are current.
- 01:58 Gate 4's first try stopped on one test: only named modules may read `large_load_rules.json`, and the utilities'
  filings block (a server component) was not named. Named, with a check that it stays on the server; merged forward to
  every later branch. The 107 test files that walk the tree were run on the last branch: no other failure.
- 02:22 **The nightly task registered again** (ruling 24): stopped after 20 hours, waits 4 hours for the data lock, not 1.
  Its start stays 09:00 local, 17:00 UTC: the script's own default is 10:00, so it was run with `-At 09:00`. The task as it
  was is kept on this machine (`runs/c970/task_before.xml`).
- 03:25 **Landing 4 merged** (`1e3675cc0a`), Vercel `success` 03:28:51, after snapshot 03:29:20: **0 differences in 29 pages**.
  03:28 gate 5 passed (0, 0, 0); 03:30 landing 5 pushed, gate 6 started.
- 03:50 **Row C975-7** (landing 15, session 30023): eight new tables and two read further, written under the data lock from
  window 2's own saved files, so no publisher was asked twice; two requests to EIA for the capacity factors of fossil plants,
  which had not been read. Every figure equals window 2's trial. Validator 0 on all ten; draft counts on Redivis equal the
  tables, nothing released. The request header that named the project's address is not sent. `caiso_midday_exports` is row
  C975-3, held by its window, and stays out; the test class that reads the unlanded tool stays with C975-6.
- 03:50 548 test files that name a changed file were run: two failures. One was real (the curtailment causes' license line did
  not say "public"), mended and rebuilt with the same rows. The other reads a copy an old build left in this folder.
- 04:06 Landing 5 live, 04:36 landing 6, 05:21 landing 7: 0 differences each. GitHub's tests take 19 to 31 minutes, its runner's
  own pace, so gates now run ahead of the landings; the order and one snapshot pair a landing are kept.
- 05:24 **Every link and download of the 194 pages followed** (`runs/c970/link_scan.mjs`: 1,310 links; 286 addresses asked, up to
  six variants of a page): none answers an error. Four places on `/research` are missing from the plain page only: they are
  internal cards, which the browser adds for a signed-in reader.
- 06:05 Landing 8 live, 06:41 landing 9, 07:12 landing 11: 0 differences each.
- 06:10 **Gate 11's first try was not clean and was run again whole.** One number of 15,084 had no answer from the check: PJM's
  demand at 04:00 UTC on `/grid/pjm` (97,757 MW). The hourly network file had been rewritten at 06:06:38, while the values
  were being read (06:03 to 06:10); read by hand after, it held the same 97,757 the page showed. The likely cause is an older
  copy of the file answering that one read; not proven. The second run was clean (0, 0, 0). First try kept in
  `runs/c970/gate11_try1` on this machine.
- 07:28 **Row C975-9** (landing 16, session 30024): `geothermal_additions_annual`, 50 rows from two tables the warehouse holds,
  no request to a publisher; validator 0, every value equals window 2's trial, draft count on Redivis equal, nothing released.
  One mend: the header named its two inputs with a comma, which coverage does not read; now a semicolon. 534 test files that
  name a changed file: the one failure is the old local copy named above.
- Rows C975-6 and C975-8 (the tool itself) say they are not asked to land yet; C975-3 is held by its window.
- 07:47 **Every page at 390 px on gate 13's own build: 194 of 194 scroll 390 of 390, nothing wide.** The check still names 18 pages
  whose tables have no scroll bar of their own; each of those tables fits its frame, so there is nothing to mend.
- 07:56 Landing 12 live, 0 differences.
- 07:57 **Gate 10's first try failed one test: a public table needs a codebook file** (`warehouse/metadata/variables/`), and the 13
  new tables of landings 10, 14, 15 and 16 had none. Written for all 13, and rebuilt for the two that grew
  (`eia_wood_pellets_monthly`, `eia_capacity_factors_monthly`), by the codebook's own builder; what a row is and what each
  variable means come from the method notes (`runs/c970/codebook_hand.py`). My filter of touched tests had left out the tests that
  read only `coverage.csv`: those 123 files were run on the last branch, 1,633 tests, no failure.
- 08:30 Gate 10 clean on its second try; 08:48 landing 13 live, 0 differences; 08:59 gate 14 clean.
- 09:09 **All 194 pages opened in a real browser** (`runs/c970/browser_scan.mjs`, at 1,280 and at 390 px): no script error, no console
  error, no empty chart, no picture missing, no block left waiting. **Two failed requests, one fault, session 30025, landing 17:** on
  `/cost-of-power/seller` the box for a reader's own plant said "The prices of 2026 could not be read". The files under `/seller/`
  were closed to a request without the site's sign-in on 4 December (session 12210), and the page asked without it. It now asks as
  every other file on the page is asked for. In the browser: 404 before, 200 with the sign-in. What a reader pastes is still in no
  request. A test now refuses any page that asks our own server without the sign-in.
- Seen, not mended, a design question: on `/policy?view=monitor` the chart by sector leaves out the name of its last bar, since the
  shared chart leaves out a name that has no room; its Table button gives them all.
- 09:32 Landing 10 live, 10:15 landing 14: 0 differences each. 09:55 gate 16 clean, 10:22 gate 17 clean.
- 09:36 **Every tool opened with choices that do not exist** (23 addresses, 285 variants: an unknown word, nothing, a wrong
  number or date): no crash, no error on a page but the one landing 17 mends.
- 09:38 Every page timed twice on the live site: half answer within 0.4 seconds, nine in ten within 1.2, the slowest 2.0
  (`/forecast`).
- 10:28 The site as a visitor sees it, 15 addresses at 1,280 and 390 px: clean. `robots.txt` and the site map answer 404: a
  question for Samuel on the review page.
- `eia930_region_hourly` needs no rebuild by hand: the nightly run builds it whole from the saved files.
- 10:49 landing 15 live, 11:31 landing 16, 12:17 landing 17 (the box for a reader's own plant): 0 differences each.
- 12:28 This machine's copies brought up to GitHub's: `scripts/sync.py --no-git` restored 55 tables, 0 failed.
- 12:43 **The IEA prune is done, and the hold on the nightly live-set load since 7 December with it.** `load.py --prune` refuses
  here, rightly: 35 tables of this machine differ from `coverage.csv` (some older, some newer than GitHub's), and a load would have put
  older rows over newer ones. So the loader has a narrow option, `--prune-source NAME`: one source, by name, and only when
  `sources.csv` no longer has it. The one row was read, saved (`runs/c970/iea_row_deleted.json` on this machine) and deleted; Supabase
  and `sources.csv` now hold the same 792 sources, and the loader ended 0.
- 12:42 **SPP's queue was missing on `/grid/spp`, and the project map drew the queues of 5 November (session 30026, landing 18).**
  Found from the loader's list. `energy_projects` was built on 14 December without SPP and ISO-NE, whose pulls had failed that day, and
  then not again: GitHub's run almost never holds the queues and EIA's list on one day. The page then said the queue was "not in
  the warehouse yet". And `scripts/sync.py` judged this machine's copy by a plant's own date (to 2039), so the November copy was
  never replaced. Mended: the run restores what it lacks and sets it aside after reading; a table of things is judged by when it was
  retrieved; the page's sentence says what is so and links the queue itself. The table was rebuilt from Monday's queues (39,967 rows,
  34,799 of them live), loaded and sent to the Redivis draft; the live pages show 0 differences. The map takes them in tonight's run.
  Its lines in `coverage.csv`, `sources.csv` and the upload record go with the landing after the daily run's own push.
- Rows C975-10 and C975-11 go with C975-6, which is not asked to land yet. `wip/c985-launch` holds three home pages for Samuel's pick
  and asks for no landing.
- 12:50 **Every blank of the 194 pages read beside its own stated reason** (`runs/c970/held_scan.mjs`, `blank_scan.mjs`): three said the
  warehouse lacks what it holds (session 30027, landing 19). The price block of `/grid/isone`, `/grid/nyiso` and `/grid/miso` said "not in
  the warehouse yet"; it now says "license needed", and MISO's "paused while terms are reviewed". `/policy?view=week` said "not held yet" over
  two tables held for a license. `/grid/caiso` said it over EIA's generation series, which is held and not drawn on purpose. The other
  blanks state a real absence.
- 13:12 **The drive ran short (1.7 GB for a moment, while a site build ran and the page file grew).** Fourteen finished work folders were
  thinned under ruling 23: each was clean and its last commit is on GitHub, none was in use. Their tracked files are hidden, logs and
  untracked files stay, and `git sparse-checkout disable` in the folder brings everything back. 29 GB free after. Left alone: three with
  a changed file, `erw-c940` (its commits are only on this machine since its branch was deleted from GitHub), and every open window's.
- 13:54 Landing 20: rows C980-4 (the Christmas stills), C980-5 (the benchmark), C980-6 (the read-only connector; its code read line by
  line: it reads, holds what the site holds, and carries no key) and C980-7 (the January posts), merged as window C980 asked.
- 14:22 Gate 20 clean. Gate 21 started 14:23.
- **Written and tested, each on the one before, waiting for its gate: landings 21 to 30**, from the launch audit
  (`docs/state/landing_request_window1.md`, rows C990). One landing a page or a kind of fault, not one a row:
  - 21 (session 30029, rows 1 and 45): stacked charts whose layers were added wrongly.
  - 22 (30030, rows 32, 33, 40): event pages: impossible demand hours left out, held hubs left out, EIA's figures of held grids shown.
  - 23 (30031, rows 25, 44): one main hub a grid on `/cost-of-power?view=grids`.
  - 24 (30032, row 5): "in review" is said from the release list, so it stops by itself when a page opens.
  - 25 (30033, rows 13, 17, 18, 19, 23): small words on five pages.
  - 26 (30034, rows 24, 36): `/supply` had stood still since November and `/data/faults` since its first build; both rebuilt and on a clock.
    The cause: `health.py run` answers 0 for a failed step unless told `--strict`, so the step's fallback never ran.
  - 27 (30035, rows 28, 34, 35, 42, 46): `/grid/caiso/alerts` opens on its finding, not on "a cut of -503.18 MW"; four pages' words.
  - 28 (30036, rows 3, 14): on a phone a chart of years opens on its newest, with its scale; dates under a chart keep a gap; two charts of
    `/storage` were drawn at 6 px text on a phone. Seen in pictures at 390 px by laying the new rules over the live pages.
  - 29 (30037, rows 8, 9, 12): license lines folded on `/board` and `/prices`; hubs named on the home page; the newest day-ahead
    hour in place of "no data" from midnight to the daily run.
  - 30 (30038, rows 11, 20, 22): `/policy` opens on the monitor while the scored list is held; `/states` gave a visitor the search log in 27
    states, not only Texas; the figure second on `/ai-energy`.
  - 31 (30039, rows 27, 29, 31): the battery game's buttons stood below a phone's screen (666 to 748 px of 664); they stay at its foot now.
    A held grid's address says why it shows nothing, where it was a bare 404. The 588 sources of `/terms` in one fold.
  - 32 (30040, rows 37, 41): a company's line is a sentence with its megawatts; its names stand once; the open tools in groups.
  - 33 (30041, rows 47, 48): `/conditions` opens on California (ERCOT has two strips blank); the queue explorer on 2021 for CAISO,
    whose list holds 361 positions of that year, 2 of 2022 and 4 of 2023, and it says so.
  - 34 (30042, row 43): **the project map's file held 278 rows of the datacenter tracker, which is held whole for a license.** They are out,
    and the builder now asks the license record, so they come back by themselves the day it is cleared.
  - 35 (30043, row 6): charts that answered only through the browser's own title answer a finger too, by one shared card. Tried on
    the live pages at 390 px: every one of 166 marks on five pages answered. `/board` has none left.
  - 36 (30044, row 16): the customer battery page opens on Seattle City Light's published rates, said to be an example, one button to clear.
    Seattle's and not Austin's: Austin's tariff carries "no unauthorized use", Seattle's page has no such words.
  - 37 (30045, row 38): which session or ruling made a choice is drawn in the internal view alone.
  - 38 (30046, row C990-10): the seller page's price years menu opens on the page's own twelve months; every window names its months.
  - 39 (30047, rows C990-49, 51, 52, 53): the battery's sentence says what each figure assumes; the queues page leads with the newest wait
    with 30 dated requests; regions with under nine tenths of an event's hours are not ranked.
  - 40 (30048, row C990-7): the board's Texas rows, still since 24 November: the resolver joins the two builds row by row. Tried at full
    size on the real files: 95 rows and 111 files kept, ERCOT to 19 to 21 December. Works from the first night after it lands.
  - 41 (30049, rows C990-21, 50): `/datacenters` opens by grid; what is held for a license is said once a page.
  - 42 (30050, row C990-54): the gas card's headline is worked out from its bars. Question 6 of the review page.
  - 43 (30051, the rest of row C990-38): no session, chain or ruling in a choice's words, default or source for a visitor
    (`site/lib/publicwords.ts`), nor in the policy notes, the stored answers and 24 sentences typed in pages.
  - 44 (30052): `/queues/places` names the 49 queue owners in words, from Berkeley Lab's own sheet of balancing areas.
  - 45 (30053) and 46 (30054): small wording faults the launch audit's readers named: "CEA (CEA)", "-0.0%", TBtu, script names in sources.
  - 47 (30055, rows CA1, C910-F4, F5, F7): what the license record counts (requests, not publishers); the tool list as the tools stand.
  - 48 (30056, row C910-F3): a facility outside the US keeps the country its story states (16 rows). The US count stays 278. The table
    takes it up at the first daily run after the landing. Row C910-F2 needs nothing: 0 of 2,271 policy rows are bare today.
  - 49 (30057): megawatts and megawatt-hours whole from 100 up (EIA gives one decimal; "56,772.20 MW" said more); hourly charts
    labelled on whole hours, not 03:50 and 07:40.
  - 50 (30058, the rest of row C990-38): the resources map links to its method note, where it printed it whole, session log and all.
  - 51 (30059): `/congestion` says what each constraint is ("Line from DOUBLTTP to FRIARS, 138 kV"), from the operator's own words.
  - 52 (30060): the seven big grids named in the network picture; a chosen grid's own figure first on its exchange view. The names were
    tried in a small page with the site's own library, at 748 and 358 px: all seven can be read at both.
  - 53 (30061): a scale under the demand heat map; no column of zeros on `/companies`; "603 tables, 177,250,145 rows".
  - 54 (30062): the names at the ends of two lines that end together stand apart (`/map?tab=queues`).
  - 55 (30063): no page names the master plan's numbering, a server's setting or a to-do; the deals tracker draws no form while held.
  - 56 (30065): the car game answers first, in a sentence ("Yes, on the cars' prices and their fuel alone. ... $3,887 better off").
  - 57 (30066, row C990-55): a policy summary says which document it is of, and a day behind today is marked "(passed)".
  - 58 (30067, row C990-57): `/congestion` opens with its answer; words lead each row; the ranked figure is the second column.
  - 59 (30068, row C990-56): the network picture opens with a sentence of the hour it draws and a one-line key.
- **Written and not to be landed before question 4 is answered: `wip/c970-search-tag`** (session 30064, row C990-4): a page's "stay away" tag
  for search engines follows its release line; the four open demos keep theirs. No `robots.txt` or site map in it yet.
- Row FW18 (one verb for the two CO2 rows) is closed by its own default: asked on 10 December, "the words stay as they are".
- Row 39 (the demos) is built on `wip/c970-demos` and **not** landed: those four pages are open, and a landing may move nothing on an open
  page. Question 5 of the review page.
- Eleven older tests fail where `site/node_modules` exists and skip in the gate, where it does not yet (sessions 148, 7534, 8901, 7601,
  14101, 17030, `test_audit_prices_5`, two of 8410, two of 8430). Each fails on `main` too: pinned figures of older page files. To mend in a landing of their own.
- 18:09 **Part B done: the health gate is open.** GitHub's run of 22 December pushed at 18:08, "failed: none";
  `build_status.py --gate` exits 0. The four tables are green, five days before 27 December.
- 18:16 Main's push merged into 18 and carried up to 59. One file differed each time a landing had written it: the
  catalogue in `package/llms.txt`, a generated list, built again from the merged lists (landings 26 and 27). The chain's own
  tests on the merged top: 205 pass, 2 skip.
- 18:22 The live pages read again for blocks that have stopped: none new. Two were looked into. CAISO's notices end on 8 October because
  CAISO's own report was last revised on 9 October (read on 20 December). The peak premium's "computed on 12 December" was the
  repository's list, eight days behind until 21 December; the table itself was built on 20 December.
- 18:40 Landing 18's gate on the new main: clean. Pushed 18:42.
- 18:48 GitHub's second push of the day: yesterday's health summary, two files, half an hour after the day's data. It moves main's tree
  too, so gate 19 (clean on the tree before it) was made again, and GitHub ran its suite twice for landing 18. From tomorrow the first
  gate after the daily run starts after this second push, about 18:50 UTC.
- 19:12 The nightly run's sync: 40 tables restored, 0 failed. Its first try met another fetch of the same moment; its own second try passed.
- 19:15 **The oil reserve needs no fetch by hand.** `eia_petroleum_stocks_weekly` (weekly since 1982) is asked every day by GitHub's run:
  retrieved today, newest week 11 December, 263.108 million barrels in the reserve. The ruling's "ends 4 December" was its state on
  17 December. The week of 18 December comes with the run after EIA publishes it.
- 19:30 30069, landing 60: the Learn pages told file paths of this repository; now words, and a link to the method.
- 20:19 The driver started: it lands and gates by itself, one gate ahead of each landing. Landings 19 to 22 live at 20:25, 21:10, 21:45 and
  22:20, 0 differences each.
- 22:25 **Rows C980-8 and C980-9** (documents only: thirty findings for the Research page, and the benchmark after a hostile reader) merged
  into landing 61 with these notes. Rows C975-10 to C975-14 say they go with C975-6, which is not asked to land yet.
- 22:31 The driver stopped: drive C fell under 14 GB for some minutes while the nightly run, a gate and a list of 207 test files ran together.
  23 GB again at 22:33. It now waits out a short dip and stops only after 40 minutes of one. Started again 22:37.
- 22:40 30070, landing 61: session 30047 stopped telling a total for a region that holds under nine tenths of an event's hours, and the public
  replication of those pages still told it. The method note now states the rule and the replication follows it: every figure agrees
  again. The gate cannot see this one: its tests run before the site's packages are installed.
- 22:47 30071, landing 61: **a second reason the nightly run is slow.** Task Scheduler's default priority gives the run and all it starts low
  disk and memory priority. Beside this chain's gate and three other windows, the archive step of one table read 712 MB in 55 minutes; set to
  normal while it ran (`runs/c970/prio.ps1`, nothing stopped), it read 753 MB in the next 15 seconds. The script that registers the task now
  asks for normal priority. Still to do: register it once tonight's run has ended.
- 23:00 Redivis: `eia_nuclear_outages_generator_daily` was archived and not uploaded, its free 10 GB being full. As on earlier nights; Samuel's to settle.

## 23 December

- 02:12 Landings 23 to 26 live (23:07, 00:20, 01:24, 02:08), 0 differences each. `/supply` moves again after 26: weeks to 11 December.
- 02:17 **Row C975-16** (session 30072, landing 62): EIA prints the closing of seven coal units (4,102.8 MW) as a year with no month, and the year
  was lost. The connector keeps it in a new column, and the states page, the authorities' facts and Research now count it. The row's
  own branch still sent the browser's name EIA has refused since 19 December (mended in 30001), so only its additions were taken. The column
  arrives with EIA's next issue; the codebook's line for it is to be written then.
- 02:28 30073, landing 63: `/supply` promised the CFTC's report for Christmas Day. A standing day on a holiday now says "a holiday, may move".
  The same holds for 1 January. No new day is worked out: the CFTC names it.
- Row C975-15 takes in C975-14 and goes with C975-6, which is not asked to land yet.
- 02:42 **Samuel's rulings of 22 December arrived** (`docs/reviews/rulings-2026-12-22.md`). To land after 63, one each: 64 the record; 65 the reuse
  line under a finding; 66 `robots.txt`, the site map and the search tag; 67 downloads for visitors; 68 shut pages out of the menu and Home; 69
  California's CO2 rate. The opening of Batteries and Generators, with row C990-2, is built and gated before 4 January and lands on the day.
- 03:13 **Landings 64 to 69 are built and tested, not landed.** 69 is California's CO2 rate (session 30078): the hours from 12 December 2023 to
  15 December 2025 are computed from CAISO's own gas; outside them every row for California is the same as before (compared row by row). The tables
  change with GitHub's first daily run after the landing, so for part of a day the pages' sentence is ahead of the figures; every page that shows it is
  in review. After that run: read `/grid` (emissions), the mix records and the compare page, and the count of rows marked
  `erw:carbon_intensity_caiso`.
- 03:24 30079, landing 70: the tests read one list of open pages (`tests/open_pages.py`). Tried with the 48 pages the launch audit calls ready set open:
  the tests that pinned a page as shut now follow the list, and one real rule stands: Home and Research may not open while two findings cards rest on the
  Texas commission's transmission table (`tests/test_session4109_public_site.py`).
- 03:26 30080, landing 71: those two cards, their pictures and their two CSV files are shut to a visitor, so the rule no longer holds Home and Research.
  The files answered anyone by address until this lands. Question 8 asks whether the charge may be shown.
- 03:39 Landing 72: row C985-1, one finished report as a page for the internal view (`wip/c985-report` merged; two lines changed for the type check).
- The opening of Batteries and Generators (session 30081, row C990-2) is on `wip/c970-opening`, built on landing 71. **HELD: it lands only on Samuel's
  word on the day.** The day before: merge main into it, gate it. Question 9 asks which other pages open with them.
- 03:43 30082 and 30083, landing 73: `/data/licenses` has its own line, and a held grid's figure frozen in a dated problem set is drawn "license needed".
  Both were found by listing every address that opens when the 38 pages of question 9 do.
- 03:44 Row C980-10, the Christmas film for 24 December: its page and files ride with landing 31, since Samuel chooses A or B before that day; its row is in
  landing 74.
- 03:58 30084, landing 75, from the rehearsal of opening day (landing 72, the held opening and question 9's 38 pages, built and served here, 704 addresses): links
  to pages in review pass the gate on twelve pages; a question with a held figure offers no file. The other files of the problem sets open on the held branch.
- 04:03 30085, also landing 75: a law's hover on `/policy` no longer carries a session number. The 38 pages read at 390 px as a visitor: none runs past the
  screen, no script error, the menu opens inside it.
- 04:15 GitHub cancelled landing 29's checks at the job's 45 minutes (tests passed, 36 min; the site build half done); run again unchanged from 04:13. 30087, in
  landing 32: the workflow runs the suite with `--batch 40 --jobs 4` and allows 75 minutes. The driver runs again from 29, to 75.
- 05:21 Landing 29 is live, 0 differences. Gate 32 failed at 05:09 on three hours the hourly network file had just dropped, no fault of the branch (decision
  65); 30088 mends the check, in landing 32, gated again from 05:21. The driver runs again from 30, to 75. No new row on the other windows' branches.
- 06:00 Landings 30 and 31 are live, 0 differences each; 31 brings the Christmas film to main. Gate 32 passed whole on its second run; it is on GitHub, the
  first there with the tests four at a time.
- 06:14 Gate 33 failed on one hour the hourly network file had just gained, no fault of the branch (decision 66); 30089 mends the check, in landing 33,
  gated again. The driver runs again from 32, to 75.
- 06:23 GitHub did not pass landing 32 (two modules without the `erw` package's folder, decision 67); mended in landing 33 (30090), which now carries 32. Its
  gate runs from 06:23. `runs/c970/hand33.sh` pushes 33 when it is clean, starts gate 34 and hands over to the driver (33 to 75).
- 07:19 Landing 33 is live with 32 in it, 0 differences: GitHub's check and merge took 24 minutes where 29's tests alone took 36. Gate 34 ran across the
  07:06 refresh of the hourly network file and passed; 34 is on GitHub, gate 35 runs.
- 09:29 The nightly run of 22 December ended: 15 h 20 min from the lock at 18:09, result 0. The two forecast steps took 4.5 h (about 5 on Sunday, whose 12 h held steps of Sundays alone). The
  health gate is green. Its commit stayed on this machine (decision 68): the main checkout stands at `055323a7b8`, which landing 41 brings to main.
- 10:12 **Before 17:00 UTC:** the main checkout takes main (`git merge --ff-only origin/main`, after 41 is live), so that the next run has today's code.
  The nightly task runs at normal priority from 17:00 (decision 69). `-At 09:00` is needed each time it is registered: the script's default is 10:00.
- 11:22 Landing 41 is live, 0 differences, with the page files of the night of 22 December. Its first gate stopped on one test pinned to the year's months
  so far: with November in the file California's curtailment peaks at 14:00, not 15:00, on the clock; the test now reads January to October (30092).
- 11:25 The main checkout stands at main (`ce0872019f`). It takes main once more before 17:00 UTC, for landing 42's mend of the nightly commit.
- 11:26 The driver had stopped at 43: its remote branch held a notes commit of 22 December that the local one did not. Merged, gated, driver on again from 42.
- 11:55 The main checkout stands at `7bafec7524`, landing 42 in it: the run of 17:00 UTC has the mend of its commit. Landing 43 live at 12:21.
- 12:30 **Why the run still takes 15 h** (`runs/c970/night_times.py`, `prof1.py`, on this machine): of 914 minutes, the forecasts 288, uploads and archive 221, the
  rest 405 (sync 63, queue statistics 49, scanner 48). `run.py` fits seven years of days again each night for 64 places, one after another: 50 s a
  place alone, about 130 that night. **To do after the run of 23 December, the first at normal priority:** time it again; if the forecasts still pass 2
  hours, run the places of `run.py` and `ahead.py` in three processes (420 MB each); the figures must be the same to the byte.
- 13:10 Landing 45 is live, 0 differences; the driver ended as the window closed. The main checkout stands at `a2294e33cd`, landing 45, for the run of 17:00.
- 13:13 Gate 46 failed on 1 MW of one tie, the hourly network file again; 30093 (decision 70) mends the whole kind, in landing 46, gated again now.
- 14:24 to 16:46 Gates 47 to 51 run in the pause to find faults early (`runs/c970/pregate.sh`): all clean, all void after GitHub's push.
- 18:41 GitHub's daily run ended (main `f254b0f2fd`); `runs/c970/resume.sh <run id> 45 51 75` waited for it, set the void gates aside, merged main into 46,
  gated it and started the driver. **The next day the same way:** `resume.sh <that day's run id> <last live> <last void gate> <last>`, after the pause.
- 19:54 The nightly run took the lock at 18:03 and is at its regional tables. The health gate is green on GitHub's run of 23 December.
- 22:39 Landings 47 to 52 are live, 0 differences each.
- 22:36 The nightly run's two long forecast steps ended: demand 73 minutes (144 the night before), days ahead 58 (124). It is the first run at normal
  priority. No step has failed.
- 22:56 **The drive dipped to 8.8 GB for some minutes and came back to 17.2 GB.** Measured: SearchIndexer.exe wrote 1.6 GB in 15 seconds and 337 GB
  since it started. Its index is rebuilt as the nightly run and the gates write their files. The setting is Samuel's by hand (the rulings of 17 December).
  Nothing was deleted. The driver starts nothing under 14 GB.
- 01:35 The nightly run ended: data steps from 18:03 to 23:57 (5 h 54 min; the run before took 15 h 20 min with its commit), no failed data step. Its push
  lost three times to landings 56, 57 and 58. Its commit `0babaf83fc` is merged into landing 61 (decision 72), and the main checkout holds it ahead of main.
- 02:10 Landing 69 would have failed its gate: the site's copy of the fault register was not built again after 30078. Mended on its branch.
- 02:10 Landing 76 (30094, decision 71) readied on `task/c970-land-76`, on 75. The driver was started to 75: start it again to 76 when it ends.
- 03:08 Landing 61 is live with the night's page files; the main checkout is at main. Stale scan at 03:26: 194 pages, all answered, nothing newly stopped. Health gate 0.
- 03:40 Landing 77 (30095, decision 73) readied on `task/c970-land-77`, on 76.
- 05:21 Landing 66 is live: robots.txt and the site map (Samuel's yes of 22 December). **One difference on the four live pages, expected:** their hidden tag
  `noindex, nofollow` is gone, before and after read by hand. The snapshot says 0 differences because it compares a page's text and numbers, not its head.
  robots.txt allows the four demo pages and shuts everything else; the site map names those four; `/`, `/board` and an unknown demo still carry the tag.
- 05:26 `runs/c970/drive2.sh` is `drive.sh` with one more way on: `cmpNN.ok`, written by hand after each difference of landing NN is read and meant.
- 08:21 Landing 72 is live: the report of row C985-1. Read on the live site with the internal view's cookie, Overview and Market, 1280 and 390 px: all good by its
  own tool (27 checks), the pictures read; a visitor meets the in-review page and no word of the report.
- 08:35 Landing 78 (30096, decision 74) readied on `task/c970-land-78`, on 77. `energy_projects`' metadata lines need no landing: GitHub's run of 23 December
  wrote them. The driver runs to 77: `drive2.sh <L> <G> 78` when it ends.

## 24 December, a fresh window from 18:38 UTC

- 18:38 Taken over. Landing 74 is live (09:19), 0 differences. **75 was gated clean at 09:44 and never pushed:** the driver stopped at 10:06 on drive C under 14 GB.
  Its gate is void since GitHub's push of 17:31. This chain's three finished gate folders are removed: 18 GB free. 75 is gated again from 18:47, the driver runs to 78.
- 18:40 **The machine was restarted from the Start menu at 18:28 and the nightly run of 17:00 UTC died in its first step,** the sync, before any table was written.
  It is to be started again tonight, after the mend below is live and chain 997's table writes are done, by 03:00 UTC (decision 76).
- 18:50 **GitHub's daily run put the price board back:** session 30079 (landing 70) made `tests.test_session132` import a neighbour that a run by name does not
  find. The nightly run names its tests the same way, so its groups would have been put back too. 30097 mends it, in landing 76 (decision 75).
- 18:46 Chain 997 sends its rows with the write commands; this window runs them. SPP's curtailment first, then the Labor Day price.
- 19:15 Rows C997-1 to C997-4 are read, tried and in landing 76: SPP's curtailment (redispatch plus manual), no price on a closed exchange day, the page reader's
  terms. **After 76 is live, before the nightly run:** pull main in the main checkout, then `lock.py run --task "spp retotal" -- bash runs/c970/spp_write.sh`, then
  coverage, the archive and the live set for `spp_curtailment_daily` and `iso_curtailment_monthly`. Copies of today's tables: `runs/archive_restore/`.
- 19:20 The drive again: 18 GB free at 18:45, 5.7 GB at 19:03, 14 GB at 19:26. SearchIndexer wrote 16 GB in the first half hour after the restart.
- 19:26 Landing 75 is pushed. Gate 76 runs.
- 19:35 30098, landing 79: `/ask` and `/grid` kept a recorded answer with SPP's old total for 2023; it is withdrawn. Two findings that waited for Samuel are marked
  withdrawn, and `docs/accelerator/impact_pathway.md` carries a dated correction. `site/data/research/answers.json` is built again after the tables.
- 19:48 Landing 75 live, 0 differences. 20:29 Landing 76 live, 0 differences. 20:31 Landing 77 pushed.
- 20:32 **The curtailment tables are corrected, archived and loaded** (decision 77; `spp_write.sh`, then `spp_finish.sh`): 279 and 119 rows of the live set written,
  0 differences in 29 pages. Read back with a visitor's key: 13,061,863 MWh for 2024, 11,600,342 for 2025, 15.48% for April 2025. **This step is done.**
  The Redivis draft takes the two tables at GitHub's next run, which starts from the archive's newest copy and not from its cache.
- 20:34 The nightly run is started by hand (`runs/data_machine_daily.out`). Its push may make a gate void; the driver gates again.
- 20:36 Landing 80 is made: the connector, 30099 (a total added again keeps the run that retrieved the table), `below_system.json`, one card of the Research answers.
- **After GitHub's run of 25 December, check:** `eia_fuel_spot_prices` has no price for 7 September 2026 (C997-2), `board_tests` ran, `build_status.py --gate`.
- 20:51 Landing 77 live, 21:31 landing 78, 22:00 landing 79: 0 differences each. 22:00 Landing 80 pushed.
- 22:05 30100, landing 81: GitHub's machine lacks `caiso_fuel_supply_history` and wrote California's December 2019 share on 720 of 744 hours each day. It now leaves
  a month alone where the table holds more hours. (It did not stop it: see 25 December.)
- 23:05 **Landings 80 and 81 live, 0 differences each. The queue is empty.** The nightly run is still at work; no step of it has failed.
- 02:12, 25 December: **the nightly run is done** (started 20:34; 15,456 tests; pushed at the first try as `bbf932fbfb`; no step failed). The curtailment page's file says
  15.48% for SPP in April 2025. The live pages after it: 0 differences in 29. The price board is built again too.
- **Next, after GitHub's run of 25 December (14:00 to about 18:30 UTC):** no price for 7 September 2026 in `eia_fuel_spot_prices` (C997-2); `board_tests ok`;
  `build_status.py --gate`; SPP's 2024 still 13.06 TWh in the live set (`runs/c970/live_spp.py`); California's December 2019 share still 3.30%.

## 25 December, after GitHub's run

- 18:18 GitHub's run has pushed (`90ef3c6e67`, 17:44). **Pass:** no WTI or Henry Hub price for 7 September 2026 (Brent keeps its own); SPP 13,061,863 MWh for 2024, 11,600,342 for 2025,
  15.4841% for April 2025; `board_tests ok`; the health gate open, 0 failed tables; the live pages 0 differences in 29. `redivis_upload` ended 1 for one table of 83, `eia930_all_emissions` (Redivis's storage is full); 82 were uploaded to the drafts.
- **Fail:** California's December 2019 share is 3.691% on 720 hours in the live set. The page's file still says 3.3019. Landing 81's rule was not at fault: the table GitHub started from already
  held 3.691. The archive leaves out a row whose hash it has ever seen, so the correction of 24 December (3.3019, a value it had seen on 7 October) was never stored, while the manifest took the corrected
  table's SHA-256. The table rebuilt from the bucket as of 24 December, 21:00, shows 3.691.
- 18:45 Session 30101: `archive.py` keeps the last row of each key and stores a value that goes back, when the row was read after the table's last archive run (a stale copy's rows were not).
  Tried on the real table with the bucket's index: the older rule stores 0 rows; the new one 0 for the copy as it is, and 3,275 (once, the five of December 2019 among them) for the table built again.
- 18:52 GitHub's log says it: `restored iso_curtailment_monthly: 3,275 rows, from the archive`. How far it goes (`runs/c970/arch_extent.csv`, read-only): of the 49 tables GitHub restores, 9 could be
  measured here (for the others this machine's copy is no archived run's); 5 come back with wrong rows. SPP's daily table: 16 rows of 5 to 14 November 2026, the old double count. The live set's own rows
  of these are right; live, only December 2019's four are wrong (every row of the two tables compared, `runs/c970/live_vs_here.py`).
- 18:54 The nightly run's sync put the archive's `spp_curtailment_daily` over this machine's right copy, so tonight's page files count 73 MWh too much of November 2026's 944,514 (0.008%).
- 18:58 Session 30102: `archive.py settle`. The rule of 30101 tells a value that goes back from a stale copy by the time a row was read; `--retotal` keeps that time, so it needs a person's word.
- 19:13 Gate 82 clean, not pushed: GitHub's health summary (`22d32e4fd8`, 18:20) had moved main. 30102 joins it and the gate is made again on that main.

## Session 30103: is every public table level with its publisher? (Samuel's word of 25 December 2026)

- 21:43 Begun, with nothing waiting to land. 616 public tables listed (coverage, the site's reads, Ask, the connector); 50 are held by license. Six helpers read the other 566 publishers' own pages, terms
  and robots files first: 337 level, 193 behind, 27 stopped by a rule, 9 not to be told.
- Why behind: 188 because no schedule asked for the table (a session built it once, in October mostly), 5 because our feed looked in the wrong place. Where the publisher itself was late (22), we were level.
- 22:51 `a28e787a63`: `warehouse/metadata/rhythms.csv` (how often each publisher posts, who asks), `warehouse/freshness.py` (the health gate's second half), `warehouse/refresh_due.py` with
  `warehouse/config/refresh.csv` (the nightly step for the tables nobody asked for). 23:10 `21c2cdb708`, 23:19 `21a32fc939`, 23:27 `f4ffb62b7b`, 23:41 `957d2c1382`: 40 connectors and derived scripts mended.
- Two causes under many of them: a reader that names one edition's file or one last year, and our own list of certificate authorities (Windows' alone), so that GFZ and Destatis "did not answer".
- 174 newer tables staged in the main checkout's `runs/refresh/`, about a million rows more than held; none taken yet: the data lock is the nightly run's.
- Room on the drive was needed. Under ruling 23 of 17 December (thin, never delete) eleven finished work folders, each clean, pushed and idle for over a day, were thinned with `git sparse-checkout`:
  erw-w3-4100, erw-posts, erw-w2-predict, erw-w3-chk, erw-s141-freeze, erw-s141-notes, erw-w4, erw-w2-c906, erw-w3, erw-c980, erw-c975. `git -C <folder> sparse-checkout disable` brings one back whole.
- 23:59 Gate 83 started on `a7118b83e5`. The nightly run still holds the data lock.
- 00:00 (26 December) Energy-Charts still answers HTTP 503. Tracking the Sun's 2026 edition: bit.ly's robots file can be read now and welcomes robots, but the link leads to Google Drive, whose robots
  files bar machines from both download addresses. Marked barred (`38d03799c5`); a person may fetch it.
- 00:08 Session 30104, while the gate ran: rows C1003-131 to 133, the first days of 2027 (`d54dd52e57`, 16 tests; the old code fails them). 00:10 row C1003-12, the sync (`e65e48ba42`, 5 tests): read
  against Redivis without writing, the new rule moves seven tables that had stood still here and leaves the 21 that only this machine writes.

- 01:09 Landing 83 is live, 0 differences on the 29 pages. 02:05 The nightly run pushed at its first try (15,624 tests on its clean copy); no step of it failed.
- 02:07 to 02:43 **The take**, each part under the data lock: eight held tables whose last rows were never archived went to the archive first; then the 171 staged tables, Belgium's by hand (its reader left the
  refresh list after it was staged) and nine derived ones. 181 tables, 1,006,589 rows more than held, none refused; each has the same row count in its file, the coverage and the archive. `spp_dam_cleared` stays
  as it is until SPP's license question is answered. The live set took the few tables that are its own; no open page reads them.
- Three faults the take showed, mended in landing 84: the refresh called a night with no table of the live set a failure (`26a06ad7f7`); `grid_peak_vs_capacity` was dated by the older of its two reads, so the
  live set refused it; the codebook lacked `planned_retirement_year`, a column of session 30072.
- `ercot_node_planned_generation` counts 39 percent more projects a node. The queue did not grow (1,758 rows in October, 1,747 now): since session 7022 its reader calls a signed agreement active, not completed.
- The freshness gate named 110 tables before the take and names 6 after it: five of Energy-Charts and the Texas production dump. On 25 December 193 were behind; 182 of those are level now.
- 02:50 Gate 84 started on `68e55892cc` (the take's records, the three mends, the review); its suite passed at 03:01 (15,627 tests, 683 skipped).
- **Landing 84's first gate (03:13 UTC) found one fault:** `site/data/siting/headroom.json`, which no schedule built, still held August's capacity of each grid while the live set held November's. `siting_page.py --peak-capacity` levels that one key and the night now runs it. The second gate (`d4f4538e28`, 03:21 to 03:48 UTC) passed every step.
- **Landing 84** merged 04:08 and live 04:11 UTC (`b718b4ed10`). The deployment before it, of the night's page files (`f9ea0b2c8d`), had run 46 minutes on Vercel and failed at 02:51; its log cannot be read from this machine. The same files are live with landing 84.
- The data machine's folder is level with main since 04:12 UTC, with the mended refresh step in it for the night of 26 December. The freshness gate there names six tables: the five of Energy-Charts and Texas's December file.

### Session 30103: the 21 written findings whose figures move with the refreshed tables

Each finding's own reproduce script was run on the held table and on the staged one (`runs/c1005/findcheck.py`, 183 findings, 162 hold). The last column is the move as a share of the change the finding
states. None of the 21 has been posted. The publishers' revisions are taken; the drafts wait for Samuel.

| Finding | Table | First year | Last year | Move |
|---|---|---|---|---|
| `power-vs-citygate-state-pow-ne` | `eia_gas_prices_state_monthly` | 2002: -0.23, unchanged | 2025: 2.34 to 1.23 | 43.4% |
| `power-vs-citygate-state-pow-wv` | `eia_gas_prices_state_monthly` | 2002: -0.39, unchanged | 2024: -3.20 to -3.98 | 27.6% |
| `hosting-revenue-us-rev518` | `census_qss_utilities_hosting_quarterly` | 2004: 55.39, unchanged | 2024: 374.94 to 395.05 | 6.3% |
| `wog-oil-use-wog-chn` | `eia_world_oil_gas_annual` | 1980: 1,940, unchanged | 2024: 16,371 to 16,948 | 4.0% |
| `co2-total-co2-ind` | `eia_world_energy_co2_annual` | 1980: 269.95, unchanged | 2024: 2,872 to 2,964 | 3.5% |
| `state-power-share-burn-pa` | `eia_gas_consumption_state_monthly` | 2001: 3.80, unchanged | 2025: 61.64 to 60.09 | 2.7% |
| `wog-oil-use-wog-worl` | `eia_world_oil_gas_annual` | 1980: 63,137, unchanged | 2024: 103,110 to 104,150 | 2.6% |
| `state-power-share-burn-nh` | `eia_gas_consumption_state_monthly` | 2001: 2.25, unchanged | 2025: 56.51 to 57.80 | 2.4% |
| `quakes-m3-eq-texas` | `usgs_comcat_earthquakes_south_central` | 2010: 9.00, unchanged | 2025: 67.00 to 66.00 | 1.7% |
| `wog-gas-exports-wog-worl` | `eia_world_oil_gas_annual` | 1990: 10,898, unchanged | 2024: 43,810 to 44,367 | 1.7% |
| `transport-co2-share-us-transport-co2-share` | `eia_co2_state_annual` | 2001: 32.29 to 32.20 | 2022: 37.29 to 37.32 | 1.7% |
| `state-production-share-prod-pa` | `eia_gas_production_state_monthly` | 2001: 0.61, unchanged | 2025: 17.76 to 18.01 | 1.5% |
| `industrial-vs-citygate-state-ind-mi` | `eia_gas_prices_state_monthly` | 2001: 0.95, unchanged | 2025: 4.56 to 4.61 | 1.3% |
| `power-co2-share-us-power-co2-share` | `eia_co2_state_annual` | 2001: 39.29 to 39.19 | 2022: 31.05 to 31.04 | 1.2% |
| `coal-co2-share-us-coal-co2-share` | `eia_co2_state_annual` | 2001: 36.25 to 36.21 | 2022: 19.16 to 19.01 | 0.9% |
| `wog-gas-wog-irn` | `eia_world_oil_gas_annual` | 1980: 250.00, unchanged | 2024: 9,853 to 9,770 | 0.9% |
| `wog-crude-wog-worl` | `eia_world_oil_gas_annual` | 1980: 59,558, unchanged | 2025: 84,463 to 84,675 | 0.8% |
| `co2-total-co2-chn` | `eia_world_energy_co2_annual` | 1980: 1,597, unchanged | 2024: 12,716 to 12,627 | 0.8% |
| `conus-temperature-conus-temp` | `noaa_climdiv_state_monthly` | 2000: 1.24, unchanged | 2025: 2.61 to 2.60 | 0.6% |
| `wog-gas-exports-wog-qat` | `eia_world_oil_gas_annual` | 1990: 0.00, unchanged | 2024: 4,439 to 4,412 | 0.6% |
| `state-production-share-prod-wv` | `eia_gas_production_state_monthly` | 2001: 0.90, unchanged | 2025: 8.33 to 8.29 | 0.5% |

### Session 30104: the rows of `wip/c1003-numbers` Samuel named (26 December)

- **C1003-131 to 133 (the first days of 2027).** Three things assumed the running year is 2026: ERCOT's yearly price workbook, the hub history's list of members, and EIA's half-year file of 2027,
  which EIA posts some days into January. Each now passes over what is not posted yet and still fails on an earlier year that is missing. 16 tests, all failing on the old code.
- **C1003-65.** The mix views and eight method notes keep to the license rule for every grid; the drawing function has the test itself, so a page file cannot bring a held series back. `/cost-of-power` counts the
  two published figures that now wait for a license beside the others. The private details stay on the data machine.
- **C1003-71 to 73.** One line under each public film says what its figures leave unsaid. Each figure was counted again first, and all agree with the rows: 38 of the 100 dearest hours, USD 30.10 and 125 hours; 6,931 and
  7,434 MW (31.46 percent) in EIA's own file; USD 58.4, 24.6 and 28.4 million lost over twenty years. 7 tests.
- **Landing 85** (rows 131 to 133) merged 04:32 and live 04:35 UTC on 26 December (`eef8aaf948`): 29 pages before and after, 0 differences. Landing 86 carries row 65 and landing 87 rows 71 to 73.
- Gate 86 (`e4884f4e47`) passed every step at 04:45 UTC and was pushed at 04:46; gate 87 (`51600ce13e`) started at 04:47.
- **Landing 86** (row 65) merged 05:03 and live 05:06 UTC (`32dc07f5ed`): 0 differences. New York's and New England's page files hold no price series on main, and a visitor gets the in-review page at the grid pages, the method notes and `/cost-of-power`. Gate 87 passed every step at 05:14; `/demos` looked at on its build at 1280 and 390 pixels: three lines, none cut, no sideways scroll.
- Landing 87 (`51600ce13e`) was pushed at 05:15 UTC; GitHub's tests passed and its site build was running at 05:34.
- **Landing 87** (rows 71 to 73) merged 05:40 and live 05:42 UTC (`e097e30a43`): 6 differences on the 29 pages, all meant: the three lines on `/demos` and one on each film's page. The data machine's folder is level with it.
- **A correction on row C1003-12.** At 00:52 I wrote to Samuel that the night of 26 December would put 18 prices of closed exchange days back into the Redivis draft. It does not: `dm_sync` reports `eia_fuel_spot_prices` as "AHEAD, not overwritten" and no step of the night uploads it (the draft still held 27,881 rows after the night of 25 December). What the row is about: seven tables stand still in the data machine's own folder (carbon intensity since 29 November, the network since 21 November, the generation map since 11 December) while the published ones are current. The mend is on `wip/c970-freshness` (`e65e48ba42`, `9ef96fb03d`) and waits for his word.
- The 88 landing branches of this chain, all on main, are deleted on GitHub (the owner's standing rule for a merged branch); their list is in `runs/c970/land_refs_deleted_1226.txt` on the data machine.
- **After them the landing desk stops and waits for Samuel**, on his word of 26 December. `wip/c970-demos` and every other row of chain 1003 stay where they are.
