# Session 11419 report (chain 770, parts E and A item 3: gate 4 read; the weekend page kept current)

Energy Research Warehouse (ERW). Old laptop, 28 November 2026, about 18:40 to 19:00 UTC. Worktree `../erw-c770-z`. Read on `origin/main` at `4b009a27a` (gate 4, "Merge task/c760-g4", 18:30 UTC) and again at `cec0c3a90` (documents only after it).

## What gate 4 changed

- No page file, component, page builder or file under `site/` changed. Three branches: `wip/c760-hubs` (the 2018 hub table's note names SPP South Hub from January 2021), `wip/c730-predict-v9` (only `replication/predict/figures_long_ahead.csv`), `wip/c760-emis` (a Sunday step `eia930_emissions.py --more --days 10`: EIA's CO2 workbooks of 17 more authorities and 13 regions; `live_set.yaml` keeps the site's eight).
- The replication file equals `long_ahead.json` to the digit (4,150 of 4,150 scalar keys; 3,830 of 3,830 hour counts and errors; 7,980 of 7,980 "True"). The refit was not run here (memory).
- No held or paused grid's figure entered (demand only in the replication file; EIA's CO2 for the regions, as for ISNE and NYIS since session 32).

## Made

- `wip/c770-gate4` (documents): the section "Gate 4 of 28 November (18:30 UTC)" at the foot of `docs/reviews/changed-since-audit-2026-11-28.md`, its "(gate 4)" bullet in "In short", the evidence folder `docs/reviews/changed-since-audit-2026-11-28/gate4/` (`check_long_ahead.py`/`.out`, `rows_and_ready.sh`/`.out`); the weekend page; this report.
- `wip/audit-changed-70` `033fb7ae4` (figure, test only, for Samuel): `tests/test_audit_changed_70.py`. The regions section's `build_mix_carbon` prints a 12-month carbon intensity from any number of hours; from the first December build, 27 places (17 authorities, 10 regions) would rest on at most 240 of 8,760 hours (2.7 percent). Measure passes on main; finding fails on main.
- `wip/audit-changed-71` `b41f04348` (words, for landing): `authority_facts.py`'s "cover the seven ISOs and the Lower 48 only" (78 authority files), the CO2 table's header and `docs/methods/emissions.md` brought true for the weekly pull; no figure moves. Test fails on main (3 of 5), passes on the branch; 15 related test files 125 passed, 14 skipped. Not drawn: the panel is a client component that fetches its file.

## Weekend page (`docs/reviews/weekend-2026-11-28.md`)

- First line: gate 4 read (10:55 PST, 18:55 UTC), history shortened to about 70 words.
- Part 1: landings counted to 28; one line, gate 4 lets a reader do nothing new. Part 5: "Landed at 18:30 UTC (gate 4): nothing to look at", newest first.
- Part 3.3: one ruling (finding 70), no branch (the desk's builder); part 7's second reads get its blank.
- Nothing settled by gate 4: the dropped list stays at 16. Minutes unchanged (one line added).
- Ten ready branches marked "At landing: conflicts with main since gate 3 (16:47 UTC), not gate 4" (eight) or "since landing 2 (13:37 UTC), not gate 4" (two), with their files. The brief's wording "since gate 4" was not used: no branch's state changed with gate 4 (each conflicts at `e3dad43b7` too), so the page names the gate that caused it.

## Rows 150 to 160

None landed: no head is an ancestor of main, no changed file equals main's copy. Gate 4 held only the desk's three branches. Row 159's finding was taken "as written" by the desk on `wip/c760-regions2` (data request 90), for its next gate.

## Rows and data requests for the main session

- Landing row: `wip/audit-changed-71` `b41f04348`, words only (the desk's `authority_facts.py`, `eia930_emissions.py`, `docs/methods/emissions.md`); reaches the 78 authority files at the data machine's next build.
- Not for landing: `wip/audit-changed-70` (for Samuel).
- Data request (the desk, before 1 December): pull `eia930_emissions.py --more` once without `--days`, or give the regions' period figure only at 80 percent of its hours (finding 70).
- Data request (the desk): name SPPSOUTH_HUB from January 2021 in `docs/methods/hub_prices_history_2018.md` when the table is rewritten with it.

## Slips

- One command held `cat > /dev/null` by mistake and waited on its input until stopped (no write, no push happened in it); the commit was redone with a message file.
