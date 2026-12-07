# D1: how many claims the hunts tested for each draft kept

Chain 805, part D, item D1. Answers data request 1 of `docs/reviews/analysis-model-audit-2026-11-26.md` (line 253) and extends it to the weekly hunt. Read only: no table written, no git change, no network, no model call. Scripts and their outputs are in `runs/c805/partd/`: `d1_common.py`, `d1_explore.py` (`d1_explore.out`), `d1_deep.py` (`d1_deep.out`), `d1_map.py` (`d1_map.out`), `d1_weekly.py` (`d1_weekly.out`).

Words used here. A claim is one row of a run file's `results`: one region of one candidate. A claim is "tested" when its row carries the key `passed` (the rule of `warehouse/analysis/findings/deep/whole_hunt.py`, `read`, and of `hunt.py` line 767); the rows left over are "no claim" (fewer than two full years, or no change) or a held grid's region. A draft is "kept" when its id is in the family file's `drafts`, and "loaded" when it is in `loaded` (added to the review list).

## In one screen

- **The deep hunt's run files on this disk are chain 502's only.** `runs/deep/2026-11-19/` holds 26 folders, every draft file of which names chain 502 (`d1_map.out`, "the chain named in each run folder's draft files"). None of chain 164's 19 folders (`whole_hunt.HUNTS[164]`) is here, and `C:\Users\Shared\Documents\erw` has no `runs/deep`.
- **Chain 502, all 26 folders:** 2,377 claims (rows), 100 with no claim, 0 marked as a held grid, **2,277 tested, 1,418 passed, 338 drafts kept, 330 loaded**: 6.74 claims tested per draft kept, 4.20 passing claims per draft kept (`d1_deep.out`, "totals"; keys `claims`, `passed`, `drafts`, `loaded` and the rows of `results` in each `<family>.json`).
- **The 23 folders tested by the five tests** (`hunt.test_claim`): **N = 2,140 tested, k = 1,360 passed (k/N 0.6355)**, 292 drafts kept: 7.33 tested per draft, 4.66 passing per draft. The other 3 folders (`events`, `large_load`, `large_load_size`) run their own tests: 137 tested, 58 passed, 46 drafts.
- **The counts are not whole for chain 502.** The family files account for 330 of the 364 drafts of 19 November. For 34 drafts (15 of weather, 19 of authorities) the run that made them left no family file here, so the claims tested behind them are not on this disk (see "The counts against the audit's").
- **Chain 164's 185 drafts, and 18 of the forty, have no run file here.** Their claims tested cannot be stated.
- **What finding 1 lacks.** The audit states no single per-claim false pass rate. It states a share of no-trend series passing all five tests by kind of series (lines 85 to 89): 11.5 to 15.6 percent, 37.8 to 43.2 percent, 50.3 to 82.8 percent. Times N = 2,140 that is 246 to 333, 808 to 925, or 1,075 to 1,771 passes, against the 1,360 that passed (`d1_deep.out`, "item 3"). The arithmetic assumes independent claims of one kind, which they are not.
- **The weekly hunt, 11 runs in `C:\Users\Shared\Documents\erw\runs\hunt\`:** 143 claims a run (137 on 5 December), 70 to 96 tested, 50 passing under three tests (to 19 October) and 25 under five (from 24 October). Summed over the runs: 955 tested, 375 passed, 41 drafts, 32 added to the review list: 23.29 tested per draft. Counted once: 96 distinct claims ever tested, 50 ever passing, 33 ever drafted (`d1_weekly.out`).
- **The forty:** 22 are chain 502's and 18 chain 164's. 21 join one run folder, each by its draft id; 19 do not (the 18 of chain 164, and number 19, an authorities draft of the missing run).

## The deep hunt, family by family (chain 502, 19 November 2026)

Source: `runs/deep/2026-11-19/<folder>/<file>`, written by `builder.run` (`warehouse/analysis/findings/deep/builder.py` lines 362 to 366: keys `candidates`, `claims` = `len(results)`, `passed`, `drafts`, `loaded`, `dry_run`, `results`) and, for `events` and `large_load`, by those modules' own `run` (no `candidates` key; the candidate count there is the distinct `candidate` values of the rows, which are event names and tariff measures). Printed by `d1_deep.py`. Every file agrees with itself (claims = rows, passed = rows passed, drafts = rows drafted, rows = tested + no claim) except weather's draft files, below. The docs family is where the folder's drafts sit in `docs/findings/`, joined by draft id (`d1_map.out`).

| Run folder | File | Drafts go to (docs/findings) | Candidates | Claims (rows) | No claim | Tested | Passed | Drafts kept | Loaded | Tested per draft | Passed of tested |
|---|---|---|---|---|---|---|---|---|---|---|---|
| authorities | authorities.json | authorities | 2 | 79 | 19 | 60 | 13 | 7 | 7 | 8.57 | 0.22 |
| boem502 | boem502.json | oil_products_world | 3 | 3 | 0 | 3 | 3 | 3 | 3 | 1.00 | 1.00 |
| cross502 | cross502.json | cross_family | 4 | 28 | 0 | 28 | 10 | 9 | 9 | 3.11 | 0.36 |
| cross502_util | cross502_util.json | cross_family | 2 | 26 | 0 | 26 | 12 | 8 | 8 | 3.25 | 0.46 |
| events | events.json | events | 9 (rows) | 113 | 0 | 113 | 42 | 30 | 30 | 3.77 | 0.37 |
| forecasts | forecasts.json | forecasts | 3 | 108 | 0 | 108 | 67 | 18 | 18 | 6.00 | 0.62 |
| forecasts_revisions | forecasts_revisions.json | forecasts | 2 | 74 | 0 | 74 | 25 | 12 | 12 | 6.17 | 0.34 |
| gas502 | gas502.json | gas | 2 | 94 | 0 | 94 | 31 | 10 | 10 | 9.40 | 0.33 |
| large_load | large_load.json | large_load | 17 (rows) | 17 | 0 | 17 | 15 | 15 | 15 | 1.13 | 0.88 |
| large_load_size | large_load.json | large_load | 7 (rows) | 7 | 0 | 7 | 1 | 1 | 1 | 7.00 | 0.14 |
| misc502 | misc502.json | markets_operations (3), other_us (2) | 2 | 100 | 0 | 100 | 5 | 5 | 5 | 20.00 | 0.05 |
| oilx502 | oilx502.json | oil_products_world | 2 | 87 | 51 | 36 | 13 | 12 | 12 | 3.00 | 0.36 |
| ops502 | ops502.json | markets_operations | 4 | 89 | 1 | 88 | 27 | 10 | 10 | 8.80 | 0.31 |
| part_d | part_d.json | coal_uranium_metals (5), emissions_climate (9), gas (6) | 6 | 156 | 4 | 152 | 102 | 20 | 20 | 7.60 | 0.67 |
| regions | regions.json | regions | 10 | 57 | 2 | 55 | 35 | 27 | 27 | 2.04 | 0.64 |
| rte502 | rte502.json | world_power | 6 | 6 | 0 | 6 | 3 | 3 | 3 | 2.00 | 0.50 |
| seds502 | seds502.json | demand | 5 | 258 | 2 | 256 | 243 | 18 | 18 | 14.22 | 0.95 |
| seds502_tariffs | seds502_tariffs.json | tariffs_policy | 3 | 156 | 0 | 156 | 156 | 12 | 12 | 13.00 | 1.00 |
| the_rest | the_rest.json | none (a dry run) | 2 | 19 | 1 | 18 | 9 | 8 | 0 | 2.25 | 0.50 |
| trade | trade.json | trade | 9 | 196 | 1 | 195 | 76 | 34 | 34 | 5.74 | 0.39 |
| utilities861 | utilities861.json | other_us | 4 | 276 | 0 | 276 | 187 | 17 | 17 | 16.24 | 0.68 |
| weather | weather.json | weather | 2 | 26 | 0 | 26 | 3 | 3 | 3 | 8.67 | 0.12 |
| world_power | world_power.json | world_power | 6 | 96 | 8 | 88 | 74 | 16 | 16 | 5.50 | 0.84 |
| worldco2 | worldco2.json | emissions_climate | 3 | 93 | 1 | 92 | 89 | 12 | 12 | 7.67 | 0.97 |
| worldcoal | worldcoal.json | coal_uranium_metals | 3 | 57 | 0 | 57 | 49 | 12 | 12 | 4.75 | 0.86 |
| worldoil | worldoil.json | gas (8), oil_products_world (8) | 4 | 156 | 10 | 146 | 128 | 16 | 16 | 9.12 | 0.88 |

Totals (`d1_deep.out`, "totals"):

| Set of folders | Folders | Claims (rows) | No claim | Tested | Passed | Drafts kept | Loaded | Tested per draft kept | Passed per draft kept | Passed of tested |
|---|---|---|---|---|---|---|---|---|---|---|
| All | 26 | 2,377 | 100 | 2,277 | 1,418 | 338 | 330 | 6.74 | 4.20 | 0.62 |
| Tested by the five tests | 23 | 2,240 | 100 | 2,140 | 1,360 | 292 | 284 | 7.33 | 4.66 | 0.64 |
| Events and large load (their own tests) | 3 | 137 | 0 | 137 | 58 | 46 | 46 | 2.98 | 1.26 | 0.42 |
| Not a dry run | 25 | 2,358 | 99 | 2,259 | 1,409 | 330 | 330 | 6.85 | 4.27 | 0.62 |
| Five tests and not a dry run | 22 | 2,221 | 99 | 2,122 | 1,351 | 284 | 284 | 7.47 | 4.76 | 0.64 |

- No claim is counted twice: the 2,377 rows are 2,377 distinct (candidate, region) pairs, and no candidate name is in two folders (`d1_deep.out`).
- Why a tested claim failed, the 23 five-test folders, 780 failures (a claim can fail several tests): "at least one typical yearly move" 541, "half the change remains without the first year" 465, "survives a change of window" 397, "holds in more than one year" 38, "sample large enough" 32 (`d1_deep.out`).
- Passed of tested by the span of years from first to last (the files keep no count of full years; the span is its upper limit): span 2 to 5, 14 of 66; 6 to 8, 138 of 460; 9 to 12, 323 of 458; 13 to 24, 126 of 279; 25 to 36, 544 of 651; 37 to 46, 215 of 226 (`d1_deep.out`, "grouped").

## The counts against the audit's and the method note's

| What is said | Where | What this disk gives | Agrees? |
|---|---|---|---|
| 549 drafts in `docs/findings/` | audit line 35; `automated_analysis_findings.md` line 171 | 549 `.md` files, each naming its draft id: 185 of chain 164 (6 November), 364 of chain 502 (19 November) (`d1_map.out`) | yes |
| 364 drafts of 19 November | `findings-shortlist-2026-11-19.md` line 8; `findings-audit-2026-11-19.md`, 364 rows marked "19 Nov" | 364 `.md` files name chain 502 and 2026-11-19, the same 364 rows | yes |
| the same 364, in the run files | | 353 draft files in the 26 folders; 345 of them are among the 364; 8 are the dry run `the_rest`, in no docs family. The family files' `drafts` name 338, `loaded` 330 | differs: 34 short |
| 2,277 claims tested over 26 families, chain 502 | `automated_analysis_findings.md` line 178 | 2,277 | yes |
| 234 candidates | audit lines 13, 35, 92; `a7.out.txt` | 234 summed over 41 modules: 135 in chain 164's 19 modules, 99 in chain 502's. The run files hold rows for 83 of those 99, and for 6 more that `a7` does not count (2 of `cross502_util`, 2 of `forecasts_revisions`, 2 of `the_rest`): 89 in the five-test files | in part |
| "thousands of claims for 549 drafts" | audit line 92 | for chain 502's part: 2,277 tested for 338 kept, not whole; chain 164's part not on this disk | cannot be confirmed for the 549 |

Why the run files are 34 drafts short of the 364 (`d1_deep.out`, "the folder's draft files against the family file's drafts"; `d1_map.out`, "chain 502's drafts that join no run folder"):

- **Weather, 15 drafts.** The folder holds 18 draft files; `weather.json` (computed 12:45:29 UTC) lists 3 drafts and 2 candidates, `cdd` and `hdd`. The other 15 files were computed at 11:23 UTC and name 10 other candidates (`hot_hours`, `winter_temp`, `hot_mw`, `cold_hours`, `cold_ratio`, `summer_temp`, `cold_mw`, `min_temp`, `hot_ratio`, `max_temp`), none of which has a row in `weather.json`. `weather.py` takes `--only` and writes one `weather.json` a day's folder: the later run replaced the earlier run's file. The claims tested at 11:23 are not on this disk.
- **Authorities, 19 drafts.** `docs/findings/authorities/` holds 26 drafts of chain 502; 7 join the run folder. The other 19 (candidates `ba_co2_intensity`, `ba_coal_co2_share`, `ba_gen_ratio`, `ba_mean_mw`, `ba_peak_mw`) say in their own CSV headers that they were computed at 11:43 UTC on 19 November; `authorities.json` (computed 12:57:39 UTC) holds 2 candidates, `ba_top_winter` and `ba_load_factor`. The folder holds no draft file of the 19, and why their files are absent where weather's earlier files remain I cannot see from this disk.
- So of `a7`'s 99 candidates in chain 502's modules, 16 have no row in any run file here: 5 of authorities' 7 and 11 of weather's 13.

Families of `docs/findings/` with no run folder here (all chain 164, `d1_map.out`, the family table): `generation_pipeline` (35 drafts), `prices` (33) and `queues_deals_datacenters` (27) wholly; and the chain 164 part of `coal_uranium_metals` (8), `cross_family` (8), `demand` (12), `emissions_climate` (7), `gas` (11), `markets_operations` (7), `oil_products_world` (18), `other_us` (7) and `tariffs_policy` (12): 185 drafts. The folders their runs wrote, by each module's own `builder.run` line: `prices`, `prices_markets`, `prices_fuels`, `demand`, `generation_pipeline_buildout`, `generation_pipeline_mix`, `generation_pipeline_fleets`, `gas`, `oil_products_world_oil`, `oil_products_world_regional`, `oil_products_world_world`, `coal_uranium_metals`, `emissions_climate`, `queues_deals_datacenters_queues`, `queues_deals_datacenters_datacenters`, `tariffs_policy_retail`, `markets_operations`, `other_us`, `cross_family`.

Held grids, counts only. `builder.run` marked 0 of the 2,377 rows as a held grid. 59 rows carry the name of ISO-NE, MISO, NYISO or SPP in their region words (55 tested, 19 passed, 11 drafted, 10 of them outside the dry run), in `authorities`, `cross502`, `forecasts`, `forecasts_revisions`, `the_rest` and `trade` (`d1_deep.out`, "rows whose region words name a held or paused grid"). The method note's line 177 says the deep hunt checks the region's key only. No figure of those grids is given here.

## What finding 1 needs

The audit states no single per-claim false pass rate. Its simulation (`docs/reviews/analysis-model-audit-2026-11-26/a1.out.txt`, column `share_passing_all_five`; the audit's lines 85 to 89) gives, for a yearly series with no trend, the share passing all five tests at six lengths:

| Series with no trend (audit lines 87 to 89) | Lowest and highest share (a1.out.txt) | Times N = 2,140 (deep, five-test folders) | Times N = 88 (weekly, 24 October to 28 November) | Times N = 96 (weekly, 5 December) |
|---|---|---|---|---|
| independent years | 0.1148 to 0.1555 | 245.7 to 332.8 | 10.1 to 13.7 | 11.0 to 14.9 |
| persistent years (AR(1), rho 0.7) | 0.3775 to 0.4320 | 807.9 to 924.5 | 33.2 to 38.0 | 36.2 to 41.5 |
| a random walk | 0.5025 to 0.8277 | 1,075.3 to 1,771.3 | 44.2 to 72.8 | 48.2 to 79.5 |
| Passed in fact (k) | | 1,360 (k/N 0.6355) | 25 (k/N 0.2841) | 25 (k/N 0.2604) |

(`d1_deep.out`, "item 3"; `d1_weekly.out`, "item 3 for the weekly hunt".)

- Stated plainly, under the audit's framing: if all 2,140 claims of the deep hunt's five-test folders were independent series with no trend, the five tests would pass 246 to 333 of them were their years independent, 808 to 925 were their years persistent, and 1,075 to 1,771 were they random walks. 1,360 passed. For 292 drafts kept that is 7.33 claims tested and 4.66 passing for each.
- What this arithmetic does not say. The claims are not independent (regions of one candidate share years and causes; 156 of 156 passed in `seds502_tariffs`, 243 of 256 in `seds502`). The series are not of one kind. The audit's simulation ran with `n_floor` 1, so its "sample large enough" test always passed, where each candidate sets its own floor. It is a comparison of counts, not a test.
- The weekly runs before 24 October carry three tests a claim, which the audit did not simulate; no rate is applied to them.
- Not available for chain 164: N and k.

## The weekly hunt, run by run

Source: `C:\Users\Shared\Documents\erw\runs\hunt\<day>\hunt.json` (keys `hunt_version`, `patterns`, `claims`, `passed`, `drafts`, `loaded`, `dry_run`, `multiple_comparisons`, `results`; written by `hunt.py` lines 810 to 812) and `C:\Users\Shared\Documents\erw\runs\weekly_hunt.log`. Printed by `d1_weekly.py`. The folder lists 11 days and `state.json`: 2026-10-13, 10-14, 10-17, 10-19, 10-24, 10-31, 11-07, 11-14, 11-21, 11-28, 12-05. Held: rows whose reason is that the grid needs a license or is held (a count of rows not tested; no figure of a grid).

| Day | Version | Patterns | Claims (rows) | Held grid | No claim | Tested | Pass the tests | Tests a claim | Drafts | Added to the review list | Dry run | Tested per draft | Log line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-13 | 1.1.0 | 20 | 143 | 44 | 29 | 70 | 50 | 3 | 12 | 12 | no | 5.83 | none |
| 2026-10-14 | 1.1.0 | 20 | 143 | 44 | 12 | 87 | 50 | 3 | 12 | 12 | no | 7.25 | none |
| 2026-10-17 | 1.1.0 | 20 | 143 | 44 | 12 | 87 | 50 | 3 | 8 | 8 | no | 10.88 | line 27, agrees |
| 2026-10-19 | 1.2.0 | 20 | 143 | 44 | 12 | 87 | 50 | 3 | 1 | 0 | yes | 87.00 | none |
| 2026-10-24 | 1.3.0 | 20 | 143 | 44 | 11 | 88 | 25 | 5 | 0 | 0 | no | none | line 53, agrees |
| 2026-10-31 | 1.3.0 | 20 | 143 | 44 | 11 | 88 | 25 | 5 | 0 | 0 | no | none | line 79, agrees |
| 2026-11-07 | 1.3.0 | 20 | 143 | 44 | 11 | 88 | 25 | 5 | 0 | 0 | no | none | line 105, agrees |
| 2026-11-14 | 1.3.0 | 20 | 143 | 44 | 11 | 88 | 25 | 5 | 2 | 0 | no | 44.00 | line 132, agrees |
| 2026-11-21 | 1.3.0 | 20 | 143 | 44 | 11 | 88 | 25 | 5 | 2 | 0 | no | 44.00 | line 159, agrees |
| 2026-11-28 | 1.3.0 | 20 | 143 | 44 | 11 | 88 | 25 | 5 | 2 | 0 | no | 44.00 | line 186, agrees |
| 2026-12-05 | 1.3.0 | 20 | 137 | 38 | 3 | 96 | 25 | 5 | 2 | 0 | no | 48.00 | line 213, agrees |

Over the runs (`d1_weekly.out`, "over the runs" and "counted once"):

| Set of runs | Runs | Claims (rows) | Tested | Passed | Drafts | Added | Tested per draft | Tested per draft added |
|---|---|---|---|---|---|---|---|---|
| All in the folder | 11 | 1,567 | 955 | 375 | 41 | 32 | 23.29 | 29.84 |
| Not a dry run | 10 | 1,424 | 868 | 325 | 40 | 32 | 21.70 | 27.12 |
| Versions before 1.3.0 (three tests) | 4 | 572 | 331 | 200 | 33 | 32 | 10.03 | 10.34 |
| Version 1.3.0 (five tests) | 7 | 995 | 624 | 175 | 8 | 0 | 78.00 | none |
| The weekly runs, 7 November to 5 December | 5 | 709 | 448 | 125 | 8 | 0 | 56.00 | none |

- Each run tests the same patterns again, so the sums above count a claim once a run. Counted once over all 11 runs: 143 distinct claims (the rows' `key`), 96 ever tested, 50 ever passing, 33 ever drafted under 35 draft ids: 2.91 claims ever tested for each claim ever drafted.
- The 8 drafts of the four runs from 14 November to 5 December are the same two each week (`stress_day_imports` for CAISO and for ERCOT, ids `scan-hunt-b0e45172c6b7` and `scan-hunt-cff83bb684c8`), and none was added: the log's lines 131, 158, 185 and 212 say "0 draft(s) added to scanner_drafts; 2 already there or with an open draft".
- Every `hunt.json` agrees with itself, and with the log's line where the log has one. The file's `multiple_comparisons` (from 24 October) gives the same tested and passing counts as the rows.

## The forty, each with its family's counts

Source: `docs/reviews/findings-shortlist-2026-11-19.md` (each heading and its chart line, `docs/findings/<family>/<slug>`), joined to a run folder by the draft id its `.md` names, by the folder's own `docs/<family>/<slug>.md` and by the slug of a drafted row; where a draft joins, the routes agree (`d1_map.out`, "item 4"). "Family" counts are the run folder's file; "candidate" counts are that file's rows of the draft's own candidate. Numbers 8 and 9 rest on EIA's rows for New York and for New England: flagged "held grid", no figure of either is given.

| n | Draft (docs/findings/) | Chain | Run folder | Family: tested | Family: passed | Family: drafts kept | Candidate | Candidate: tested | Candidate: passed | Candidate: drafted |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | demand/sub-mean-pjm-sub-dom | 164 | none here | | | | | | | |
| 2 | other_us/util-commercial-u861-19876-va | 502 | utilities861 | 276 | 187 | 17 | util_commercial | 69 | 42 | 6 |
| 3 | markets_operations/tight-solar-ercot-tight-solar | 164 | none here | | | | | | | |
| 4 | prices/midday-discount-ercot-lz-west | 164 | none here | | | | | | | |
| 5 | prices/evening-premium-ercot-hb-south | 164 | none here | | | | | | | |
| 6 | prices/cheapest-hour-ercot-hb-north | 164 | none here | | | | | | | |
| 7 | other_us/util-commercial-u861-14127-ne | 502 | utilities861 | 276 | 187 | 17 | util_commercial | 69 | 42 | 6 |
| 8 | trade/pair-flow-rp-can-ny (held grid) | 502 | trade | 195 | 76 | 34 | pair_flow | 21 | 9 | 8 |
| 9 | trade/region-against-rn-ne (held grid) | 502 | trade | 195 | 76 | 34 | region_against | 10 | 6 | 2 |
| 10 | cross_family/battery-per-peak-caiso-bat-peak | 164 | none here | | | | | | | |
| 11 | authorities/ba-load-factor-ba-erco | 502 | authorities | 60 | 13 | 7 | ba_load_factor | 42 | 11 | 5 |
| 12 | queues_deals_datacenters/dc-construction-us-dc-build | 164 | none here | | | | | | | |
| 13 | demand/seds-elec-comm-sd-va | 502 | seds502 | 256 | 243 | 18 | seds_elec_comm | 50 | 50 | 4 |
| 14 | generation_pipeline/gas-heat-rate-hr-gas-us | 164 | none here | | | | | | | |
| 15 | gas/lng-share-us-lng | 164 | none here | | | | | | | |
| 16 | prices/henry-hub-volatility-us-henry-hub | 164 | none here | | | | | | | |
| 17 | oil_products_world/gasoline-crack-crack-gasoline | 164 | none here | | | | | | | |
| 18 | large_load/tariff-min-bill-pct | 502 | large_load | 17 | 15 | 15 | tariff_min_bill_pct | 1 | 1 | 1 |
| 19 | authorities/ba-co2-intensity-ba-erco | 502 | none here (the 11:43 run) | | | | | | | |
| 20 | prices/wide-spread-days-ercot-lz-west | 164 | none here | | | | | | | |
| 21 | events/cold-2026-tex | 502 | events | 113 | 42 | 30 | cold_2026 | 12 | 7 | 5 |
| 22 | events/elliott-2022-car | 502 | events | 113 | 42 | 30 | elliott_2022 | 13 | 10 | 5 |
| 23 | coal_uranium_metals/uranium-price-us-uranium-price | 164 | none here | | | | | | | |
| 24 | coal_uranium_metals/us-origin-uranium-us-uranium-origin | 164 | none here | | | | | | | |
| 25 | coal_uranium_metals/wc-consumption-wc-ind | 502 | worldcoal | 57 | 49 | 12 | wc_consumption | 19 | 17 | 4 |
| 26 | emissions_climate/power-co2-per-mwh-co2mwh-us | 164 | none here | | | | | | | |
| 27 | coal_uranium_metals/us-enrichment-share-us-enrich-origin | 164 | none here | | | | | | | |
| 28 | regions/coal-share-st-se-cow | 502 | regions | 55 | 35 | 27 | coal_share | 6 | 6 | 4 |
| 29 | regions/gas-share-st-fla-ng | 502 | regions | 55 | 35 | 27 | gas_share | 6 | 6 | 4 |
| 30 | regions/solar-share-st-sw-sun | 502 | regions | 55 | 35 | 27 | solar_share | 6 | 6 | 3 |
| 31 | tariffs_policy/commercial-sales-com-sales-us | 164 | none here | | | | | | | |
| 32 | world_power/eu-share-coal-eu-el | 502 | world_power | 88 | 74 | 16 | eu_share_coal | 15 | 12 | 3 |
| 33 | weather/cdd-wd-tex | 502 | weather (the 12:45 run) | 26 | 3 | 3 | cdd | 13 | 2 | 2 |
| 34 | world_power/eu-share-solar-eu-eu27-2020 | 502 | world_power | 88 | 74 | 16 | eu_share_solar | 16 | 14 | 2 |
| 35 | world_power/eu-net-imports-eu-pt | 502 | world_power | 88 | 74 | 16 | eu_net_imports | 16 | 11 | 3 |
| 36 | world_power/eu-share-wind-eu-fi | 502 | world_power | 88 | 74 | 16 | eu_share_wind | 16 | 16 | 3 |
| 37 | oil_products_world/us-liquids-share-us-world-liquids | 164 | none here | | | | | | | |
| 38 | gas/wog-gas-exports-wog-usa | 502 | worldoil | 146 | 128 | 16 | wog_gas_exports | 33 | 26 | 4 |
| 39 | markets_operations/reactor-power-rp-us | 502 | misc502 | 100 | 5 | 5 | reactor_power | 95 | 3 | 3 |
| 40 | coal_uranium_metals/wc-exports-wc-idn | 502 | worldcoal | 57 | 49 | 12 | wc_exports | 19 | 15 | 4 |

- Joined: 21 of 40, all by draft id (18 also by the folder's own docs copy and by slug; numbers 25 and 40 by id and slug, `worldcoal` having no docs copy; number 18 by id and docs copy).
- Not joined: 19. Eighteen are chain 164's drafts of 6 November (numbers 1, 3, 4, 5, 6, 10, 12, 14, 15, 16, 17, 20, 23, 24, 26, 27, 31, 37). One is chain 502's: number 19, `authorities/ba-co2-intensity-ba-erco`, of the 11:43 UTC run whose file is not here.
- Events and large load (numbers 18, 21, 22) were tested by their modules' own tests, not the five tests of a yearly series.
- The family numbers are of the run folder, which is not the docs family: `docs/findings/other_us` holds drafts of `utilities861` and `misc502`, `docs/findings/gas` of `gas502`, `part_d` and `worldoil`, and so on (the family table above).

## What could not be done

- **Chain 164's counts.** No run file of chain 164 is on this disk (`runs/deep/` holds the one day 2026-11-19, all chain 502; `C:\Users\Shared\Documents\erw\runs\deep` does not exist). Candidates, claims tested and passed are unknown for its 185 drafts and for 18 of the forty. Only `erw-w2` and `erw` were looked in; no other worktree or machine was searched.
- **Chain 502's two overwritten runs.** The claims tested by weather's 11:23 UTC run (15 drafts, 10 candidates) and by authorities' 11:43 UTC run (19 drafts, 5 candidates) are not held: each folder's family file is that of a later run of other candidates. The 2,277 tested is therefore a floor for chain 502, not its whole count, and "tested per draft kept" (6.74) is of the 338 drafts the files name, not of the 364.
- **A count of claims tested for all 549 drafts.** Not computable from this disk, for the two reasons above.
- **A single chance figure.** The audit gives no per-claim false pass rate, only shares by kind and length of series; none was invented. The run files keep each claim's first and last year but not its count of full years, so no rate could be matched to each claim's length.
- **Why authorities' 19 draft files are absent** from the run folder while weather's 15 earlier files remain: not visible in the files read.
- **The weekly hunt before 13 October, and second runs of a day.** The folder's first day is 2026-10-13; the log's first summary line is for 17 October (its first lines begin inside a run), so 13, 14 and 19 October have no log line to compare. The folder of 13 October holds files of 20 draft ids where its `hunt.json` names 12; whether an earlier run of that day was replaced is not recorded in the files read.
- Nothing was re-run: no hunt, no test, no table read. Every number is a count of keys or rows of the files named.
