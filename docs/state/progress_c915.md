# Chain 915 progress (portable-laptop, code role, one window, sessions 24000 to 24999)

One line a step, newest last. Times UTC. Model spend: USD 0 (no model API called).

Goal: the private data path. A customer's own file used beside the public record without leaving the customer's
machine, built on row 77 (the `erw` package's own-file check, `package/src/erw/ownfile.py`).

Branch: `wip/c915-private-data`, cut from `origin/main` at `1337b9875`, in the worktree `erw-c915`. Nothing is pushed
to main by this chain. What must land is a row for chain 900.

Stop: 21:04 UTC on 14 December 2026 (ten hours from the start at 11:04 UTC).

## Start (session 24000)

- 11:04 Start. Main folder moved to `origin/main` (`1337b9875`). Left as found, not mine: `docs/reviews/scv-2026-12-04/first-visit.md` and its folder, untracked in the main folder since 4 and 10 December. A line-ending-only change to `site/data/policy/paused.json` was put back.
- 11:06 The rules read: chain 840's file, and through it 820 and 800. No file `REVIEW_FREEZE` (`scripts/freeze.py status`: exit 0); the reviewer pages' freeze of chain 820 holds to the end of 20 December (UTC) and this chain changes no file it lists. Chain 900 (window 1, desktop) is read on `origin/wip/c900-notes`.
- 11:08 Sessions 24000 to 24999 checked free: no commit, branch or queue file on origin names one.
- 11:09 Power: the laptop reports it is on battery (90 percent) with sleep after 3 minutes on battery, never on mains. Not changed (the owner's setting). Every step is committed and pushed so that a sleep or the weekly limit loses nothing.
- 11:11 Row 77 read: it landed on 10 December (`2802129b5`). `ownfile.py` checks the series shape only and writes nothing.

## The plan

- Part A (session 24001): `package/src/erw/private.py`, a workspace outside any repository; bills, interval meter data and a contract's terms typed by stated rules; files already in a standard shape (series, entities, events) checked and stamped; every row with `source`, `retrieved_at` and the license `private`.
- Part B (session 24002): one sealed run. Bills beside `eia_retail_electricity_prices` and `cost_of_power_monthly` for the place and months; the customer battery's arithmetic (`docs/methods/battery_customer.md`) with the contract's terms and the meter's peak in place of the typed fields. The answer, its CSV, a Python file and a Stata file written inside the workspace.
- Part C (session 24003): the seal (no connection, no write outside the workspace while a run is open) and tests that fail on either.
- Part D (session 24004): `docs/private_data.md`, `docs/methods/private_data.md`, the review page `docs/reviews/review-2026-12-14-private.md`, the note.

## Steps

- 11:17 Part A built and pushed (`26e35ebac`): `package/src/erw/private/` (a folder, not the one file the plan named): `workspace.py`, `shapes.py`, `intake.py`, `seal.py`. A workspace is refused inside a repository or a synced folder. Fixtures, named as fixtures, in `package/tests/fixtures/private/`.
- 11:20 A change to the plan, found by reading the license of each table: `cost_of_power_monthly` and the all-grid hub tables are held (license needed), so the run does not read them. The wholesale side is `ercot_peak_premium_monthly` (public), for Texas only; another place gets the retail side and the reason in words.
- 11:27 Part B built and pushed (`718059a37`): `public.py` (the one step with a connection, public tables only), `run.py` (the bills run and the battery run, both sealed), `replication.py` (the Python and Stata files each run writes), `__main__.py` (the command line).
- 11:32 Part C pushed (`3457f764d`): `package/tests/test_private_intake.py` 63 passed; `test_private_seal.py` 23 passed, 1 skipped (a symbolic link this Windows account may not make).
- 11:34 The runs' tests pushed (`7abe9ef39`): `test_private_run.py` 20 passed.
- 11:36 A trial outside the repository (the session's scratch folder): the two public tables pulled from the live set (114,946 and 31,080 rows), the fixture bills typed, the bills run made in 2.2 seconds, its `replicate.py` 48 of 48. One bill's retail and wholesale price worked by hand from the pulled rows: both agree. The trial's figures mix invented bills with real prices and are written nowhere.
- 11:43 Part D pushed (`a643a906b`): `docs/private_data.md` (the how-to), `docs/methods/private_data.md` and, apart from it, `docs/methods/private_data_battery.md`. Why two notes: every file of `docs/methods` is a page a reviewer can open unless `site/lib/reviewer.ts` shuts it by its name (ruling of 4 December), so the path's note names no battery and the battery run's note carries the word in its name. The answer no longer states EIA's delay (no table gave it). A pull the backend cannot give is now a refusal in words, not a traceback.
- 11:47 The gate's own test pushed (`1596d2eff`): `tests/test_session24003_private.py` runs the package's private tests on the checkout's code, since the gate collects `tests/` alone. The package README names `erw.private`. The whole suite started on a clean second worktree at that head (`erw-c915-suite`), in batches of 40, as the gate runs it.
- 11:50 The review page pushed (`057503115`): `docs/reviews/review-2026-12-14-private.md`.
- 11:53 Pushed (`10dc0767c`): the bills Stata file proofread and set to double precision (its asserts compare to five decimals; a float would have failed them; still not run, no Stata here); a second export layout tested (the unit in the column's name, a cost column, dates month first).
- 12:00 Session 24005, the load run, pushed (`d28f022ec`): `package/src/erw/private/load.py`, `python -m erw.private load`. A flat load's last twelve whole months at ERCOT's hub price beside the same months on the reader's contract (the Datacenters page's contract arithmetic, `site/lib/datacenter.ts` `contractResult`). Texas only; a missing price or share refused; twelve whole months in a row or refused. One trial with the real public table and the fixture contract: one month worked by hand agrees; written nowhere.
- 12:02 The four test files run on a copy with CRLF line endings, as a Windows checkout holds them (`git archive` of the head): one test assumed a clone and is mended; 128 passed, 2 skipped there (the two that need a clone or a link).
- 12:05 The first whole-suite run was stopped unfinished (it stood on `1596d2eff`, three commits behind the branch; 11 batches had ended with no failure). `origin/main` merged into the branch (`861a10f0f`, chain 900's daily mend) and the suite started again at 12:06 on the merged head `215376061`, in the clean second worktree.
- 12:08 The note's first form pushed (`docs/state/note_2026-12-14_portable_c915.md`).
- 12:09 The seal also stops a process started by `multiprocessing` on Windows (`_winapi.CreateProcess`); the new files hold no form of text that only Python 3.12 or later reads (the gate runs 3.12, this laptop 3.14; checked with a script, the generated replication files too).
- 12:12 Pushed (`d3d6d09d4`): eight files typed as a spreadsheet saves them. One fault found and mended: empty columns to the right of the table were refused with every column named as appearing twice. Now a column with no name and no value, and empty rows at the end, are passed over; a refusal names the row's own line with blank lines counted.
- 12:16 Pushed (`015c89bb5`): the audit events of the three runs were counted (none is a `ctypes`, registry or system-log event), so inside a seal those are stopped too, with a named pipe and a write through `_winapi.CreateFile`. A Windows junction stands in for the link test this account may not make. The four test files: 138 tests, 137 pass, 1 skipped.
- 12:19 Pushed (`e4155a37c`): a run reads a public copy's own unit and converts nothing; a month held twice is refused; a row without a number is a month not held.
- 12:21 Pushed (`5ff027cc5`): a battery size typed as not-a-number is refused.
- 12:24 Pushed (`2c857e982`): `pull` checks that a start or an end is a date before anything is asked. The four test files: 140 tests, 139 pass, 1 skipped; on a CRLF copy 138 pass, 2 skipped.
- 12:29 The whole suite was stopped by Claude Code for low memory: 17 of 46 processes ended, all OK, 5,180 tests, on `215376061`. Not started again. Its clean worktree was removed at 12:37.
- 12:33 In its place, on `2c857e982`: the 22 modules the suite had not reached that read the method notes, the reviewer rule or the site's file lists, 270 tests OK; the 29 modules of the reviewer rule and the notes from the part that had run, 429 OK.
- 12:36 `origin/main` merged in again (`01950e859`, chain 900's AVERT tables) and the landing row pushed (`0738357af`): C915-1, the last section of `docs/state/landing_request_window1.md`. The nine tests that read the landing files: 139 OK.
- 12:38 The review page and the note brought up to this state.
- 12:46 Session 24006 (checked free), the meter run, pushed (`7fdc860d4`): `package/src/erw/private/meter.py`, `python -m erw.private meter`. A reader's meter intervals at ERCOT's hub price for each 15-minute interval (`ercot_all_hub_prices_history`, public), beside the same energy spread evenly. An interval the copy does not hold whole is counted, named and left out. A long copy is read in pieces. 16 tests; the calculation by hand is written out in the test file.
- 12:47 The real table could not be read here: `pull` through Redivis answered that it knows no such table, the live set does not hold it, and the laptop has no copy. The run is made on a fixture only, and every document says so.
- 12:51 Pushed (`843702d87`): the meter run in the method note, the how-to, the README, the review page and the note; the gate's test runs the fifth file. Five files: 156 tests, 155 pass, 1 skipped; the gate's test 7 OK; the 57 other modules that read the notes, the reviewer rule, the file lists and the landing files: 792 OK.
- 12:54 Row C915-1 brought up to that head and to four runs, in the same commit as these lines.
- 13:01 Session 24007 (checked free) pushed (`c726d06cd`): an answer made from made-up files says so in its third line and in `run.json`. A file says it of itself in its first line or a `#` line; the word in a row is not read. `package/tests/test_private_madeup.py`, 9 tests.
- 13:03 `origin/main` merged in at `8e8b34acd` (chain 900's documents; no file in common). Head `1da7a3df2`. 38 files against main; 0 on the reviewer freeze's list; `scripts/freeze.py status` exit 0.
- 13:05 On that head: six package files, 165 tests, 164 pass, 1 skipped; the gate's test and the 57 other modules, 799 OK.
- 13:06 Row C915-1, the note and the review page brought up to it, in the same commit as these lines.
- 13:10 A scale trial in the scratch folder (invented rows, the long table's shape and length): `pull --from-file` held a file whole in memory, 216 MB for a tenth of the table, and passed over `--start` in silence.
- 13:14 Session 24008 (checked free) pushed (`781cead98`): `pull --from-file` keeps the rows starting in [start, end) and copies a file over 64 MB in pieces. The whole trial file, 3,141,360 rows: 23.5 seconds, 206 MB at the most; the meter run on it 6.7 seconds, 156 MB. `package/tests/test_private_pull.py`, 10 tests.
- 13:17 Two more meter cases held by tests (`c702a436e`): a meter of power in kW, and the night the clocks go back (both hours of one o'clock kept, each at its own price).
- 13:19 `origin/main` merged in at `6802debef`. Window 2 had added a section to the end of `landing_request_window1.md`, so the merge stopped on that file: main's file taken whole, this chain's section put after it (against main: 8 lines added, none taken away). Head `2f3b91c2f`.
- 13:21 On that head: seven package files, 177 tests, 176 pass, 1 skipped; the gate's test and the 57 other modules, 799 OK.
- 13:22 Row C915-1, the note and the review page brought up to it, in the same commit as these lines.
- 13:26 Session 24009 (checked free) pushed (`f5e4b2835`): the gate's test stops a landing when a tracked data file is a reader's own (a typed table, an answer, a run's manifest, rows marked `private`). On this branch: none found among 28,251 tracked files. A second test makes a clone in a temporary folder and holds that each form is found.
- 13:27 The review page's five-minute trial run again as written, in a scratch workspace: each thing the page says the reader will see is there, and the answer's third line now says the bills are made up.
- 13:28 The seven package files on a CRLF copy of the head: 175 pass, 2 skipped.
- 13:29 Row C915-1 and the note brought up to `f5e4b2835`, in the same commit as these lines.
- 13:34 A hole in the seal, found with a listener on this laptop (loopback): on Windows an asyncio loop made before the seal opened a new connection inside it, and the bytes arrived. No run does this. Closed: no socket is made in a seal, no overlapped call, no database. Session 24010 (checked free), pushed (`285534f99`).
- 13:40 A second hole: `shutil.copy2` and `Path.copy` copied a file out of a sealed workspace on Windows (`_winapi.CopyFile2`). Closed. A sweep of 94 ways of writing written as a test file; on this laptop every one is stopped but memory shared by name and an anonymous pipe, which the note names. Session 24011 (checked free), pushed (`1f5a7c608`).
- 13:48 `origin/main` merged in at `fa96d89a0` (chain 900's second landing, 337 commits, 271 files). The landing file stopped the merge again; same answer: main's file whole, this chain's section after it. Head `f91f8da6f`.
- 13:53 On that head: eight package files, 349 tests, 343 pass, 6 skipped (CRLF copy: 342 and 7); the gate's test, the 57 other modules and the eight modules the landing added or changed, 1,078 OK.
- 13:55 Row C915-1 and the note brought up to it, in the same commit as these lines.
- 13:59 The review page read through as Samuel would and corrected: the row is on the branch and not on main, said at its top with the command that reads it (question 4 replaces the entity type question); pull's two dates; the Linux line; the suite line. The note rewritten into one clean form with a section "To finish". Main tracks ten bytecode files since window 2's commit 38f8f3dff: restored in this worktree, none committed, said in the note.
- 14:33 Session 24012 (checked free). A probe on the laptop's own address found that a logging handler which writes to a socket swallows the seal's stop (nothing sent; the call returns): PrivateRunLeak made a BaseException. A second sweep written, package/tests/test_private_seal_network.py, 41 ways of reaching another machine against a listener on 127.0.0.1, sealed and (34 of them) unsealed. Its first run hung: a name looked up through an asyncio loop inside a seal was stopped and the loop waited for ever on Windows, since session 24010 refused every overlapped operation. Mended: such an operation may read and nothing else. Mutation check on a copy: with the error an Exception again the sweep fails on the four logging handlers. Nine package files 420 passed, 6 skipped (426 tests); CRLF copy 418 passed, 8 skipped; the gate test 9 OK with the ninth file; gate test with the 57 and 8 other modules 1,078 OK, 21 skipped. Runs through the command line on the scratch workspaces: bills, load, meter exit 0. Code commit 359d2675d pushed; row C915-1, the note and the review page brought up.
