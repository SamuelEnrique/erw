# Chain 906 (lab-desktop, window 2): progress, one line a step

Energy Research Warehouse (ERW). Sessions 22100 to 22999 (each checked free on origin/main and every branch first).
Started 21:09 UTC on 14 December 2026. Model spend: USD 0 (no model API called). Folder `erw-w2` and worktrees beside
it; nothing checked out, pulled or edited in `erw`. This window lands nothing: its rows go to
`docs/state/landing_request_window1.md` for chain 900. For Samuel in short bullets:
`docs/reviews/review-2026-12-14-window2-private.md`.

The branch: `wip/c915-private-data`, taken over from the personal laptop (chain 915, off), worked in the sparse
worktree `erw-w2-c906`.

## Steps (times UTC)

- 21:09 Session 22100. Read the chain's rules (840, 820, 800), the laptop's note
  `docs/state/note_2026-12-14_portable_c915.md`, row C915-1 on the branch and on main, and window 1's finding of 18:56
  (`docs/reviews/review-2026-12-14-window1.md`). Sessions 22100 to 22105 checked free. Drive C: 7.6 GB free.
- 21:12 No WSL and no container on this machine (`wsl.exe` says it is not installed; no docker, no podman). The
  package's tests cannot run on Linux here: the row asks chain 900's gate to run them.
- 21:15 The gate's job log read (run 49361650288, job 151910105679, Python 3.12.16 on Linux): the test fails at its
  first try, a `ctypes` function found before the seal and called inside it.
- 21:17 Cause found in CPython's own source (`Modules/_ctypes/callproc.c`, branches 3.12, 3.13, 3.14): on Python 3.12
  and 3.13 a call of a foreign function raises no audit event (`ctypes.call_function` is raised there only by
  `_ctypes.call_function`, a function kept for debugging); Python 3.14 raises it on every call. The laptop ran 3.14,
  the gate 3.12. The hole is the version's, on every system, not Linux's.
- 21:19 Two more of its kind in the same source: `_posixsubprocess.fork_exec` (how `multiprocessing` starts a process
  by its spawn and forkserver methods on Linux and macOS, and its resource tracker) raises no event on 3.12 and 3.13
  and an event the seal did not list on 3.14; and `os.open` with `dir_fd` raises an `open` event that does not carry
  the `dir_fd`.
- 21:21 Python 3.12.10 unpacked from python.org's NuGet package into the session's scratch folder (no install), with
  pandas 2.3.3, numpy 2.5.5, pytest 9.2.0 in a venv there. The gate's failure reproduced on Windows on 3.12: the nine
  package files, 1 failed (the same test), 407 passed, 18 skipped.
- 21:31 Session 22101, the seal (`package/src/erw/private/seal.py`). On Python 3.12 and 3.13 every class of ctypes
  function gets a call that refuses while a seal is open, and ctypes' base names a refusing class so that a class made
  inside the seal refuses too; all put back when it closes. Loading ctypes for the first time inside a seal is refused.
  `_posixsubprocess.fork_exec` refused (an event on 3.14, a replaced name on 3.12 and 3.13). A name given with a
  folder held open (`dir_fd`) judged in that folder; a bare name given to `os.open` for writing refused where `dir_fd`
  exists; a file's mode, owner, times, size or attributes changed through a number judged by where its file is
  (refused where the system cannot say); `fcntl.ioctl` refused.
- 21:31 The tests: the write sweep 93 to 129 ways (ctypes four ways, each start method of multiprocessing,
  `os.posix_spawn`, a fork, `os.spawnv`, ten `dir_fd` ways, five through a number held open to read, xattr, chown,
  ioctl); the network sweep 41 to 45 (unix sockets, a socket pair); five tests in the seal file. Against the old seal
  on Python 3.12 the four ctypes ways of the sweep fail: a kernel32 call wrote a file outside the workspace.
  Committed `136e31700`, pushed.
