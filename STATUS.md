# ERW status

Generated 2026-12-31 17:11 UTC by `warehouse/metadata/build_status.py`, which the daily run regenerates after coverage; the daily workflow commits it. Every number below is read from `warehouse/metadata/coverage.csv`, `warehouse/metadata/run_status.csv` or Supabase.

## Tables

| | Tables | Rows |
|---|---|---|
| All | 733 | 204,412,019 |
| Public | 616 | 180,046,164 |
| Internal (never shown publicly) | 117 | 24,365,855 |

Newest table refresh: 2026-12-31 16:03:17 UTC. Validator: 729 of 733 tables pass. Per-table detail: [`docs/coverage.md`](docs/coverage.md).

## Health gate

**Open.** The latest daily run on GitHub (2026-12-31) has 0 failed tables outside the known-gap list below. While the gate is closed, no session adds a new source or a new tool (`PRIORITIES.md`); fixing the failures, or a human adding one to the list, opens it. `python warehouse/metadata/build_status.py --gate` exits 1 while it is closed.

### Behind their publishers

**Closed.** 48 public tables stand behind their publisher by more than its own rhythm allows (one period, never less than 4 days nor more than 45: `warehouse/freshness.py`, from `warehouse/metadata/rhythms.csv`). The same `--gate` command exits 1 while there is one. 1 more wait for a publisher that is itself late, and 26 are stopped by a rule the ERW keeps.

| Table | Days past due | Allowed | Why |
|---|---|---|---|
| `energy_charts_belgium_hourly` | 67 | 4 | we hold 2026-10-23; the next period is due on 2026-10-25; last asked on 2026-10-24 |
| `energy_charts_central_europe` | 67 | 4 | we hold 2026-10-23; the next period is due on 2026-10-25; last asked on 2026-10-24 |
| `energy_charts_italy_power` | 67 | 4 | we hold 2026-10-22; the next period is due on 2026-10-25; last asked on 2026-10-24 |
| `energy_charts_portugal_power` | 67 | 4 | we hold 2026-10-22; the next period is due on 2026-10-25; last asked on 2026-10-24 |
| `energy_charts_southeast_europe_daily` | 67 | 4 | we hold 2026-10-22; the next period is due on 2026-10-25; last asked on 2026-10-24 |
| `rrc_lease_production_monthly` | 65 | 31 | we hold 2026-07-01; the publisher had 2026-09-01 on None; we last asked on 2026-10-01 |
| `eia_nuclear_outages_daily` | 6 | 4 | we hold 2026-12-23; the next period is due on 2026-12-25; last asked on 2026-12-25 |
| `eia_nuclear_outages_facility_daily` | 6 | 4 | we hold 2026-12-23; the next period is due on 2026-12-25; last asked on 2026-12-25 |
| `eia_nuclear_outages_generator_daily` | 6 | 4 | we hold 2026-12-23; the next period is due on 2026-12-25; last asked on 2026-12-23 |
| `ercot_storage_dam_offers_daily` | 6 | 4 | last asked on 2026-11-21; its publisher posts daily |
| `gfz_kp_index_3h` | 6 | 4 | we hold 2026-12-24; the next period is due on 2026-12-25; last asked on 2026-12-25 |
| `nrc_reactor_status` | 6 | 4 | we hold 2026-12-23; the next period is due on 2026-12-25; last asked on 2026-12-25 |
| `aeso_alberta_load_hourly` | 5 | 4 | we hold 2026-12-25; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `aneel_siga_plants` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `ba_trade_partners` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `caiso_reliability_daily` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `constraints_binding_hourly` | 5 | 4 | we hold 2026-12-26; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `constraints_binding_monthly` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `eia930_daily_total_interchange` | 5 | 4 | we hold 2026-12-24; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `eia930_region_fuel_hourly` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `eia930_region_hourly` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `eia930_region_pair_hourly` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `eia930_subba_demand_hourly` | 5 | 4 | we hold 2026-12-24; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `elexon_gb_demand_daily` | 5 | 4 | we hold 2026-12-24; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `equity_fundamentals_quarterly` | 5 | 4 | we hold 2026-12-22; the next period is due on 2026-12-26; last asked on 2026-12-26 |
| `ercot_peak_premium_annual` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `ercot_peak_premium_monthly` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `ercot_rtm_node_prices` | 5 | 4 | we hold 2026-12-25; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `ercot_wind_solar_forecast` | 5 | 4 | last asked on 2026-12-25; its publisher posts hourly |
| `interchange_event_pairs` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `interchange_pair_daily` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `interchange_pair_monthly` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `noaa_cpc_degree_days_daily` | 5 | 4 | we hold 2026-12-23; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `node_basis_daily` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `node_basis_summary` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `nrc_event_notifications` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `nuclear_fleet_status` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `ons_brazil_balance_hourly` | 5 | 4 | we hold 2026-12-24; the publisher had 2026-12-25 on None; we last asked on 2026-12-25 |
| `predict_demand_backtest` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `predict_demand_forecasts` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `predict_price_backtest` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `predict_price_forecasts` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `price_congestion_hourly` | 5 | 4 | we hold 2026-12-26; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `price_congestion_monthly` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `region_weather_hourly` | 5 | 4 | last asked on 2026-12-25; its publisher posts daily |
| `usbr_crsp_reservoirs_daily` | 5 | 4 | we hold 2026-12-22; the next period is due on 2026-12-26; last asked on 2026-12-25 |
| `usgs_comcat_earthquakes_south_central` | 5 | 4 | last asked on 2026-12-25; its publisher posts hourly |
| `usgs_streamflow_daily` | 5 | 4 | we hold 2026-12-24; the next period is due on 2026-12-26; last asked on 2026-12-25 |

