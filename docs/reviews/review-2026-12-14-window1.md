# Window 1, Monday 14 December 2026 (chain 900): for your read

Short bullets, newest first. Times UTC. Model spend: USD 0. Progress, one line a step: `docs/state/progress_c900.md`.

## Where each part stands (Tuesday 15 December, 08:00 UTC)

- **Landed today:** ten landings, A to J, each with 0 differences on the 29 live pages: Part C; window 910's Research
  rows C910-1 to C910-43 (without C910-8, which would call the model) and its documents (less six held files); window
  906's C906-1 to C906-5; these notes. Next: landing J, when window 910 writes its next row.
- **The data machine's daily run** (started by hand at 03:28): every step so far ok, or skipped for a reason already
  known. Its forecast step has run since 06:52 (about 3 hours on 13 December); it commits and pushes the page files
  last, and I take snapshots around that push. Its two live-set steps were skipped by the loader's guard, because
  Supabase's `sources` still holds the old extra IEA row; removing it is your command (`load.py --prune`).
  **Its task reached its 6-hour limit at 09:28** (`-ExecutionTimeLimit` 6 hours in
  `scripts/register_data_machine_daily.ps1`): Task Scheduler stopped only the launcher, and the run itself goes on under
  the lock. A run started by hand at 03:28 with a 3-hour forecast step passes 6 hours; whether the limit should be
  longer is for your read. I have not changed it.
- **Part E, large-load waits:** no list of requests found beyond those already followed. Bounds and context from the
  utilities' own filings (Texas's Batch Zero, FirstEnergy, Exelon, PPL, APS, NorthWestern, Avista, AEP's Piketon
  campus) are in `docs/reviews/ercot-large-load-history-2026-12-14.md`; the waits note's text for after 20 December
  (rows AF10, AF11, AF13, AF15) is drafted and its tests pass on it.
- **For your read:** ERCOT's audit report says "234" loads qualified where its table says 344 (below); the six held
  files of window 910 (below).

## Tuesday 15 December (resumed 01:20 UTC, after the showing)

- **Landed 02:26, deployed 02:30: Part C and window 910's Research rows C910-1 to C910-21** (C910-8 stays out: it would
  call the model). The method note's new Research section waits to 20 December (row AF14). 0 differences on the live
  pages. The first gate failed two tests that walk the whole code; both mended (one my own comment, one a second copy
  of the CAISO join's date in window 910's caution), no figure or word changed.
- **Landed 02:53, deployed 02:57: window 906's private data path (C906-1).** The seal's tests passed on the gate's
  Linux with Python 3.12, where it failed yesterday. 0 differences on the live pages. One new address,
  `/data/methods/private_data`, which no page links to.
- **The marginal CO2 answer checked by hand on real rows:** a flat 100 MW load in 2025 gives 475,222 t in ERCOT and
  365,357 t in CAISO at EPA AVERT's marginal rate. A plain count gives the same figures to the thousandth of a ton.
- **Landed 03:24, deployed 03:27: window 910's documents**, with the evidence comparison
  (`docs/accelerator/evidence_2026-12-14.md`), less the six held files. 0 differences on the live pages.
- **The data machine's daily run started by hand at 03:28.** AVERT's two tables are now in the archive, so a code
  machine can restore them (window 910's ask).
- **Landed 04:38, deployed 04:41 (0 differences on the live pages), landing D:** window 910's Research rows C910-22 to C910-30 (their method-note lines wait to
  20 December, row AF14) and window 906's C906-2 to C906-5 (the large-load run, Thesis Builder's nine ready niches, the
  battery revenue run, the fixed block). Window 906's questions 2, 3, 5 and 6 default to yes only after 24 hours; I
  land them on your word of this morning, "the other windows' rows as they come". The private-data note's new
  sections name no battery or storage word; its battery note stays shut to reviewers. The data machine's run takes hours and pushes last; D touches none of its files, so it lands before.