- 21:35 A sweep of CPython's own audit events, 3.12 against 3.13 and 3.14, from the three branches' source
  (`runs/c906/audit_events_by_version.py`, its output beside it, ignored): the events and call sites that differ.
  Version gaps: ctypes' call (closed above), `_posixsubprocess.fork_exec` (closed above), readline's history (already
  refused), and on 3.14 `sys.remote_exec`, which the seal did not list: on this machine a Python started before
  the seal, asked by it, wrote a file. Now refused, with a test (fails on the old seal on 3.14). The rest are
  Windows' named events and mutexes (memory of the same machine; the note now names them), sleeps and threads.
- 21:37 Lost and remade: adding `site` to the worktree's sparse checkout removed the ignored folder `runs/c906` (two
  scripts and the first logs). The audit script was written again; `runs` is now in the sparse set.
- 21:39 The method note `docs/methods/private_data.md`, sections 6 and 7, brought to the seal. The nine package
  files: Python 3.12.10 425 passed, 66 skipped; Python 3.14.7 437 passed, 54 skipped (exit 0 both). The gate's own
  `tests.test_session24003_private` on 3.12 OK; with the six modules that read every method note (12210, 12213,
  142, 147, 158, 160) on 3.14: 236 tests OK, 1 skipped.
- 21:41 Session 22103. `wip/c906-private-ready` made: `origin/main` at `0850d15cd`, the revert of `7665792de` (C915-1's
  40 files back; the only conflict, the landing file, taken as main's), then `wip/c915-private-data` merged in with
  no conflict. 43 files against main, 0 of `scripts/scv_freeze.py files` (339 lines), `check` exit 0. On it: the nine
  package files 425 passed on 3.12 and 437 on 3.14 (exit 0 both); the gate's private test and the six method-note
  readers 236 OK; the nine modules that read the landing files 139 OK.
- 21:40 A mistake caught: a `;` chain went on after a branch switch failed (the doc tests had rewritten ten tracked
  bytecode files under `warehouse/thesis`), and a revert started on the private branch. Aborted before any commit;
  the bytecode files put back. Each step is now guarded (`|| exit`).
- 21:45 Row C906-1 for chain 900 (replaces C915-1) in `docs/state/landing_request_window1.md`, on
  `wip/c906-private-ready` (pushed, `1a0891896`) and on this branch. It asks for the gate on Linux.
- 21:45 The review page for Samuel begun: `docs/reviews/review-2026-12-14-window2-private.md`.
- 21:46 Part B, session 22104: the meter run on the real `ercot_all_hub_prices_history`, the note's step 3 word for
  word, reading `C:\Users\Shared\Documents\erw\warehouse\output` read-only, the workspace in the scratch folder.
  The four commands exit 0 in about 10 seconds. The copy holds 140148 rows (from 1 June 2026 to the table's last
  interval, 05:45 UTC 13 December). 72 of 72 meter hours priced, each from four 15-minute prices of `ercot:HB_HUBAVG`.
  The answer says it is made up (the fixture meter's first line), so no figure of it is written here.
- 21:47 Checked: `replicate.py` in the run folder 308 of 308 figures; `runs/c906/check_meter_real.py` (no erw
  package, the table read in chunks, the header skipped by count) the run's figures again, largest difference 4e-15;
  `erw.license("ercot_all_hub_prices_history")` says public. No Stata on lab-desktop. The note gains a section for
  window 2.
- 21:49 `wip/c906-private-ready` brought up to the private branch (docs only; the one conflict, the row both carry, kept
  as the ready branch's). Row C906-1 now names its code by `bb28bbaa8` and says that later commits are documents and
  `runs/c906` only. `wip/c915-private-data` stays at `b91a445a7`. From 21:53 the documents go on
  `wip/c906-large-load`, which carries the ready branch.
- 21:53 Part C, session 22105, begun on `wip/c906-large-load` (from `wip/c906-private-ready`). The second decision,
  as `docs/architecture/three-phases.md` names the decisions ("which site, which battery or which contract",
  answered in dollars and tons): a large load's own contract on its own intervals. The design: the meter kind for the
  intervals and the terms kind for the contract, under one label. Five public tables beside them, each `public` by
  `erw.license`:
  - the hub's 15-minute price (`ercot_all_hub_prices_history`, as the meter run);
  - the hour's average rate (`carbon_intensity_hourly`, `eia930:ERCO`, `intensity_demand`);
  - the marginal rate (`epa_avert_marginal_co2_hourly`, `avert:texas`, by month and local standard hour, as
    `warehouse/derived/battery_carbon_marginal.py` does);
  - the waits to connect: Berkeley Lab's request-to-operation durations for ERCOT
    (`interconnection_durations_summary`), labelled as generators' requests, not loads';
  - ERCOT's own large load status report (`ercot_large_load_status`).

  `large_load_waits` is internal (the method note: "not measured here" for Texas), so the run does not read it.
- 22:00 `erw/private/large.py` and `python -m erw.private large`: the large-load run. Per interval: the hub's price
  (the meter run's rule); the contract by the terms in force at the interval's start (`contract_price` and
  `contract_share`; `contract_mw` is not read and the answer says so); the CO2 at the hour's average rate and at
  AVERT's rate for the interval's month and local standard hour. It sums over the intervals that hold each part, and
  counts the rest by month. Beside these, the waits as written: Berkeley Lab's newest year with a median, and ERCOT's
  newest report. The answer says that neither is a load's wait. It writes CSV files, `replicate.py` (standard library)
  and `replicate.do` (Stata; not run, none here). The fixtures are written by
  `package/tests/fixtures/private/make_fixtures_large.py`.
- 22:08 `package/tests/test_private_large.py`: 19 tests, against a calculation by hand from the fixtures' rules. The
  gate's `tests/test_session24003_private.py` runs it, holds `large.py` to the seal and the license mark, and lets the
  second fixture maker stand in the fixture folder. Two faults fixed on the way: the word "requests" in the module (the
  seal test forbids the library's name) and the maker's name (the gate's fixture rule). Ten package files: Python
  3.12.10 444 passed, 66 skipped; Python 3.14.7 456 passed, 54 skipped; the gate's test OK on both.
- 22:08 Trial on the five real tables, read-only from `C:\Users\Shared\Documents\erw\warehouse\output`, with the
  made-up load and contract. Every command exits 0; `replicate.py` gives 4085 of 4085. Both rates of all 288 intervals
  match exactly, against the battery tab's own AVERT reader (`warehouse/derived/battery_carbon_marginal.py`,
  `profile()`) and the hourly table read apart from the package (`runs/c906/check_large_real.py`). The real AVERT
  table fills all 288 cells. No figure is written: the load is the fixture.
- 22:12 The method note (section 5 "The large-load run", sections 7 and 9), the how-to and the package README. The
  meter run's first run on the real table is now said there too. The doc-reading tests: 236 OK. 62 files against
  main, none of `scripts/scv_freeze.py files`; `check` exit 0.
- 22:15 Row C906-2 for chain 900 in `docs/state/landing_request_window1.md` on `wip/c906-large-load` (after C906-1;
  the branch carries C906-1's commits, and lands after it). The review page: Part C's bullets and question 2.
- 22:16 Part D begins in `erw-w2`, on a new branch `wip/c906-thesis-ready` from `origin/main` (C905-1 has landed, and
  main untracks the ten bytecode files chain 900's note named, so the old branch is left as it stands).
- 22:21 Part D (`f3e2789f5`, `docs/state/c906/ready/`, `runs/c906/ready_series.py`): the nine niches the fit check
  passes, each with the series a run offers its writer (`series_offered.csv` and the writer's text word for word,
  `series_offered.txt`) and the charts read again from today's tables (20 ERW charts, each Python file run, all the same
  values as chain 905's build of 13:00; geothermal's EIA API chart copied, not asked again). The offered list is run.py's
  own block, with the small call for the series' words replaced by the run's answer when that call fails. Checked apart
  (`runs/c906/check_offered.py`): `execute_market` itself, with a stand-in that refuses every call and stops at the first
  research call, gives the same list in all nine. What a run still needs: its writer, the small call, and research. Events
  stores exist for three (LNG, time to connect, curtailment); six have none.
- 22:28 Part D's titles (`ec8895eca`, `350bcde22`): the own series of five niches the fit check passes (RNG, EV, pellets,
  uranium, geothermal) titled in the publisher's own words (each row's node, each table's header) in `series.py`'s
  `TITLE_WORDS`: no more "rins generated, d3" or "price purchased total, United States" in the writer's list. A title
  also feeds the word match for neighbour series, so the pellet plants are "facilities", EIA's word: "plants" had
  matched "power plants" and moved a neighbour into time to connect's list.
  `tests/test_session22108_titles.py`.
- 22:35 Part D's sentences (`b7e298064`, `881beb389`): each ready chart now carries the sentence a run writes in code
  from it (run.py `series_sentence`, the series as `sr.pull` gives it). Building them showed "532,547 MMcf in 1
  September 2026" for every monthly series, "2.734 pct", and "50 in 1 January 2025" for CAISO's yearly queue counts.
  The catalog gave the queues' snapshot table's yearly rows the table's interval `;P1Y`. Mended: a monthly value is
  written as its month, a unit code in words, and those rows read as years. 9 tests; 61 thesis test files: 1079
  passed, 11 skipped. The lists were rebuilt and checked again: all nine the same, no chart value changed (the
  queue charts' Python files now keep 30 values, a yearly series', where they kept 240; each holds 20).
- 22:36 Row C906-3 for chain 900 (`wip/c906-thesis-ready` at `881beb389`): 130 files against main, none frozen,
  none under `site/`, none shared with C906-1 or C906-2. Landing-file tests: OK.
- For Samuel's read, not mended: D3 RINs (the RNG niche's first chart) read 135,891,289 in August 2026 and
  16,423,338 in September 2026, the newest month of EPA's file. D6 in the same file falls by about 8%. The table's
  own header says "the latest year is partial, and EPA's figures change when reports are corrected". A run would draw
  September and, if the writer did not state it, write that it fell from 114,289,372 in September 2025. Only one EPA
  file is kept on the data machine, so the ERW's own data cannot show how a month grows after its first report.
- 22:41 Part D (`c54b6f83e`, `085284c26`): the ready charts' newest values against the one before and a year earlier
  (`runs/c906/newest_values.py`): one marked, D3 (question 4). The writer's "What the tables hold" lines were empty in
  the ready build (no `TABLE_DIR` set; set now as run.py's main sets it, and the build stops on an empty line). With
  them filled, a fault of the run: a table rebuilt from the ERW archive was described to the writer by the restore's
  note ("Rebuilt from the ERW archive by warehouse/restore_tables.py ..."), not its own header. 106 of the data
  machine's 734 tables open so, the LCFS credit price among them. `table_about` now skips the note; test 10 of
  `tests/test_session22108_titles.py`; 61 thesis test files: 1080 passed. Rebuilt and checked again: nine the same.
  Row C906-3 brought to `085284c26` (138 files).
- 22:44 Part D (`bade08641`): for the three ready niches with an events store, `events_offered.txt`, the block of the
  year's events a run would give its writer today, made by the run's own functions in its order
  (`runs/c906/ready_events.py`; a researcher made without a client numbers the sources). LNG offers 28 of 28,
  time to connect 20 of 28 (today's rules leave eight out), curtailment 18 of 18. One event each of LNG and time to
  connect leaves the year's window by 1 January 2027.
- 22:44 Part D (`runs/c906/fit_on_day.py`): the fit check on 1 January 2027 on today's tables, with no row added. The
  nine still fit, each with the same drawable series; the five refused stay refused.
- 22:47 Part D (`runs/c906/override_effect.py`): the ready charts read three tables from chain 905's corrected copies
  (`runs/c875/tables`), as its runs did. Of the nine niches only time to connect uses one: Berkeley Lab's median months
  from request to operation (row 58 of `docs/state/landing_request_window2.md`, a table fix for window 1, not
  landed). A run started from the site sets no override and reads the warehouse's own table. For 2025 that gives 65.3
  months, up from 61.4, where Berkeley Lab's own table gives 60.82, down from 62.71: the year's direction reverses.
  The niche's README says so.
- 22:51 Part D: each ready chart's own Python file (`chart_N.py`, the table alone, no ERW code), run on its table
  (the corrected copy where the chart reads one): the 20 ERW charts give their `chart_N.csv` byte for byte. Geothermal's
  first chart reads EIA's API and needs a key, so it was not run (no request).
- 22:48 to 23:11 The whole suite on the Part C branch merged with main (`scripts/suite_gate.py` in this folder, no
  key in its environment): 17 failing of 13371. The same 17 fail on main itself in this folder
  (`runs/c906/fail_mods_main.out`, the 15 modules alone: 181 tests, 17 failures). They are this folder's site setup
  (node tests, pages drawn from its own site data), and none reads a file the branch changes. One of them rewrote two
  tracked files under `replication/problem_sets/` from the local page data, as it is known to; both were put back.
- 23:14 Part D (`thesis-ready` head): each ready niche's chart values in one long table, `series_values.csv` (chart,
  series id, title, unit, period, value), checked equal to every `chart_N.csv`. `runs/c906/repro_charts.py` is now on
  the branch, and the index README names it.
- 23:16 The three rows' branches combine cleanly (`git merge-tree`, no checkout): C906-1 is inside C906-2, and
  C906-3 merges with either. The thesis branch at `2bfb41bdb`: 166 files against main, none frozen, none under `site/`.
  The whole suite on it started at 23:15 (`runs/c906/full_suite_d.out`).
- 23:38 The whole suite on the thesis branch (`2bfb41bdb`): 17 failing of 13372, the same 17 names as on main in
  this folder. Row C906-3 updated with it and the branch's file count.
- 23:41 Part D: `docs/state/c906/ready/run_commands.md` (`runs/c906/run_commands.py`), each ready niche's run command
  as text: chain 905's run script with the niche and geography of its ready list and its events store where one
  exists. Nothing run.
- 23:47 Part A, a sixth relative (`a83fbed8f` on `wip/c906-private-ready`): `_posixshmem.shm_open` and
  `shm_unlink` (Linux and macOS). `multiprocessing.shared_memory` makes a block by name with them; on Linux the block
  is a file under `/dev/shm` that outlives the run, and no event of the hook names it. The method note had said
  memory shared by name makes no file. Now in `PAST_THE_HOOK`, refused while a seal is open. Two tests: a stand-in
  module, refused and put back on every system (it fails without the mend), and the real call on Linux and macOS
  (the gate's to run). Python 3.14, 439 passed; 3.12, 427 passed; the note's readers 236 OK.
- 23:51 Merged into `wip/c906-large-load` (`5b12abe3d`, no conflict): 3.14, 457 passed; 3.12, 445 passed; the
  note's readers 236 OK in window 2's folder, renderer run included. Rows C906-1 and C906-2 name the new heads.
- 00:00 (15 December) Part A, a seventh relative (`2483f572a` on `wip/c906-private-ready`), on Windows: a path
  that names another machine. `runs/c906/probe_unc.py` at `\\127.0.0.1\...` (this machine's own file sharing):
  a read and a listing went through a seal to it, and judging a write resolved the path, over the network, before
  refusing. Now refused in `open`, `_winapi.CreateFile`, the path events and the listing events, from the path's
  text before anything resolves it. Not seen, and said in the note: a stat of one, a folder already mounted.
  `docs/private_data.md`: keep the workspace on the machine's own disk. Two tests, both failing without the mend.
  3.14, 441 passed; 3.12, 429 passed; the documents' readers 245 OK.
- 00:02 Merged into `wip/c906-large-load` (`6d3136274`, no conflict): 3.14, 459 passed; 3.12, 447 passed; the
  note's readers 236 OK. Rows C906-1 and C906-2 name the new heads.
- 00:04 On C906-2's head (`fad08e4c2`, C906-1 inside it): the nine repository test modules that touch the private
  package or its documents (177, 181, 233, 24003, 5162, 5170, 5173, 72, 90), 179 tests OK. The whole suite again,
  from 00:04, since its last run predates the two seal mends.
- 00:25 The whole suite on `fad08e4c2` (C906-2 with both seal mends): 18 failing of 13371. Seventeen are this
  folder's site setup, as on main. The eighteenth, `test_session408` (`/digest/[date]`), fails on main itself since
  00:00 UTC: the newest Digest (12 November) left `check-values.mjs`'s 33-day window, so the route has no address.
  Chain 910 found it at 00:08 and mends the test (C910-F10, `ddd464098` on `wip/c910-research-land-no8`). Until
  that lands, every gate on main fails it.
- 00:28 The method note's table of tests names the network-path test (`0e5bd3753` on C906-1, merged into C906-2
  as `11888dd7b`; its readers OK). Rows C906-1 and C906-2 name those heads and the suite's result.
- 00:30 Part D (`75ef517b1`): the index README points to `run_commands.md` and the events blocks. The ready folders
  were rebuilt on 15 December: only the build date in headers changed, and every check is the same (series lists 9
  of 9, charts 20 of 20). Row C906-3's later commits still touch only `docs/state/c906` and `runs/c906`.
- 01:20 Session 22112 (sessions 22112 to 22129 checked free on every branch's commit messages and main's files).
  Resumed from the line above on `origin/wip/c906-large-load` (`78783719f`). Parts C and D stand as rows C906-2 and
  C906-3; what is left of them needs Linux (C906-1's gate) or the key (1 January 2027). The third private decision
  begins on a new branch, `wip/c906-battery-revenue`, from C906-2's head; the documents go on it from here.
- 01:27 (`76e78b913`) A fifth kind, `statements`: a battery's statement lines, one row an interval (`start`,
  `discharged_mwh`, `charged_mwh`, `energy_usd`; optional `as_usd` and the MW held in each of five services). The
  meter kind's time reading is now one function both kinds call (`_interval_times`); `read_public_rows` takes several
  entities in one pass. The meter, intake and large-load tests: 106 passed.
- 01:31 (`6d5d123a9`) `erw/private/revenue.py`, `python -m erw.private revenue --label L --node POINT`: the owner's
  statements beside the real-time price of the battery's own settlement point and of the hub
  (`ercot_rtm_node_prices`, both `public`), the held MW at the day-ahead clearing price of each service
  (`ercot_as_prices`, `public`), and the CO2 moved at the hour's average rate and AVERT's marginal rate (the
  large-load run's two tables), with the battery tab's sign (avoided positive) and its rule for days: a local day
  with a charge or discharge in an hour without the average rate is left out whole and named. The statements less the
  point's price is stated and not split. CSV files, `replicate.py` (standard library) and `replicate.do` (Stata, not
  run: none here).
- 01:33 (`454839656`) The fixtures (`make_fixtures_revenue.py`): a made-up battery over three July days, a made-up
  point's and hub's prices with one quarter left out, made-up Regulation Up prices with one hour left out; the day
  with the average rate's missing hour is a charging day. A smoke run: the replication matches every figure.
- 01:34 (`c7a007a27`) `package/tests/test_private_revenue.py`, 17 tests against a calculation by hand from the
  fixtures' rules: each sum, what each interval and day is left out of, the statements kind's typing and its seven
  refusals, the run's refusals (no state, another place, a node not written as ERCOT writes it, an unknown hub, the
  hub as the node, a node the copy lacks, a profile held in part, each missing copy), a leak stopped, the path under
  the test's own watch, and the replication failing when a sum, an interval's CO2 or ancillary figure, or a day left
  out is changed by hand. Python 3.14: the package's tests 569 passed (exit 0). Python 3.12.10: the eleven private
  files 464 passed (exit 0); the whole package folder on 3.12 fails only `test_codebook_api.py`'s three tests, for
  want of `yaml` in that scratch venv.
- 01:38 (`dd18932d3`) The gate's `tests/test_session24003_private.py` runs the new file, holds `revenue.py` to the
  seal and the license mark, admits the third fixture maker: OK (9 tests).
- 01:39 (`ca45c6589`) On the real tables, read-only from the data machine's copies, at a storage resource's real
  settlement point (`ADL_RN`) with a made-up battery's statements for 1 to 3 October 2026
  (`runs/c906/trial_revenue_real.sh`): every command exits 0; `replicate.py` matches every figure;
  `runs/c906/check_revenue_real.py` (pandas and the battery tab's own AVERT profile, no `erw.private`) gives the same
  point and hub prices, Regulation Up prices and both rates for all 288 intervals (largest difference 1.1e-13 kg).
  No figure is written: the statements are made up.
- 01:44 (`9c9535e4a`) The method. A first draft in the open note `docs/methods/private_data.md` failed two tests:
  that note may name no battery or storage word (the ruling of 4 December: a reviewer may not open such a page).
  The run's method is now `docs/methods/private_data_battery.md`, section 6 (shut by its name, as the customer
  battery run's note is); the open note names the fifth kind in neutral words and points there. The how-to
  (`docs/private_data.md`) and the package README. The 14 modules that read the method notes and the private
  documents: 378 OK (`test_session177` left out: it reads an archive report this sparse worktree lacks).
- 01:45 The whole suite on the branch at `9c9535e4a` (a fast-forward of main `0850d15cd`), in window 2's folder on a
  local branch `wip/c906-rev-suite` (`scripts/suite_gate.py`, `runs/c906/full_suite_e.out`).
- 01:47 Session 22114, Part C goes on, on `wip/c906-large-block` (from the battery branch's head `e4f128083`, so it
  carries C906-4). The large-load run's answer said "a block of fixed megawatts is not modeled" and did not read
  `contract_mw`. Now it reads it as a fixed block: the block's energy at the contract's price, the load's energy
  above it bought and below it sold at the hub's price in the same interval (`0c1f95e61`). Each interval gains three
  figures, the sums eleven, the month table two columns; `replicate.py` and `replicate.do` make them again. Terms
  without `contract_mw` leave the block empty, and the answer says so. `test_private_large.py`: 21 tests, the
  fixture's 60 MW block against its 50 MW load worked by hand.
- 01:52 (`1032e29e3`) The open note's large-load section and the how-to, in neutral words: 378 OK.
- 01:53 (`e09c04868`) On the real hub table with the made-up fixture load: every command exits 0, `replicate.py`
  4971 of 4971, and `runs/c906/check_block_real.py` (pandas, no `erw.private`) gives each interval's block figure
  and the nine sums again, largest difference 0 USD. No figure is written.
- 01:56 Python 3.12: the eleven private files 466 passed; 3.14: the package's tests 571 passed; 24003 OK.
- 02:07 The whole suite on C906-4 (`9c9535e4a`): 18 failing of 13371, the same 18 names as on C906-2's head (the
  folder's 17 and main's own `test_session408`; `runs/c906/full_suite_e_names.txt`). Rows C906-4 and C906-5 for
  chain 900 (`a376e5703`); the landing file's nine readers, 139 OK.

## To finish

For chain 900 (this window lands nothing):

1. Row C906-1, `wip/c906-private-ready`: gate on Linux (no WSL or container here). The 27 sweep lines for Linux and
   macOS have their first run there.
2. Row C906-2, `wip/c906-large-load`: after C906-1 (it carries C906-1's commits).
3. Row C906-3, `wip/c906-thesis-ready`: alone or after C906-2 (no file in common).
4. Row C906-4, `wip/c906-battery-revenue`: after C906-2 (it carries C906-1's and C906-2's commits).
5. Row C906-5, `wip/c906-large-block`: after C906-4 (it carries it). Rows C906-4 and C906-5, this file's newest
   lines and the review page's Part E are on `wip/c906-large-block`, the newest branch of this window.

For Samuel: questions 1 to 6 on `docs/reviews/review-2026-12-14-window2-private.md`.

When the key returns (1 January 2027), a run of a ready niche is the run of `runs/c905/run_local.sh`, one line a
niche in `docs/state/c906/ready/run_commands.md` (on `wip/c906-thesis-ready`). That means:
- with `THESIS_TABLE_OVER=C:/Users/Shared/Documents/erw-w2/runs/c875/tables` until row 58 of window 2's landing file
  lands (only time to connect reads that table);
- `--niche` and `--geography` as `docs/state/c906/ready/NN_key/series_offered.txt` names them in its first line;
- for LNG, time to connect and curtailment, `--events-from runs/c905/events/events_<niche>-<geography>.json`;
- a new spend ledger and cap for the new chain.

The writer's list and the charts are in the niche's folder. The list was built without the small words call; the run
makes that call itself.
