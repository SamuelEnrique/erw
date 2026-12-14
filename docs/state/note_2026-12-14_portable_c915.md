# Chain 915, the portable laptop: the private data path (note)

Energy Research Warehouse (ERW). Kept current; newest state first. Sessions 24000 to 24005. Started 11:04 UTC on 14 December 2026; stop 21:04 UTC. Model spend: USD 0 (no model API called). Step by step: `docs/state/progress_c915.md`. For Samuel in short bullets: `docs/reviews/review-2026-12-14-private.md`.

## Where it stands (12:08 UTC)

- **Parts A to D are built, tested and pushed** on `wip/c915-private-data`. Nothing is on main. No frozen file is touched (`scripts/scv_freeze.py files`), no page, no table, no workflow.
- **The whole suite is running** on a clean second worktree (`C:\Users\lossa\Documents\erw-c915-suite`, detached at `215376061`, the branch with `origin/main` merged in at `861a10f0f`), started 12:06 UTC: `scripts/suite_batches.py --batch 40`, output in this session's scratch folder. The landing row is written when it ends.
- **The landing row is not written yet.** It goes in `docs/state/landing_request_window1.md` on this branch, as the chain asks, for chain 900.

## What was built

- **`package/src/erw/private/`**, ten files, on top of row 77's own-file check (`erw/ownfile.py`):
  - `workspace.py`: one folder outside any repository and any synced folder (refused inside either, at `init` and at every later call).
  - `intake.py`, `shapes.py`: a reader's bills, meter intervals and terms typed as `series`; a file already in a standard shape (`series`, `entities`, `events`) checked and stamped. Every row: `source`, `retrieved_at`, `x_license` = `private`.
  - `public.py`: `pull`, the one step with a connection. A table's name and nothing else; public tables only; never opens the private folder.
  - `run.py`, `load.py`: three sealed runs. Bills beside the state's retail price and, in Texas, ERCOT's hub price. The customer battery tool's arithmetic on the reader's terms and meter. A flat load's last twelve whole months at the hub beside the reader's contract (the Datacenters page's contract arithmetic).
  - `replication.py`: the Python and Stata files each run writes beside its answer and CSVs.
  - `seal.py`: an audit hook. While a run is open, a connection, a second program, a write outside the workspace (the registry and the system log included) or a call through `ctypes` raises before it happens.
  - `__main__.py`: `python -m erw.private init | check | add | pull | bills | battery | load | list`.
- **Tests**: `package/tests/test_private_intake.py`, `test_private_seal.py`, `test_private_run.py`, `test_private_load.py`: 138 tests, 137 pass, 1 skipped on Windows (a symbolic link this account may not make; a junction stands in for it there). `tests/test_session24003_private.py` runs them in the gate (7 tests).
- **Fixtures**: `package/tests/fixtures/private/`, nine CSV files and their maker, each named `fixture_...` and saying so in its first line. Invented, not data.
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

- **Stata was not run.** There is none on this laptop. Each `.do` file says so in its first lines. The bills file was proofread and one fault mended (it computed in single precision against asserts of five decimals).
- **No Linux run.** The symbolic-link test is skipped on this Windows account; the gate's Linux is the first to run it.
- **No real utility export was read**, and no real bill. The Green Button reader is tested on two made-up layouts.
- **`docs/methods/packages.md` and `package/llms.txt` do not name `erw.private`** (the three packages' one specification, and a generated file: not this window's).
- **The warehouse's gates do not refuse `License: private`** (question 3 of the review page).
- **A large load that turns off or moves its energy**: it needs hourly prices; the public monthly table holds means.

## Left on the laptop

- Worktrees: `C:\Users\lossa\Documents\erw-c915` (the branch) and `C:\Users\lossa\Documents\erw-c915-suite` (clean, for the suite; remove with `git worktree remove` once the row has landed).
- The main folder is at `origin/main` as of 11:04 UTC, detached. Its two untracked files of 4 and 10 December (`docs/reviews/scv-2026-12-04/first-visit.md` and folder) are as found.
- No workspace was made in the home folder. The trials used the session's scratch folder, with fixture files and the real public tables; their figures are written nowhere.
