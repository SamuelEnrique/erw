# Machines

How the Energy Research Warehouse (ERW) runs on several machines at once without two of them writing the warehouse at the same
time, and without anyone having to remember a schedule (session 59). The pieces are a role per machine, a data lock, the
schedule in the database, code work on branches merged by a check, and a queue of tasks that workers take.

## The machines and their roles

Every machine has one setting, its **role**, in `.erw/machine.json` (not in git):

| Role | What it does | What it may not do |
|---|---|---|
| `data` | pulls sources, writes `warehouse/output`, loads Supabase, uploads Redivis drafts, writes the archive | write without the data lock (every data writer refuses) |
| `code` | the site, docs, tests, methods, derived pages from data already loaded | take the data lock, so it writes no warehouse data |

| Machine | Role | Notes |
|---|---|---|
| Home laptop | `code` (since 10 October 2026, switched by its owner before session 184; `data` from session 59 until then) | its raw files were handed to the lab desktop through the archive bucket (session 187) and verified there, every file (session 185); its own copy is the owner's to keep or delete |
| Portable laptop | `code` | may close at any time: whatever task it holds survives (see "Interruption") |
| Lab desktop, `lab-desktop` | `data` (since session 184, 10 October 2026) | the data machine: see "The lab desktop" below |
| GitHub Actions | `data` | the daily job and the weekly vacuum take the lock like any machine, named `github:<workflow>#<run id>` |

Switching a machine is one command: `python warehouse/lock.py role data` (or `code`). `python warehouse/lock.py role` shows
the current setting. `ERW_ROLE=data` in the environment overrides the file for one command.

### The lab desktop (session 184)

Recorded on 10 October 2026, the day it took the data role from the home laptop. The home laptop's switch to `code` was
made by its owner and was not checked from here.

| | |
|---|---|
| Name and role | `lab-desktop`, `data` (`.erw/machine.json`). The data lock names it `lab-desktop/<session>` |
| Host name | `SU-4QC3QR3`. The findings worker writes this name, not `lab-desktop`, in a request's `machine` |
| System | Windows 11 Education; account `Shared`, not an administrator; Pacific time |
| Checkout | `C:\Users\Shared\Documents\erw`, on `main`, with the repository's git hooks |
| Python | 3.14.7 in `.venv` (`requirements-py314.txt`); pandas, psycopg and pyarrow all load |
| Shell | Git Bash at `C:\Program Files\Git\bin\bash.exe`. `bash` is not on PowerShell's PATH: name it in full |
| Disk | 398 GB free at setup; `warehouse/output` 9.4 GB, `warehouse/raw` 756 MB |
| Sleep | never while plugged in (sleep and hibernate on AC power both 0) |
| Set up by | `scripts\setup.ps1 -Role data -Name lab-desktop`, which restored all 198 tables from Redivis |

**What it holds (checked in session 184).**

- All 198 tables of `coverage.csv`, 37,002,032 rows: each with coverage's row count and newest timestamp, and each
  `current` against Redivis (`scripts/sync.py --check`).
- EIA's eight grid monitor workbooks and their extracts, `warehouse/raw/eia930_emissions/20261010T212712Z/`
  (694,031,944 bytes, pulled as the daily run pulls them, no table written). `scheduled.py <step> --check` finds
  every input of all ten scheduled steps.
- No local archive month files: the bucket `erw-archive` is read directly (`restore.py --from-bucket`).

**What it does not hold: the raw files that never left the home laptop.** The archive keeps table rows only, never a
raw file, so none of these could be restored from it. Each has a reason it was not pulled again:

| On the home laptop | Why it matters | Why not pulled again here |
|---|---|---|
| `warehouse/raw/ercot_zone_prices/` whole (`manifest.csv`, `counts.json`, `requests.csv`, `parsed/`, the workbooks) | it is the count against the ceiling of 3,000,000 rows of `ercot_zone_prices.py --refresh` | a pull here starts the count at zero and asks ERCOT again for rows already counted |
| `warehouse/raw/zone_price_history/` and `warehouse/raw/isone_zone_load/` | the count against the ceiling of 3,000,000 rows of `zone_price_history.py`, and ISO-NE's saved workbooks | the same: the count would restart |
| `warehouse/raw/ercot_wind_solar_history/` | the count against its ceiling of 2,000,000 rows | the same |
| `warehouse/raw/ercot_60d_dam/` | the saved 60-day disclosure files and their manifest | not read by the data machine's run; the runner pulls its own each day |
| `warehouse/raw/policy_monitor_refresh/` and the saved Virginia filings | the commission is paused (`paused_sources.csv`): its documents cannot be asked for again | paused publishers are never requested |
| every other `manifest.csv` under `warehouse/raw/` | what was downloaded, when, from where, with which SHA-256 | a manifest cannot be pulled again |
| untracked outputs outside `coverage.csv`: `warehouse/output/rrc_lease_production_statewide/`, `severance_screen_summary.json`, `analysis_internal/`, `thesis_state/`, `thesis_charts/`, `shadow/`, `logs/`; `private/`; `runs/` (the snapshots, the session outputs, the chain prompts) | on no cloud copy | not rebuildable without their own pulls or model calls |

**Until `warehouse/raw/ercot_zone_prices/` is copied here, do not start `warehouse/run_data_machine.sh` for real on this
machine** (its `--check` is safe). With that folder empty the refresh asks ERCOT for four workbooks it already gave,
counts from zero, reads every row as replaced, and so sends the whole table to the archive and the Redivis draft.

**Two things the cloud copies got wrong for a machine synced from them.**

- Redivis's `erw_headers` holds header lines older than the rows for five tables (`caiso_`, `ercot_`, `isone_` and
  `spp_interconnection_queue`, and `energy_projects`: rows of the run of 5 October, headers of 26 and 29 September).
  The loader therefore refuses them here ("coverage describes the run ..., the file is from ..."). The archive holds
  the same rows with the right header:

  ```bash
  cd /c/Users/Shared/Documents/erw
  .venv/Scripts/python.exe warehouse/lock.py acquire --task "five tables from the archive" --minutes 30
  for t in caiso_interconnection_queue energy_projects ercot_interconnection_queue isone_interconnection_queue spp_interconnection_queue; do
    .venv/Scripts/python.exe warehouse/archive/restore.py $t --from-bucket --as-of 2026-10-09T00:00:00Z --out warehouse/output/$t.csv; echo "exit=$?"
  done
  .venv/Scripts/python.exe warehouse/supabase/load.py --dry-run > runs/load_dry_run.out 2>&1; echo "exit=$?"
  .venv/Scripts/python.exe warehouse/lock.py release
  ```

  Session 184 rebuilt them to `runs/session184/archive_asof/` and compared: four are row for row the synced files, and
  the SPP queue differs in nine values of `poi`, where the archive keeps a character Redivis's export turned into a space.
- The archive's newest state of `iso_zone_prices_history` is the home laptop's of 9 October (1,664,445 rows, to
  10 October 06:00 UTC), which was never uploaded: Redivis, coverage and this machine hold 1,663,123 rows to 8 October.
  The rebuilt file is `runs/session184/archive_latest/iso_zone_prices_history.csv`. The archive's newest state of
  `energy_projects` and `ercot_interconnection_queue` is the laptop's older copy (the pull of 26 September), archived
  again on 9 October: it is not newer than Redivis.

**Services on this machine.**

| Task Scheduler task | State | Notes |
|---|---|---|
| `ERW findings worker` | registered; running since 11 October 2026, 07:10 UTC (session 185 found it stopped at 06:54 UTC and started it again; see below) | `scripts\register_findings_worker.ps1 -Root "C:\Users\Shared\Documents\erw"` (the script's default root is the home laptop's path). It starts at log-on of `Shared` only: the session's shell was not elevated, so the startup trigger was left out. Run the same command once from an elevated PowerShell to add it. Remove the task on the home laptop (`scripts\unregister_findings_worker.ps1` there), or two workers read one queue |
| `ERW data machine daily` | registered on 11 October 2026 (session 185), every day at 10:00 Pacific, while `Shared` is logged on | `scripts\register_data_machine_daily.ps1 -Root "C:\Users\Shared\Documents\erw"`; no elevation needed. Remove it with `scripts\unregister_data_machine_daily.ps1` |
| `ERW worker` (the task queue) | not registered | it runs Claude Code and spends on the model: `scripts\setup.ps1 -Role data -Name lab-desktop -Worker` when wanted |

### The lab desktop, the handover finished (session 185)

11 October 2026. What session 184 left open, and how each stands now.

- **The raw files are here.** `scripts/raw_handover.py fetch` (session 187's script, run from its branch's file) read all
  857 parts of `runs/session187/handover.json` from the bucket and wrote 33,630 files, 25.99 GB, into `warehouse/raw`:
  0 parts with a wrong SHA-256, 0 files already here with other bytes. `verify` then hashed every file against the
  manifest: 33,630 the same, 0 missing, 0 different. The folder this machine pulled itself
  (`eia930_emissions/20261010T212712Z/`) stands beside the laptop's.
- **ERCOT's count carried over.** `ercot_zone_prices.counted()` on the restored folder gives 2,473,320 of 3,000,000 rows
  in 24 workbooks, the rows the table itself holds. (The laptop's log of 7 October says 2,524,608: a workbook just
  saved is counted as a full year until it is read; the two 2026 workbooks then held 51,288 fewer rows than a year.)
- **The five tables are the archive's.** `caiso_`, `ercot_`, `isone_` and `spp_interconnection_queue` and
  `energy_projects` were rebuilt from the bucket as of 9 October 00:00 UTC under the data lock; the validator passes
  and `load.py --dry-run` exits 0. Two things the rebuilt files carry that the synced ones did not:
  - `energy_projects`: 30,921 of 39,784 rows have an older `retrieved_at` (26 September, where the synced file said
    5 October). The archive keeps a row's `retrieved_at` from the run that first archived its values
    (`warehouse/archive/README.md`); no other value differs. Session 184's "row for row" was the archive's own
    comparison, which leaves that column out.
  - `spp_interconnection_queue`: nine `poi` values hold the character Redivis's export had turned into a space.
  - The synced files are kept in `runs/session185/synced_before/` with their hashes.
- **`iso_zone_prices_history` took the archive's state**: 1,664,445 rows to 10 October 06:00 UTC (the two days the
  home laptop archived and never uploaded). Validator exit 0; its coverage row rebuilt; the archive wrote 0 new
  rows; the Redivis draft holds 1,664,445 (`count(*)`), nothing released.
- **Still wrong at the source:** Redivis's `erw_headers` holds the older header lines for the five tables. Another
  machine synced from the cloud will fail the loader's check on them as this one did.
- **The findings worker had stopped.** Its log ends with an interrupt after 06:54 UTC on 11 October, minutes before
  session 185's first command (why is not known), and the task did not restart it. It was
  started again at 07:10 UTC and took a request at 07:55 UTC. It still starts at log-on only.
- **This machine still cannot push to GitHub.** No sign-in is stored for `Shared`. Until one is, the daily run's
  commits stay on `main` here, and every branch of this machine waits to be pushed by a person.
  (No longer so: a sign-in is stored since 11 October 2026, 09:22 UTC. See the next section.)

### The lab desktop, as it stands (session 200)

Read on the machine at about 02:00 UTC on 12 October 2026. Each line names the command it is read from. Where a line
above says otherwise, this section is the newer one.