- **Landed 05:26, deployed 05:30 (0 differences), landing E, after window 910's mend (my decision to wait for it):** its own new questions, asked at 04:39, found two answers its
  mends made worse: a first-quarter curtailment question given two whole years (row C910-27, landed in D) and an "in how
  many months" battery question given the year's total (row C910-31, in E). Both are internal Research answers; no
  visitor sees them. E lands with the mends. **The mends came at 04:53;** on E the two are refused by name, and the
  third wrong answer (the grid's CO2 in curtailment hours) is now answered as asked, and I counted it by hand: the same.
- **Part E: no large load was energized within two years of asking** (by the year it asked, only years that have had
  two whole years). Of 60 requests of 300 MW and over at Alberta, Bonneville and NYISO: none for certain, one possibly;
  20 withdrawn, 35 still waiting. Of 51 of 100 to 300 MW: none for certain, two possibly.
- **Part E, one more lead:** Douglas County PUD (Washington), 5 requests: no list of load requests, so no wait.
- **Landed 06:04, deployed 06:08 (0 differences), landing F:** window 910's rows C910-36 and C910-37. **Landing G** (C910-38
  to C910-40) landed 06:40, deployed 06:44 (0 differences). **Landing H** (C910-41, the ninth thirty's two mends) landed 07:17, deployed 07:20 (0 differences).
  **Landing I** (C910-42 and C910-43) landed 07:56, deployed 07:59 (0 differences).
  **Landing J** (window 910's documents and these notes) landed 09:00, deployed 09:03 (0 differences).
- **Part E, three more utilities, none with a list of requests:** Chelan County PUD (Washington) states 1,428 MW of
  requests in its queue against about 228 average MW of load. Exelon's slides state a pipeline in 11 of 12 quarters,
  but name it five ways (6+ GW of expected data-center growth at the end of 2023; ~11 GW of "high probability" load
  and ~23 GW of future pipeline now), so they are not one series. PPL states Pennsylvania's (about 35.3 GW in advanced
  stages, 11.4 GW under signed service agreements) only in its last two releases. No wait comes from any of them.
- **Part E, the clearest of the utilities' figures: FirstEnergy's.** Its last four decks print contracted and pipeline
  data-center demand by state. The demand contracted to arrive by 2026 stays at about 2.2 GW in all four, while contracted
  demand by 2031 rose from 4.1 to 6.7 GW and by 2036 to 7.9 GW: the new contracts are for later years. Its large-load
  studies of over 500 MW not yet in the pipeline: 117 GW in the last twelve months. APS (Arizona): committed load 4.5
  then 5.8 GW, about 0.9 GW of it served. TNMP's owner, the one ERCOT utility left to read, states none.
- **Part E, Texas: ERCOT's Batch Zero in the utilities' own filings.** Oncor: about 24 GW classified as base load (10 GW
  of it already energized) and 21 GW as studied, conditionally (5 November). AEP Texas: about 45 GW seeking it.
  CenterPoint: about 10 GW of base load and 2 GW studied remain of 14 GW submitted. ERCOT has approved 9,456 MW to
  energize in three years, and none since its pause of 3 August. The next dates the filings give: ERCOT's audit in
  December 2026, ramp information in April 2027, a transmission plan in fall 2027.
  ERCOT's own count (its audit report of 10 December): 344 loads with 180 GW qualified for Batch Zero, 73 GW of it
  base load. **One thing for your read:** that report's sentence says "234" loads qualified where its table, twice,
  says 344. The waits table uses the table's 344.
- **Part E, Montana:** NorthWestern names its three data-center requests quarter by quarter. None has a service agreement
  (Atlas: 686 days from its announcement to the release of 5 November); one (Sabey) was terminated; the first start date moved from early 2026 to late 2027.
- **Part E, a pause outside Texas:** Avista (Washington and Idaho) "paused the processing of large data center applications"
  in September 2026, for at least 12 months (its 10-Q of 4 November). It gives no count of the applications held.
- **Six of window 910's files held off main (my decision, 01:37):** its hand read of the extracted deals, facilities and
  policy rows keeps each sample row's id, and those rows are held (license needed). On main they would stop the daily
  run at its held-data check, as on 12 and 13 December. The repository is public, so three of its run files with the
  same ids are held too. Everything else of window 910's lands. The six stay on its branch; the landing file tells it
  how to make them landable (ids out).
- **Window 906's C906-2 and C906-3 are also requested** (the large-load run on the private path; Thesis Builder's
  nine ready niches). They landed with D at 04:38, above: D touched none of the run's files.