### Known gaps

Failures a human has accepted for now (`warehouse/metadata/known_gaps.csv`, edited by hand). A table here does not close the gate.

| Table | Why | Since | Decided |
|---|---|---|---|
| `ercot_large_load_queue` | ERCOT publishes no request-level large-load list (Protocol 3.2.7 requires only an aggregate monthly report); the connector watches the page and fails loudly until one appears | 2026-09-27 | session 17 design; listed as a known gap in session 28 |
| `carb_auction_allowance_prices` | CARB's auction summary PDF answers GitHub runners with HTTP 202 and no body on every run since 2026-09-27; it downloads from a residential connection. Refreshed locally: docs/runbook.md, "CARB auction prices". On the runner price_board_carbon carries its CARB rows forward from the draft (session 30), and build_coverage.py takes CARB's license from the previous coverage (session 33, after the 2026-09-29 run failed there), so this gap no longer stops the run | 2026-09-27 | session 29 ruling (prompt, Part A 1); reason brought up to date in session 34 |
| `nyiso_interconnection_queue` | NYISO's queue workbook answers GitHub runners with HTTP 202 and no body on every run since 2026-09-27; it downloads from a residential connection. Refreshed locally: docs/runbook.md, "NYISO interconnection queue" | 2026-09-27 | session 29 ruling (prompt, Part A 1) |
| `carb_lcfs_credit_prices` | CARB's LCFS credit price workbook answers GitHub runners with HTTP 202 and no body, as CARB's auction summary does (the same host, the same answer); it downloads from a residential connection and is refreshed by warehouse/refresh_board.sh on the data machine. On the runner the board's builder keeps the held rows for it (page_keep.py) | 2026-10-06 | decided: Samuel, 8 October 2026 (the chain prompt of that day, session 166 D) |
| `nyiso_load_queue` | NYISO's load interconnection requests are the sheet "Load Projects" of the same workbook as nyiso_interconnection_queue, and the same host answers GitHub runners HTTP 202 with no body (first run on the runner Monday 12 October 2026: "the answer is not the workbook (HTTP 202, first bytes b'')"). It downloads from a residential connection. On the runner the pull is recorded as skipped, not failed (session 206) | 2026-10-12 | decided: Samuel, 12 October 2026 (the chain prompt of that day, session 206, step 5) |
| `policy_monitor_refresh:orpuc` | Oregon's docket host (apps.puc.state.or.us) did not answer GitHub's runner on 11 and 12 October 2026 (a read timeout, then a connection error) while the other regulators answered. Not a table: the regulator key orpuc of warehouse/connectors/policy_monitor_refresh.py, whose rows go into large_load_rules and large_load_rules_internal. On the runner its failure is recorded as skipped, not failed (session 206); the data machine's daily run asks Oregon once a day (warehouse/run_data_machine.sh) | 2026-10-11 | decided: Samuel, 12 October 2026 (the chain prompt of that day, session 206, steps 5 and 6) |
| `eia930_all_storage:gap_days` | Each balancing authority's first day of BAT (battery) values: EIA's series begins part-way through it (ERCO and ISNE 2024-11-06, MISO 2025-01-15, SWPP 2026-02-04), and EIA's API answered the same on session 309's re-ask (run 20261019T111546Z). The day can never be complete at the source | 2026-10-19 | decided: Samuel, 19 October 2026 (the chain prompt of that day, daytime; the morning note's item 16, session 309's finding) |
| `eia930_all_storage:gap_days` | US48's BAT series from EIA is not complete for these days (July 2024 to January 2026): session 309 asked again from 2024-07-15 (run 20261019T111546Z) and EIA's API added 72 rows but filled none of the 109 open days | 2026-10-19 | decided: Samuel, 19 October 2026 (the chain prompt of that day, daytime; the morning note's item 16, session 309's finding) |
| `eia930_all_emissions:gap_days` | EIA's per-BA workbook for SWPP holds no CO2 value for these hours (for example 12 to 21 March 2021): session 309 read the workbooks of 17 October 2026 (Last-Modified) and rewrote the table from them; a day with no value at the source cannot fill | 2026-10-19 | decided: Samuel, 19 October 2026 (the chain prompt of that day, daytime; the morning note's item 16, session 309's finding) |

## Last runs

| Workflow | Last run (UTC) | Outcome |
|---|---|---|
| daily prices, on GitHub | 2026-12-31 16:03 | 144 ok, 1 failed, 95 gap, 2 skipped (table results of that day) |
| daily run, local | 2026-10-19 23:20 | 941 gap (table results of that day) |
| latest prices, every 15 minutes | 2026-12-31 17:01 | 39 hubs and zones in `latest_prices` (newest retrieval) |

A table that failed is not written that day; nothing partial is. The reasons are in `warehouse/metadata/run_status.csv`.

## Tables whose last run failed

