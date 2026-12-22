# Chain 970 progress (lab-desktop window 1, data machine and landing desk, sessions 30000 to 30999)

One line a step, newest last. Times UTC. Model spend: USD 0 (no model API called). The review for Samuel:
`docs/reviews/review-2026-12-21-window1.md`.

## If this window stops here (kept current)

0. The order, each its own gate and landing, each branch holding the ones before it: `wip/c970-land1` (pushed at 23:00 UTC,
   21 December), `wip/c970-land2`, `wip/c970-land3` (the Digest block), `wip/c970-land4` (row C980-2), `wip/c970-land5` (BW13, BW17).
1. Landing 1 (`task/c970-land-1` in `erw-c970`, saved `wip/c970-land1`): the health gate's mends, the nightly run's
   resolver and its 20-hour limit. Gate, snapshot, push, after snapshot, compare. After it lands, on the data machine:
   `powershell -ExecutionPolicy Bypass -File scripts/register_data_machine_daily.ps1` (the task itself still says six
   hours until it is registered again), and the main checkout needs it before 17:00 UTC (bash keeps the script it opened).
2. The main checkout holds three nights' page files (18, 19 and 20 December) that never reached main. The new resolver
   replays them: after landing 1, in the main checkout, `git pull --rebase origin main`, and at each stop
   `.venv/Scripts/python.exe scripts/resolve_metadata.py` then `git rebase --continue`; the push guard before the push.
3. Then: the forecast steps' hours (Part B), the IEA prune (`docs/state/progress_c900.md` on `wip/c900-notes2`, its last
   section, item 3), Part C (`wip/c950-thesis` at `ad0bf64a7f`, rows C950-1 to C950-5), Part D (AF14, AF10, AF11, AF13,
   AF15), then Part E (row C980-1 is the oldest waiting).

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