## Where each part stands (14:26 UTC)

- **The daily run:** the Supabase load step's fault of 11 December is mended and landed (11:29). GitHub's daily run
  starts at 14:00 UTC and the data machine's at 17:00 UTC; both are read here when they end.
- **AVERT's two tables:** registered and landed (12:33).
- **A, the impact pathway:** done, `docs/accelerator/impact_pathway.md`, every line from `runs/c900/`. Oncor's queue
  added as [E6] (13:44).
- **B, Monday's path:** walked, `docs/reviews/demo-2026-12-14.md` (one row a step, with the fallback).
- **C, ancillary income between two bounds:** built and checked on a local build (internal view, ERCOT only; reviewer
  links 0 faults). It lands after 14:30 PST.
- **D, SPP's wind gap:** SPP's posted 2025 files equal the table; they agree with the monitor's page 82, not its page 54. SPP stays internal until you say which it must match.
- **E, large-load waits:** Ontario followed (Canada, internal). Texas's history, Oncor's queue by quarter, PG&E's
  pipeline by stage (internal). The four queues already followed brought current (13:28). No other public list of
  load requests found (six more leads read today). Alberta's data-centre load by copy (14:00). The waits note's text for after 20 December is drafted.
- **Landed 13:37:** C905-1 with these notes. **Next landings:** C915-1 and C905-1's newer head after 16:15 UTC;
  Part C and C910-1, -2, -4, -5 and -6 after 22:30 UTC.
- **For your decision:** the branch `wip/c900-notes` (12:36 below).

## Newest first

- **20:21 Monday's path walked on the deployed site:** all five steps load, the figures match the demo sheet, the Grid
  tab shows 13 December on its first load. **Ask's live answer is expected to fail** (the API key is at its limit); the
  sheet now says to go straight to the stored answer on the page.
- **19:54 For your read before it lands (22:30, with window 910's documents): `docs/accelerator/evidence_2026-12-14.md`.**
  Window 910's facts-only comparison of the ERW with six other projects. Its section 4 records three terms questions
  of its own: twelve requests to Halcyon's site before its terms (browser only) were read, none after, nothing used but
  one sentence of the terms; Grid Status's terms bar "competitive analysis", so whether a side-by-side falls under
  that line is put to you; Modo Energy's pages copied on that machine, outside git, short descriptions quoted.
- **19:53 Landed: `b5c5ad710`** (window 905's newer Thesis head, the SPP queue mend, the bytecode untrack, these
  notes). The 29 live pages before and after: 0 differences (expected). Window 915's private data path stays out.
- **19:01 The data machine's own daily run did not run today:** it waited an hour for the lock GitHub's longer run
  held (to 18:30) and stopped at 18:00 UTC. It is started by hand after 22:30 UTC, so no live figure moves during the
  showing. Until then, the tables only this machine builds (ERCOT's load zones and nodes among them) stand as their last run left them (the run of 13 December was stopped from outside).
- **18:59 The daily run is green:** GitHub's run of 14:00 ended in success at 18:58, every step passed (its live load,
  its commit to main at 18:30, the package tests). The fault of 11 December is mended.
- **18:56 Window 915's private data path (C915-1) did not land: the gate found a way through its seal on Linux.**
  The gate's tests run on Linux, where window 915's seal tests had never run. One failed: a `ctypes` call made inside
  a seal was not stopped ("DID NOT RAISE PrivateRunLeak", Python 3.12; 404 of the package's other tests passed). Its
  own row says such a finding is to be closed, not skipped. Taken out; the rest of the landing (window 905's newer
  Thesis head, the SPP queue mend, the bytecode untrack, these notes) is back in the gate. The row is marked with the
  evidence for window 915.
- **18:18 The daily run's live load, from its own log:** 61 tables loaded, 110,898 rows written, the database at
  1,922.8 MB after the vacuum (warning line 6,000, limit 7,500). Two tables held as the loader is built to: the news
  index (model-built, older here than live) and the sources list. **For your decision:** the live sources list has one
  entry no longer in `sources.csv` ("IEA – International Energy Agency"); only a person removes it
  (`python warehouse/supabase/load.py --prune`), and until then the sources table stays held.
- **18:18 Found and mended (lands in the next landing): SPP's queue.** The daily run's SPP queue step failed on a new
  status in SPP's file, "DISIS PHASE TWO" (last read fine on 7 December). Mapped as active, as SPP's "DISIS STAGE" is,
  with a test. Until it lands and runs, SPP's queue table stays at its 7 December copy.
- **17:52 The daily run's live load ran to its end today,** for the first time since 10 December: the live database
  shows the load's closing vacuum at 17:21 UTC. The run itself is still going (3 h 26 min, longer than on 13
  December), so its full result comes later. Every landing waits for it to end.
- **15:17 For your decision: window 910's row C910-8, left out of tonight's Research landing.** It makes the
  Research page send questions with one of five kinds of condition (hours of the day, a season, a count and two more)
  to the planner, a model call, where main gives a written answer at no cost. The API key is at its usage limit until
  1 January 2027, and this chain spends nothing on models. Its row says it can be left out. Its tests passed here (305
  research tests). It lands when you say so.
- **14:55 Windows 915 and 910 sent newer heads; merged and tested, nothing landed.** C915-1's seal mend (429 passed,
  6 skipped) lands after 16:15; window 915 notes its seal sweeps have never run on Linux, where the gate runs, so the
  gate is their first Linux run. C910-7 (mends from a third twenty) lands after 22:30.
