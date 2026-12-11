# `ercot_hub_prices_daily`

One daily statistic of ERCOT's day-ahead or real-time price at one of its six trading hubs, for one complete local operating day from 2015.

| | |
|---|---|
| Shape | series (ercot family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the local (America/Chicago) operating day at 00:00:00Z. |
| Span | 2015-01-01T00:00:00Z to 2026-12-11T00:00:00Z (P1D) |
| Rows | 350,634 in the staged file; 350,634 in coverage.csv; 350,634 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-05T02:03:57Z to 2026-12-11T15:14:55Z (each row's retrieved_at); header: Retrieved: 20261211T151455Z (UTC) by warehouse/derived/ercot_hub_prices_daily.py |
| Revisions | Rebuilt whole by each run from the hub price tables; days the inputs on the machine hold no interval of are carried from the last run's table. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | USD/MWh; count |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT hub prices by day (docs/methods/ercot_hub_prices_daily.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_hub_prices_daily.md |
| License | public (ERCOT: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_hub_prices_daily.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT hub prices by day (docs/methods/ercot_hub_prices_daily.md). Via the Energy Research Warehouse (ERW), table `ercot_hub_prices_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<hub>. Type: text. values: ercot:HB_BUSAVG, ercot:HB_HOUSTON, ercot:HB_HUBAVG, ercot:HB_NORTH, ercot:HB_SOUTH, ercot:HB_WEST (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-11-16T00:00:00Z; 4336 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -251.0, highest 9315.45; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam for the da_ statistics, ercot_rtm for the rt_ statistics. Type: text. values: ercot_dam, ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ERCOT's trading hub: HB_HOUSTON, HB_NORTH, HB_SOUTH, HB_WEST, HB_HUBAVG (average of the four) and HB_BUSAVG (average over the hubs' buses). Type: text. values: HB_BUSAVG, HB_HOUSTON, HB_HUBAVG, HB_NORTH, HB_SOUTH, HB_WEST (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_hub_prices_daily (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_hub_prices_daily.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-05T02:03:57Z, latest 2026-11-16T14:59:45Z; 30 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `da_hours_above_200` | Hours of the day whose day-ahead price was above 200 USD/MWh | count | 26,166 |
| `da_hours_below_zero` | Hours of the day whose day-ahead price was below 0 | count | 26,166 |
| `da_max` | Highest day-ahead hourly price of the day, USD/MWh | USD/MWh | 26,166 |
| `da_mean` | Mean of the day's hourly day-ahead prices, USD/MWh | USD/MWh | 26,166 |
| `da_min` | Lowest day-ahead hourly price of the day, USD/MWh | USD/MWh | 26,166 |
| `da_offpeak_mean` | Mean day-ahead price over the off-peak hours, USD/MWh | USD/MWh | 26,166 |
| `da_peak_mean` | Mean day-ahead price over peak hours (hours ending 7 to 22 local, Monday to Friday, NERC holidays off-peak), USD/MWh; no row for a day with no peak hour | USD/MWh | 18,306 |
| `rt_hours_above_200` | Hours of the day priced above 200 USD/MWh in real time, a 15-minute interval counting 0.25 | count | 26,172 |
| `rt_hours_below_zero` | Hours of the day priced below 0 in real time, a 15-minute interval counting 0.25 | count | 26,172 |
| `rt_max` | Highest 15-minute real-time price of the day, USD/MWh | USD/MWh | 26,172 |
| `rt_mean` | Mean of the day's 15-minute real-time prices, USD/MWh | USD/MWh | 26,172 |
| `rt_min` | Lowest 15-minute real-time price of the day, USD/MWh | USD/MWh | 26,172 |
| `rt_offpeak_mean` | Mean real-time price over the off-peak hours, USD/MWh | USD/MWh | 26,172 |
| `rt_peak_mean` | Mean real-time price over peak hours (hours ending 7 to 22 local, Monday to Friday, NERC holidays off-peak), USD/MWh; no row for a day with no peak hour | USD/MWh | 18,300 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_hub_prices_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
