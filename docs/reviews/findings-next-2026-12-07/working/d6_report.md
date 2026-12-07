# D6: where finding 2 of the analysis audit stands today

Chain 805, part D, item D6. Read on 7 December 2026 from 00:11 to 00:24 UTC, on the worktree `C:\Users\Shared\Documents\erw-w2`, branch `wip/c805-dec6` at `97c1b3d9c`. The finding: "Held and paused grids' figures in public files", finding 2 of `docs/reviews/analysis-model-audit-2026-11-26.md` (session 10204, commit `582fa1f74`, 26 November 2026).

Nothing was changed outside `runs/c805/partd/`. No request, no build, no server, no model call. No figure of ISO-NE, MISO, NYISO or SPP is printed here or in any output file: counts of files and rows, names and dates only.

Scripts and outputs, all in `runs/c805/partd/`: `d6_census.py` (`d6_census.out`), `d6_proxy.mjs` (`d6_proxy.out`), `d6_extra.py` (`d6_extra.out`), `d6_scanner.py` and `d6_scanner2.py` (their `.out`), `d6_peek.py` (shapes only).

## In one screen

| Place | The audit, 26 November | Today | State |
|---|---|---|---|
| 1. Impact study's default card and download | 56 NYISO daily values in `control_value`; default control NYISO New York City; file open to anyone | 0 NYISO values. The default control is SPP South Hub day ahead; the file holds 56 rows of it; the file is still served to a stranger and to a reviewer | changed in part |
| 2. Gallery `docs/analysis/gallery/` | NYISO 88, ISO-NE 54, MISO 48, SPP 12 files | NYISO 0, ISO-NE 0, MISO 0, SPP 16 files; `run.py` reads the license file and skips the three; two old watch charts (NYISO's and SPP's regulation prices) are still in the folder | changed in part |
| 3. Weekly `results.json` | `watch_nyiso_reg` and `watch_spp_regup` in every week since the holds | neither line in any of the 7 weeks; `watch_curtailment_spp` (SPP's own curtailment) in 6 of 7; every week file answers 404 on the site by the proxy's rule | changed in part |
| 4. Deep hunt's drafts 8 and 9 | `grid_of` passes `rp_can_ny` and `rn_ne`; the note said the opposite | `grid_of` passes both, unchanged; 4 draft files on disk; the note now states the difference | changed in part (words only) |
| 5. Scanner | reads `coverage.csv`, never the license file; daily chart `HELD` is NYISO and SPP | the same | still as the audit found it |

- **Closed for the three grids the license file holds (ISO-NE, MISO, NYISO)** in the gallery, the weekly results and the impact download. Commits: `8fcf85de3` (26 November, landed by `66d07052c` at 20:42 UTC), `ecc57e07b` (28 November), `3fc0f4ff5` (28 November, landed by `6649885e1` on 29 November, "Samuel's yes of 29 November").
- **Not closed for SPP.** The sources disagree on SPP (next section). The impact download's control column, 16 gallery charts and one watch line are SPP's own figures in files a stranger is served, or in the repository's own files.
- **The code that reads drafts and flags is as it was**: `hunt.grid_of`, `builder.run`, `findings_scanner.public_time_tables`, `daily_chart.HELD`.

## Which grids are held today, by source

All from `d6_census.out`, section A (script `d6_census.py`).

| Source | What it gives |
|---|---|
| `warehouse/metadata/license_status.csv` (50 rows, all "license needed", all from 2026-10-21, none with a permission) | ISO-NE, MISO, NYISO: the grids among the deciding publishers (30, 28 and 35 tables name each). 0 rows name SPP, 0 name PJM |
| `warehouse/metadata/paused_sources.csv` | scopes `miso` (2026-10-04) and `vascc` (2026-10-10) |
| `daily_chart.HELD` | `nyiso`, `spp` (the owner's hold of 12 October; `docs/roadmap.md` line 105) |
| `hunt.blocked_grids()` (copied) | `isone`, `miso`, `nyiso`, `spp` |
| `watch.held_grids()` (copied) | `isone`, `miso`, `nyiso`, `spp` (the license grids plus a literal `nyiso`, `spp`) |
| `run.held_isos()`, the gallery (copied) | `isone`, `miso`, `nyiso` |
| `findings_common.held_grid_codes()` and `impact_study.held_reason`, the cards | `isone`, `miso`, `nyiso` |
| `site/data/license_status.json` (written 2026-12-05, same 50 tables), `lib/license.ts` `licenseHeldGrids` restated | `isone`, `miso`, `nyiso` |
| `site/app/research/page.tsx` `HELD`; `site/lib/reviewer.ts` `HELD_GRID_WORD`; `site/proxy.ts` `HELD_FILES` | `pjm`, `miso`, `nyiso`, `isone` (with `nyis`, `isne`, `iso-ne`); no `spp` word; the proxy names `watch_spp_regup` by its name |
| `docs/licenses_holds.csv` (14 rows, all dated 2026-10-21) | ISO-NE, NYISO |
| `warehouse/metadata/coverage.csv` | NYISO: 7 public tables, 7 of them license needed. MISO: 1 of 1. SPP: 7 public tables, 0 license needed |

Where they disagree:

- **SPP.** Held in `daily_chart.HELD`, `hunt.blocked_grids` and `watch.held_grids` (and in this review's own rule set). Not held in the license file, so not in `run.held_isos`, the cards' `held_grid_codes`, `impact_study.held_reason`, `lib/license.ts`, the research page's `HELD`, or the proxy's grid words.
- **PJM.** In no warehouse list and no license row, but in the site's three word lists.
- **ISO-NE and MISO.** In every list that reads the license file; not in `daily_chart.HELD` (their license-needed tables leave the daily chart through the license file, which `daily_chart.public_tables` subtracts).
- **`docs/licenses_holds.csv`** is of 21 October and names no MISO row.

## The five places

### 1. The impact study's default card and its download: changed in part

- **The file today** (`site/public/findings/erw_2026_impact_event_control.csv`, `d6_census.out` section B): 4 header lines, 56 data rows, columns `day, t, period, after, in_window, series_value, control_value, diff`; 56 rows carry a `control_value`. Its header line reads "Series: ERCOT North Hub real-time price (ercot_hub_prices_daily); control: SPP South Hub day-ahead price (iso_zone_prices_history); date 2021-02-07; window 14 days", computed 2026-12-04T21:35:36Z. The header names no NYISO and no New York.
- **So: 0 NYISO values, 56 SPP values.** The control column is SPP's own day-ahead price. SPP is not "license needed"; it is held by `daily_chart.HELD` and blocked in the hunt. Held grid: no figure given here.
- **The catalogue** (`site/data/findings/catalogue.json`, `impact_study`): the control's default is `spp_south_da`. Five `nyiso_` series are still listed as choices by name; `impact_study.held_reason` refuses a held grid's price as series or control. `site/data/findings/impact_study.json` has the same parameters and 56 rows.
- **How it changed.** `ecc57e07b` (28 November, session 11200, done-line request 591) moved the default from NYISO New York City to SPP South Hub; `3fc0f4ff5` added `findings_common.withhold` for every card; `db21651f3` merged the first on 29 November.
- **The proxy** (`d6_proxy.out`, the exact path tested against the two expressions and the matcher copied out of `site/proxy.ts`): the matcher runs on `/findings/...`; `HELD_FILES` does not name this file; `exempt()` is true for an address with an extension. Answer: served, to a stranger and to a reviewer alike. `HELD_FILES` closes 42 of the 65 files of `site/public/findings` (battery, storage, seller words, the hourly curtailment CSV, the replication script, the rendered pictures); this file is among the 23 left open.
- **Stale words.** `docs/methods/automated_analysis_findings.md` line 62 still says "The default control is NYISO New York City, so the default card is that refusal until a person picks another control". `docs/methods/automated_analysis.md` line 160 says `spp_south_da`, as the code does.
- **Other downloads in the folder** (`d6_census.out`, counts of lines only; answers from `d6_proxy.out`): rows naming SPP in `erw_2026_grids_peak_hour_solar.csv` (192, served), `erw_2026_gas_share_hours.csv` (8, served), `erw_2026_negative_hours_hubs.csv` (8, served) and `erw_2026_grids_spikes_batteries.csv` (29, 404 by its battery word). `erw_2026_event_interchange_flips.csv` (served) has one row each for NYISO, ISO-NE, MISO and SPP under EIA-930's codes (`nyis`, `isne`, `miso`, `swpp`): EIA's rows. No other CSV there has a data row naming NYISO or ISO-NE.

### 2. The gallery: changed in part

- **Counts today** (`d6_census.out` section C; `docs/analysis/gallery`, 150 chart files): by `iso=` in the name and by each file's own `params.iso`: `ercot` 48, `caiso` 24, `spp` 16, none 62. NYISO 0, ISO-NE 0, MISO 0. The audit: 88, 54, 48 and SPP 12.
- **Where they went.** `8fcf85de3` (session 10000, 26 November 11:29 Pacific; merged to main at 20:42 UTC, after the audit's commit of 03:40 Pacific) deleted 142 gallery files (40, 40, 40 and 22 in four templates). `3fc0f4ff5` (session 11405, 28 November) deleted 48 more (16 in each of three templates). 142 plus 48 is the audit's 190.
- **Does the weekly run write them again?** No. `run.py` now imports `license_status` (`held_isos()`), and `gallery()` skips a combination whose `iso` is held, removes the old file, and records "held" in `index.json`. `index.json` (computed 2026-12-06T23:39:31Z) marks 88 NYISO, 72 ISO-NE and 92 MISO combinations "held", with no file. The weekly run of 6 December (commit `4dd518b02`, 23:39 UTC) rewrote the gallery and wrote none of them.
- **SPP is written.** `held_isos()` reads the license file only, so `iso=spp` is computed: 16 files in four templates (4 each in `peak_premium_block`, `da_rt_spread_by_hour`, `implied_heat_rate`, `negative_price_hours`), 4 of them added by the 6 December run. `docs/reviews/weekend-2026-11-28.md` line 70 lists "SPP's 12 charts" as not on the held-out branch.
- **Two old watch charts are still in the folder and in git**: `watch_nyiso_reg/.json` (table `nyiso_as_prices`, license needed, 104 plotted points) and `watch_spp_regup/.json` (`spp_as_prices`), both computed 8 November, last committed by `78b8666f9`. Neither is in `index.json`; `gallery()` removes old files only for a held `iso` parameter, and a line dropped from `WATCH` is no longer visited. On the site both answer 404 by the proxy (next section).
- **Not in the audit's count**: `forecast_error` holds 2 files each for `ba=nyis`, `isne`, `miso`, `swpp` and `pjm` (`d6_extra.out`): EIA-930's rows (`eia930_all_demand`, not license needed) about those regions.

### 3. The weekly results: changed in part

- **The two lines** (`d6_census.out` section D): `watch_nyiso_reg` and `watch_spp_regup` are in none of the 7 weeks' `results.json` (2026-W39, W40, W41, W43, W44, W45, W49). `3fc0f4ff5` rewrote W41, W43, W44 and W45; W39 and W40 never held watch lines (9 results each); W49 was computed on 2026-12-06T23:34:27Z without them.
- **`watch.py`** still writes both lines in `WATCH` (31 lines as written), then `HELD_WATCH` takes out every line whose entity's grid is in `held_grids()` and whose table name carries "price": exactly those two.
- **What remains: `watch_curtailment_spp`** (`spp_curtailment_daily`, entity `spp:SPP`), kept because its table name has no "price". It is in 6 weeks (W41 to W49), each with a headline value and 104 frame rows, and it is among W49's `also_moved`. Held grid: no figure given here.
- **No other held run.** No result of any week has `params.iso` of NYISO, ISO-NE, MISO or SPP (`d6_extra.out`: the values are `ercot`, `erco` or none). MISO, SPP and NYISO appear elsewhere only as words in source lines and citations of shared tables. Results naming a license-needed table: 2 in W39, 7 in W40, 8 in each later week, each run for ERCOT or with no grid parameter (`energy_deals` and `datacenter_facilities`, held whole, among them).
- **The site.** `build-content.mjs` still copies `docs/analysis` whole to `public/analysis-files` (no license test in that step) and puts every week's results in the content bundle. `site/proxy.ts` `HELD_FILES` (rule added by `c40c624de`, 5 December) names every file of a week folder: `/analysis-files/2026-W49/results.json` and `/analysis-files/2026-W45/results.json` both answer 404 to a stranger and a reviewer (`d6_proxy.out`). The files stay in the repository under `docs/analysis/`.

### 4. The deep hunt's drafts 8 and 9: changed in part (words only)

- **The code** (`d6_census.out` section E, `hunt.grid_of` copied and checked against the file's text): `grid_of("rp_can_ny")` is `rp`, `grid_of("rn_ne")` is `rn`; neither is in `blocked_grids()`. `deep/builder.py` still decides by `hunt.grid_of(region) in blocked`. As the audit found it.
- **The drafts** are on disk: `docs/findings/trade/pair-flow-rp-can-ny.md`, `pair-against-summer-rp-can-ny.md`, `region-against-rn-ne.md`, `region-net-rn-ne.md` (EIA-930's region tables, public).
- **The note** no longer says the opposite. `docs/methods/automated_analysis_findings.md` line 165: the never-drafted rule "is the weekly hunt's rule; the deep hunt (the section below) checks the region's name only". Line 177: "the deep hunt drafts EIA's own rows for New York and New England (regions `rp_can_ny`, `rn_ne`; chain 502's choice, under 'For Samuel's ruling' in its plan)". Both came with `6d912256f`, the audit's own words branch for finding 5.

### 5. The scanner: still as the audit found it

- **`findings_scanner.public_time_tables`** (`d6_census.out` section F): its one license test is `coverage.csv`'s `license != "public"`, at line 168 today as at the audit's commit. The file names `license_status` nowhere. `scanner.yaml` is unchanged since 11 October and still pairs `iso_zone_prices_history`.
- **What that scans.** Of 601 public tables in `coverage.csv`, 50 are license needed today. The run of 6 December scanned 463 tables, 25 of them license needed, 8 of those named for NYISO or ISO-NE, and 5 SPP tables (`d6_scanner.out`, `C:\Users\Shared\Documents\erw\runs\scanner\2026-12-06\scan_summary.json`). A paused publisher's series is skipped (`paused_sources.csv`; 142 series on 6 December).
- **`daily_chart.HELD`** is still `("nyiso", "spp")`; `public_tables` also subtracts the license-needed tables; `held_series()` tests an entity's prefix against `HELD` only.
- **In the runs since the audit** (11 days, 26 November to 6 December; `d6_scanner.out`, `d6_scanner2.out`): 2,230 flags, 37 of them on a license-needed table (`merchant_revenue_monthly` 26, `clean_energy_summary` 11). Each day 3 or 4 matches of the words MISO, NYIS, SPP or SWPP in a flag's key or label, in derived or EIA tables; no flag's entity begins with `nyiso:`, `isone:`, `miso:` or `spp:`. 0 of the 71 draft rows (summed over the days) name a held grid.

## The build's public copies

`site/public/analysis-files` (216 files, git-ignored, this worktree's build copy of 6 December 23:58 UTC) and `site/public/findings` (65 files, tracked). Counts by `d6_proxy.mjs`, which opens no file; "404" is `HELD_FILES` matched, for a stranger and a reviewer alike.

| Group (the path carries) | Files | Proxy's answer |
|---|---|---|
| `nyiso`: `gallery/watch_nyiso_reg/.json` | 1 | 404 |
| `isone`, `iso-ne` | 0 | |
| `miso`: `gallery/forecast_error/ba=miso_*` (EIA-930) | 2 | served |
| `spp`: `iso=spp` charts in four templates | 16 | served |
| `spp`: `gallery/watch_curtailment_spp/.json` | 1 | served |
| `spp`: `gallery/watch_spp_regup/.json` | 1 | 404 |
| under `site/public/findings`, any of the five | 0 | |

- Beside the five strings: `forecast_error` files for `ba=nyis`, `isne`, `swpp`, `pjm`, 2 each, served.
- Whole folders: `analysis-files` 62 files 404 and 154 served; `findings` 42 and 23.
- A rule test on three addresses not on disk (`.../peak_premium_block/hub=..._iso=nyiso_...json`, `iso=isone`, `iso=miso`): the proxy would serve each. Its gallery rule reads the template's folder name, not a file's `iso=`. Only `run.py`'s skip keeps those files from being written.

## What could not be done

- **No request to the live site.** The proxy's answers are worked from the text of `site/proxy.ts`, not observed. The matcher is read as an ordinary regular expression (`^` plus the string plus `$`), which is this script's reading of how Next compiles it, not Next's own compile. What the deployed build holds was not seen; the `analysis-files` copy is this worktree's.
- **The drafts' review states** (approved, dismissed) are in the live set, not on disk: not read. Whether drafts 8 and 9 moved is unknown here.
- **The repository's history** was not searched for the removed files; only today's files were counted.
- **`/research` as drawn** for a stranger or a reviewer was not rendered (no build, no server): only the proxy and `build-content.mjs` were read for place 3.
- **No test was run**, including `tests/test_ready_held_out_analysis.py` and `tests/test_session10000_held_files.py`. `tests/test_audit_analysis_2.py` is not on this checkout.
- **The weekly hunt's own runs** were not opened; `hunt.blocked_grids` was copied and run, not the hunt.
- A first run of `d6_census.py` undercounted the gallery by 31 files (a watch chart is named `.json`, which `glob` skips); the counts above are from the corrected run.