- **14:29 For your read: Alberta's median wait is mostly reductions.** Of Alberta's 45 measured requests to
  energized, 21 lower a load's contracted demand (megawatts below zero), at 2.37 to 4.86 months; they set the overall
  median of 5.55 to 8.77 months. The 24 that add load take 40.20 to 40.87 months. The connector labels the reductions
  "megawatts not a number". Which figure the summary and Ask give for Alberta is yours to decide; nothing changed.
  Summing a request's phases, as the operator's decks do, moves 2 of 165 Alberta requests to another size class.
- **14:28 Part E: Alberta's decks reproduced, and a reading of Alberta's megawatts for your read.** The operator's
  data-centre figures (22 projects and 11,834 MW in March 2025; "over 20,000 MW" in September 2025) come out exactly
  from its own list when the generator-with-data-load rows are counted and the three energization columns are added
  (20,125.9 MW in September 2025; 65 projects and 27,804.8 MW on 1 December 2026). The connector reads only the first
  energization, so every Alberta request in the waits table is sized, and size-classed, by its first phase. Not
  changed; the choice of reading is yours.
- **14:26 Two newer rows from the other windows, merged and tested; nothing landed.** Window 905 asks for a
  newer head of C905-1 (`60595689f`: its fit check's code and a test, 574 passed, 1 skipped); it lands after 16:15.
  Window 910 adds C910-6 (two Research answers: a queue's share by fuel, retail prices over the last months held;
  286 research tests passed); it lands after 22:30 with the rest of window 910's rows, because Research is on
  Monday's path. Its two lines for the Research method note wait for 20 December with the others (AF14).
- **14:00 Part E: Alberta's data-centre load, copy by copy.** From the operator's saved project lists (no request):
  "Data Load" first appears on 12 November 2024 (12 projects, 6,455.0 MW) and stands at 55 projects and 19,363.8 MW
  on 1 December 2026. A floor: rows listed as a generator with a load are not counted. The operator's own decks say
  22 projects and 11,834 MW (March 2025) and "over 20,000 MW" (September 2025), against 18 and 10,775.0 MW, and
  15,080.9 MW, here. The gap is stated, not explained. For your read.
- **13:51 Part E: waits to energized, by size.** Of 88 requests of 300 MW and over (Alberta, Bonneville,
  New York), 5 have reached energized in the copies read, all Bonneville's: 93.27 to 103.82 months (median range). Alberta's
  overall median of 5.55 to 8.77 months comes mostly from reductions of contracted demand (corrected at 14:29: first
  written here as requests without a numeric size). Its requests in the numbered classes took 37.82 to 42.84 months. Table in the Part E document.
- **13:46 Found and mended (lands after 16:15): 10 bytecode files tracked on main.** Window 905's branch committed
  `warehouse/thesis/__pycache__/*.pyc`, which `.gitignore` excludes, and C905-1 carried them onto main at 13:37. Python
  rewrites them when the thesis code runs, which leaves tracked files changed in a checkout. The next landing untracks
  them (the files stay on disk), and the landing file asks window 905 to untrack them on its branch.
- **13:46 For your decision: keeping every copy of the four queues.** The waits note asks that every new
  copy be kept, but nothing pulls them on a schedule: the last pull was 16 November, and today's was by hand. A weekly
  pull of the publishers' current copies would cost about 6 requests a week (490 of the 1,500 approved are spent). Yes
  or no. Part E also read WAPA (its robots file forbids every page) and Québec (terms: personal, non-commercial use
  only; the list has no dates). Neither gives a wait.
- **13:41 Landed: C905-1 and this window's notes (`6173ffb67`).** Window 905's fit check for Thesis
  Builder (code and tests only), the demo sheet's Grid reload note, Part D's check of twelve months, and Part E's
  reads. Snapshot before and after: 29 pages, 0 differences, as expected. Thesis Builder's two method notes wait for
  20 December (row AF12): a reviewer can open their pages.
- **13:36 The other windows' rows, and when each lands.** C905-1 (Thesis Builder's fit check) is in
  the landing now. C915-1 (the private data package) lands after 16:15 UTC: 185 of its tests pass here, and its new
  method note `/data/methods/private_data` is linked from no page a reviewer opens (checked on a local build). Its
  own question 1 to you (land before 20 December, default yes) is answered by that default. C910-1 and C910-4 (typed
  questions in Research) and C910-2 (documents) land after 22:30 UTC: Research is on your Monday path. C910-3 is not
  requested.
