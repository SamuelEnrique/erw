# Page files of "where the next gigawatts can go" (contract)

Written by session 11200 (chain 760, part B) on 28 November 2026, before any file lands, for the new section of the datacenter page's All grids tab (Samuel's ruling of 22 October 2026: it lives on that tab, not on a page of its own). The personal laptop (chain 780) builds the section against it. A shape that later has to change is changed here first, with a dated line at the foot saying what moved, and one line in `docs/state/landing_request_portable.md` saying so.

Builder: `warehouse/derived/siting_regions.py` (a daily step of the data machine). Method: `docs/methods/siting_regions.md` (internal, with a decisions block). Replication: `replication/siting_regions/`. Every file is written whole by the builder, from warehouse tables already held; no builder makes a request.

**No score, no rank, no advice.** Each count is what its publisher published, or a plain arithmetic of it (a share, a sum, a mean, a percentile, a count of hours) written in the method note. No composite, no weighting of one count against another, no "best region". How a reader sorts the places is the reader's choice on the page.

## The places

Three kinds, as the Grid tool (`site/data/regions/index.json`) and the forecast (`site/data/predict/`) already name them. No new list of places.

| Kind | Ids | Rule |
|---|---|---|
| `region` | `region-cal`, `region-car`, `region-cent`, `region-fla`, `region-mida`, `region-midw`, `region-ne`, `region-nw`, `region-ny`, `region-se`, `region-sw`, `region-ten`, `region-tex` | EIA's 13 regions, as `regions[]` of `site/data/regions/index.json` (members: its `bas`) |
| `operator` | `op-caiso`, `op-ercot`, `op-spp`, `op-miso`, `op-pjm`, `op-nyiso`, `op-isone` | the seven market operators, as the Grid and conditions pages name them (`ba`: CISO, ERCO, SWPP, MISO, PJM, NYIS, ISNE) |
| `ba` | `ba-<code lower case>` (`ba-soco`, `ba-tva`, `ba-duk`, ...) | every balancing authority of `bas[]` with `us` true and `active` true whose highest hourly demand in the last 12 whole months of `eia930_ba_demand_hourly` is at least 5,000 MW. The seven operators' own authorities are listed as operators, not again as `ba` |

## How a count is written (every file)

A count is a cell:

```json
{"v": 46.31, "unit": "USD/MWh", "period": "2025-11-01..2026-10-31", "src": "ercot_hub_prices", "held": null}
```