- **The GitHub sign-in is stored for `Shared`.**
  - How: git's credential helper is `manager`, Git Credential Manager (`git config --get credential.helper`). It keeps
    one entry, `git:https://github.com`, in the Windows credential store of the account `Shared` (`cmdkey /list`
    names the entry; its value is never read or printed).
  - Since: 11 October 2026, 09:22 UTC, when a person completed the sign-in window on a push (session 185's report).
  - Proven each session: `scripts/precheck.py` makes a push dry run (`push_dry_run`).
  - The `GH_TOKEN` in `.env` is the scheduler's, for workflow dispatch. No session pushes with it.
- **The daily run.** Task `ERW data machine daily` (`Get-ScheduledTask`, `Get-ScheduledTaskInfo`).
  - Time: every day at 10:00 Pacific (17:00 UTC in summer, 18:00 UTC in winter), after the runner's run.
  - Trigger: the daily trigger alone, and only while `Shared` is logged on (logon type `Interactive`).
  - The twenty-hour stop: the task is ended after twenty hours (`ExecutionTimeLimit` `PT20H`; six until 21 December
    2026, ruling 24 of `docs/reviews/rulings-2026-12-17.md`).
  - Normal priority (`Priority` 5, session 30071, 22 December 2026). Task Scheduler's default, 7, gives a task and all it starts low
    disk and memory priority: beside a gate and three other windows, one archive step read 712 MB in 55 minutes, and 753 MB in the
    15 seconds after it was set to normal. It takes hold when the task is registered again.
  - What it runs: `warehouse/lock.py run --task 'data machine daily' --wait 240 -- bash warehouse/run_data_machine.sh`,
    with `GCM_INTERACTIVE=never` and `GIT_TERMINAL_PROMPT=0`, its output added to `runs/data_machine_daily.out`.
  - Last run: 11 October 2026, 17:00 UTC, result 0; 14 steps, all `ok` (`runs/data_machine_status.txt`); its commit
    `483c412d` was pushed.
- **The quantities step** (`ercot_as_quantities`, session 198).
  - It is block 2b of `warehouse/run_data_machine.sh` on the branch `task/198-battery-data`.
  - It is not on `main`: GitHub's check of that branch failed on 11 October (run 38172045438), so the branch did not
    merge. The daily run here does not run the step until it does. `main` passes the check again since 02:23 UTC on
    12 October (session 199); the branch had not landed at 02:30 UTC.
  - Session 198 ran it once by hand: 4,800 rows, to 13 October 04:00 UTC.
- **The worker's triggers.** Task `ERW findings worker`.
  - Two triggers: at log-on of `Shared` and at startup (`MSFT_TaskLogonTrigger`, `MSFT_TaskBootTrigger`). The startup
    trigger that sessions 184 and 185 could not add is there.
  - Logon type `S4U`: it runs with nobody logged on. No time limit. Running since 11 October 2026, 07:10 UTC.
  - It writes a requested card into the main checkout as untracked files (`site/data/findings/`,
    `site/public/findings/`): four tonight (`git status`).
  - `ERW worker` (the task queue) is still not registered.
- **The raw folders.** `warehouse/raw`: 57 top folders, 33,690 files, 26,796,470,950 bytes, 26.8 GB
  (`Get-ChildItem warehouse/raw -Recurse -File`). 33,630 of the files came by the handover.
- **The tables.** `warehouse/output`: 198 tables, 37,036,977 rows, 10,022,364,641 bytes, each `current` against Redivis
  (`scripts/sync.py --check --no-git`, exit 0). Every table's state: `docs/state/data_2026-10-11.md`.
- **Disk.** 387 GB free on `C:` (`Get-PSDrive C`). Sleep on AC power: never (`powercfg`).
- **The venv rule.** Every Python command on this machine names `.venv\Scripts\python.exe` (`.venv/Scripts/python.exe`
  in Git Bash). The bare `python` is the global Python 3.14.7 and holds no package: a command started with it fails
  on its first import (session 198's first precheck). The daily task and the worker name the venv's Python in full.
- **A monthly table can stand a day behind its daily one here.** `scripts/sync.py` restores a table when Redivis holds
  more rows or a newer timestamp. A monthly table rewritten whole keeps both, so the sync leaves the older file.
  Session 200 found `ercot_storage_dam_offers_monthly` and `ercot_storage_dam_awards_monthly` so (10 August days
  against the daily table's 11) and rebuilt them under the data lock:

  ```
  .venv\Scripts\python.exe warehouse/lock.py acquire --task "storage monthly rollup" --minutes 30
  .venv\Scripts\python.exe warehouse/derived/ercot_storage_dam_awards.py
  .venv\Scripts\python.exe warehouse/derived/ercot_storage_dam_offers.py
  .venv\Scripts\python.exe warehouse/lock.py release
  ```

  The next sync brings a new daily table and leaves the monthly ones again: the two commands are needed after each.
- **Other checkouts.** Seven worktrees beside the main one (`git worktree list`): `erw-184`, `erw-185`, `erw-185n`,
  `erw-191`, `erw-192`, `erw-193` (all merged) and `erw-200`.
  A fresh worktree (session 503, 21 October 2026) has no `.venv`, no `site/node_modules`, no `.env`, no
  `site/.env.local` and none of the files the build generates. Python: the main checkout's interpreter
  (`.venv\Scripts\python.exe` of the main checkout). The site's packages: `npm ci` in `site/` (a junction to another
  checkout's `node_modules` is refused by Turbopack). Keys: copy the main checkout's `.env` and, for a build or a
  check against a local server, `site/.env.local` (never printed, never committed). Without `site/node_modules` every
  test that runs node skips; with it, the generated `site/content/docs.json` and `site/content/waits.json` write
  themselves: the alias loader (`site/scripts/alias-loader.mjs`) runs the script `npm run content` runs for a missing
  one, once, and stops with an error naming `npm run content` if that script fails. `tsc --noEmit` needs the types
  `next build` writes (`.next/types`): run it after a build. Tests that read `warehouse/output` skip where it is absent.
  The whole suite in a fresh worktree of `wip/429-combined`, with `npm ci` done and nothing else, is session 503's
  record.
- **The build lock** (session 504). One heavy process at a time on a machine (a site build, the whole suite, a browser
  check, Lighthouse): `python scripts/buildlock.py acquire <who>` waits until it is free (180 minutes by default, then
  exit 1), `release <who>` frees it only for its holder, `status` says who holds it (exit 1 when held). The lock is
  `runs/build.lock` in the main checkout, found from any worktree of it, holding "<who> <UTC time>" (the format of
  chain 019's helper, so either honours the other); a lock older than 3 hours is taken as stale. It takes no path, so
  Git Bash's `MSYS_NO_PATHCONV=1` cannot hide it.
- **The landing gate** (session 579). `python scripts/land_check.py [--ref <branch>] [--task <name>] [--port 3700]`
  runs the gate of a landing for one commit, each step its own process with its exit code read: freeze status,
  origin/main merged, a trial merge with every remote `task/` branch in flight, the database probe, the build lock,
  the whole suite in a clean worktree of the commit (no keys in its environment), `npm ci` and the build (stopped after
  30 minutes, built once more if its log holds "statement timeout"), the page checks against it (check-values resumed
  with `CHECK_VALUES_RESUME=1` on exit 3, at most three tries; the license holds' ten floors pass only when each page
  shows "license needed"; check-routes, check-cross-checks, check-csp), and the server stopped by PID. One line a step
  in `runs/land_check/<sha>.txt`. It ends by printing the snapshot, push and compare commands; it never pushes, never
  takes a snapshot and never deletes a branch. Exit 0 every step passed, 1 one failed or the site is frozen, 2 bad input.
- **The gate on an 8 GB machine** (session 4000). The suite runs with the maths libraries on one thread
  (`OPENBLAS_NUM_THREADS=1` and its kin): numpy's OpenBLAS otherwise commits a buffer a thread at import, about 610 MB a
  process on the desktop's 20 threads, in the suite and in every Python child a test starts. On a machine with under
  12 GB, `land_check.py` runs the suite through `scripts/suite_batches.py`, at most 40 modules a process, in discover's
  order, with unittest's own closing lines (`--suite-batch N` sets the size, 0 one process; `scripts/suite_alone.txt`
  names modules run alone); a batch that dies is run again one module a process, and a module that still dies is named
  as a failing test. `python scripts/suite_gate.py --ref <commit> --batch 40` is the same for the guard's runner, and
  `python scripts/suite_batches.py --profile <csv>` writes every module's peak memory, run alone.
- **A test's residue.** `warehouse/output/raw/madeup_as_prices/` (untracked, two files, 112 bytes) was made on
  11 October at 20:22 UTC, while session 198 ran the suite; session 200's run of the suite in a clean worktree made
  the same folder there. `scripts/raw_handover.py` names `tests/test_session85.py` as the writer of a folder of that
  name. It is not a source, and session 200 left it.

## Setting up a machine

```powershell
# Windows
git clone https://github.com/SamuelEnrique/erw.git; cd erw
copy-item <the .env from a password manager> .env
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1 -Role data -Name home-laptop
```

```bash
# macOS or Linux
git clone https://github.com/SamuelEnrique/erw.git && cd erw
cp <the .env from a password manager> .env
bash scripts/setup.sh --role code --name portable-laptop
```

Setup checks git, Python, Node and Claude Code; makes `.venv` and installs `requirements.txt` (on Python 3.14,
`requirements-py314.txt` with `--no-deps`); installs the site's packages; checks that `.env` names every key the role needs
(never printing a value); sets the role; runs the sync; and, on Windows, keeps the machine awake while plugged in (a data
machine by default; a code machine with `-KeepAwake`), so a run started in the evening is not cut off by sleep. On battery
the power plan is unchanged. `-Worker` also registers the worker to start at logon (Task Scheduler).

**Every python command names `.venv`'s interpreter** (session 199): `.venv\Scripts\python.exe` on Windows, `.venv/bin/python` elsewhere, wherever this document or a chain prompt writes `python`. The bare `python` is the machine's global one and may hold no package: on the lab desktop it failed session 198's first precheck.

## Sync: the cloud is the source of truth

`scripts/sync.py` (`sync.ps1`, `sync.sh`) starts every session on every machine:

1. **git**: on `main` with no uncommitted tracked changes, a fast-forward to `origin/main` (a merge if local commits exist;
   never a force or a rebase). On another branch it fetches and reports.
2. **the tables**: every table in `warehouse/metadata/coverage.csv` against the local CSV's rows. A table missing here is
   restored from its Redivis dataset (the public one or the internal one, as coverage's license says), with its provenance
   header from Redivis's `erw_headers` table, and checked against Redivis's row count. A table present with another row
   count is reported (a data machine may hold rows newer than the last upload); `--refresh` replaces it. `--check` only
   reports. Since session 30104 a table that is longer here, or holds other rows, is replaced when the published copy was
   retrieved later (a mend can take rows away); the copy held here is kept first, in `runs/sync_aside/`. On 26 December
   2026 that was seven tables of GitHub's daily run, carbon intensity and the network among them, which had stood still
   on the data machine for up to five weeks.

The archive (`warehouse/archive/`, and the private Supabase Storage bucket `erw-archive`) holds every row ever written, by
month; `python warehouse/archive/restore.py <table>` rebuilds a table Redivis lacks. Raw source files stay on the data
machine that downloaded them: they are too large for any copy the ERW pays nothing for, and every table records the URL
it came from.

**Handing the raw files to another machine (session 187).** When the data role moves to a machine that cannot reach
the old one, `scripts/raw_handover.py` carries `warehouse/raw` through the same private bucket, under the prefix
`_handover/187/`: each top folder cut into parts of at most 40 MiB (the bucket refuses an object over 50 MB), every part
written once, with a manifest of every file's name, bytes and SHA-256. `runs/session187/handover.json` (in git) lists
every part. On the receiving machine: `python scripts/raw_handover.py fetch`, then `verify`. A file already there with
other bytes is never overwritten. Neither side takes the data lock, and the archive's own objects are not touched: its
scripts read only `.csv.gz` objects at the third level, and the handover has none there. It is a copy for a move, not a
standing backup: once the new data machine has verified its files, a person may delete the prefix.

### Where each scheduled job reads its tables from (session 305)

Redivis is the citable release, never a scheduled job's working store. Until session 305 the daily run restored its
rolling-window tables from the Redivis draft every run (about 2.5 GB of exports; `eia930_all_emissions` alone 1.1 GB).
With the reruns, the Roundup and this machine's sync that passed Redivis's limit of 100 GB of exports in 30 days, and from
15 October 2026 Redivis refused every export ("Cannot export more than 100GB within a 30 day period"): the daily run
stopped at its first step on 15, 16, 17 and 18 October, and every store step of the data machine failed on its read of
`erw_headers`. Uploads were never refused; only reads were.

| Job | Its tables come from, in order | Redivis |
|---|---|---|
| The daily run (`daily-prices.yml`, `warehouse/run_daily.sh`) | GitHub's cache (`actions/cache`, the copies the last good run stashed, taken only when the copy's data SHA-256 is the archive's latest for the table); a copy in the bucket (`_copies/<table>/<sha>.csv.gz`, same test); the archive, rebuilt from the bucket `erw-archive` and taken only with the row count the latest run recorded; `warehouse/restore_tables.py` | last, under the ceiling |
| The Roundup (`roundup.yml`) | the same restore, from the daily run's cache; then `scripts/sync.py` for the other tables it reads | last, under the ceiling |
| A data machine's sync (`scripts/sync.py`, `dm_sync`) | compares with Redivis's counts and statistics (metadata, not an export); restores a missing or behind table from the archive first (a bucket copy, else the rebuild) | last, under the ceiling |
| A store step (`warehouse/table_stores.py`, the daily run's upload) | writes to Redivis; reads only `erw_headers`, and a read refused for the cap is "skipped: Redivis export cap", the draft's header lines left as they are | an upload refused for the cap is a skip (exit 75): the table waits in the archive |
| The latest prices, the hourly network, the chain watch, the thesis | pull from the publishers and read Supabase; never Redivis | never |

The ceiling is `export_ceiling_gb_per_day` in `warehouse/redivis/config.yaml`: 2 GB a UTC day, all machines together
(60 GB in 30 days). Before any export the restore reads the day's ledger in the bucket (`_exports/<YYYY-MM-DD>/`, one
object an export, its bytes in its name) and does not ask when the export would pass it; each export made is written
there. A table that none of the sources gives fails the restore, and the run stops before a short window could be
uploaded over the full one (session 28's rule). The archive's rebuild of a large table is replayed in sixteen slices of
keys, so `eia930_all_emissions` (4.3 million rows) is rebuilt in under a minute without being held whole. A rolling-window
table that drops keys (`policy_reads_evidence`: the archive records no deletion for a rolling-window table) cannot be
rebuilt row for row; it comes from the cache, or from the bucket copy a person seeds with
`python warehouse/restore_tables.py <table> --seed-bucket` from a machine whose copy is the latest archived.

### Cloud copies

Measured 2026-10-02 (session 59):

| Copy | What | Where | Size | Limit | Monthly cost |
|---|---|---|---|---|---|
| Code, metadata, news tables | git | GitHub, `SamuelEnrique/erw`, public | 172 MB | GitHub recommends under 1 GB, 5 GB strongly; files under 100 MB | USD 0 (public repository; Actions minutes free) |
| Every public table, as last uploaded | Redivis draft | `samuelca.energy_research_warehouse` (81 tables) | 2.79 GB | not reported by Redivis's API; check the account page | USD 0 so far |
| Every internal table (PJM, licensed) | Redivis draft | `samuelca.energy_research_warehouse_internal` (14 tables) | 119 MB | as above | USD 0 so far |
| The live set the site reads | Postgres | Supabase project (Pro plan, spend cap on) | 381 MB | 8 GB included (the loader stops at 7,500 MB, warns at 6,000 MB) | USD 25 (Samuel's plan; the ERW adds nothing to it) |
| The append-only archive | object storage | Supabase Storage, private bucket `erw-archive` (547 files) | 507 MB | 100 GB included in Pro | included |
| The network map's hourly file | object storage | Supabase Storage, public bucket `erw-public` | 191 kB | as above | included |
| Raw source files | files | the data machine's disk only | several GB | the disk | USD 0 |
| Raw source files, the handover of session 187 | object storage | Supabase Storage, `erw-archive`, prefix `_handover/187/` | see `runs/session187/handover.json` | 100 GB included in Pro, shared with the archive | included |

No other service is used. The site (Vercel) reads Supabase; it holds no copy.

## The data lock

One row, `data`, of the Supabase table `erw_locks` (migration 016, functions `erw_lock_acquire`, `renew`, `check`,
`release`, `status`, callable with the service key only). It names its holder and task and expires (default 120 minutes)
unless renewed, so a machine that closes or crashes cannot hold it forever.

```bash
python warehouse/lock.py acquire --task "backfill x" --minutes 120 --wait 30   # prints nothing secret; token in .erw/, per session
python warehouse/lock.py run --task "daily" -- bash warehouse/run_daily.sh      # take, renew every 10 minutes, run, release
python warehouse/lock.py release
python warehouse/lock.py status
```

**The holder is the session, not the machine (session 65).** A session's identity is `ERW_SESSION`, else Claude Code's
`CLAUDE_CODE_SESSION_ID`, else the GitHub run id; a plain terminal has none and counts as the machine's one terminal. The
holder recorded in `erw_locks` is `<machine>/<first 8 characters of the session>`, and the token is kept in
`.erw/lock.<session>.json`, which only that session reads (`ERW_LOCK_TOKEN` in the environment still wins, so a worker
passes its token to the task it starts). Two sessions on one machine therefore cannot both hold the lock: the second
finds it held by the first, by name, and its writers refuse. Before session 65 the token sat in one file per machine,
`.erw/lock.json`, which every process on the machine read: while one session held the lock, any other session on that
machine passed `require()` with the same token, and `release` in either gave it up for both.

Every data writer calls `lock.require()` and refuses without the lock: the connectors' writer (`iso_prices.write_csv`,
`write_snapshot`, so every connector), the Supabase loader (`load.py`, except `--dry-run`), the Redivis uploader
(`upload.py`, except its read-only `--reconcile`, `--restore` and `--check-license` without `--fix`), the archive
(`archive.py write`, `reindex`, `seed-consolidated`, `sync`) and the vacuum. Not data writes: a write outside
`warehouse/output` (tests, scratch folders), and test runs (`python -m unittest`, pytest, or `ERW_LOCK_EXEMPT=1`).

The daily job takes the lock before its first step (waiting up to 60 minutes for a machine that holds it) and releases it
after its commit, whatever happened; the weekly vacuum runs under `lock.py run`. Two scheduled writers are outside the
lock by design: `latest-prices` (every 15 minutes, replaces the rows of the small table `latest_prices` in Supabase) and
`hourly-network` (writes one object to `erw-public`). Each writes only its own live object, never `warehouse/output`, so
neither can collide with a data run.

## The schedule

The schedule lives in the database, not on any machine (migration 015, `warehouse/supabase/scheduler.py`): pg_cron calls
`public.erw_dispatch(workflow, body)`, which uses pg_net to call GitHub's `workflow_dispatch` with a token kept in
Supabase Vault (`github_dispatch`; set by `python warehouse/supabase/scheduler.py --set-token` from `GH_TOKEN` in `.env`,
never in the repository).

| Job | When (UTC) | Workflow |
|---|---|---|
| `erw-daily` | 14:00 daily | `daily-prices.yml`, `once=1` (a second run the same day is skipped) |
| `erw-latest-prices` | every 15 minutes | `latest-prices.yml` |
| `erw-hourly-network` | :05 every hour except 14:05 | `hourly-network.yml` |
| `erw-roundup` | Sundays 23:00 | `roundup.yml`, `once=1` |
| `erw-weekly-vacuum` | Sundays 10:00 | `weekly-vacuum.yml` |

`python warehouse/supabase/scheduler.py --status` lists the jobs and their last runs. When the GitHub token is renewed,
run `--set-token` once.

### Health: skips, retries, the daily summary (session 61)

No scheduled job fails on GitHub, so GitHub sends no failure email; the digest and the Roundup are the only emails.
Every step runs under `warehouse/health.py run`, which writes one row per step to the Supabase table `erw_health`
(migration 017, service key only):

- **skipped**, a success with a one-line reason, when the job should not run: the data lock is held after the wait, the
  day's work is done (the daily job: a run's "daily run" step passed today, read from `erw_health` since session 321,
  or today's "Daily prices" commit is on main; the Roundup:
  not Sunday), EIA has not finished publishing the newest hour (the network), or the start duplicates another
  (`health.py dedupe`: the database's dispatch is the schedule; a run GitHub's own schedule starts yields to it);
- **retried**, when a step failed once and passed on its second try a minute later;
- **failed**, when it failed twice. A step that spends on the model or sends email (the daily run, the Roundup and its
  send) is not retried: its connectors retry their own requests, and a second try could send twice.

The daily job writes the previous UTC day's rows into `queue/summary/<day>-health.md`: runs against the expected count
(fewer than half means the schedule may have stopped), every failure and retry, and the skips by reason.
`python warehouse/health.py summary --day <day>` writes it by hand. A market failing three daily runs in a row is a
failure row there, no longer a GitHub issue.

### The budget of a publisher pull, and the gate (session 321)

The owner's ruling of 19 October 2026. The daily job was cancelled at GitHub's 180-minute limit on 14, 15 and 19
October: a good run takes about 140 to 170 minutes, and a publisher that does not answer the runner adds 39 minutes a
market (four tries of about 2.4 minutes, three days a run; CAISO's OASIS and SPP's file server), or an hour (EIA's API on
19 October). The rules now:

- **The job's limit is 300 minutes** (`timeout-minutes` of `daily-prices.yml`), and the data lock it takes lasts 320.
- **Every publisher pull of the daily run has a budget of 15 minutes of wall clock** (`warehouse/pull_budget.py`;
  `PULL_BUDGET_MIN` changes it). This covers every connector of `warehouse/run_daily.sh` that asks a publisher, and the
  pulls of `refresh_board.sh` and `refresh_supply.sh`; derived steps and the warehouse's own stores (Supabase, Redivis,
  the archive) have none. A connector that imports `iso_prices.py` has each request's connect and read timeouts cut to
  the time left, retries included, and asks nothing after the deadline; any command still running at the budget is
  stopped with its children.
- **A pull stopped at its budget is a skip, not a failure.** Its tables are gap rows of `run_status.csv` with the reason
  "publisher did not answer within the budget" (the day in the market column, so `STATUS.md` lists them until filled),
  the step exits 75 and is recorded as skipped (session 305's skip rule), and the next run asks for the same days again.
- **The day is red when a daily step failed, whatever the job's color.** A failed step of `run_daily.sh` is a failed row
  of `erw_health` (a step under `health.py run` records itself), and a run stopped at the time limit is a failed row of
  its "daily run" step. A skipped step is not a failure.
- **The gate reads the steps, not the job's color.** A scheduled run, or a dispatch with `once=1`, is skipped only when a
  run's "daily run" step is an ok or retried row of `erw_health` today, or today's "Daily prices" commit is on main.
  Before, a run that stopped at its restore (17 and 18 October) left a green job, and the later trigger was skipped.
- `eia930_emissions`: a window with no complete day of CO2 values is the publisher's lag (stale at source, a skip), and
  the daily run reads the last 10 days, not 3, so days EIA posts late are still written.

### The builders that were run by hand (session 114)

Seven pages in review read a file a person used to build (`docs/state_2026-10-04.md`, item 5). Each builder is now a
step of a schedule, started by `warehouse/scheduled.py` under `warehouse/health.py` without `--strict`
(`warehouse/soft_step.sh`): a failure is tried once more, recorded in `erw_health` and in the run's status file, and
never fails the run.

- **Every day, in the daily run:** `eia930_daily_interchange` and `eia930_daily_demand` take EIA's newest days
  (`--days 5`, merged into the table held; a table that is not on the machine is rebuilt from the archive first and is
  never started from nothing), then `network_daily.py --daily` rebuilds the replay's newest year and its index. The
  replay holds every day to EIA's newest, which is a day or two behind the calendar.
- **Once a month, `warehouse/run_monthly.sh`:** the hourly mix, the hub price comparison, demand growth, the
  curtailment profile, the project map and ERCOT's large-load figures. The daily run starts it with its first run on or
  after the third of the month (`scheduled.py --monthly-due`), or on any day with `MONTHLY=1` (the workflow's `monthly`
  input).
- **A step whose inputs are not on the machine is a skip with the reason**, and the page keeps the copy it has.
  `python warehouse/scheduled.py <step> --check` says which inputs a machine lacks. The GitHub runner does not hold the
  ERCOT price history, so there the hub price comparison is a skip each month and is rebuilt on the data machine
  (`MONTHLY=1`, or the builder alone, under the data lock).
- The daily workflow commits the site's copies the steps rebuild (`site/public/network/daily_*.json`, `site/data/mix/`
  and the five other files). Each page prints the date its copy was built.

### The data machine's daily run (session 149)

Five page files are rebuilt whole from the price histories, and the GitHub runner holds none: built there they would
come out thinner (sessions 144 and 145 left them to a person). `warehouse/run_data_machine.sh` builds them on a data
machine, once a day, after the runner's daily run:

| Step | What | Recorded as |
|---|---|---|
| sync | `scripts/sync.py`: main fast-forwarded, and every table behind the Redivis draft brought up to it | `dm_sync` |
| ERCOT's load zones | `ercot_zone_prices.py --refresh`: ERCOT's two lists each day, a workbook only when the list names a document not held (ERCOT posts the current year again on Sundays); the count against the ceiling of 3,000,000 rows in the step's log on every run, the request that would pass it refused before it is made | `dm_ercot_zone_prices` |
| its stores, when rows were added | the validator (a gate), `build_coverage.py --only`, `archive.py write`, the Redivis draft | `dm_zone_archive`, `dm_zone_redivis` |
| the page files | `datacenter_page.py`, `capture_price.py`, `curtailment_shares.py`, `free_energy.py`, `curtailment_worth.py`; since session 284, `page_keep.py board` (the price board: ERCOT's rows need the history) | `dm_datacenter_page`, `dm_capture_price`, `dm_curtailment_shares`, `dm_free_energy`, `dm_curtailment_worth`, `dm_board_page` (its tests: `dm_test_board`) |
| the files' own tests | `test-capture.mjs`, `test-freeenergy.mjs`, `test-datacenter-rule.mjs`; a file whose builder or test fails is put back as committed | `dm_test_*` |
| the commit | the page files and the metadata the refresh changed, committed to main and pushed, only on the branch main | `dm_commit` |

- **Every step runs under `warehouse/health.py`** (`warehouse/soft_step.sh`): a failure is tried once more, recorded in
  `erw_health` and in `runs/data_machine_status.txt`, and never stops the run.
- **It refuses to run on the runner.** In this order: `GITHUB_ACTIONS` is `true` (GitHub sets it in every job); the
  machine's role is not `data`; or one of the three price histories (`ercot_all_hub_prices_history`,
  `ercot_zone_prices_history`, `iso_zone_prices_history`) is not in `warehouse/output`. One line, nothing built, exit 0.
  `bash warehouse/run_data_machine.sh --check` says which holds and what would run, and does nothing else. No workflow
  calls the script.
- **It runs under the data lock**, in the checkout that holds the tables and the saved workbooks:

  ```bash
  .venv/Scripts/python.exe warehouse/lock.py run --task "data machine daily" --wait 240 -- bash warehouse/run_data_machine.sh > runs/data_machine_daily.out 2>&1; echo "exit=$?"
  ```

- **When.** After the day's prices are in: the runner's daily run starts at 14:00 UTC and holds the data lock until
  about 16:00 UTC; 17:00 UTC leaves room, and `--wait 240` waits for the lock if the runner is late (its run ended as late as 18:58 UTC in December 2026, and a wait of 60 minutes then lost the night).
- **What starts it.** Nothing in the repository: GitHub cannot reach a laptop, and the schedule in the database only
  dispatches workflows. A person runs the command above, or registers it once with the machine's own scheduler. On
  Windows, once, from a terminal of the person who owns the checkout (10:00 Pacific is 17:00 UTC in summer and 18:00
  UTC in winter, both after the runner):

  ```
  schtasks /Create /TN "ERW data machine daily" /SC DAILY /ST 10:00 /TR "\"C:\Program Files\Git\bin\bash.exe\" -lc \"cd /c/Users/<you>/Documents/erw && .venv/Scripts/python.exe warehouse/lock.py run --task 'data machine daily' --wait 240 -- bash warehouse/run_data_machine.sh >> runs/data_machine_daily.out 2>&1\""
  ```

  `schtasks /Delete /TN "ERW data machine daily"` removes it. This is the one schedule that lives on a machine and not
  in GitHub Actions or the database; it is the owner's to register or not. A day the machine is closed is a day the
  files keep the copy they have: nothing is thinned.
- **The script that registers it (session 185).** `scripts\register_data_machine_daily.ps1` registers the same command as a
  Task Scheduler task and `scripts\unregister_data_machine_daily.ps1` removes it. It takes its root from the checkout it
  is in (`-Root` names another), needs no elevation, and refuses two things: a machine whose role is not `data` or that
  lacks a price history, and a machine without `warehouse\raw\ercot_zone_prices\manifest.csv`, where the refresh
  would ask ERCOT for every workbook again and count from zero (`-Disabled` registers it switched off there). The task
  sets `GCM_INTERACTIVE=never` and `GIT_TERMINAL_PROMPT=0`, so on a machine with no GitHub sign-in the run's push
  fails at once and is recorded (`dm_commit` failed), and never waits for a sign-in window while it holds the data
  lock. A missed run is not started late; the task is stopped after twenty hours.
- **What it does not do.** It downloads no EIA-930 workbook: the capture price and SPP's shares advance only as far as
  the workbooks under `warehouse/raw/eia930_emissions` on the machine. It does not build
  `site/data/curtailment/ercot.json`, which the runner builds every day from a table that is newer there. A commit to
  main deploys, as the daily workflow's does; the files are read by pages in review only.

### The data machine's daily run since session 204

The owner's rulings of 12 October 2026 added these to the run above. Each is a soft step, started through
`warehouse/scheduled.py`, which lists them (`--list`, after the runner's steps) and refuses each anywhere but on a data
machine that holds the price histories.

| Step | What | Recorded as |
|---|---|---|
| the monthly storage tables | `ercot_storage_dam_awards.py`, then `ercot_storage_dam_offers.py`, right after the sync: the sync leaves a table that was rewritten whole as it was, so the monthly offers stood a day behind the daily ones | `dm_storage_awards_rollup`, `dm_storage_offers_rollup` |
| ERCOT's node prices | `ercot_rt_spp.py --daily --max-rows 500000`: ERCOT's list (it keeps seven days and no more), each listed 15-minute file not yet saved, then the table. At most 500,000 rows a UTC day, counted in `warehouse/raw/ercot_rtm_spp/rows_by_run.csv`; the request that could pass the ceiling is not made. Internal: no page reads the table and it is in no live set | `dm_ercot_node_prices` |
| its stores, when the table moved | `warehouse/table_stores.py`: the validator and the coverage row (gates for this table's stores), the archive, the Redivis draft | `dm_node_stores` |
| the node basis's real-time days (session 376) | `warehouse/derived/node_basis.py --daily`: when the saved 15-minute files hold a whole Central day `node_basis_daily` does not (ERCOT's list keeps seven days, so a day not built within the week is built only from the files this machine saved), the three tables are rebuilt from the saved files (about 3 minutes); otherwise exit 75, a skip. No request: the files are the node prices' own. Then the stores of the tables that moved, `node_basis_daily`'s without the Redivis draft (`table_stores.py --no-redivis`: the account's storage is full) | `dm_node_rt`, `dm_node_rt_stores_daily`, `dm_node_rt_stores_summary`, `dm_node_rt_stores_hourly` |
| the runner's known gaps (session 206, the owner's ruling of 12 October 2026) | `carbon_auctions.py --table carb` (CARB's auction summary), `carb_lcfs.py` (CARB's LCFS credit prices), `policy_monitor_refresh.py --only orpuc` (Oregon's docket lists, into the two large-load rule tables): the publishers that answer GitHub's runner HTTP 202 with no body or do not answer it (`warehouse/metadata/known_gaps.csv`, where the runner records each as skipped). Each table that moved gets its stores through `table_stores.py` | `dm_carb_auction`, `dm_carb_auction_stores`, `dm_carb_lcfs`, `dm_carb_lcfs_stores`, `dm_orpuc_dockets`, `dm_orpuc_rules_stores`, `dm_orpuc_held_stores` |
| the battery page's downloads | `battery_dispatch_export.py --keep-same`, `battery_scenario_steps.py --keep-same` (about 13 minutes). A file whose hours, months and model are as held is left as it is: the page prints the steps file's build date, so that date moves only when a month did | `dm_battery_dispatch_export`, `dm_battery_scenario_steps` |
| the generator page's builders | `merchant_revenue.py` (the snapshot and the table `merchant_revenue_monthly`, which gets its stores when it moved), then `merchant_hubs.py` (about 10 minutes) and `seller_hybrid.py` | `dm_merchant_revenue`, `dm_merchant_stores`, `dm_merchant_hubs`, `dm_seller_hybrid` |
| the generator page's hourly CSV | `generator_hourly_export.py`, from the snapshot and the capture file as they now stand, with its dated record under `docs/methods/figures/` | `dm_generator_hourly_export` |
| each group's own tests | `python -m unittest` on the modules that read the group's files (`tests.test_session178`; `tests.test_session179`; `tests.test_session51`, `183`, `183_replication`, `186` and `199`; `tests.test_session162`) | `dm_test_battery_dispatch`, `dm_test_battery_steps`, `dm_test_generator`, `dm_test_hybrid` |

- **A group one of whose steps did not finish, or whose tests fail, is put back whole as the last commit has it,** and
  recorded as failed. The snapshot, the hub files and the CSV are one group: the CSV is checked against the snapshot
  and the hub files against it. So `main` never gets a file its own tests refuse. The table
  `merchant_revenue_monthly` is not in git and stays as written; the next run writes both again.
- **Three of the generator's steps are switched off: `merchant_revenue`, `merchant_hubs`, `generator_hourly_export`.**
  `GENERATOR=1` in the run's environment runs them. Six tests that a landing must pass hold the CSV to its export of
  7 October 2026 (four of `tests/test_session183_replication.py`: 72,384 rows, the last hour, the last local day, 72
  blank hours; two of `tests/test_session199.py`: the capture build the header names, and the list of dated records).
  A re-export fails them, and the snapshot cannot move without the CSV. Session 204 was told not to change a test's
  logic, so the steps wait for a session that may. `seller_hybrid` is not of that group and runs every day.
- **The node prices cannot be had later.** A week without the run loses the days that left ERCOT's list. The table
  grows by about 30,000 rows a day (96 files, some 310 settlement points each).
- **The daily commit will be larger once the three steps are on.** The hub files (14 MB), the snapshot (2 MB), the
  generator's CSV (4 MB) and the record of the day (67 KB) would then move every day, beside the datacenter files that
  already do. Today the hybrid's file and its yearly price files (1.3 MB together) are what this session added.

### The data machine's daily run since session 247

Session 218 found 33 public tables behind their cadence and listed the line each needed. The owner's chain prompt of 12 October 2026 asked for them. They are one block, `warehouse/run_data_machine_tables.sh`, which the daily run sources after ERCOT's reserve price adders (session 244's step, `dm_ercot_rt_adders`). Every step is a soft step, and a table a step moved gets its stores through `warehouse/table_stores.py`.

| Step | Table | When | What it asks |
|---|---|---|---|
| `dm_eia930_total_interchange` | `eia930_daily_total_interchange` | every day | EIA's API; it resumes by month from its checkpoints |
| `dm_caiso_ws_forecast` | `caiso_wind_solar_forecast` | every day | CAISO, the last ten days: two requests |
| `dm_ercot_ws_forecast` | `ercot_wind_solar_forecast` | every day | ERCOT's week of hourly postings; ERCOT keeps a week, so a day not pulled is a day of forecasts lost |
| `dm_nrc_reactor_status` | `nrc_reactor_status` | every day | the NRC's file of the last 365 days: one request |
| `dm_caiso_emergencies` | `caiso_grid_emergencies` | every day | CAISO's Grid Emergencies History Report: one document. California's battery stress days are made from it |
| `dm_caiso_reliability` | `caiso_reliability_daily` | every day | nothing: derived |
| `dm_caiso_curtailment` | `caiso_curtailment_intervals` | once a month | `--new-only`: the library's index, a page a month of the year, and the daily reports no earlier run saved (about 11 requests and a month's days; it was about 290 before the option) |
| `dm_storage_owners` | `storage_owners_monthly` | once a week (session 30103: EIA's inventory comes about the 23rd) | nothing: derived |
| `dm_shoulder_hours` | `shoulder_hours_monthly` | once a month | nothing: derived |
| `dm_live_set` | the five of these tables and of session 244's that the live set holds | every day | nothing of a publisher: `load.py --no-vacuum --only` for the tables only this machine builds, so the site's copy follows |

Session 271 (the owner's rulings of 14 October 2026) adds eight steps after them and a weekly load:

| Step | Table | When | What it asks |
|---|---|---|---|
| `dm_ercot_large_load` | `ercot_large_load_status` | every day | ERCOT's LLWG and TAC meeting pages, about 76 requests: the guard. The runner's monthly step and the Monday watch of ERCOT's large-load page are kept |
| `dm_ercot_hub_append` | `ercot_all_hub_prices_history` | every day | nothing: `hub_history.py append-ercot` appends the live tables' ERCOT hub rows after each year's newest interval (a workbook's row is never replaced) |
| `dm_ercot_sced_pull`, `dm_ercot_sced_write` | `ercot_sced_esr_hourly` | once a week | ERCOT's 60-Day SCED Disclosure, the days not yet held, within the approved 12 GB of downloads (10.92 GB on 14 October 2026); at the ceiling the step is a skip that says so |
| `dm_ercot_storage_rt` | `ercot_storage_rt_monthly`, `ercot_storage_node_basis` | once a week | nothing: derived |
| `dm_eia930_workbooks` | none (EIA-930's eight workbooks under `warehouse/raw`) | once a week | `eia930_emissions.py --days 3 --dry-run`: the workbooks, no table |
| `dm_clean_energy` | `clean_energy_hourly`, `clean_energy_summary` | once a week | nothing: derived from those workbooks; the site's copy under `site/data/clean/` is not rebuilt here |
| `dm_noaa_weather` | the four NOAA weather tables | once a week | NOAA: the days since a week before the newest hour held, under the ceiling of 6,000,000 rows a year (`warehouse/raw/noaa_grid_weather/ceiling.json`) |
| `dm_live_set_weekly` | every table this machine's steps write that a live-set rule names | once a week | nothing of a publisher |

Session 30103 (the owner's word of 25 December 2026) puts one step before them all, `dm_refresh_due`, for the public tables no schedule asked for: `python warehouse/refresh_due.py --minutes 60 --workers 2`.

- **What it asks for:** the runs of `warehouse/config/refresh.csv` that have a table whose publisher should have posted since (`warehouse/metadata/rhythms.csv`), the one furthest behind first, for `REFRESH_MINUTES` (60) at most. The rest wait for the next night. `--list` prints what is due and asks nobody.
- **How it asks:** a saved raw file does not stand in for the publisher (`ERW_FRESH=1` in `warehouse/connectors/iso_prices.py`); each host's robots file is read first and its pause kept; two runs never share a host.
- **What it takes:** each run writes into `runs/refresh/<run>/`, and the new table replaces the held one only when it is better: the same columns, units, sources and variables, no thinner, no shorter, and past the validator. Otherwise the held one stays and `warehouse/metadata/refresh_status.csv` says why. A table built from other tables comes after them, and each is put in place before the next is built.
- **By hand:** `python warehouse/refresh_due.py --pull-only --only '^<run>$' --all` stages and weighs without the data lock; `--take-staged` takes what is staged, under it.
- **Tables taken but not stored** (coverage, the archive or the live set failed) wait in `runs/refresh/to_store.txt` and are stored first by the next run.

- **"Once a week"** is the first run of each ISO week (the stamp `runs/dm_weekly_<YYYY-Www>.done`), or any run with `WEEKLY=1`.
- **The CARB rule (session 271):** a step that fails only because a publisher has not published within the connector's limit ("<n> days old (limit <m>)") is recorded as skipped, "stale at source", is not tried again, and is a yellow row (`stale` in `site/data/health_days.json`), never a failed step or a red day.

- **"Once a month"** is the first daily run on or after the third (the stamp `runs/dm_monthly_<YYYY-MM>.done`), or any run with `MONTHLY=1`. `MONTHLY_PULLS=0` leaves the month's pull out of a forced run.
- **By itself:** `bash warehouse/run_data_machine_tables.sh` under the data lock (it refuses on the runner and on a machine whose role is not data); `--list` names every step and its command and runs nothing.
- **Not in the block, each for its reason:**
  - **NOAA's weather** (three tables): the pull's approved ceiling is 3,000,000 rows, counted over every file kept, and session 218's refresh reached 2,777,645. The next refresh passes it and the connector stops. A new ceiling is the owner's to give. Session 271: the ceiling is 6,000,000 rows a year and the step is in the block.
  - **The page files of `/mix` and `/storage/owners`:** the block refreshes tables. A page file joins a scheduled commit only with its own tests, as the files of this run do.
  - **`price_board_stats`:** its page was retired in session 132; retire the table or schedule its builder is a ruling. Session 247 gave the table its stores (session 218 had rebuilt it and not stored it). Session 271: retired (`warehouse/metadata/retired_tables.csv`).
  - **ERCOT's 15-minute hub history:** the live table (`iso_rtm_hub_prices`) has kept every interval since the history ends, and no run trims it; the two meet at 26 August 2026 and stay met. Session 271: appended from the live window every day (`dm_ercot_hub_append`).
  - **The event tables** (`event_window_daily`, the Flex Alert scorecard, the alert-day prices): they move when there is a new event or alert day, by a person's run.
  - **The tables of NYISO, ISO-NE and SPP:** another chain's to ask.

## Code work: branches, checks, merge

A code task works on its own branch, `task/<NNN>-<slug>`. A push to `task/**` runs `.github/workflows/code-branch.yml`:
`tests/` (lock-exempt), the site build, and `check-routes` against the live site; when they pass, the workflow opens a pull
request with its own token and merges it (or, if the repository does not let Actions open pull requests, merges the
branch into `main` directly, after the same checks). A failing branch stays unmerged, and the run's log says why. Data
tasks do not use branches: they commit to `main` under the data lock.

## The queue and the worker

```
queue/todo/NNN-<role>-<slug>.md     waiting
queue/doing/NNN-<role>-<slug>.md    claimed by a machine
queue/done/NNN-<role>-<slug>.md     finished, with its report
queue/summary/<day>-<machine>.md    one line per task a machine finished that day
```

A task file is front matter (`role`, `spend_cap_usd`, `timeout_minutes`, `permission_mode`), then the full prompt.
`python scripts/taskqueue.py new --role code --slug x --title "..." --cap 3 --prompt-file p.md` adds one;
`python scripts/taskqueue.py list` shows the queue.

- **Claiming** is a commit moving the file from `todo/` to `doing/`, pushed to `main`. If another machine pushed first,
  the claim is undone and the worker moves on to the next task.
- **Heartbeat**: a worker renews a row `task:NNN` in `erw_locks` every 10 minutes (it expires after 30). A task in `doing/`
  whose heartbeat expired more than 15 minutes after its claim goes back to `todo/` (any worker does this each turn).
- **The worker** (`scripts/worker.ps1`, `worker.sh`, or `python scripts/worker.py`) loops: sync; requeue stale tasks;
  resume its own task in `doing/` or claim the first one for its role (a data machine takes the data lock first); run
  Claude Code headless (`claude -p`) with the repo's permission settings, the task's permission mode, its spend cap
  (`--max-budget-usd`) and its timeout; write the report into the task file; move it to `done/`; add the day's summary
  line; push. With nothing to do it waits 15 minutes. `--once` takes at most one task.
- **A usage limit** never fails a task: the worker waits until the reset time Claude names (else 30 minutes) and resumes
  the same Claude session, as often as it takes. The pause does not count against the timeout.
- **Run the worker in its own clone** (for example `C:\Users\<you>\erw-worker`), so it never switches branches under
  someone working in the main checkout. It needs the same `.env`.

### Interruption

A code task's branch is pushed to `wip/<NNN>-<slug>` every 10 minutes while it runs. If the laptop closes: its heartbeat
expires; another worker (or the same one, when it wakes) requeues the task; whoever takes it next starts from the
`wip/` branch, not from nothing. A worker that wakes and finds its task still in `doing/` under its own name resumes it on
its own branch. A data task's commits are on `main`; the data lock expires on its own if the machine never comes back.

## Starting the worker at logon

Windows: `scripts\setup.ps1 -Worker` registers a Task Scheduler task "ERW worker" that runs `scripts\worker.ps1` at logon,
restarting it if it stops. macOS: a LaunchAgent running `scripts/worker.sh` with `KeepAlive`. Linux: a systemd user
service with `Restart=always`. Stop it from the same place.

## Alerts: when an unattended session needs a person (session 91)

A night's chain of sessions can stand still with nobody told in two ways: a session waits for input or for a permission,
or the chain stops saving (the laptop closed, a crash, a usage limit, a command that hangs). Each now sends one line by
email, through the sender the digest and `scripts/notify.py` use (Resend), to the fixed recipients only
(`DIGEST_RECIPIENTS`), never to a subscriber. One script does both: `scripts/alert.py`. It needs only Python's standard
library and the keys in `.env`.

### A session waits: the Notification hook

Claude Code runs the hooks named in `.claude/settings.json`. Its `Notification` event fires when Claude Code sends a
notification; the matcher filters by notification type (Claude Code's hooks reference,
`https://code.claude.com/docs/en/hooks`). Four types are a wait, and each has a matcher group that pipes the event to
`python scripts/alert.py hook`:

| Type | When | The line says |
|---|---|---|
| `permission_prompt` | Claude needs a permission to use a tool | waits for a permission |
| `idle_prompt` | Claude finished and nobody has typed, about a minute | waits for input |
| `elicitation_dialog` | a connected tool asks the person a question | waits for an answer |
| `agent_needs_input` | a background session needs input | waits for input |

The line names the machine, the first eight characters of the session, the folder, the chain if one is marked on this
machine, and what Claude Code said: "A Claude Code session waits for a permission on samueloldlaptop (session f4e41419,
in erw), in the chain "night of 4 October": Claude needs your permission to use Bash".

- **At most one email per session and kind every 10 minutes** (`.erw/alerts/`), so a session left open does not fill an
  inbox. A send that failed is not counted.
- **A session that said it finished is not a wait (session 116).** For ten minutes after a session's last words held
  `REPORT READY` or `CHAIN DONE`, the "waits for input" line is not sent (`idle_prompt` and `agent_needs_input`): it
  has finished and said so, and the line used to arrive a minute after every report. The hook reads this from the end
  of the session's transcript, the file the event names in `transcript_path`: the last entry that is the session's own
  text, and its time. A person's entry after it means a new prompt, and nothing is quieted. After ten minutes a wait
  is said as before. A wait for a permission or for an answer is never quieted. A transcript that is missing or
  cannot be read quiets nothing: an alert too many, never one too few.
- **It cannot stop or slow a session.** The reference says a Notification hook cannot block (its exit code is
  ignored); the hook is `async`, has a 45-second timeout, prints nothing and always exits 0.
- **To silence it on a machine:** `ERW_ALERTS=off` in the environment, or an empty file `.erw/alerts_off`. Working at
  the keyboard, the "waits for input" line arrives a minute after every answer you leave unread for a minute: silence
  it there, or keep it.
- **A running session does not pick the hook up.** Hooks are read when a session starts; start a new session (or
  review them in `/hooks`). A session started with `claude -p` fires the hook too.
- The hook runs in bash (`"shell": "bash"`, Git Bash on Windows), like the session-start hook beside it.

### A chain stops saving: the mark and the watch

```bash
python scripts/alert.py chain start --name "night of 4 October, sessions 90 to 101" --hours 14   # first thing in a chain
python scripts/alert.py chain beat      # a save GitHub cannot see (a long pull pushes nothing for half an hour)
python scripts/alert.py chain done      # last thing: with "CHAIN DONE"
python scripts/alert.py chain status    # the mark, the newest save on GitHub, and what the check would say now
python scripts/alert.py chain check --dry-run
```

- **The mark** is one row, `chain`, of `erw_locks`, the data lock's own table (migration 016): who started the chain,
  its name, when, and when the mark lapses by itself (`--hours`, default 16). It is not the data lock and blocks nothing.
  The token is in `.erw/chain.json` on the machine that started it; `done` and `beat` work only there.
- **A save** is any commit or push by the running chain (session 116). Until then it was a commit pushed to a `wip/`
  or `task/` branch, so a landing read as silence: the workflow merges the task branch into main and deletes it, and
  the commits are then on main only. Three things count now:
  - **a commit on any branch on GitHub, main included,** that a scheduled workflow did not write. The daily run, the
    roundup and the vacuum commit as `github-actions[bot]`; those are not the chain's and are passed over. The check
    reads the 20 newest branches and the 30 newest commits of each. The line calls it "a push to wip/x" or "a commit
    on main";
  - **the workflow's merge of a `task/` branch into main** ("Merge task/x: checks passed"), written by the same bot
    and counted, because it is the landing of the chain's own push. The line calls it "the landing of task/x on main";
  - **a beat.** The git hooks in `scripts/githooks/` (`post-commit`, `pre-push`) send one at each commit and each
    push on the machine that marked the chain, so a commit that is not pushed yet counts too. They do nothing when
    `.erw/chain.json` is absent, run the beat in the background and always exit 0: they never refuse or slow a commit
    or a push. `scripts/setup.ps1` and `setup.sh` install them (`git config core.hooksPath scripts/githooks`) unless
    the checkout already has hooks of its own; a git worktree has no `.erw/` and sends none.

  GitHub cannot say who pushed a commit: a commit by a person on another machine during a chain counts as a save
  too. A chain needs to do nothing more than start and end the mark.
- **The watch** is `.github/workflows/chain-watch.yml`: every 15 minutes it runs `alert.py chain check` on GitHub, not on
  the machine that runs the chain, because the usual reason a chain stops saving is that its machine stopped. No chain
  marked: it says so and ends. A marked chain with no save for 30 minutes: one line, "The chain "..." (machine/session)
  has saved nothing for 37 minutes: its last save was a push to wip/090-fixes at 06:48 UTC. Marked as running since
  05:52 UTC." (or "a commit on main", "the landing of task/x on main", "a beat") It says so **once**, and not again for
  that silence (session 202, "One alert policy"; until then it said so again every hour).
  A mark that lapsed without `done` is said once.
- Like every scheduled job it runs under `warehouse/health.py` and never fails on GitHub; its 96 runs a day are in the
  daily health summary. The database's schedule starts it (migration 022, `erw-chain-watch`), and GitHub's own schedule
  too; the second start is skipped.
- **A long step is a silence.** A pull or a build of more than half an hour commits and pushes nothing: run
  `chain beat` before it, or expect the line.

### The permission allowlist

`.claude/settings.json` also holds the project's permission rules (Claude Code's permissions reference,
`https://code.claude.com/docs/en/permissions`). Rules are read deny first, then ask, then allow; a rule must match each
part of a compound command; `*` stands for any text, and belongs after the subcommand.

| Allowed without asking | Not in the list, so asked for in a session that asks |
|---|---|
| git: status, diff, log, show, branch, fetch, add, commit, merge, checkout, switch; a push to a `wip/` branch | a push to `main` by any other spelling than `git push origin main`, or to a `task/` branch named as such |
| the tests, the validator, the coverage builder, the lock, the health wrapper, the derived builders, the archive, the Redivis draft uploader, the loader, sync, the two email helpers | the connectors (a pull is approved per session), `apply.py` (a migration), `ask.py` and anything that calls the model |
| the site: `npm ci`, the build, `tsc`, `next start`, the scripts in `site/scripts/` | inline code (`python -c`, `python - <<EOF`, `node -e`): it can do anything, so it is not a routine action |
| writes under `runs/` (where a gate's output is redirected), and fetches of the live site and GitHub | edits to the repository's files: that is the session's permission mode, not this list |

**Denied in every mode:** a force push, in the five spellings a session writes (`--force`, `-f`, before or after the
branch, and `--force-with-lease`). Every chain's rules already say "never force push"; this makes Claude Code refuse it.

Three limits, from the reference, to keep in mind:

- **The `wip/` rule also matches `git push origin wip/x:task/x`**, the push that deploys: a `*` matches any text, and no
  allow rule can say "but not this". Rules 8 and 9 of `CLAUDE.md` govern that push, not this list.
- **A rule matches the command as written.** `git -C . push --force` is not stopped by the deny rules. They are a guard
  against the usual spelling, not a wall.
- **Project allow rules apply once the folder is trusted** (the dialog an interactive session shows the first time);
  deny rules always apply. `.claude/settings.local.json` is the place for one machine's own rules; it is not in git.

The rules reduce how often a session asks. They do not choose the mode a chain runs in (`defaultMode` is not set here).

### The email rule (session 243)

The owner's ruling of 12 October 2026. It replaces the table of "One alert policy" below, and every sentence above
and below that says a line is sent by email: those lines are now recorded, not emailed. The digest and the Roundup are the product,
not alerts, and are not touched by this.

**A person gets two emails from the machinery, and no other.**

| What happens | What is sent | When | By what |
|---|---|---|---|
| A machine went idle: its chain's last step found nothing waiting (`python scripts/chain_queue.py next`), or its precheck failed | one email for that machine: "The machine lab-desktop is ready for review. Idle since 07:40 UTC: ..." | 15 minutes after it went idle, at the first check after that; not at all when the machine is on duty again by then | `python scripts/alert.py ready`, a step of `.github/workflows/chain-watch.yml` |
| The daily run is red: a step of the workflow `daily prices`, or a `dm_` step of a data machine's daily run, newly failed; or by 18:00 UTC the workflow recorded no step that day | one email: "The daily run is red on 2026-10-13 UTC: ..." | once a UTC day, at the first check that sees it | `python scripts/alert.py failures`, the same workflow |

**Everything else still runs and still records, and emails nothing.**

| What happens | Where it is recorded |
|---|---|
| A machine on duty has run nothing for 30 minutes, or its mark lapsed | once in `erw_health` (workflow `alerts`, step `idle alarm`) and in the log of the chain watch's run: "recorded, not emailed" |
| A marked chain has saved nothing for 30 minutes, or its mark lapsed | the same, step `chain watch` |
| A step of any other scheduled job failed (the hourly network, the latest prices, the Roundup, the vacuum) | its own row of `erw_health`, which `/internal/health` and the day's summary in `queue/summary/` show; and a line of the chain watch's log |
| A step of the daily run failed after the day's email went, or failed again as it did at its run before | the same: one email a day, and no repeat for a failure that is still there |
| The daily model cap skipped steps | their rows of `erw_health`, and a line of the chain watch's log, once a day |
| A session waits for a permission or for input | one row of `erw_health`, workflow `local:<machine>`, step `session waits`, at most one per session and kind every 10 minutes |
| A precheck failed | its report in `runs/precheck/`, and the idle row that the machine's one email is read from |
| A session finished or could not finish | its report; `scripts/notify.py` sends nothing, with or without `--failed` |
| A Roundup's run failed | its rows of `erw_health` and the last step of its own log (`warehouse/health.py alert` prints the line) |
| Every morning | the morning summary is written into the log of the chain watch's run at 07:00 Pacific, once a day |

- **The sender itself holds the rule.** `deliver()` in `scripts/alert.py` is the one function that reaches the sender,
  and it sends only a line of the kind `ready` or `daily red`. A caller that hands it any other kind, or none, gets 0
  and nothing goes out. In the workflow only the two steps above are given the key that sends (`RESEND_API_KEY`).
- **How a machine goes idle.** `python scripts/chain_queue.py next` with nothing waiting writes one row of
  `erw_health` (step `idle`, workflow `local:<machine>`) whose reason begins "ready for review: ", and takes the
  machine off duty. It emails nothing. A failed precheck writes the same row with its line as the reason. The check
  reads the newest such row of each machine from the last six hours.
- **Why 15 minutes.** A machine that takes its next chain, or whose next session passes its precheck, is on duty again
  and is not ready for review: nothing is sent. The check runs every 15 minutes on GitHub, so the email arrives 15 to
  30 minutes after the row, later when GitHub's schedule runs late.
- **At most one.** What was sent is remembered as before (rows of `erw_health`, workflow `alerts`: `ready|<machine>|<the
  minute it went idle>`, `daily red|<day>`). A machine that asks the queue again while off duty writes a row that does
  not begin with the mark, so asking twice is one email. When the memory cannot be read, only the check in the quarter
  of an hour after the 15 minutes sends.
- **To see what would be sent now:** `python scripts/alert.py ready --dry-run`, `python scripts/alert.py failures
  --dry-run`. Every other check has a dry run that says "would record, not email".
- **What GitHub itself sends is outside this,** as before: a failed "code branch" check emails the pusher from GitHub.

### One alert policy, draft for Samuel's ruling (session 377)

Draft for Samuel's ruling, not in force: the rules already in force (the email rule of session 243, the chain watch,
the idle alarm, the data machine's twenty-hour stop) said as one policy. Where it and the sections around it differ, they
govern until the ruling.

1. A person gets two emails from the machinery: a machine is ready for review (15 minutes after its idle row, not at all when it is on duty again by then), and the daily run is red (once a UTC day).
2. The daily run is red when a step of `daily prices` or a `dm_` step of a data machine's run newly failed, or when `daily prices` recorded no step by 18:00 UTC.
3. Everything else is recorded and not emailed: a row of `erw_health` and a line of the chain watch's log (the idle alarm, a chain's silence, another job's failed step, the model cap's skips, a session that waits).
4. A machine on duty is watched by its duty mark: the precheck writes it; the queue's idle step or `duty.py off` removes it; it lapses by itself after 16 hours.
5. A silence is 30 minutes on duty without a commit, a push or a beat; `duty.py beat` comes before a step longer than that; each silence and each lapsed mark is said once.
6. Every message is said once: the memory is a row of workflow `alerts`, and a failure still there at the next run adds nothing.
7. The data machine's daily task is stopped at twenty hours (`PT20H`, ruling 24 of 17 December 2026; six before), so it holds the data lock until 05:00 Pacific the next day at the latest, an hour before GitHub's run of 14:00 UTC; a missed run is not started late.
8. A day is green when no step of a scheduled job and no `dm_` step failed (a publisher's lag, "stale at source", is not a failure); `site/data/health_days.json` counts the days, and a session's own rows never count.
9. What GitHub sends itself (a failed `code branch` check, to the pusher) is outside this policy.

### One alert policy (session 202)

Replaced by "The email rule (session 243)" above: the table below is what was sent until 13 October 2026, kept as
the record. What it says of the memory, the morning summary's lines and the green streak still holds.

Every email the machinery sends to a person follows these rules. They are implemented in `scripts/alert.py`,
`scripts/duty.py`, `scripts/notify.py` and `.github/workflows/chain-watch.yml`. The digest and the Roundup are the
product, not alerts, and are not touched by this.

| What happens | What is sent | When | By what |
|---|---|---|---|
| A machine declares idle (its queue is empty) | one email | once, when it declares | `scripts/chain_queue.py next` |
| A machine on duty has run nothing for 30 minutes | one email | once for that silence; a new commit, push or beat ends it, and a later silence is a new one | `scripts/duty.py check` |
| A marked chain has saved nothing for 30 minutes | one email | once for that silence | `scripts/alert.py chain check` |
| A duty mark or a chain mark lapsed with nobody ending it | one email | once | the same two checks |
| A step of a scheduled job is recorded as failed | one email for that failure | once: when the step's run before did not fail. While it keeps failing, nothing more | `scripts/alert.py failures` |
| A step failed and passed at the second try | nothing | | it is recorded as `retried`, and the morning summary counts it |
| More than five steps newly failed in one quarter of an hour | one email naming them all | once | `scripts/alert.py failures` |
| The daily model cap skipped steps | one email | once a UTC day | `scripts/alert.py failures` |
| A session waits for a permission or for input | one email | at most one per session and kind every 10 minutes (the hook, unchanged) | `scripts/alert.py hook` |
| A precheck failed | one email | once, by the session that ran it | `scripts/precheck.py` |
| A session finished, a job ran, a landing passed | nothing | | successes send nothing; `scripts/notify.py` sends only with `--failed` |
| Every morning | the morning summary | 07:00 Pacific, once a day | `scripts/alert.py summary` |

- **The morning summary** lists the runs since the last morning, one line each, the word `green` or `red` first (and
  `open` for a check that has not finished): each scheduled job with its runs and its failed steps, each machine that
  recorded a step, each branch whose checks ran (a `task/` branch whose checks passed was merged). A job that runs
  every day and recorded no run is red. Its first line is the green streak: "Scheduled jobs green for N days".
  `python scripts/alert.py summary --dry-run --html runs/summary.html` prints it and writes the email's body without
  sending.
- **One place sends failures, but for the Roundup.** The chain watch, every 15 minutes, reads `erw_health` for every
  job. The daily workflow's own step ("Tell a person what failed in this run", session 119) is gone: it sent one line
  for the whole run, every day the same steps failed. The Roundup's workflow keeps that step (session 202 was not to
  touch that workflow), so a failed Roundup is told by its own run, once a run, and the chain watch leaves it alone;
  the morning summary lists it like any other job.
- **"Once" is remembered, not timed.** What was said is a row of `erw_health` with the workflow name `alerts` (the
  step names the kind, the reason is the key: the machine and the minute its silence began, or the step and the minute
  it failed). A check that runs late still sends its line; a check that runs twice does not send it twice. When the
  memory cannot be read, a silence is said only by the check that falls in the quarter of an hour after 30 minutes, as
  before, and a failure only when it is under a quarter of an hour old: never more than once. A test never reads or
  writes the memory unless it hands in a stand-in.
- **The green streak** is in `site/data/health_days.json`, which `python warehouse/health.py summary` writes with each
  day's summary (the daily run commits both): per UTC day, each job's steps by outcome and the failures that count.
  N is the number of days in a row, back from the newest day recorded, with no failed step; it is 0 whenever a job
  failed on that day, and a day with no record ends the count, as does a day on which a job that runs every day
  (latest prices, hourly network, daily prices, chain watch) recorded no run. A scheduled workflow's steps count, and a machine's own
  daily run (steps named `dm_...`); a session's other rows do not. `/internal/health` shows the line and the days;
  `node site/scripts/check-internal-health.mjs <address>` compares the page with the file. The line is the counter of
  the public day's gate (`docs/roadmap.md`: seven green days of every scheduled job).
- **What GitHub itself sends is outside this.** A failed "code branch" check emails the pusher from GitHub. No
  scheduled job fails on GitHub (session 61), so those send nothing.

### The green streak, as counted (session 3716)

`/internal/health` prints the streak from `site/data/health_days.json`, which `python warehouse/health.py summary`
writes each morning from `erw_health`, beside the day's `queue/summary/<day>-health.md`. The rule, as
`warehouse/health.py` counts it (`counted`, `day_record`, `green_streak`):

- **The rows that count:** every step of a scheduled workflow on GitHub, and a machine's own daily run (steps named
  `dm_...`). The alerts' memory rows (workflow `alerts`) and a machine's other rows (a session's checks, an idle row) do
  not.
- **A red day:** a counted step failed (it failed twice; a step that passed at its second try is `retried`, not a
  failure), or a job that runs every day (latest prices, hourly network, daily prices, chain watch: `EXPECTED`) recorded
  no run that day.
- **Not a failure:** a publisher's lag, "stale at source" (session 271): a yellow row, listed apart.
- **A short day** (a job that ran, but fewer than its share of the expected runs, session 479) is shown and does not end
  the streak while `SHORT_ENDS_STREAK` is off (Samuel's ruling, open).
- **The count:** back from the newest day recorded (`counted_to`); a red day stops it, and a missing day ends the count.
- **Held to the summaries:** `tests/test_session3716.py` recomputes the last fourteen days from the summary files alone and
  holds `health_days.json` and the streak to them. On 6 November 2026 all fourteen days (23 October to 5 November) were
  red, with 1 to 10 failures each, and the streak was 0, as the page says.

## Continuous work (session 188)

Four pieces keep a machine working without a person at it, and tell a person when it is not: a precheck every session
runs first, a queue of prompt files a chain draws its next work from, an alarm for a machine on duty that has run
nothing, and one page of what waits for Samuel.

### The precheck: what every session runs first

```bash
python scripts/precheck.py --what "session 188"             # the checks; on a pass the machine goes on duty
python scripts/precheck.py --what "session 188" --dry-run   # the same checks; nothing is sent, and no duty mark
```

Every session runs it before anything else, and every chain file names it as its first rule
(`queue/CHAIN_TEMPLATE.md`). Six lines, each a name, pass or fail, and a plain reason:

| Check | Passes when |
|---|---|
| `github_credentials` | a way to sign in to GitHub is on the machine: `GH_TOKEN` (or `GITHUB_TOKEN`), a git credential helper, or an ssh address for origin. Names only |
| `push_dry_run` | `git push --dry-run origin HEAD:refs/heads/wip/precheck-<machine>` answers. A dry run signs in and creates nothing; it cannot ask at the keyboard and stops at 90 seconds |
| `claude_signed_in` | `claude auth status` says signed in. No session is started and no prompt is sent: no model call. A CLI too old for that command is read from its credentials file or the environment |
| `role_file` | `.erw/machine.json` is there and names the machine and its role. A git worktree has no `.erw/` and reads the main checkout's |
| `env_keys` | `.env` (or the environment) holds every key the role needs, the lists of `scripts/setup.sh`, and the two the alerts need (`RESEND_API_KEY`, `DIGEST_RECIPIENTS`). Names only: no value is printed |
| `daily_cap` | the daily cap of the scheduled model steps can be read as `warehouse/health.py budget` reads it: `DAILY_MODEL_USD` is a number of dollars (or unset: the default), and the day's spend answers from the cost ledger on the machine or from Supabase's copy |

- **All pass:** exit 0, and the machine is on duty (below).
- **Any fails:** exit 1. The precheck writes a short report to `runs/precheck/<time>-<machine>.md` (every check with
  its reason), records the machine as idle in `erw_health` with its one line as the reason, and ends. It does not wait
  for a person, and the session starts no work. It sends no email itself (session 243, "The email rule"): the
  machine's one email follows 15 minutes later and carries that line, unless a later precheck has passed by then. A
  row that could not be written is said in the report and on the screen.
- It makes no model call and writes nothing to the warehouse. Its one write is the duty mark, and only on a pass.

### The chain queue: what a machine runs next

```
queue/next/NNN-<slug>.md    a whole prompt file (a chain, or one session), waiting; taken in name order
queue/done/NNN-<slug>.md    taken: the file as it was run
```

```bash
python scripts/chain_queue.py list
python scripts/chain_queue.py next [--dry-run]
```

`python scripts/chain_queue.py next` is the last step of a chain's last session (the last rule of
`queue/CHAIN_TEMPLATE.md`).

- **A file waits:** it is moved to `queue/done/` in one commit that holds that move and nothing else, and its new path
  is the last line printed (exit 0). The session reads that file and runs it. The commit is on the branch the session
  is on and is not pushed by the command: a push to main deploys, and rule 8 of `CLAUDE.md` governs it.
- **Nothing waits:** one row of `erw_health` through `warehouse/health.py`'s own writer (step `idle`, status `ok`,
  workflow `local:<machine>`: the table's statuses are ok, skipped, retried and failed, so idle is the step), the
  machine off duty, and exit 3. No email is sent by the command (session 243, "The email rule"): the row is what the
  chain watch reads, and the machine's one email, "ready for review", follows 15 minutes later.
- A name that is not `NNN-<slug>.md`, and a name of the task queue below (`NNN-code-`, `NNN-data-`), is left where it
  is and never run.
- **A file says its machine** (session 365) with a line `machine: code` or `machine: data` in its first ten lines:
  `next` takes only files for this machine's role or with no line, names the others and leaves them, and
  `next --file NNN-<slug>.md` takes one named file (`queue/README.md` has the rules).
- This is not the task queue of "The queue and the worker" above: that one hands single tasks to whichever worker
  claims them, by role, and its claim is a push. `queue/README.md` describes both.
- One machine draws from `queue/next/` at a time. A second machine that has not pulled the move would take the same
  file.

### The idle alarm: a machine on duty that has run nothing

```bash
python scripts/duty.py status          # this machine's mark, and what the check would say of every machine on duty
python scripts/duty.py beat            # a sign of work nothing else shows: before a long build or pull
python scripts/duty.py off             # signing off: the machine is no longer watched
python scripts/duty.py check --dry-run
```

- **On duty** is one row, `duty:<machine>`, of `erw_locks`, taken through the lock's own functions as the chain's mark
  is (migration 016: no new table, no migration). It names the machine, what it is on duty for, since when, its last
  sign of work, and when it lapses by itself (16 hours after the precheck). It is not the data lock and blocks nothing.
  The token is in `.erw/duty.json` of the machine's main checkout.
- **From the precheck until idle or sign-off.** A passing precheck writes the mark. `python scripts/chain_queue.py
  next` with nothing waiting removes it, and so does `python scripts/duty.py off`. A session that no other follows and
  that does not end on the queue step signs off with `python scripts/duty.py off`, or the alarm reports the machine half
  an hour later. A session with a person at the keyboard runs the precheck with `--no-duty`.
- **The mark is the machine's, not a session's.** Several sessions on one machine (one worktree each) share it: each
  precheck renames it for the newest work, any of their commits renews it, and one sign-off takes the whole machine off
  duty. The last session to finish is the one that signs off.
- **A sign of work** is a commit, a push or a beat made on that machine. The git hooks in `scripts/githooks/` renew the
  mark at each commit and each push, from the main checkout and from any worktree of it (the hook finds the main
  checkout's `.erw/`), so a chain whose sessions each work in a worktree is seen. GitHub cannot say which machine
  pushed a commit, so this check reads the marks and not GitHub.
- **The check** is the second step of `.github/workflows/chain-watch.yml`, every 15 minutes, on GitHub and not on the
  machine: a machine on duty that has run nothing for 30 minutes gets one line, "The machine samueloldlaptop, on duty
  for "session 188", has run nothing for 37 minutes: its last sign of work was a commit, a push or a beat at 06:48
  UTC. On duty since 05:52 UTC." It says so once, and not again for that silence (session 202, "One alert policy";
  until then it said so again every hour). A new commit, push or beat ends the silence; a later one is a new one. A
  mark that lapsed without idle or sign-off is said once. Each machine on duty is judged by itself.
- It runs under `warehouse/health.py` (step `idle alarm`) and never fails the job; it adds no secret and no schedule.
- **A long step is a silence**, as for the chain: run `python scripts/duty.py beat` before a build or a pull of more
  than half an hour.
- **The chain's own mark** (`python scripts/alert.py chain start`, above) still works and asks a different question:
  has anybody pushed anything to the repository. A chain written from the template uses the precheck and the duty
  mark; one that also marks itself gets two lines for one silence.

### What waits for Samuel: `/internal/waits`

- The page lists, newest first, every session report after the last one he answered: the report's number, title and
  date, each thing it leaves for his ruling in the report's own words with its line, and a link to the report on
  GitHub. A report with nothing waiting is not listed. What a session decided without him is folded under the report.
- **The last one he answered is a file a person edits:** `archive/sessions/LAST_ANSWERED`, two lines, `last_answered:
  186` and `on: 2026-10-11` (a line beginning with `#` is a note). To mark reports as answered, write the newest
  answered report's number there, commit and push: that report and every one before it leave the page. A file that
  cannot be read hides nothing: every report is listed and the page says the file could not be read.
- **Where it comes from.** `site/scripts/build-waits.mjs` reads `archive/sessions/` before every build of the site, as
  `build-content.mjs` reads `docs/`, and writes `site/content/waits.json` (not in git). The rule of what counts as
  waiting is in that script: every item of a section headed for him ("For Samuel's ruling", "To finish (Samuel)", "Open
  questions"), and any item elsewhere that says so itself ("your ruling", "your approval", "Rule on ..."). It reads
  words: it can list a line that no longer waits and miss one worded another way. The report is the record.
- The page checks the internal cookie as the other `/internal` pages do (open `/internal/open` first), is linked from
  nothing, and answers 404 to a visitor.
- **Each ruling once (session 414).** At the top of the page, the ledger of one run of sessions (`LEDGER` in
  `build-waits.mjs`, 351 to the newest report present at the build since session 425, 351 to 413 before): every item of a section for him in those reports, listed once, under what it
  blocks (money, a data pull, a ruling on a figure, a public page, or none of the four), with a count at the top and the
  three that the state notes rank highest first. Fixed rules, no model, each printed on the page: two items of
  different reports are one when they match one subject (`SUBJECTS`), or when one names the other's session and they
  share three words, or when they share five words, 60 percent of the shorter's; an item that restates two items of
  another report is kept beside each. The first rule of `BLOCK_RULES` that an item's words match places it. The rank
  comes only from a note of `docs/state/` whose "Waiting for you" list says it is ranked by value ("highest value
  first", "in the order of their value"), newest note first; a numbered list that does not say so is shown beside each
  item and puts nothing first, and where no note ranks by value the page says so. A report that lands later joins at
  the next build; the page names the sessions of the run whose reports it did not read. Its test:
  `node site/scripts/test-waits-ledger.mjs` (`tests/test_session414.py`).

### The planner: the next chain, drafted from the roadmap (session 197)

When the chain queue is empty a machine idles until a person writes the next prompt file. The planner writes that file
from what the owner has already written down, `docs/roadmap.md`. It is **off unless a person writes `planner: on`
there**, and it is a prompt builder, not a writer of prompts: it makes no model call, and every sentence of a planned
chain is copied from the roadmap or from `queue/CHAIN_TEMPLATE.md`, or is one of the planner's own fixed lines.

```bash
python scripts/planner.py check                      # why it would or would not run, for this machine; exit 3 when it would not
python scripts/planner.py draft --dry-run            # print the chain it would write; write nothing
python scripts/planner.py draft                      # write queue/next/NNN-planned-<slug>.md; its path is the last line
python scripts/planner.py draft --dry-run --roadmap tests/fixtures/roadmap_sample.md --machine sample --role code   # a sample, to see one
```

- **`docs/roadmap.md` is its only source of what to do.** Seven sections (six until session 209, which added "Backlog", what is wanted and not yet this week's, between "This week" and "Rulings"; the planner reads nothing from it): "Status" (`planner: on` or `off`; `budget: N
  sessions a day per machine`; `earliest start` and `latest start`, in UTC; `deploy cutoffs`), "This week" (numbered
  items, `N. [ ] title` while open, each with `machine:`, `where:`, `done:`, its `rulings:`, and where wanted
  `session:` lines, `cap:` and `lands:`), "Rulings" and "Holds" (pasted into every planned chain as they stand),
  "Input from Ben and Khalid" and "Review log" (read by people only). The planner never edits the file.
- **What it also reads:** the reports after `archive/sessions/LAST_ANSWERED` and the count of what waits
  (`site/content/waits.json`), which it lists in the chain as not yet ruled; and the template, whose every rule it
  copies.
- **What it writes:** one file, `queue/next/NNN-planned-<slug>.md`, NNN being the chain's first session number. Its
  first line is "PLANNED by scripts/planner.py from docs/roadmap.md as of <time>". It holds the first open item of "This
  week" for the machine's role, as one to three sessions, with model spend USD 0 unless the item names a cap.
- **It refuses, and says every reason,** when: the planner is off; the roadmap is older than 7 days (its last commit,
  or the file's own time when it holds an edit not yet committed); "This week" has no open item for the machine that
  was not planned before; `queue/next/` already holds a file; the machine is at its budget of sessions for the UTC
  day; the hour is outside the start hours; "Status" does not state the budget, the start hours or the cutoffs.
- **Hard stops,** in the code and in `tests/test_planner.py`:
  - the budget and the start hours of "Status";
  - the deploy cutoffs of "Status" are copied into every planned chain, with the start hours;
  - a planned chain never names a pull, a migration, a secret, a release-gate change, a change to `CLAUDE.md` or to a
    permission file, or a deletion. An item whose words do is refused, not skipped: it waits for a person's own prompt;
  - a planned chain holds one to three sessions and at most one of them lands, the last;
  - an item is planned once: an item already in a planned chain, waiting or taken, is not taken again. To plan it
    again a person rewrites the item;
  - a chain that fails its own checks (its name by the chain queue's rule, the precheck as its first rule, the queue
    step as its last, no em dash, no unfilled blank) is not written.
- **The budget's count is a floor.** It counts the sessions of the chain files the machine took from the queue that
  day (each take is a commit that names the machine) and the reports first committed that day that name the machine,
  whichever is larger. A chain pasted by hand whose reports do not name the machine is not seen.
- **The session number** is one above the highest known: the reports of `archive/sessions/` in this checkout and on
  every branch git holds on the machine, the sessions named in the queue's files, and the sessions named in the last 30
  days' commit subjects. Two machines that plan at the same minute without a pull can still take one number: one
  machine plans at a time, as one machine draws from the queue at a time.
- **The closing step.** `python scripts/chain_queue.py next`, with nothing waiting and `planner: on`, runs the planner
  for this machine. A chain it writes is committed alone ("Planner: <name> drafted for <machine> from
  docs/roadmap.md"), pushed to the branch `wip/<name>` (a `wip/` branch does not deploy) and taken as the next file,
  exit 0. When the planner is off, which is the default, or refuses, the command idles exactly as before: the health
  row, the one line by email, the machine off duty, exit 3. `next --dry-run` prints what the planner would do and
  writes nothing.
- **To turn it on:** fill in "Status" and "This week" of `docs/roadmap.md`, write `planner: on`, commit and push. To
  turn it off: `planner: off`, or delete the line.