| Table | Run | Reason |
|---|---|---|
| `coverage` | 20260929T185935Z | price_board_carbon: input tables ['carb_auction_allowance_prices'] are not in warehouse/output; fixed in 670ba69 (session 33); recorded in session 34 from the j |
| `ercot_as_prices` | 20261105T234655Z | RuntimeError: https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=13091 failed after 4 attempts: RuntimeError('HTTP 503 for https://www.ercot.co |
| `price_board` | 20261127T152708Z | FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/erw/erw/warehouse/output/eia_fuel_spot_prices.csv' |

## Open gaps

Days a per-day connector could not write complete, re-checked against the table with the connector's own completeness rule. Recorded gap days: 3005; filled since: 1924; closed as known gaps: 609 (`eia930_all_emissions` 496, `eia930_all_storage` 113; the rows of warehouse/metadata/known_gaps.csv keyed <table>:gap_days); open: 472.

| Table | Day | State | First recorded reason |
|---|---|---|---|
| `eia930_all_emissions` | 2018-07-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-08-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-08-25 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-09-19 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-10-17 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-11-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-11-05 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-11-08 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-11-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-11-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-11-12 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-12-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2018-12-23 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-02-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-02-06 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-03-11 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-04-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-04-17 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-04-18 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-06-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-06-12 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-06-28 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-07-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-07-05 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-07-12 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-08-13 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-08-25 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-08-29 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-09-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-09-24 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-11-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-11-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-11-13 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-11-14 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-12-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-12-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-12-12 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-12-13 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2019-12-14 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-02-14 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-03-08 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-03-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-03-30 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-06-18 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-08-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-08-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-08-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-08-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-10-31 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2020-11-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-03-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-07-28 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-08-18 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-08-27 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-08-29 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-08-30 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-08-31 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-10-22 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-11-08 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-12-08 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-12-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2021-12-28 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-01-05 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-03-13 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-03-14 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-05-17 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-06-06 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-06-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-06-13 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-10-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-10-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-11-05 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-11-06 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2022-11-07 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-03-12 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-03-13 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-04-13 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-10-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-10-12 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-10-31 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-11-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-11-05 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-11-06 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-11-07 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-11-14 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2023-11-28 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-01-17 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-01-18 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-03-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-03-11 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-03-28 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-05-17 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-05-18 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-06-30 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-07-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-07-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-10-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-10-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-10-19 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-10-31 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-11-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-11-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-11-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-11-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-11-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2024-11-19 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-01-15 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-01-16 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-01-17 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-03-07 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-03-08 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-03-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-07-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-07-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-07-24 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-07-25 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-10-31 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-11-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-11-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-11-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-11-02 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-11-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-12-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-12-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2025-12-06 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-01-24 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-01-25 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-01-30 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-02-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-02-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-02-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-02-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-02-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-02-18 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-03-06 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-03-07 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-03-08 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-03-08 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-03-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-03-27 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-04-23 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-05-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-05-05 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-06-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-06-25 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-07-01 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-08-25 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-09-27 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-09-27 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-09-28 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-09-28 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-09-29 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-03 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-04 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-05 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-06 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-07 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-07 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-08 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-09 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-10 | still incomplete in the table | 0 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-10-10 | still incomplete in the table | session 325 re-check (EIA's per-BA workbooks of 19 October 2026, Last-Modified 16:12 GMT, saved by this machine's daily run at 17:24 UTC; no |
| `eia930_all_emissions` | 2026-10-11 | still incomplete in the table | 0 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-10-12 | still incomplete in the table | 21 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-10-12 | still incomplete in the table | 7 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-10-15 | still incomplete in the table | 12 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-10-15 | still incomplete in the table | 20 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-10-16 | still incomplete in the table | 13 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-10-16 | still incomplete in the table | 22 of 24 hours with both CO2 values; not written for this day |
| `eia930_all_emissions` | 2026-10-19 | still incomplete in the table | 4 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-10-20 | still incomplete in the table | 20 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-10-21 | still incomplete in the table | 1 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-10-22 | still incomplete in the table | 0 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-10-23 | still incomplete in the table | 0 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-10-24 | still incomplete in the table | 4 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-10-26 | still incomplete in the table | 0 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-10-27 | still incomplete in the table | 0 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-10-28 | still incomplete in the table | 6 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-11-02 | still incomplete in the table | 19 of 24 hours with both CO2 values; not written for this day |
| `eia930_all_emissions` | 2026-11-07 | still incomplete in the table | 20 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-11-07 | still incomplete in the table | 5 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-08 | still incomplete in the table | 0 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-09 | still incomplete in the table | 19 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-10 | still incomplete in the table | 23 of 24 hours with both CO2 values; not written for this day |
| `eia930_all_emissions` | 2026-11-12 | still incomplete in the table | 11 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-13 | still incomplete in the table | 16 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-14 | still incomplete in the table | 5 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-15 | still incomplete in the table | 0 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-15 | still incomplete in the table | 23 of 24 hours with both CO2 values; not written for this day |
| `eia930_all_emissions` | 2026-11-16 | still incomplete in the table | 19 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-16 | still incomplete in the table | 21 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-11-17 | still incomplete in the table | 2 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-11-19 | still incomplete in the table | 20 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-21 | still incomplete in the table | 5 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-22 | still incomplete in the table | 0 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-11-23 | still incomplete in the table | 19 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-06 | still incomplete in the table | 23 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-06 | still incomplete in the table | 23 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-06 | still incomplete in the table | 23 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-13 | still incomplete in the table | 5 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-14 | still incomplete in the table | 19 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-18 | still incomplete in the table | 5 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-23 | still incomplete in the table | 23 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-12-23 | still incomplete in the table | 23 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-23 | still incomplete in the table | 23 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-23 | still incomplete in the table | 23 of 24 hours with co2_emissions_generated; not written for this day |
| `eia930_all_emissions` | 2026-12-23 | still incomplete in the table | 23 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-23 | still incomplete in the table | 23 of 24 hours with co2_emissions_natural_gas; not written for this day |
| `eia930_all_emissions` | 2026-12-23 | still incomplete in the table | 23 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-23 | still incomplete in the table | 23 of 24 hours with co2_emissions_other; not written for this day |
| `eia930_all_emissions` | 2026-12-24 | still incomplete in the table | 14 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-25 | still incomplete in the table | 0 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-29 | still incomplete in the table | 5 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_consumed; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_exported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 0 of 24 hours with co2_emissions_imported; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_generated; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_generated; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_generated; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_generated; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_generated; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_natural_gas; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_natural_gas; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_natural_gas; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_natural_gas; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_natural_gas; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_oil; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_other; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_other; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_other; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_other; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 5 of 24 hours with co2_emissions_other; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 6 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 6 of 24 hours with co2_emissions_generated; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 6 of 24 hours with co2_emissions_natural_gas; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 6 of 24 hours with co2_emissions_other; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 8 of 24 hours with co2_emissions_coal; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 8 of 24 hours with co2_emissions_generated; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 8 of 24 hours with co2_emissions_natural_gas; not written for this day |
| `eia930_all_emissions` | 2026-12-30 | still incomplete in the table | 8 of 24 hours with co2_emissions_other; not written for this day |
| `eia930_all_emissions` | ciso 2018-07-20..2026-08-19 | a range recorded by a history build (run_status.csv) | 275 UTC days without 24 hours with co2_emissions_coal, not written (first 2018-07-20, 2019-05-28, 2019-08-25; last 2026-08-19) |
| `eia930_all_emissions` | ciso 2018-07-20..2026-08-20 | a range recorded by a history build (run_status.csv) | 10 UTC days without 24 hours with co2_emissions_natural_gas, not written (first 2018-07-20, 2019-08-25, 2019-12-19; last 2026-08-20) |
| `eia930_all_emissions` | ciso 2018-07-20..2026-09-27 | a range recorded by a history build (run_status.csv) | 189 UTC days without 24 hours with co2_emissions_oil, not written (first 2018-07-20, 2019-03-15, 2019-03-16; last 2026-09-27) |
| `eia930_all_emissions` | ciso 2026-10-21..2026-10-24 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_coal, not written (first 2026-10-21, 2026-10-22, 2026-10-23; last 2026-10-24) |
| `eia930_all_emissions` | ciso 2026-10-21..2026-10-25 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_coal, not written (first 2026-10-21, 2026-10-22, 2026-10-23; last 2026-10-25) |
| `eia930_all_emissions` | ciso 2026-10-21..2026-10-26 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_coal, not written (first 2026-10-21, 2026-10-22, 2026-10-23; last 2026-10-26) |
| `eia930_all_emissions` | ciso 2026-10-21..2026-10-27 | a range recorded by a history build (run_status.csv) | 7 UTC days without 24 hours with co2_emissions_coal, not written (first 2026-10-21, 2026-10-22, 2026-10-23; last 2026-10-27) |
| `eia930_all_emissions` | ciso 2026-10-30..2026-11-04 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with both CO2 values, not written (first 2026-10-30, 2026-10-31, 2026-11-01; last 2026-11-04) |
| `eia930_all_emissions` | ciso 2026-11-10..2026-11-19 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with both CO2 values, not written (first 2026-11-10, 2026-11-15, 2026-11-18; last 2026-11-19) |
| `eia930_all_emissions` | ciso 2026-12-23..2026-12-26 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-23, 2026-12-24, 2026-12-25; last 2026-12-26) |
| `eia930_all_emissions` | ciso 2026-12-23..2026-12-27 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-23, 2026-12-24, 2026-12-25; last 2026-12-27) |
| `eia930_all_emissions` | ciso 2026-12-23..2026-12-28 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-23, 2026-12-24, 2026-12-25; last 2026-12-28) |
| `eia930_all_emissions` | ciso 2026-12-23..2026-12-29 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-23, 2026-12-24, 2026-12-25; last 2026-12-29) |
| `eia930_all_emissions` | ciso 2026-12-23..2026-12-30 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-23, 2026-12-24, 2026-12-25; last 2026-12-30) |
| `eia930_all_emissions` | isne 2024-07-19..2026-09-27 | a range recorded by a history build (run_status.csv) | 366 UTC days without 24 hours with co2_emissions_coal, not written (first 2024-07-19, 2024-07-20, 2024-07-21; last 2026-09-27) |
| `eia930_all_emissions` | isne 2024-09-06..2026-09-27 | a range recorded by a history build (run_status.csv) | 318 UTC days without 24 hours with co2_emissions_oil, not written (first 2024-09-06, 2024-09-07, 2024-09-08; last 2026-09-27) |
| `eia930_all_emissions` | isne 2026-10-10..2026-10-15 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-10, 2026-10-11, 2026-10-12; last 2026-10-15) |
| `eia930_all_emissions` | isne 2026-10-11..2026-10-15 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-11, 2026-10-12, 2026-10-13; last 2026-10-15) |
| `eia930_all_emissions` | isne 2026-10-12..2026-10-19 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-12, 2026-10-13, 2026-10-14; last 2026-10-19) |
| `eia930_all_emissions` | isne 2026-10-13..2026-10-20 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-13, 2026-10-14, 2026-10-15; last 2026-10-20) |
| `eia930_all_emissions` | isne 2026-10-14..2026-10-20 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-14, 2026-10-15, 2026-10-19; last 2026-10-20) |
| `eia930_all_emissions` | isne 2026-10-19..2026-10-25 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-19, 2026-10-20, 2026-10-24; last 2026-10-25) |
| `eia930_all_emissions` | isne 2026-10-19..2026-10-26 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-19, 2026-10-20, 2026-10-24; last 2026-10-26) |
| `eia930_all_emissions` | isne 2026-10-20..2026-10-27 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-20, 2026-10-24, 2026-10-25; last 2026-10-27) |
| `eia930_all_emissions` | isne 2026-10-26..2026-11-02 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-10-26, 2026-10-27, 2026-10-31; last 2026-11-02) |
| `eia930_all_emissions` | isne 2026-11-02..2026-11-09 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-02, 2026-11-07, 2026-11-08; last 2026-11-09) |
| `eia930_all_emissions` | isne 2026-11-14..2026-11-21 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-14, 2026-11-15, 2026-11-16; last 2026-11-21) |
| `eia930_all_emissions` | isne 2026-11-15..2026-11-22 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-15, 2026-11-16, 2026-11-21; last 2026-11-22) |
| `eia930_all_emissions` | isne 2026-11-21..2026-11-26 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-21, 2026-11-22, 2026-11-23; last 2026-11-26) |
| `eia930_all_emissions` | isne 2026-11-21..2026-11-27 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-21, 2026-11-22, 2026-11-23; last 2026-11-27) |
| `eia930_all_emissions` | isne 2026-11-21..2026-11-28 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-21, 2026-11-22, 2026-11-23; last 2026-11-28) |
| `eia930_all_emissions` | isne 2026-11-22..2026-11-29 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-22, 2026-11-23, 2026-11-26; last 2026-11-29) |
| `eia930_all_emissions` | isne 2026-11-23..2026-11-30 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-23, 2026-11-26, 2026-11-27; last 2026-11-30) |
| `eia930_all_emissions` | isne 2026-11-26..2026-12-01 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-26, 2026-11-27, 2026-11-28; last 2026-12-01) |
| `eia930_all_emissions` | isne 2026-11-26..2026-12-04 | a range recorded by a history build (run_status.csv) | 9 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-26, 2026-11-27, 2026-11-28; last 2026-12-04) |
| `eia930_all_emissions` | isne 2026-11-26..2026-12-05 | a range recorded by a history build (run_status.csv) | 9 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-26, 2026-11-27, 2026-11-28; last 2026-12-05) |
| `eia930_all_emissions` | isne 2026-11-27..2026-12-06 | a range recorded by a history build (run_status.csv) | 9 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-27, 2026-11-28, 2026-11-29; last 2026-12-06) |
| `eia930_all_emissions` | isne 2026-11-28..2026-12-07 | a range recorded by a history build (run_status.csv) | 9 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-28, 2026-11-29, 2026-11-30; last 2026-12-07) |
| `eia930_all_emissions` | isne 2026-11-29..2026-12-08 | a range recorded by a history build (run_status.csv) | 9 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-29, 2026-11-30, 2026-12-01; last 2026-12-08) |
| `eia930_all_emissions` | isne 2026-11-30..2026-12-09 | a range recorded by a history build (run_status.csv) | 8 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-11-30, 2026-12-01, 2026-12-02; last 2026-12-09) |
| `eia930_all_emissions` | isne 2026-12-01..2026-12-10 | a range recorded by a history build (run_status.csv) | 7 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-01, 2026-12-02, 2026-12-03; last 2026-12-10) |
| `eia930_all_emissions` | isne 2026-12-05..2026-12-13 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-05, 2026-12-06, 2026-12-07; last 2026-12-13) |
| `eia930_all_emissions` | isne 2026-12-07..2026-12-16 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-07, 2026-12-13, 2026-12-14; last 2026-12-16) |
| `eia930_all_emissions` | isne 2026-12-13..2026-12-19 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-13, 2026-12-14, 2026-12-18; last 2026-12-19) |
| `eia930_all_emissions` | isne 2026-12-13..2026-12-20 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-13, 2026-12-14, 2026-12-18; last 2026-12-20) |
| `eia930_all_emissions` | isne 2026-12-13..2026-12-21 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-13, 2026-12-14, 2026-12-18; last 2026-12-21) |
| `eia930_all_emissions` | isne 2026-12-13..2026-12-22 | a range recorded by a history build (run_status.csv) | 7 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-13, 2026-12-14, 2026-12-18; last 2026-12-22) |
| `eia930_all_emissions` | isne 2026-12-14..2026-12-23 | a range recorded by a history build (run_status.csv) | 7 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-14, 2026-12-18, 2026-12-19; last 2026-12-23) |
| `eia930_all_emissions` | isne 2026-12-18..2026-12-24 | a range recorded by a history build (run_status.csv) | 6 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-18, 2026-12-19, 2026-12-20; last 2026-12-24) |
| `eia930_all_emissions` | isne 2026-12-18..2026-12-25 | a range recorded by a history build (run_status.csv) | 7 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-18, 2026-12-19, 2026-12-20; last 2026-12-25) |
| `eia930_all_emissions` | isne 2026-12-18..2026-12-26 | a range recorded by a history build (run_status.csv) | 8 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-18, 2026-12-19, 2026-12-20; last 2026-12-26) |
| `eia930_all_emissions` | isne 2026-12-18..2026-12-27 | a range recorded by a history build (run_status.csv) | 9 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-18, 2026-12-19, 2026-12-20; last 2026-12-27) |
| `eia930_all_emissions` | isne 2026-12-19..2026-12-28 | a range recorded by a history build (run_status.csv) | 9 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-19, 2026-12-20, 2026-12-21; last 2026-12-28) |
| `eia930_all_emissions` | isne 2026-12-20..2026-12-29 | a range recorded by a history build (run_status.csv) | 9 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-20, 2026-12-21, 2026-12-22; last 2026-12-29) |
| `eia930_all_emissions` | isne 2026-12-21..2026-12-30 | a range recorded by a history build (run_status.csv) | 8 UTC days without 24 hours with co2_emissions_oil, not written (first 2026-12-21, 2026-12-22, 2026-12-24; last 2026-12-30) |
| `eia930_all_emissions` | miso 2018-07-02..2026-09-27 | a range recorded by a history build (run_status.csv) | 2982 UTC days without 24 hours with co2_emissions_oil, not written (first 2018-07-02, 2018-07-03, 2018-07-04; last 2026-09-27) |
| `eia930_all_emissions` | pjm 2026-10-31..2026-11-04 | a range recorded by a history build (run_status.csv) | 5 UTC days without 24 hours with both CO2 values, not written (first 2026-10-31, 2026-11-01, 2026-11-02; last 2026-11-04) |
| `eia930_all_emissions` | swpp 2026-11-01..2026-11-04 | a range recorded by a history build (run_status.csv) | 4 UTC days without 24 hours with both CO2 values, not written (first 2026-11-01, 2026-11-02, 2026-11-03; last 2026-11-04) |
| `eia930_all_interchange` | pairs | names no single day (run_status.csv): listed, not re-checked | 375 pair-days with fewer than 24 hours not written: AECI-MISO 2026-12-30 (6 h); AECI-SIKE 2026-12-30 (6 h); AECI-SPA 2026-12-30 (6 h); AECI- |
| `eia930_all_storage` | 2025-12-05 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/fuel-type-data BAT, ERCO asked again from 2025-12-01): still incomplete |
| `eia930_all_storage` | 2025-12-06 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/fuel-type-data BAT, ERCO asked again from 2025-12-01): still incomplete |
| `eia930_erco_demand` | 2026-09-04 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/region-data, asked again for the last 50 days): still incomplete |
| `eia930_erco_demand` | 2026-09-05 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/region-data, asked again for the last 50 days): still incomplete |
| `eia930_erco_demand` | 2026-10-05 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/region-data, asked again for the last 50 days): still incomplete |
| `eia930_erco_demand` | 2026-10-06 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/region-data, asked again for the last 50 days): still incomplete |
| `eia930_nyis_demand` | 2026-09-04 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/region-data, asked again for the last 50 days): still incomplete |
| `eia930_nyis_demand` | 2026-09-05 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/region-data, asked again for the last 50 days): still incomplete |
| `eia930_pjm_generation` | 2026-11-02 | still incomplete in the table | net_generation_mw: 23 of 24 hours (1 missing, 0 published as null; first missing ['2026-11-02T04:00:00Z']) |
| `eia930_swpp_demand` | 2026-09-28 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/region-data, asked again for the last 50 days): still incomplete |
| `eia930_swpp_demand` | 2026-09-29 | still incomplete in the table | session 325 re-check (EIA's API, electricity/rto/region-data, asked again for the last 50 days): still incomplete |
| `eia930_swpp_demand` | 2026-11-10 | still incomplete in the table | demand_forecast_mw: 6 of 24 hours (18 missing, 0 published as null; first missing ['2026-11-10T06:00:00Z', '2026-11-10T07:00:00Z', '2026-11- |
| `eia930_swpp_demand` | 2026-11-11 | still incomplete in the table | demand_forecast_mw: 18 of 24 hours (6 missing, 0 published as null; first missing ['2026-11-11T00:00:00Z', '2026-11-11T01:00:00Z', '2026-11- |
| `ercot_storage_dam` | 2026-11-20 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-11-22 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-11-23 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-11-24 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-11-25 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-11-27 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-11-29 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-11-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-01 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-02 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-03 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-04 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-05 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-06 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-07 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-08 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-09 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-10 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-11 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-14 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-17 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-18 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-19 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-20 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-21 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-22 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-23 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-24 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-25 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-26 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-27 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-28 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-29 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `ercot_storage_dam` | 2026-12-31 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: stopped after 15 minutes, nothing writte |
| `iso_hub_prices_history` | 2025-09-03 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2025-09-03T04:45:00Z']), extra 0 |
| `iso_hub_prices_history` | 2025-09-10 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2025-09-10T15:41:00Z |
| `iso_hub_prices_history` | 2025-09-15 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 94 rows, expected 96, missing 2 (first ['2025-09-15T06:30:00Z', '2025-09-15T07:15:00Z']), extra 0 |
| `iso_hub_prices_history` | 2025-09-16 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 89 rows, expected 96, missing 7 (first ['2025-09-16T18:15:00Z', '2025-09-16T18:30:00Z', '2025-09-16T18:45:0 |
| `iso_hub_prices_history` | 2025-09-25 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 94 rows, expected 96, missing 2 (first ['2025-09-25T15:00:00Z', '2025-09-25T15:15:00Z']), extra 0 |
| `iso_hub_prices_history` | 2025-10-22 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2025-10-22T13:30:00Z']), extra 0 |
| `iso_hub_prices_history` | 2025-10-23 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2025-10-23T15:35:05Z |
| `iso_hub_prices_history` | 2025-10-26 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2025-10-26T09:40:01Z |
| `iso_hub_prices_history` | 2025-11-01 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2025-11-02T02:45:00Z']), extra 0 |
| `iso_hub_prices_history` | 2025-11-12 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2025-11-12T15:25:00Z |
| `iso_hub_prices_history` | 2025-11-19 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 89 rows, expected 96, missing 7 (first ['2025-11-19T20:45:00Z', '2025-11-19T21:00:00Z', '2025-11-19T21:15:0 |
| `iso_hub_prices_history` | 2025-11-23 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2025-11-23T11:00:00Z']), extra 0 |
| `iso_hub_prices_history` | 2025-12-01 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2025-12-01T16:05:03Z |
| `iso_hub_prices_history` | 2025-12-06 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 90 rows, expected 96, missing 6 (first ['2025-12-06T19:30:00Z', '2025-12-06T19:45:00Z', '2025-12-06T20:00:0 |
| `iso_hub_prices_history` | 2025-12-09 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 93 rows, expected 96, missing 3 (first ['2025-12-09T21:15:00Z', '2025-12-09T21:30:00Z', '2025-12-09T21:45:0 |
| `iso_hub_prices_history` | 2025-12-10 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2025-12-10T20:45:00Z']), extra 0 |
| `iso_hub_prices_history` | 2025-12-30 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2025-12-30T12:25:02Z |
| `iso_hub_prices_history` | 2026-02-03 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 91 rows, expected 96, missing 5 (first ['2026-02-03T19:45:00Z', '2026-02-03T20:00:00Z', '2026-02-03T20:15:0 |
| `iso_hub_prices_history` | 2026-02-07 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2026-02-07T14:40:02Z |
| `iso_hub_prices_history` | 2026-03-27 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2026-03-27T13:50:05Z |
| `iso_hub_prices_history` | 2026-04-10 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-04-10T04:15:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-04-21 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-04-21T05:00:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-04-28 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 79 rows, expected 96, missing 17 (first ['2026-04-28T21:00:00Z', '2026-04-28T21:15:00Z', '2026-04-28T21:30: |
| `iso_hub_prices_history` | 2026-05-21 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 89 rows, expected 96, missing 7 (first ['2026-05-21T18:15:00Z', '2026-05-21T18:30:00Z', '2026-05-21T18:45:0 |
| `iso_hub_prices_history` | 2026-05-27 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 80 rows, expected 96, missing 16 (first ['2026-05-28T00:00:00Z', '2026-05-28T00:15:00Z', '2026-05-28T00:30: |
| `iso_hub_prices_history` | 2026-06-04 | still incomplete in the table | DAM 2026-06-04 failed after 4 attempts: KeyError('Interval End') |
| `iso_hub_prices_history` | 2026-06-06 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 92 rows, expected 96, missing 4 (first ['2026-06-06T10:15:00Z', '2026-06-06T13:15:00Z', '2026-06-06T17:15:0 |
| `iso_hub_prices_history` | 2026-06-12 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2026-06-12T11:05:02Z |
| `iso_hub_prices_history` | 2026-06-30 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 91 rows, expected 96, missing 5 (first ['2026-06-30T13:30:00Z', '2026-06-30T18:30:00Z', '2026-06-30T18:45:0 |
| `iso_hub_prices_history` | 2026-07-01 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-07-01T04:30:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-07-03 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2026-07-03T22:25:05Z |
| `iso_hub_prices_history` | 2026-07-20 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-07-20T11:00:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-07-22 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 89 rows, expected 96, missing 7 (first ['2026-07-22T19:30:00Z', '2026-07-22T19:45:00Z', '2026-07-22T20:00:0 |
| `iso_hub_prices_history` | 2026-07-24 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-07-24T12:45:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-07-27 | still incomplete in the table | day incomplete: 1 intervals longer than 5 minutes (a missing time stamp), first at N.Y.C. 2026-07-28T00:15:00Z |
| `iso_hub_prices_history` | 2026-07-30 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 93 rows, expected 96, missing 3 (first ['2026-07-30T20:15:00Z', '2026-07-30T20:30:00Z', '2026-07-30T22:00:0 |
| `iso_hub_prices_history` | 2026-08-25 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-08-25T19:45:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-09-02 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-09-03T03:45:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-09-11 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-09-12T03:45:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-09-12 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-09-12T04:15:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-09-13 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 94 rows, expected 96, missing 2 (first ['2026-09-13T04:00:00Z', '2026-09-13T04:15:00Z']), extra 0 |
| `iso_hub_prices_history` | 2026-09-15 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 88 rows, expected 96, missing 8 (first ['2026-09-15T18:00:00Z', '2026-09-15T18:15:00Z', '2026-09-15T18:30:0 |
| `iso_hub_prices_history` | 2026-09-25 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-09-25T17:15:00Z']), extra 0 |
| `isone_rtm_zone_prices` | 2026-09-02 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-09-03T03:45:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-09-11 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-09-12T03:45:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-09-12 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-09-12T04:15:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-09-13 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 94 rows, expected 96, missing 2 (first ['2026-09-13T04:00:00Z', '2026-09-13T04:15:00Z']), extra 0; .Z.CONNE |
| `isone_rtm_zone_prices` | 2026-09-15 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 88 rows, expected 96, missing 8 (first ['2026-09-15T18:00:00Z', '2026-09-15T18:15:00Z', '2026-09-15T18:30:0 |
| `isone_rtm_zone_prices` | 2026-09-25 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-09-25T17:15:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-10-01 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 94 rows, expected 96, missing 2 (first ['2026-10-01T04:00:00Z', '2026-10-01T04:15:00Z']), extra 0; .Z.CONNE |
| `isone_rtm_zone_prices` | 2026-10-20 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 88 rows, expected 96, missing 8 (first ['2026-10-20T19:30:00Z', '2026-10-20T19:45:00Z', '2026-10-20T20:00:0 |
| `isone_rtm_zone_prices` | 2026-11-17 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 93 rows, expected 96, missing 3 (first ['2026-11-17T20:30:00Z', '2026-11-17T20:45:00Z', '2026-11-17T21:00:0 |
| `isone_rtm_zone_prices` | 2026-11-18 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-11-18T16:30:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-11-24 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-11-24T18:45:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-12-03 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-12-04T04:45:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-12-10 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-12-10T05:00:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-12-12 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-12-12T05:15:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-12-19 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-12-19T06:30:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-12-25 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-12-26T04:45:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices` | 2026-12-26 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 95 rows, expected 96, missing 1 (first ['2026-12-26T05:15:00Z']), extra 0; .Z.CONNECTICUT: 95 rows, expecte |
| `isone_rtm_zone_prices_hourly` | 2026-10-02 | still incomplete in the table | RTM_HOURLY 2026-10-02 failed after 4 attempts: EmptyDataError('No columns to parse from file') |
| `isone_rtm_zone_prices_hourly` | 2026-10-09 | still incomplete in the table | RTM_HOURLY 2026-10-09 failed after 4 attempts: EmptyDataError('No columns to parse from file') |
| `isone_rtm_zone_prices_hourly` | 2026-11-24 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 23 rows, expected 24, missing 1 (first ['2026-11-24T18:00:00Z']), extra 0; .Z.CONNECTICUT: 23 rows, expecte |
| `isone_rtm_zone_prices_hourly` | 2026-12-11 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 23 rows, expected 24, missing 1 (first ['2026-12-11T10:00:00Z']), extra 0; .Z.CONNECTICUT: 23 rows, expecte |
| `isone_rtm_zone_prices_hourly` | 2026-12-12 | still incomplete in the table | day incomplete: .H.INTERNAL_HUB: 23 rows, expected 24, missing 1 (first ['2026-12-12T05:00:00Z']), extra 0; .Z.CONNECTICUT: 23 rows, expecte |
| `large_load_rules` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: failed: 1 requests, 0 new rows; the requ |
| `large_load_rules` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: failed: 1 requests, 0 new rows; the requ |
| `large_load_rules` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: failed: 1 requests, 0 new rows; the requ |
| `large_load_rules` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: failed: 1 requests, 0 new rows; the requ |
| `large_load_rules` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: failed: 1 requests, 0 new rows; the requ |
| `large_load_rules` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: failed: 1 requests, 0 new rows; the requ |
| `large_load_rules` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: failed: 1 requests, 0 new rows; the requ |
| `large_load_rules` | 2026-12-30 | not on this machine, not verifiable here | publisher did not answer within the budget (15 minutes of wall clock); asked again by the next run: failed: 1 requests, 0 new rows; the requ |
| `spp_rtm_hub_prices` | 2026-11-30 | still incomplete in the table | SPP has no daily RTBM file for 2026-11-30 and its interval file for 2026-11-30 15:40:00-06:00 is missing: SPP RTBM interval 2026-11-30 15:40 |
| `spp_rtm_hub_prices` | 2026-12-01 | still incomplete in the table | SPP has no daily RTBM file for 2026-12-01 and its interval file for 2026-12-01 14:30:00-06:00 is missing: SPP RTBM interval 2026-12-01 14:30 |
| `spp_rtm_hub_prices` | 2026-12-07 | still incomplete in the table | SPP has no daily RTBM file for 2026-12-07 and its interval file for 2026-12-07 15:45:00-06:00 is missing: SPP RTBM interval 2026-12-07 15:45 |
| `spp_rtm_hub_prices` | 2026-12-12 | still incomplete in the table | SPP has no daily RTBM file for 2026-12-12 and its interval file for 2026-12-12 16:10:00-06:00 is missing: SPP RTBM interval 2026-12-12 16:10 |
| `spp_rtm_hub_prices` | 2026-12-14 | still incomplete in the table | SPP has no daily RTBM file for 2026-12-14 and its interval file for 2026-12-14 15:40:00-06:00 is missing: SPP RTBM interval 2026-12-14 15:40 |
| `spp_rtm_hub_prices` | 2026-12-15 | still incomplete in the table | SPP has no daily RTBM file for 2026-12-15 and its interval file for 2026-12-15 18:00:00-06:00 is missing: SPP RTBM interval 2026-12-15 18:00 |
| `spp_rtm_hub_prices` | 2026-12-23 | still incomplete in the table | SPP has no daily RTBM file for 2026-12-23 and its interval file for 2026-12-23 21:10:00-06:00 is missing: SPP RTBM interval 2026-12-23 21:10 |
| `spp_rtm_hub_prices` | 2026-12-28 | still incomplete in the table | SPP has no daily RTBM file for 2026-12-28 and its interval file for 2026-12-28 11:30:00-06:00 is missing: SPP RTBM interval 2026-12-28 11:30 |
