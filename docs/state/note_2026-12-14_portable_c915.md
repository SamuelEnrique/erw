# Chain 915, the portable laptop: the private data path (note)

Energy Research Warehouse (ERW). Kept current; newest state first. Sessions 24000 to 24011. Started 11:04 UTC on 14 December 2026; stop 21:04 UTC. Model spend: USD 0 (no model API called). Step by step: `docs/state/progress_c915.md`. For Samuel in short bullets: `docs/reviews/review-2026-12-14-private.md`.

## Where it stands (13:59 UTC)

- **Parts A to D are built, tested and pushed** on `wip/c915-private-data`. Nothing is on main. No frozen file is touched (`scripts/scv_freeze.py files`, 339 lines, 0 in common with the branch's 40 files), no page, no table, no workflow.
- **The landing row is C915-1**, the last section of `docs/state/landing_request_window1.md`, for chain 900. State: requested, can wait. Code and method notes as of `f91f8da6f`, with `origin/main` merged in at `fa96d89a0` (chain 900's second landing).
- **The row is on the branch, not on main** (this chain's rule: branches only). Window 1 does not see it in its own file. To read it: `git show origin/wip/c915-private-data:docs/state/landing_request_window1.md`. Question 4 of the review page asks whether a session should put the section on main.
- **The whole suite did not finish on this laptop.** Run on `215376061`, Claude Code stopped it for low memory at about 12:29 UTC: 17 of 46 processes had ended, all OK, 5,180 tests. It was not started again (the harness says not to, unasked).
- **Run in its place on `f91f8da6f`:** the eight package test files (349 tests, 343 pass, 6 skipped; on a copy with CRLF line endings 342 pass, 7 skipped); the gate's own test, the 57 other modules that read the method notes, the reviewer rule, the site's file lists or the landing files (21 of them from the part of the suite that had not been reached) and the eight test modules chain 900's second landing added or changed: 1,078 tests OK, 21 skipped. The rest of the suite from `test_session17090` on is the gate's to run.
- **Nothing here has run on Linux**, where the gate runs (see "Not done").

## To finish (for window 1, or a later session)

1. Land the row: a `task/` branch from `wip/c915-private-data`, with rule 8's snapshot before and after. Expected differences on the 29 pages: none.
2. If the gate fails in `package/tests/test_private_seal_sweep.py` with "went through a seal": that call writes past the seal on Linux. Add its audit event to `PATH_EVENTS`, or its name to `PAST_THE_HOOK`, in `package/src/erw/private/seal.py`. Do not skip the try.
3. The meter run's first run on the real table, on a machine that holds `warehouse/output/ercot_all_hub_prices_history.csv` (the fixture meter stands in for a meter; its answer says it is made up):

```
python -m erw.private init
python -m erw.private add package/tests/fixtures/private/fixture_meter.csv --label try --kind meter --tz America/Chicago --state TX
python -m erw.private pull ercot_all_hub_prices_history --from-file warehouse/output/ercot_all_hub_prices_history.csv --start 2026-06-01
python -m erw.private meter --label try
```

4. If Samuel wants the whole suite on this laptop: in a clean worktree at the branch head, with no build, server or browser running, in PowerShell `$env:ERW_LOCK_EXEMPT = "1"`, then `..\erw\.venv\Scripts\python.exe scripts\suite_batches.py --batch 40` with its output to a file and the exit code read.

## What was built

`package/src/erw/private/`, eleven files, on top of row 77's own-file check (`erw/ownfile.py`):

- `workspace.py`: one folder outside any repository and any synced folder (refused inside either, at `init` and at every later call).
- `intake.py`, `shapes.py`: a reader's bills, meter intervals and terms typed as `series`; a file already in a standard shape (`series`, `entities`, `events`) checked and stamped. Every row: `source`, `retrieved_at`, `x_license` = `private`. A file that says of itself that it is made up is typed into a table that keeps one fixed line saying so (session 24007).
- `public.py`: `pull`, the one step with a connection. A table's name and at most two dates; public tables only; never opens the private folder. From a file already on the machine it opens no connection, keeps the rows of the dates asked and copies a long file in pieces (session 24008). A scale trial in the scratch folder, on 3,141,360 invented rows in the long table's shape: placed whole in 23.5 seconds with 206 MB held at the most, and the meter run on that copy in 6.7 seconds with 156 MB. Before, a tenth of that file took 216 MB.
- `run.py`, `load.py`, `meter.py`: four sealed runs.
  - Bills beside the state's retail price and, in Texas, ERCOT's hub price.
  - The customer battery tool's arithmetic on the reader's terms and meter.
  - A flat load's last twelve whole months at the hub beside the reader's contract (the Datacenters page's contract arithmetic).
  - A meter's intervals at ERCOT's hub price for each 15-minute interval, beside the same energy spread evenly (session 24006).
  - An answer made from made-up files says so in its third line and in `run.json`: a trial on the repository's example files cannot be read as a result.
- `replication.py`: the Python and Stata files each run writes beside its answer and CSVs.
- `seal.py`: an audit hook. While a run is open, a connection, a socket made, a second program, a write outside the workspace (the registry and the system log included), a database opened or a call through `ctypes` raises before it happens.
- `__main__.py`: `python -m erw.private init | check | add | pull | bills | battery | load | meter | list`.

**Two holes in the seal, found on this laptop and closed.** No run of the package used either.

- Session 24010. On Windows, an asyncio loop made before the seal opened a new connection inside it through the `_overlapped` module, which raises no `socket.connect` event: a listener on this laptop (loopback, nothing left the machine) received the bytes. The seal now stops a socket being made at all, and opens no database (a database writes where its statements say).
- Session 24011. `shutil.copy2` and `Path.copy` copied a file out of a sealed workspace on Windows, through `_winapi.CopyFile2`, an event the seal had not listed. The seal's own tests had tried `shutil.copy`, which goes another way.
- So `package/tests/test_private_seal_sweep.py` was written: 94 ways a Python process writes, changes or removes something on disk, each tried in a seal and, where safe, again with none, so that each try is real. With the event taken out of the list the sweep fails on the four calls that go that way.
- Calls that raise no audit event at all (Windows' `_overlapped`, `dbm`, `os.mkfifo` and `os.mknod`, `readline`'s history) are replaced by a refusal while a seal is open. The way is held by a test on a module made up for it.
- Not stopped, and said in the method note: a named memory map, a shared memory block, an anonymous pipe (memory of the same machine: no file, no connection).

**A lock in the gate** (session 24009): `tests/test_session24003_private.py` stops a landing when a tracked `.csv`, `.tsv`, `.txt` or `.json` file is a typed private table, a private answer, a run's manifest or rows marked `private`. It stops a landing, not a push.

**Tests**: `package/tests/test_private_intake.py`, `test_private_seal.py`, `test_private_run.py`, `test_private_load.py`, `test_private_meter.py`, `test_private_madeup.py`, `test_private_pull.py`, `test_private_seal_sweep.py`: 349 tests, 343 pass, 6 skipped on Windows (five calls of the sweep that are not on Windows or need a package not installed, and a symbolic link this account may not make; a junction stands in for it). `tests/test_session24003_private.py` runs them in the gate (9 tests of its own).

**Fixtures**: `package/tests/fixtures/private/`, ten CSV files and their maker, each named `fixture_...` and saying so in its first line. Invented, not data.

**Documents**: `docs/private_data.md` (how to), `docs/methods/private_data.md` (every rule), `docs/methods/private_data_battery.md` (the battery run, apart, because a reviewer can open any note whose name does not shut it), the review page, a section of `package/README.md`.

## Decisions made without asking

1. **The wholesale side is ERCOT only.** `cost_of_power_monthly` and the all-grid hub tables carry the verdict `license needed`. A private run reads public tables only. `ercot_peak_premium_monthly` and `ercot_all_hub_prices_history` are public. For another place the wholesale column is empty and says why; the load run and the meter run are refused with the reason.
2. **Two differences from the validator**, both stated in the check's report: a private `events` row, and a row of a private `entities` table, may leave `source_url` empty.
3. **The seal is named for what it is**: an audit hook, not a sandbox. The documents send a reader who wants a wall the code cannot touch to airplane mode.
4. **A missing number is refused, not assumed**, except the values the two tools themselves start filled (the battery tool's 4 hours, 21 days, 86 percent; the Datacenters page's 100 MW), each marked in the answer.
5. **A month held in part is never used**, and nothing is carried over from another month, sector or place. A meter interval without every price inside it is counted and left out.
6. **The battery run's note is a second file**, `private_data_battery.md`: the reviewer rule of 4 December shuts a note by its name, and the path's own note names no battery.
7. **A line of the first answer was taken out**: it stated EIA's publication delay, which no table gave.
8. **The gate gets a test of its own**, since it collects `tests/` alone and no workflow runs the package's other test files.
9. **Inside a seal no socket is made and no database is opened at all**, not only those that reach outside: the hook cannot read where either goes afterwards. A program that keeps a loop or a database of its own busy on another thread while a private run is open would see that work refused until the run ends. The command line is a process of its own, where there is none.
10. **Off Windows the sweep passes over a call that fails for a reason of its own** (no display for a clipboard, no right to make a node), since this laptop cannot see those reasons. What holds everywhere: no call goes through a seal, and none changes anything outside.
11. **The landing file's merges.** Main was merged in five times. Twice another window had added a section to the end of `landing_request_window1.md` and the merge stopped on it: main's file was taken whole and this chain's section put after it, so against main the file differs by this section alone (8 lines added, none taken away).
12. **The row stays on the branch.** See "Where it stands".

## Not done, and why

- **No Linux run.** The gate's Linux is the first to run the symbolic-link test and the sweep. A call that goes through a seal there fails the gate; that is a hole to close (step 2 above).
- **The meter run has not read the real interval table.** `ercot_all_hub_prices_history` is public, but it is not in the live set or a released Redivis version, and this laptop holds no copy: `pull` with `--backend redivis` answered that it knows no such table. The run is tested on a fixture written from the table's variables file (step 3 above).
- **Stata was not run.** There is none on this laptop. Each `.do` file says so in its first lines. The bills file was proofread and one fault mended (it computed in single precision against asserts of five decimals).
- **No real utility export was read**, and no real bill. The Green Button reader is tested on two made-up layouts.
- **`docs/methods/packages.md` and `package/llms.txt` do not name `erw.private`** (the three packages' one specification, and a generated file: not this window's).
- **The warehouse's validator, uploader and loader do not refuse `License: private`** (question 3 of the review page). The gate's lock above stands in for now.
- **A large load that turns off or moves its energy in answer to the price** is not built. The load run is a flat load's; the meter run prices what a meter recorded.

## Seen, not this window's

- Main tracks ten Python bytecode files since chain 900's second landing: nine under `warehouse/thesis/__pycache__/` and one under `warehouse/thesis/eval/__pycache__/` (commit `38f8f3dff`, window 2). A test run on this laptop rewrites them, so they show as changed in any worktree after its tests. This session restored its worktree's copies and committed none. Whether they should be untracked is window 2's or Samuel's to say.

## Left on the laptop

- Worktree: `C:\Users\lossa\Documents\erw-c915` (the branch). The second one made for the suite, `erw-c915-suite`, was removed at 12:37 UTC.
- The main folder is at `origin/main` as of 11:04 UTC, detached. Its two untracked files of 4 and 10 December (`docs/reviews/scv-2026-12-04/first-visit.md` and folder) are as found.
- No workspace was made in the home folder. The trials used the session's scratch folder, with fixture files and the real public tables; their figures are written nowhere. The scale trial's two large files were deleted at 13:23 UTC.
- Two memory files of this laptop's Claude Code were extended (the landing row's merges; the suite and the sweep).