| Field | Type | What |
|---|---|---|
| `v` | number, string or `null` | the figure (a string only where the count is a time or a name, said in its row below) |
| `unit` | string | as the table names it (`USD/MWh`, `MW`, `MWh`, `hours`, `pct`, `count`, `years`, `kgCO2/MWh`, `UTC`) |
| `period` | string | the span the figure covers, `YYYY-MM-DD..YYYY-MM-DD` (UTC days, both included), or a single date or `YYYY` for a snapshot or a year |
| `src` | string | a key of the file's `sources` (below), for the hover |
| `held` | `null` or string | `null` when shown. When the figure is not shown, `v` is `null` and `held` gives the reason in plain words, beginning with one of: `license needed:` (a license holds it; `docs/licenses.md`), `paused:` (the publisher is paused; `warehouse/metadata/paused_sources.csv`), `not published:` (the publisher prints no such figure in the files read), `not held:` (the warehouse holds no table of it for this place yet), `not a market:` (no hub price: the place is not an organised market), `too few:` (below the method note's floor) |

Every file carries `sources`: one entry a source key, `{"table": "...", "publisher": "...", "license": "public" | "internal", "retrieved": "<the table's last retrieval, UTC>", "report": "<the publisher's report in words>"}`. A `license` of `internal` is never shown with a figure: such a count is written with `held` `license needed:`.

## 1. `site/data/siting/regions/index.json`

| Key | Type | Unit | Source table | License | Example |
|---|---|---|---|---|---|
| `built` | string | UTC | | | `"2026-11-28T12:00:00Z"` |
| `example` | boolean | | | | `false` (`true` only in the example file) |
| `contract`, `method`, `license` | string | | | | `"docs/state/page_files_siting_regions.md"`, `"docs/methods/siting_regions.md"`, `"public"` |
| `ba_floor_mw` | number | MW | | | `5000` |
| `ba_floor_period` | string | | `eia930_ba_demand_hourly` | public | `"2025-11-01..2026-10-31"` |
| `places[]` | list | | | | one entry a place, below |
| `places[].id`, `.kind`, `.code`, `.name` | string | | `site/data/regions/index.json` | public | `"ba-soco"`, `"ba"`, `"SOCO"`, `"Southern Company Services, Inc. - Trans"` |
| `places[].region` | string or `null` | | `site/data/regions/index.json` | public | `"SE"` (an operator: `null`) |
| `places[].regions` | list of strings | | the members' regions | public | `["MIDW", "CENT", "SW", "TEX"]` for `op-miso`; one item for a `ba` or `region` |
| `places[].operator` | string or `null` | | | | `"op-pjm"` for a `ba` inside a market; `null` otherwise |
| `places[].members` | list of strings | | `site/data/regions/index.json` | public | the authorities summed for a region; `["ERCO"]` for `op-ercot` |
| `places[].tz` | string | | `site/data/regions/index.json` | public | `"America/New_York"` |
| `places[].peak_mw` | number | MW | `eia930_ba_demand_hourly` | public | `40711.0`: the highest hour of `ba_floor_period` (a region: the highest hour of its members' summed demand) |
| `places[].ref_hub` | string or `null` | | the price tables | public | `"ercot:HB_HUBAVG"`: the hub `table.json` shows for the place (the method note names each); `null` where no hub price is public |
| `places[].file` | string | | | | `"ba-soco.json"` |
| `sections[]` | list | | | | the ten sections in order, each `{"id", "title", "counts": [{"key", "label", "unit"}]}`: the page can draw every section and column from it |

## 2. `site/data/siting/regions/<id>.json` (one file a place)

Top: `built`, `example`, `contract`, `method`, `license`, `id`, `kind`, `code`, `name`, `tz`, `members`, `sources` (above), `sections` (below); and, in a region's file since chain 795 (29 November 2026), `members_counted` and `members_left_out`: the members whose demand is summed (90 percent of the hours of the period and the 12 months before it) and the others, together `members`. Each section has `status` (`shown`, or a reason in the words of `held` when nothing in it can be shown) and its counts. Lists are cut to the length named.

| Key (under `sections.`) | Type | Unit | Source table | License | Example |
|---|---|---|---|---|---|
| **`price`** | | | | | |
| `price.hubs[]` | list | | `ercot_all_hub_prices_history`, `iso_hub_prices_history`, `iso_dam_hub_prices`, `iso_rtm_hub_prices` | public for ERCOT, CAISO, SPP; PJM, NYISO and ISO-NE `license needed`; MISO `paused` | each hub of the place's operator held in the tables, both markets |
| `price.hubs[].hub_id`, `.hub`, `.operator`, `.market` | string | | | | `"ercot:HB_HUBAVG"`, `"ERCOT Hub Average"`, `"op-ercot"`, `"day-ahead"` or `"real-time"` |
| `price.hubs[].mean`, `.p95` | cell | USD/MWh | as above | as above | `{"v": 46.31, ...}`: the mean and the 95th percentile of the hourly prices (real time: the hour's mean of its intervals) over the last 12 whole months |
| `price.hubs[].hours_over_100`, `.hours_below_0`, `.hours` | cell | hours | as above | as above | `{"v": 312, ...}`: hours above USD 100, below zero, and hours held, same period |
| **`congestion`** | | | | | |
| `congestion.hubs[]` | list | | `price_congestion_monthly` | public (CAISO, SPP); the others `not published:` or as `price` | `{"hub_id", "hub", "congestion_share_pct": cell (pct), "congestion_mean": cell (USD/MWh)}` over the last 12 whole months, as `site/data/conditions/congestion.json` computes them |
| `congestion.top_by_hours[]`, `.top_by_cost[]` | list (10) | | `constraints_binding_monthly` | public (CAISO, SPP) | `{"name", "contingency", "hours", "cost", "abs_mean"}`: the operator's own constraint name; `hours` (hours bound), `cost` (USD/MWh times hours), `abs_mean` (USD/MWh), the last 12 whole months |
| `congestion.top_period`, `.top_src`, `.top_held` | string, string, `null` or string | | | | the period and source of both lists, and their reason when not shown |
| **`tightness`** | | | | | |
| `tightness.peak_mw`, `.peak_prior_mw` | cell | MW | `eia930_ba_demand_hourly` | public | the highest hour of the last 12 whole months, and of the 12 before |
| `tightness.peak_growth_pct` | cell | pct | `eia930_ba_demand_hourly` | public | `(peak_mw / peak_prior_mw - 1) * 100` |
| `tightness.peak_hour` | cell (string) | UTC | `eia930_ba_demand_hourly` | public | `"2026-08-20T21:00:00Z"` |
| `tightness.alerts`, `.watches`, `.emergencies`, `.alert_days` | cell | days | `grid_all_alerts` | public (CAISO, ERCOT, DOE) | notices of each kind as the operator names them (the method note maps each operator's words to the three), and days with any, last 12 whole months; others `not published:` |
| `tightness.out_mw_at_peak` | cell | MW | `generation_outages_hourly` | public (CAISO, SPP) | megawatts out of service in the peak hour, as published |
| `tightness.reserve_margin_pct`, `.reserve_target_pct` | cell | pct | `ercot_cdr_reserve_margins`, `iso_reserve_margin_reports` | public | the planning reserve margin the operator prints for the next summer, and the target or requirement it prints beside it; the period is the season it describes |
| **`queue`** | | | | | |
| `queue.active_mw`, `.active_projects` | cell | MW, count | `lbnl_interconnection_queue` | public | requests active at the edition's date (Berkeley Lab's "Queued Up", 2026 edition, through 2025), summed |
| `queue.by_fuel[]` | list | | `lbnl_interconnection_queue` | public | `{"fuel", "active_mw": cell, "active_projects": cell}`, fuels as Berkeley Lab cleans them |
| `queue.withdrawn_share_pct` | cell | pct | `lbnl_interconnection_queue` | public | requests withdrawn as a share of requests that reached an end (withdrawn or operating), entered 2000 to 2020, by megawatts |
| `queue.median_years_to_operation` | cell | years | `interconnection_durations` | public | the median from request to operation of projects operating 2021 to 2025 |
| **`large_load`** | | | | | |
| `large_load.rules_n`, `.smallest_threshold_mw` | cell | count, MW | `utility_large_load_rules` | public (the held rows `license needed:`) | rules of the place's utilities in the table, and the smallest load a rule applies to |
| `large_load.rules[]` | list | | `utility_large_load_rules` | public | `{"id", "utility", "state", "status", "threshold_mw", "contract_term", "collateral", "exit_fee", "study_timeline", "source_url"}`, each as the table holds it (text as printed; `null` where the document prints none) |
| `large_load.queue_totals[]` | list | | `utility_large_load_queue_totals` | public | `{"utility", "state", "date", "mw", "figure", "source_url"}`, the figure as printed with its date |
| `large_load.laws[]` | list | | `state_large_load_laws` | public | `{"state", "bill", "status", "title"}` for the states the place reaches |
| **`mix_carbon`** | | | | | |
| `mix_carbon.mix[]` | list | | `eia930_ba_supply_hourly` | public | `{"fuel", "share_pct": cell}`: each fuel's share of net generation over the last 12 whole months |
| `mix_carbon.intensity` | cell | kgCO2/MWh | `carbon_intensity_hourly` | public | the mean over the last 12 whole months (the demand basis, `intensity_demand`) |
| `mix_carbon.intensity_by_hour` | list (24) | kgCO2/MWh | `carbon_intensity_hourly` | public | the mean by hour of day in the place's clock, same period; `intensity_by_hour_period`, `intensity_by_hour_src`, `intensity_by_hour_held` beside it |
| **`imports`** | | | | | |
| `imports.net_import_share_pct` | cell | pct | `eia930_ba_interchange_hourly_<year>`, `eia930_ba_demand_hourly` | public | net imports as a share of demand over the last 12 whole months (negative: a net exporter) |
| `imports.net_import_share_peak_pct` | cell | pct | same | public | the same over the 100 highest-demand hours of that period |
| `imports.partners[]` | list (3) | | `eia930_ba_interchange_hourly_<year>` | public | `{"ba", "name", "net_import_mwh": cell}`: the three neighbours it took most from, net (a region or operator: neighbours outside it) |
| **`spare`** | | | | | |
| `spare.curtailed_wind_mwh`, `.curtailed_solar_mwh` | cell | MWh | `iso_curtailment_monthly` | public (CAISO, ERCOT, SPP) | curtailment as the operator publishes it, last 12 whole months; others `not published:` |
| `spare.negative_price_hours` | cell | hours | as `price` | as `price` | hours below zero at `ref_hub`, day-ahead, same period |
| **`forecast`** | | | | | |
| `forecast.operator_mape_pct`, `.erw_mape_pct`, `.hours` | cell | pct, hours | `site/data/predict/scores.json` (from `eia930_ba_demand_hourly`) | public | the mean absolute error, in percent of demand, of the operator's day-ahead demand forecast as filed on EIA-930, and of the ERW forecast, over the forecast's own scoring window; `not held:` for a place the forecast does not cover |
| **`datacenters`** | | | | | |
| `datacenters.facilities_n`, `.facilities_mw_stated` | cell | count, MW | `datacenter_facilities` | held: license needed (`site/data/license_status.json`, from 21 October 2026), so `v` null with `held` `license needed:` while the hold stands | facilities held in the place, and the sum of the megawatts stated where a figure is stated (`facilities_mw_n`: how many state one) |
| `datacenters.projects_n`, `.projects_mw_stated` | cell | count, MW | `datacenter_projects` | held: license needed, as the row above | announced projects held, the same way |
| `datacenters.list[]` | list (25) | | `datacenter_facilities`, `datacenter_projects` | held: the list is empty and `datacenters.list_held` gives the reason while the hold stands | `{"name", "operator", "state", "county", "mw", "status", "source_url"}`, the largest stated first |

How a place reaches a table: a `ba` by its EIA code; an `operator` by its `ba` code and by the operator's own id in the operator tables; a `region` by its member authorities (summed for demand and interchange, the members' utilities and states for the large-load tables). The states and utilities a place reaches, and the grid each datacenter is in, are read from the columns the tables already carry (`grid`, `x_iso_region`, `state`); the method note writes each mapping.

## 3. `site/data/siting/regions/table.json` (every place side by side)

| Key | Type | Unit | Source table | License | Example |
|---|---|---|---|---|---|
| `built`, `example`, `contract`, `method`, `license`, `sources` | | | | | as above |
| `columns[]` | list | | | | `{"key": "price.mean_da", "section": "price", "label": "Day-ahead price, mean", "unit": "USD/MWh"}` |
| `rows[]` | list | | | | one a place, in the order of `index.json` |
| `rows[].id`, `.kind`, `.name` | string | | | | `"op-ercot"`, `"operator"`, `"ERCOT"` |
| `rows[].v` | list | | | | one value a column, `null` where held |
| `rows[].cell` | object | | | | for each column index (as a string) that is not plainly shown: `{"period", "src", "held"}`; a column with no entry takes the period and source of `columns[].period` and `columns[].src` |
| `columns[].period`, `columns[].src` | string | | | | the common period and source of the column |

The columns (one value a place): `price.mean_da`, `price.p95_da`, `price.hours_over_100_da`, `price.hours_below_0_da`, `price.mean_rt` (at `ref_hub`); `congestion.share_pct` (at `ref_hub`); `tightness.peak_mw`, `tightness.peak_growth_pct`, `tightness.alert_days`, `tightness.out_mw_at_peak`, `tightness.reserve_margin_pct`; `queue.active_mw`, `queue.withdrawn_share_pct`, `queue.median_years_to_operation`; `large_load.rules_n`, `large_load.smallest_threshold_mw`; `mix_carbon.intensity`; `imports.net_import_share_pct`, `imports.net_import_share_peak_pct`; `spare.curtailed_wind_mwh`, `spare.curtailed_solar_mwh`; `forecast.operator_mape_pct`, `forecast.erw_mape_pct`; `datacenters.facilities_n`, `datacenters.projects_mw_stated`. Every value is a count of the place file's own; `table.json` computes nothing new.

## Example files

Pushed with this contract, each with `"example": true` and every value `null` with `held` `"not held: example file, written before the builder"`: `site/data/siting/regions/index.json` (three places, one of each kind), `site/data/siting/regions/op-ercot.json`, `site/data/siting/regions/table.json`. They are replaced whole by the builder's first run; no figure in them is real or invented.

## Dated lines

- **28 November 2026, session 11200 (data requests 584 and 585 of chain 780, and the builder's first build).** (1) `datacenter_facilities` and `datacenter_projects` are held whole by `site/data/license_status.json` (from 21 October 2026); their counts are written with `v` null and `held` beginning `license needed:`, `datacenters.list` is empty and `datacenters.list_held` gives the reason, while the hold stands (request 584; the three rows above corrected). The builder reads `license_status.json` on each build, so a table held whole there is held in these files, and a table held only for some grids' rows holds those grids (PJM, NYISO, ISO-NE, MISO), as before. (2) A cell may carry `trend`: `{"months": [24 x "YYYY-MM"], "period": "YYYY-MM-DD..YYYY-MM-DD", "v": [24 values or null]}`, in the cell's unit and from the cell's source, over the 24 whole months of the period and the 12 before (request 585, part 1). Carried on: `price.hubs[].mean` (each month's mean of the hourly prices), `tightness.peak_mw` (each month's highest hour), `mix_carbon.intensity` (each month's mean), `imports.net_import_share_pct` (each month's net imports over its demand), `spare.curtailed_wind_mwh` and `.curtailed_solar_mwh` (each month's sum). The queue has no trend: the warehouse holds one edition of Berkeley Lab's file. A held cell's trend is all null. (3) `sources.<key>.url`: the publisher's address of the table's report (the `source_url` of the table's first row; a derived table's is its method note's address), and `sources.<key>.held`: the hold's reason or null (request 585, part 2). (4) The notices' unit is days: `tightness.alerts`, `.watches` and `.emergencies` count the days with at least one notice of the group (the method note writes the groups). (5) Added beside the rows above: `price.hubs[].status` (an operator held with no hub listed, PJM), `large_load.rules[].threshold_text` (the threshold as the table prints it, beside `threshold_mw`, the figure read from it), `large_load.states` (the states the place reaches), `large_load.rules_src`, `.queue_totals_src`, `.laws_src`, `mix_carbon.mix_held`, `datacenters.facilities_mw_n`, `datacenters.list[].kind` (`facility` or `project`). (6) A region's demand and interchange are its members' sums, a member counted when it reports in at least 90 percent of the two years' hours (method note, decision `region-sum`).

- **28 November 2026, session 11200 (done-line request 586 of chain 780).** (1) `sources.<key>.url` is the address of the place's own operator's report for a table of several publishers: the hub prices, the notices and the outages each have one key an operator (`iso_prices_<op>`, `alerts_<op>`, `outages_<op>`), its address the first row of that operator's; `url` is null for the large-load tables and the datacenter tables, whose listed rows carry their own `source_url`, and for a table that has no address column. (2) `table.json`'s `columns[].period` and `.src` are the period and source most of the column's shown cells share; `rows[].cell` holds an entry only for a cell that is held or whose period or source differs from its column's (539 entries on 28 November, from 950).

- **28 November 2026, session 11200 (done-line request 589).** (1) A region whose one member is an operator's own authority (Texas and ERCOT, New York and NYISO, New England and ISO-NE) and that operator carry the same mix and carbon intensity: the region's `mix_carbon.intensity` is the authority's, marked `mix_carbon.intensity_from` (the authority's code), and the operator's `mix_carbon.mix` is the region's, marked `mix_carbon.mix_from` (the region's code). (2) `mix_carbon.mix[].fuel` is a word ("Natural gas", "Battery storage"), as `queue.by_fuel[].fuel` is; `mix_carbon.mix[].key` keeps EIA-930's key (`natural_gas`).

- **28 November 2026, session 11200 (a reader's case).** Every hour of demand passes the warehouse's rule for impossible hours (`docs/methods/impossible_hours.md`) before any count reads it, the 5,000 MW floor of the `ba` places included: TVA's 44,377 MW hour of 20 October 2026 was such an hour, and BANC's one hour at 6,091 MW, so BANC leaves the list (37 places on 28 November). No field moved.

- **28 November 2026, session 11200 (part F, five years).** A cell that carries `trend` also carries `years`: `{"years": [5 x "YYYY"], "period": "YYYY-01-01..YYYY-12-31", "v": [5 values or null]}`, the five whole calendar years before the build's year, by the same arithmetic as the cell's own figure; a year under 80 percent of its hours (twelve months for curtailment) is null. Additions only.

- **28 November 2026, session 11200 (done-line request 590).** (1) `table.json`'s `columns[].period` and `.src` are given only when every shown cell of the column shares them, and are null otherwise (the prices' columns, of CAISO's, SPP's and ERCOT's sources); a cell keeps its own entry wherever it differs from its column. This replaces the dated line of request 586 (2) on the most common pair. (2) `sources.<key>.report` of a per-operator key lists that operator's reports only. (3) A market whose price is held writes `spare.negative_price_hours.held` with the price section's reason (license needed, paused), not "not a market". (4) `congestion.hubs[].hub` is the hub's name as `price.hubs[].hub` writes it (CAISO's load areas named as the congestion page names them), with `congestion.hubs[].code` the operator's code.

- **28 November 2026, session 11415 (the old laptop's audit of the All grids tab, finding 5; on `wip/audit-allgrids-5`, for the desk).** (1) A held market's price source (`sources.iso_prices_<op>`) is written `license` `internal` with `held` its reason, as each cell it feeds is (data request 90). (2) `price.hubs[].src` on the entry of a market held with no hub listed (PJM): that source's key. (3) `spare.negative_price_hours.src` is the price section's source, not the curtailment's; a place with no price keeps the curtailment key as before. (4) A hub's `mean` held `too few:` carries its `trend` and `years` all null, as the dated line of request 585 (2) says. No figure moves.

- **28 November 2026, session 11200 (five-tools requests 90, 95, 96 and 97, from the audit of the All grids tab).** (1) The audit's finding 5 taken as written (`wip/audit-allgrids-5`, request 90). (2) `sources[key].retrieved` is the later of the coverage row's `last_run` and the newest `retrieved_at` of the rows the key reads (with its `match`, one operator's rows): a consolidated table's `last_run` stays at its first build while later runs add rows (ERCOT's prices read "retrieved 2026-09-26" for figures to 31 October; now 2026-11-27). The later of the two never moves a date earlier. (3) An events table's coverage count ("1 outlets", "4 outlets") is written "1 source, each row naming its own report (its source and source_url)" (request 586 (3)). (4) `replication/siting_regions/replicate.py` exits 2 when a table is not on the machine, as its docstring says.