- **13:28 Part E: the four queues already followed are brought current.** New copies from NYISO, Grant County PUD,
  Bonneville and Alberta (6 requests). 32 more waits are measured. Alberta's median wait from request to energized is
  now 5.55 to 8.77 months, from 8.66 to 10.66: one short new wait shifted the middle of 45. No other publisher was
  found that posts a list of load requests: four more leads were read today, and 122 utilities' rules were read in
  November.
- **13:12 Part D, closed as far as SPP's data reach: no revision explains the 4.2 percent.** SPP's twelve
  monthly files of 2025, as posted today, equal the table month by month (to 0.1 MWh). Wind redispatch and manual
  curtailment averaged 1,313.6 MW. The market monitor prints 1,382 MW on page 54 and "just over 1,300 MW" on page
  82 of the same report, and SPP's data agree with page 82. **For your decision:** which figure SPP must match before
  it leaves the internal view.
- **13:09 Part B, on the deployed site: load the Grid tab twice before the meeting.** The first load after a quiet
  spell showed an hour six days old (2026-12-08 05:00 UTC) with "EIA has published nothing newer". The next load,
  minutes later, showed 2026-12-13 04:00 UTC. The page serves its last copy and refreshes behind it. The demo sheet
  says so in its pre-meeting step 3 and in step 5's fallback. The battery's CO2 rows read the same as on the build.
- **13:05 Part E: PG&E's data-center pipeline by stage, February 2025 to September 2026** (internal; Part A cites it
  as [E5]). From PG&E's quarterly earnings slides: 5,500 MW to 12,870 MW, of which 240 MW in construction in
  September 2026. The first stage fell from 3,600 MW (December 2025) to 650 MW (March 2026), then rose to 8,200 MW
  (June 2026), next to the decks' "2026 Cluster Study". These are stocks by stage, not waits.
