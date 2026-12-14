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
- Not done yet: part D's two documents, the review page, the whole suite, the landing row, the note.
