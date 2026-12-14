# Chain 915, the portable laptop: the private data path (note)

Energy Research Warehouse (ERW). Kept current; newest state first. Sessions 24000 to 24011. Started 11:04 UTC on 14 December 2026; stop 21:04 UTC. Model spend: USD 0 (no model API called). Step by step: `docs/state/progress_c915.md`. For Samuel in short bullets: `docs/reviews/review-2026-12-14-private.md`.

## Where it stands (13:55 UTC)

- **Parts A to D are built, tested and pushed** on `wip/c915-private-data`. Nothing is on main. No frozen file is touched (`scripts/scv_freeze.py files`, 0 in common), no page, no table, no workflow.
- **The landing row is written: C915-1**, the last section of `docs/state/landing_request_window1.md` on the branch (`origin/wip/c915-private-data`), for chain 900. State: requested, can wait. Code and method notes as of `f91f8da6f`; `origin/main` merged in at `fa96d89a0` (chain 900's second landing, 337 commits). The row was first written at 12:36 UTC for `2c857e982` and brought up at 12:54 (the meter run, session 24006) at 13:06 (the made-up line, session 24007) and at 13:22 (the copy from a file in pieces, session 24008). Main was merged in each time. At the last merge window 2 had added a section of its own to the end of the landing file: main's file was taken whole and this chain's section put after it, so against main the file differs by this section alone.
- **The whole suite did not finish on this laptop.** Run on `215376061` (the branch with main merged in), Claude Code stopped it for low memory at about 12:29 UTC: 17 of 46 processes had ended, all OK, 5,180 tests. It was not started again (the harness says not to, unasked). An earlier run on `1596d2eff` was stopped by this session at 11 processes, none failed, because the branch had moved.
- **Run in its place on `f91f8da6f`** (main merged in at `fa96d89a0`): the eight package test files (349 tests, 343 pass, 6 skipped; on a CRLF copy 342 pass, 7 skipped); the gate's own test, the 57 other modules that read the method notes, the reviewer rule, the site's file lists or the landing files (21 of them from the part of the suite that had not been reached) and the eight test modules chain 900's second landing added or changed (1,078 tests OK, 21 skipped). The rest of the suite from `test_session17090` on is the gate's to run.
- **If Samuel wants the whole suite here:** in a clean worktree at the branch head, with no build, server or browser running, in PowerShell `$env:ERW_LOCK_EXEMPT = "1"`, then `..\erw\.venv\Scripts\python.exe scripts\suite_batches.py --batch 40` with its output to a file and the exit code read.

## What was built

- **`package/src/erw/private/`**, eleven files, on top of row 77's own-file check (`erw/ownfile.py`):
  - `workspace.py`: one folder outside any repository and any synced folder (refused inside either, at `init` and at every later call).
  - `intake.py`, `shapes.py`: a reader's bills, meter intervals and terms typed as `series`; a file already in a standard shape (`series`, `entities`, `events`) checked and stamped. Every row: `source`, `retrieved_at`, `x_license` = `private`.
  - `public.py`: `pull`, the one step with a connection. A table's name and nothing else; public tables only; never opens the private folder.
  - An answer made from files that say they are made up says so in its third line and in `run.json` (session 24007): a trial on the repository's example files cannot be read as a result.
  - `pull --from-file` keeps the rows of the dates asked and copies a long file in pieces (session 24008). A scale trial in the scratch folder, on 3,141,360 invented rows in the long table's shape: placed whole in 23.5 seconds, 206 MB held at the most; the meter run on that copy 6.7 seconds, 156 MB. Before, a tenth of that file took 216 MB.
  - A lock in the gate (session 24009): `tests/test_session24003_private.py` stops a landing when a tracked `.csv`, `.tsv`, `.txt` or `.json` file is a typed private table, a private answer, a run's manifest or rows marked `private`. It stops a landing, not a push.
  - `run.py`, `load.py`, `meter.py`: four sealed runs. The fourth (session 24006): a meter's intervals at ERCOT's hub price for each 15-minute interval, beside the same energy spread evenly. Bills beside the state's retail price and, in Texas, ERCOT's hub price. The customer battery tool's arithmetic on the reader's terms and meter. A flat load's last twelve whole months at the hub beside the reader's contract (the Datacenters page's contract arithmetic).
  - `replication.py`: the Python and Stata files each run writes beside its answer and CSVs.
  - `seal.py`: an audit hook. While a run is open, a connection, a second program, a write outside the workspace (the registry and the system log included) or a call through `ctypes` raises before it happens.
  - **A hole in the seal, found and closed (session 24010).** On Windows, an asyncio loop made before the seal opened a new connection inside it through the `_overlapped` module, which raises no `socket.connect` event: a listener on this laptop (loopback, nothing left the machine) received the bytes. No run of the package does this. The seal now stops a socket being made at all, replaces four names of `_overlapped` by a refusal while it is open, and opens no database (a database writes where its statements say). Three tests.
  - **A second hole, found and closed (session 24011).** `shutil.copy2` and `Path.copy` copied a file out of a sealed workspace on Windows, through `_winapi.CopyFile2`, an event the seal had not listed. The seal's tests had tried `shutil.copy`, which goes another way. No run uses either. So `package/tests/test_private_seal_sweep.py` was written: 94 ways a Python process writes, changes or removes something on disk, each tried in a seal and, where safe, again with none (so that each try is real). With the event taken out of the list the sweep fails on the four calls that go that way. **The sweep has not run on Linux**, where the gate runs: a call that goes through a seal there fails the gate, and is a way through to close, not a test to skip.
  - Not stopped by the seal, and said in the method note: a named memory map, a shared memory block, an anonymous pipe (memory of the same machine: no file, no connection).
  - `__main__.py`: `python -m erw.private init | check | add | pull | bills | battery | load | list`.
- **Tests**: `package/tests/test_private_intake.py`, `test_private_seal.py`, `test_private_run.py`, `test_private_load.py`, `test_private_meter.py`, `test_private_madeup.py`, `test_private_pull.py`, `test_private_seal_sweep.py`: 349 tests, 343 pass, 6 skipped on Windows (a symbolic link this account may not make; a junction stands in for it there). `tests/test_session24003_private.py` runs them in the gate (7 tests).
- **Fixtures**: `package/tests/fixtures/private/`, ten CSV files and their maker, each named `fixture_...` and saying so in its first line. Invented, not data.
- **Documents**: `docs/private_data.md` (how to), `docs/methods/private_data.md` (every rule), `docs/methods/private_data_battery.md` (the battery run, apart, because a reviewer can open any note whose name does not shut it), the review page, a section of `package/README.md`.

## Decisions made without asking

1. **The wholesale side is ERCOT only.** `cost_of_power_monthly` and the all-grid hub tables carry the verdict `license needed`. A private run reads public tables only. `ercot_peak_premium_monthly` is public. For another place the wholesale column is empty and says why; the load run is refused with the reason.
2. **Two differences from the validator**, both stated in the check's report: a private `events` row, and a row of a private `entities` table, may leave `source_url` empty.
3. **The seal is named for what it is**: an audit hook, not a sandbox. The documents send a reader who wants a wall the code cannot touch to airplane mode.
4. **A missing number is refused, not assumed**, except the values the two tools themselves start filled (the battery tool's 4 hours, 21 days, 86 percent; the Datacenters page's 100 MW), each marked in the answer.
5. **A month held in part is never used**, and nothing is carried over from another month, sector or place.
6. **The battery run's note is a second file**, `private_data_battery.md`: the reviewer rule of 4 December shuts a note by its name, and the path's own note names no battery.
7. **A line of the first answer was taken out**: it stated EIA's publication delay, which no table gave.
8. **The gate gets a test of its own**, since it collects `tests/` alone and no workflow runs the package's other test files.

## Not done, and why

- **The meter run has not read the real interval table.** `ercot_all_hub_prices_history` is public, but it is not in the live set or a released Redivis version, and this laptop holds no copy: `pull` with `--backend redivis` answered that it knows no such table. The run is tested on a fixture written from the table's variables file. Its first real run is on a machine that holds the warehouse's files.
- **Stata was not run.** There is none on this laptop. Each `.do` file says so in its first lines. The bills file was proofread and one fault mended (it computed in single precision against asserts of five decimals).
- **No Linux run.** The symbolic-link test is skipped on this Windows account; the gate's Linux is the first to run it.
- **No real utility export was read**, and no real bill. The Green Button reader is tested on two made-up layouts.
- **`docs/methods/packages.md` and `package/llms.txt` do not name `erw.private`** (the three packages' one specification, and a generated file: not this window's).
- **The warehouse's gates do not refuse `License: private`** (question 3 of the review page).
- **A large load that turns off or moves its energy**: it needs hourly prices; the public monthly table holds means.

## Left on the laptop

- Worktree: `C:\Users\lossa\Documents\erw-c915` (the branch). The second one made for the suite, `erw-c915-suite`, was removed at 12:37 UTC.
- The main folder is at `origin/main` as of 11:04 UTC, detached. Its two untracked files of 4 and 10 December (`docs/reviews/scv-2026-12-04/first-visit.md` and folder) are as found.
- No workspace was made in the home folder. The trials used the session's scratch folder, with fixture files and the real public tables; their figures are written nowhere.