- **13:02 Landed: the window's documents** (merge `8e8b34acd`): parts A, B, D and E, this page and the after-freeze rows.
  Live pages before and after: 29 pages, 0 differences.
- **12:36 For your decision: delete the branch `wip/c900-notes`.** Before 12:33 it carried SPP's March 2025 file
  (SPP's terms need written permission) and the screenshots and logs of the internal pages from the walks. The
  repository is public, so that branch shows them to anyone. They are gone from its head, and nothing of them goes to
  main: the notes land from a clean commit (`task/c900-notes-1`). The branch's history still holds them, and my force
  push to rewrite it was refused. The copies stay on the data machine in `runs/c900/`. Notes continue on
  `wip/c900-notes2`.
- **12:33 Landed: EPA AVERT's two tables registered** (merge `01950e859`). They are in coverage, the license record
  and the codebook, held out of Redivis v1 and the live catalogue as late tables are. Live pages before and after:
  29 pages, 0 differences.
- **12:26 Part E: Ontario's load proposals followed through 15 dated copies (Canada, internal).** The IESO's Application
  Status list, 2019 to 2026: 248 load proposals followed. Assessment complete: 92 measured, at least 0.47 and at most
  2.15 years (the medians of each side); 53 still waiting, from 0.16 to 7.95 years. **One rule differs from the
  waits note, for your read:** the file carries no date, so a copy is dated by its Archive capture, and what is measured
  is the time until the list showed a stage. Method row AF11 waits for the freeze to end.
- **12:24 Part A: California's requests added** (impact_pathway.md, section 2, [E4]). The California Energy
  Commission's August 2026 deck: utilities in CAISO reported 23,278 MW of data-center capacity requests in December 2025
  (5,086 signed, 9,587 active applications, 8,604 inquiries). Two dated totals, not a series.
- **12:16 Part E: Oncor's large-load queue by quarter, 2024 to 2026** (the same document, internal). Oncor's quarterly
  earnings releases (SEC, 8-K Exhibit 99.1) count its LC&I interconnection queue: 299 requests (31 March 2024) to 795
  (30 September 2026); data-center gigawatts from 156 (31 March 2025) to about 293. These are stocks: no release says
  how many requests left or connected, **so no wait is measured from them**.
- **12:15 Part E: ERCOT's approved-to-energize history back to May 2023**
  (`docs/reviews/ercot-large-load-history-2026-12-14.md`, internal). ERCOT's 2023 and 2024 decks and its overviews
  of June to October 2026 add 10 dated figures: 2,620 MW (31 May 2023) to 9,456 MW (17 November 2026), 1,972 MW a year.
  **The figure has stood at 9,456 MW in every overview since 17 August 2026**, after ERCOT's pause of 3 August. The rows
  are in an internal table, and the public table and Ask's answer are unchanged. No other jurisdiction publishes a
  request-level load queue that the earlier pass or Berkeley Lab's June 2026 report names. Berkeley Lab (page 24):
  "most transmission owners, transmission providers, and distribution utilities do not publish data on load
  interconnection queues".
- **12:12 Two method-note changes wait for 20 December** (rows AF9 and AF10 of `docs/state/after_freeze.md`).
  Their pages are open to a reviewer, so their text waits: the SPP paragraph (part D) and the ERCOT history (part E).
- **12:05 Part D: SPP's 4.2 percent wind gap is not in SPP's data.** The definition (redispatch plus manual) matches
  the market monitor in 2019 (135.8 against 137 MW) and 2024 (1,487.0 against 1,483). For 2025, SPP's own monthly file
  for March equals the table to 0.001 MWh, every day is complete, and no annual 2025 file is posted. The monitor's
  report has two 2025 figures: 1,382 MW (page 54) and "just over 1,300 MW" (page 82). The table's 1,324.2 agrees with
  the second. **SPP stays internal** until you say which figure it must match. The method note's correction (page 54,
  not 53) waits for 20 December (row AF9). Script: `runs/c900/spp_gap.py`.
