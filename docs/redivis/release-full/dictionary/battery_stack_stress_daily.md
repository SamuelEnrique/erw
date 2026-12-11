# `battery_stack_stress_daily`

One modelled battery's revenue by stream on one local day inside a stress event's window, for one hub, strategy and duration, per MW of rated power.

| | |
|---|---|
| Shape | series (battery family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the market's local day at 00:00:00Z (freq P1D). |
| Span | 2021-02-07T00:00:00Z to 2026-10-08T00:00:00Z (P1D) |
| Rows | 1,890 in the staged file; 1,890 in coverage.csv; 1,890 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T21:00:50Z to 2026-10-14T12:07:36Z (each row's retrieved_at); header: Retrieved: 20261211T054656Z (UTC) by warehouse/derived/battery_stack.py |
| Revisions | Rebuilt by each run of the builder, except that a (hub, strategy, duration, day) held in the earlier file and not reached by the run's inputs keeps its earlier rows; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MW |
| Publishers | CAISO; ERCOT |
| Source | Energy Research Warehouse (ERW), derived, The battery revenue stack: energy and ancillary services co-optimized, per MW (docs/methods/battery_stack.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_stack.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23); every input is public. No capacity price is in it: iso_all_capacity_prices is internal and is not read. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_stack.md |

## Cite

Energy Research Warehouse (ERW), derived. The battery revenue stack: energy and ancillary services co-optimized, per MW (docs/methods/battery_stack.md). Via the Energy Research Warehouse (ERW), table `battery_stack_stress_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: <market>:<hub> (ercot:HB_HUBAVG, caiso:TH_SP15_GEN-APND). Type: text. values: caiso:TH_SP15_GEN-APND, ercot:HB_HUBAVG (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2021-02-07T00:00:00Z, latest 2026-10-08T00:00:00Z; 99 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -10466.5448, highest 685719.0643; 1668 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: The grid (ercot, caiso), the partition column. Type: text. values: caiso, ercot (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: text. values: HB_HUBAVG, TH_SP15_GEN-APND (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:battery_stack (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_stack.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T21:00:50Z, 2026-10-13T07:20:11Z, 2026-10-13T08:10:28Z, 2026-10-14T12:07:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_strategy` | The strategy: foresight (perfect foresight, the upper bound) or dayahead (the day-ahead schedule, no real-time trading) | none | Type: text. values: dayahead, foresight (read 2026-11-20). An empty cell: never empty. |
| `x_duration_hours` | The battery's duration: hours of discharge at full power (2, 4 or 8) | hour | Unit: hour. Type: integer. values: 2, 4, 8 (read 2026-11-20). An empty cell: never empty. |
| `x_metric` | The measure, the part of the variable after <strategy>_<N>h_ | none | Type: text. values: revenue_ancillary_usd_per_mw, revenue_energy_usd_per_mw, revenue_total_usd_per_mw (read 2026-11-20). An empty cell: never empty. |
| `event` | The stress event whose window holds the day: uri_2021 (Winter Storm Uri), elliott_2022 (Winter Storm Elliott), ercot_heat_2023 (the summer 2023 heat), or caiso_notices_<first day> (a run of CAISO's own system-wide notices) | none | Type: text. values: caiso_notices_20230815, caiso_notices_20230828, caiso_notices_20240703, caiso_notices_20240715, caiso_notices_20240724, caiso_notices_20240805, caiso_notices_20240904, caiso_notices_20250120, caiso_notices_20260909, caiso_notices_20261005, elliott_2022, ercot_heat_2023, uri_2021 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dayahead_2h_revenue_ancillary_usd_per_mw` | 2-hour battery, day-ahead schedule: ancillary services revenue (the products summed), USD per MW | USD/MW | 105 |
| `dayahead_2h_revenue_energy_usd_per_mw` | 2-hour battery, day-ahead schedule: energy revenue, USD per MW | USD/MW | 105 |
| `dayahead_2h_revenue_total_usd_per_mw` | 2-hour battery, day-ahead schedule: total revenue, energy plus ancillary,, USD per MW | USD/MW | 105 |
| `dayahead_4h_revenue_ancillary_usd_per_mw` | 4-hour battery, day-ahead schedule: ancillary services revenue (the products summed), USD per MW | USD/MW | 105 |
| `dayahead_4h_revenue_energy_usd_per_mw` | 4-hour battery, day-ahead schedule: energy revenue, USD per MW | USD/MW | 105 |
| `dayahead_4h_revenue_total_usd_per_mw` | 4-hour battery, day-ahead schedule: total revenue, energy plus ancillary,, USD per MW | USD/MW | 105 |
| `dayahead_8h_revenue_ancillary_usd_per_mw` | 8-hour battery, day-ahead schedule: ancillary services revenue (the products summed), USD per MW | USD/MW | 105 |
| `dayahead_8h_revenue_energy_usd_per_mw` | 8-hour battery, day-ahead schedule: energy revenue, USD per MW | USD/MW | 105 |
| `dayahead_8h_revenue_total_usd_per_mw` | 8-hour battery, day-ahead schedule: total revenue, energy plus ancillary,, USD per MW | USD/MW | 105 |
| `foresight_2h_revenue_ancillary_usd_per_mw` | 2-hour battery, perfect foresight: ancillary services revenue (the products summed), USD per MW | USD/MW | 105 |
| `foresight_2h_revenue_energy_usd_per_mw` | 2-hour battery, perfect foresight: energy revenue, USD per MW | USD/MW | 105 |
| `foresight_2h_revenue_total_usd_per_mw` | 2-hour battery, perfect foresight: total revenue, energy plus ancillary,, USD per MW | USD/MW | 105 |
| `foresight_4h_revenue_ancillary_usd_per_mw` | 4-hour battery, perfect foresight: ancillary services revenue (the products summed), USD per MW | USD/MW | 105 |
| `foresight_4h_revenue_energy_usd_per_mw` | 4-hour battery, perfect foresight: energy revenue, USD per MW | USD/MW | 105 |
| `foresight_4h_revenue_total_usd_per_mw` | 4-hour battery, perfect foresight: total revenue, energy plus ancillary,, USD per MW | USD/MW | 105 |
| `foresight_8h_revenue_ancillary_usd_per_mw` | 8-hour battery, perfect foresight: ancillary services revenue (the products summed), USD per MW | USD/MW | 105 |
| `foresight_8h_revenue_energy_usd_per_mw` | 8-hour battery, perfect foresight: energy revenue, USD per MW | USD/MW | 105 |
| `foresight_8h_revenue_total_usd_per_mw` | 8-hour battery, perfect foresight: total revenue, energy plus ancillary,, USD per MW | USD/MW | 105 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/battery_stack_stress_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