- **12:00 Part C built, lands after 14:30 PST (`wip/c900-C`).** The battery's ancillary income between two bounds, in
  the internal view, ERCOT only. Default 100 MW 4-hour, January to August 2026: the model takes 17.10 USD per kW, and
  ERCOT's storage fleet was awarded 3.00 day-ahead (17.5 percent). By service, the fleet got 2.4 percent of the model's
  regulation down and 39.6 percent of its non-spin. **Batteries of 4 hours and over were awarded almost nothing**
  (0.01 USD per kW over 7 months, 10 to 750 MW of them). This agrees with the line already under the income table.
- **11:58 AVERT's two tables registered (landing `task/c900-avert`).** Tonight's data run would have stopped at
  coverage without it. They are held out of v1 and the live catalogue, like the other late tables, so there is no
  Redivis upload. Adding them to v1 is your choice.
- **11:15 Part B done: `docs/reviews/demo-2026-12-14.md`.** Your path at 13:00 PST, one row a step: the battery
  tab's two CO2 rows (4,721 t avoided at the average rate, 9,942 t added at the marginal), the four Decisions records,
  one typed Research question, Ask, and the Grid network view. Walked on a local build at 1440 and 1280 px: no
  sideways scroll, no page error, nothing to mend on the five pages.
  - **Type Research's question exactly as the sheet gives it.** Looser wording ("Where does a Texas battery earn half
    its revenue?") is taken by no written answer and goes to the model.
  - **Record 4 keeps its sign at the page's default.** Since chain 870 Decisions uses EIA's tested fleet heat rate
    (10,975 Btu per kWh): +718,431 t at the average rate, +60,612 t at the marginal. The sign turns only with the new
    turbine's rate (9,447), the other choice.
  - The Grid view's latest hour on the build was 2026-12-12 04:00 UTC: the daily runs of 12 and 13 December stopped
    before their commit (below).
- **10:55 Part A drafted: `docs/accelerator/impact_pathway.md`.** Every line printed by `runs/c900/impact_pathway.py`
  from tables held. Per GW of large load a year (80 percent load factor, stated), siting in one grid rather than
  another moves 34,865 t (CAISO or NYISO) to 2,233,938 t (CAISO or SPP) at the marginal rate; median 1,036,709 t.
  **A gigaton a year takes 965 GW of large load a year whose grid the ERW decides outright** at the median (448 GW at
  the largest pair difference). ERCOT approves about 1.9 GW a year to energize and received about 140 GW of requests
  in its recent wave. Curtailed energy of CAISO and SPP in 2025, used in full: 0 to 12.4 Mt a year. The ERW's share is
  a variable, shown at 0.01, 0.1 and 1.
- **10:59 The daily run, mended (landing, `task/c900-daily-mend`).**
  - 11 December: the Supabase load was refused because the loader and the coverage builder read
    `iso_hub_prices_history`'s run two ways (chain 840's FW31 changed one of them). Now one rule, with a test.
  - 12 and 13 December: the run stopped before the live set, the commit and the Redivis draft, because the staged
    Redivis documents (`docs/redivis/release-full/`, chain 885) carried six ids of `news_stories` and
    `large_load_statements`, internal tables. The examples are removed from three descriptions; chain 885's generator
    will write them again on its next staging unless it leaves them out (for window 4).
  - The data machine's checkout had been left mid-merge since 13 December 09:00 PST, so that day's run failed its
    coverage gate. Resolved; `scripts/sync.py` now resolves or aborts such a merge instead of leaving it.
  - The 12 and 13 December page files failed ten consistency tests on a clean copy and stay on
    `wip/red-dm-2026-12-13`; tonight's run rebuilds them. Only that run's records (coverage, archive manifest, Redivis
    record) are replayed onto main.
- **11:05 Drive C was full (42 MB).** Seven clean, pushed worktrees of earlier chains removed: 13 GB free. Tonight's
  data run needs room; the other 40-odd worktrees hold about 1.6 GB each.

## Open, with a default that holds after 24 hours

1. Chain 885's Redivis staging writes example values of internal tables into `docs/redivis/release-full/`. Leave
   examples out for internal and held tables in its generator? Default: yes, at window 4's next staging.
