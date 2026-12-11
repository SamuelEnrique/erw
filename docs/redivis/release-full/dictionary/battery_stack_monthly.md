# `battery_stack_monthly`

One modelled battery's value of one revenue or day-count measure for one hub, strategy, duration (2, 4 or 8 hours) and local month, per MW of rated power (ERCOT and CAISO).

| | |
|---|---|
| Shape | series (battery family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the market's local month at 00:00:00Z (freq P1M). |
| Span | 2018-01-01T00:00:00Z to 2026-12-01T00:00:00Z (P1M) |
| Rows | 11,712 in the staged file; 11,712 in coverage.csv; 11,712 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T21:00:50Z to 2026-12-11T05:46:56Z (each row's retrieved_at); header: Retrieved: 20261211T054656Z (UTC) by warehouse/derived/battery_stack.py |
| Revisions | Rebuilt by each run of the builder, except that a (hub, strategy, duration, month) whose earlier file rested on more days keeps its earlier rows, and months the run's inputs no longer reach are carried; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh/MW; USD/MW; count |
| Publishers | CAISO; ERCOT |
| Source | Energy Research Warehouse (ERW), derived, The battery revenue stack: energy and ancillary services co-optimized, per MW (docs/methods/battery_stack.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_stack.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23); every input is public. No capacity price is in it: iso_all_capacity_prices is internal and is not read. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_stack.md |

## Cite

Energy Research Warehouse (ERW), derived. The battery revenue stack: energy and ancillary services co-optimized, per MW (docs/methods/battery_stack.md). Via the Energy Research Warehouse (ERW), table `battery_stack_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: <market>:<hub> (ercot:HB_HUBAVG, caiso:TH_SP15_GEN-APND). Type: text. values: caiso:TH_SP15_GEN-APND, ercot:HB_HUBAVG (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-01-01T00:00:00Z, latest 2026-11-01T00:00:00Z; 107 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -44237.9335, highest 3152926.5657; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh/MW, USD/MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: The grid (ercot, caiso), the partition column. Type: text. values: caiso, ercot (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: text. values: HB_HUBAVG, TH_SP15_GEN-APND (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:battery_stack (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_stack.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T21:00:50Z, 2026-10-03T14:48:07Z, 2026-10-03T17:09:57Z, 2026-10-06T14:47:01Z, 2026-10-12T15:03:07Z, 2026-10-13T15:03:39Z, 2026-10-14T12:07:36Z, 2026-10-19T16:26:22Z, 2026-10-20T01:04:16Z, 2026-10-22T15:05:29Z, 2026-10-23T15:04:47Z, 2026-10-24T15:12:22Z, 2026-10-25T14:55:44Z, 2026-10-27T14:58:35Z, 2026-10-29T14:54:33Z, 2026-10-30T15:05:44Z, 2026-11-12T22:14:35Z, 2026-11-13T15:16:06Z, 2026-11-14T10:03:46Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_strategy` | The strategy: foresight (perfect foresight, the upper bound) or dayahead (the day-ahead schedule, no real-time trading) | none | Type: text. values: dayahead, foresight (read 2026-11-20). An empty cell: never empty. |
| `x_duration_hours` | The battery's duration: hours of discharge at full power (2, 4 or 8) | hour | Unit: hour. Type: integer. values: 2, 4, 8 (read 2026-11-20). An empty cell: never empty. |
| `x_metric` | The measure, the part of the variable after <strategy>_<N>h_ | none | Type: text. values: days_held, days_in_month, days_left_out, days_left_out_ancillary, days_left_out_energy, discharged_mwh_per_mw, revenue_ancillary_usd_per_mw, revenue_ecrs_usd_per_mw, revenue_energy_usd_per_mw, revenue_nonspin_usd_per_mw, revenue_nspin_usd_per_mw, revenue_regdn_usd_per_mw, revenue_regup_usd_per_mw, revenue_rrs_usd_per_mw, revenue_spin_usd_per_mw, revenue_total_usd_per_mw (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dayahead_2h_days_held` | 2-hour battery, day-ahead schedule: days solved (every hour of every price held) | count | 147 |
| `dayahead_2h_days_in_month` | 2-hour battery, day-ahead schedule: days in the month | count | 147 |
| `dayahead_2h_days_left_out` | 2-hour battery, day-ahead schedule: days left out (a price hour not held) | count | 147 |
| `dayahead_2h_days_left_out_ancillary` | 2-hour battery, day-ahead schedule: days left out for an ancillary price not held | count | 147 |
| `dayahead_2h_days_left_out_energy` | 2-hour battery, day-ahead schedule: days left out for an energy price not held | count | 147 |
| `dayahead_2h_discharged_mwh_per_mw` | 2-hour battery, day-ahead schedule: energy delivered to the grid, MWh per MW | MWh/MW | 147 |
| `dayahead_2h_revenue_ancillary_usd_per_mw` | 2-hour battery, day-ahead schedule: ancillary services revenue (the products summed) over the held days, USD per MW | USD/MW | 147 |
| `dayahead_2h_revenue_ecrs_usd_per_mw` | 2-hour battery, day-ahead schedule: revenue from ERCOT Contingency Reserve Service over the held days, USD per MW | USD/MW | 41 |
| `dayahead_2h_revenue_energy_usd_per_mw` | 2-hour battery, day-ahead schedule: energy revenue over the held days, USD per MW | USD/MW | 147 |
| `dayahead_2h_revenue_nonspin_usd_per_mw` | 2-hour battery, day-ahead schedule: revenue from CAISO Non-Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `dayahead_2h_revenue_nspin_usd_per_mw` | 2-hour battery, day-ahead schedule: revenue from ERCOT Non-Spin reserve over the held days, USD per MW | USD/MW | 106 |
| `dayahead_2h_revenue_regdn_usd_per_mw` | 2-hour battery, day-ahead schedule: revenue from Regulation Down over the held days, USD per MW | USD/MW | 147 |
| `dayahead_2h_revenue_regup_usd_per_mw` | 2-hour battery, day-ahead schedule: revenue from Regulation Up over the held days, USD per MW | USD/MW | 147 |
| `dayahead_2h_revenue_rrs_usd_per_mw` | 2-hour battery, day-ahead schedule: revenue from ERCOT Responsive Reserve over the held days, USD per MW | USD/MW | 106 |
| `dayahead_2h_revenue_spin_usd_per_mw` | 2-hour battery, day-ahead schedule: revenue from CAISO Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `dayahead_2h_revenue_total_usd_per_mw` | 2-hour battery, day-ahead schedule: total revenue, energy plus ancillary, over the held days, USD per MW | USD/MW | 147 |
| `dayahead_4h_days_held` | 4-hour battery, day-ahead schedule: days solved (every hour of every price held) | count | 147 |
| `dayahead_4h_days_in_month` | 4-hour battery, day-ahead schedule: days in the month | count | 147 |
| `dayahead_4h_days_left_out` | 4-hour battery, day-ahead schedule: days left out (a price hour not held) | count | 147 |
| `dayahead_4h_days_left_out_ancillary` | 4-hour battery, day-ahead schedule: days left out for an ancillary price not held | count | 147 |
| `dayahead_4h_days_left_out_energy` | 4-hour battery, day-ahead schedule: days left out for an energy price not held | count | 147 |
| `dayahead_4h_discharged_mwh_per_mw` | 4-hour battery, day-ahead schedule: energy delivered to the grid, MWh per MW | MWh/MW | 147 |
| `dayahead_4h_revenue_ancillary_usd_per_mw` | 4-hour battery, day-ahead schedule: ancillary services revenue (the products summed) over the held days, USD per MW | USD/MW | 147 |
| `dayahead_4h_revenue_ecrs_usd_per_mw` | 4-hour battery, day-ahead schedule: revenue from ERCOT Contingency Reserve Service over the held days, USD per MW | USD/MW | 41 |
| `dayahead_4h_revenue_energy_usd_per_mw` | 4-hour battery, day-ahead schedule: energy revenue over the held days, USD per MW | USD/MW | 147 |
| `dayahead_4h_revenue_nonspin_usd_per_mw` | 4-hour battery, day-ahead schedule: revenue from CAISO Non-Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `dayahead_4h_revenue_nspin_usd_per_mw` | 4-hour battery, day-ahead schedule: revenue from ERCOT Non-Spin reserve over the held days, USD per MW | USD/MW | 106 |
| `dayahead_4h_revenue_regdn_usd_per_mw` | 4-hour battery, day-ahead schedule: revenue from Regulation Down over the held days, USD per MW | USD/MW | 147 |
| `dayahead_4h_revenue_regup_usd_per_mw` | 4-hour battery, day-ahead schedule: revenue from Regulation Up over the held days, USD per MW | USD/MW | 147 |
| `dayahead_4h_revenue_rrs_usd_per_mw` | 4-hour battery, day-ahead schedule: revenue from ERCOT Responsive Reserve over the held days, USD per MW | USD/MW | 106 |
| `dayahead_4h_revenue_spin_usd_per_mw` | 4-hour battery, day-ahead schedule: revenue from CAISO Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `dayahead_4h_revenue_total_usd_per_mw` | 4-hour battery, day-ahead schedule: total revenue, energy plus ancillary, over the held days, USD per MW | USD/MW | 147 |
| `dayahead_8h_days_held` | 8-hour battery, day-ahead schedule: days solved (every hour of every price held) | count | 147 |
| `dayahead_8h_days_in_month` | 8-hour battery, day-ahead schedule: days in the month | count | 147 |
| `dayahead_8h_days_left_out` | 8-hour battery, day-ahead schedule: days left out (a price hour not held) | count | 147 |
| `dayahead_8h_days_left_out_ancillary` | 8-hour battery, day-ahead schedule: days left out for an ancillary price not held | count | 147 |
| `dayahead_8h_days_left_out_energy` | 8-hour battery, day-ahead schedule: days left out for an energy price not held | count | 147 |
| `dayahead_8h_discharged_mwh_per_mw` | 8-hour battery, day-ahead schedule: energy delivered to the grid, MWh per MW | MWh/MW | 147 |
| `dayahead_8h_revenue_ancillary_usd_per_mw` | 8-hour battery, day-ahead schedule: ancillary services revenue (the products summed) over the held days, USD per MW | USD/MW | 147 |
| `dayahead_8h_revenue_ecrs_usd_per_mw` | 8-hour battery, day-ahead schedule: revenue from ERCOT Contingency Reserve Service over the held days, USD per MW | USD/MW | 41 |
| `dayahead_8h_revenue_energy_usd_per_mw` | 8-hour battery, day-ahead schedule: energy revenue over the held days, USD per MW | USD/MW | 147 |
| `dayahead_8h_revenue_nonspin_usd_per_mw` | 8-hour battery, day-ahead schedule: revenue from CAISO Non-Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `dayahead_8h_revenue_nspin_usd_per_mw` | 8-hour battery, day-ahead schedule: revenue from ERCOT Non-Spin reserve over the held days, USD per MW | USD/MW | 106 |
| `dayahead_8h_revenue_regdn_usd_per_mw` | 8-hour battery, day-ahead schedule: revenue from Regulation Down over the held days, USD per MW | USD/MW | 147 |
| `dayahead_8h_revenue_regup_usd_per_mw` | 8-hour battery, day-ahead schedule: revenue from Regulation Up over the held days, USD per MW | USD/MW | 147 |
| `dayahead_8h_revenue_rrs_usd_per_mw` | 8-hour battery, day-ahead schedule: revenue from ERCOT Responsive Reserve over the held days, USD per MW | USD/MW | 106 |
| `dayahead_8h_revenue_spin_usd_per_mw` | 8-hour battery, day-ahead schedule: revenue from CAISO Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `dayahead_8h_revenue_total_usd_per_mw` | 8-hour battery, day-ahead schedule: total revenue, energy plus ancillary, over the held days, USD per MW | USD/MW | 147 |
| `foresight_2h_days_held` | 2-hour battery, perfect foresight: days solved (every hour of every price held) | count | 147 |
| `foresight_2h_days_in_month` | 2-hour battery, perfect foresight: days in the month | count | 147 |
| `foresight_2h_days_left_out` | 2-hour battery, perfect foresight: days left out (a price hour not held) | count | 147 |
| `foresight_2h_days_left_out_ancillary` | 2-hour battery, perfect foresight: days left out for an ancillary price not held | count | 147 |
| `foresight_2h_days_left_out_energy` | 2-hour battery, perfect foresight: days left out for an energy price not held | count | 147 |
| `foresight_2h_discharged_mwh_per_mw` | 2-hour battery, perfect foresight: energy delivered to the grid, MWh per MW | MWh/MW | 147 |
| `foresight_2h_revenue_ancillary_usd_per_mw` | 2-hour battery, perfect foresight: ancillary services revenue (the products summed) over the held days, USD per MW | USD/MW | 147 |
| `foresight_2h_revenue_ecrs_usd_per_mw` | 2-hour battery, perfect foresight: revenue from ERCOT Contingency Reserve Service over the held days, USD per MW | USD/MW | 41 |
| `foresight_2h_revenue_energy_usd_per_mw` | 2-hour battery, perfect foresight: energy revenue over the held days, USD per MW | USD/MW | 147 |
| `foresight_2h_revenue_nonspin_usd_per_mw` | 2-hour battery, perfect foresight: revenue from CAISO Non-Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `foresight_2h_revenue_nspin_usd_per_mw` | 2-hour battery, perfect foresight: revenue from ERCOT Non-Spin reserve over the held days, USD per MW | USD/MW | 106 |
| `foresight_2h_revenue_regdn_usd_per_mw` | 2-hour battery, perfect foresight: revenue from Regulation Down over the held days, USD per MW | USD/MW | 147 |
| `foresight_2h_revenue_regup_usd_per_mw` | 2-hour battery, perfect foresight: revenue from Regulation Up over the held days, USD per MW | USD/MW | 147 |
| `foresight_2h_revenue_rrs_usd_per_mw` | 2-hour battery, perfect foresight: revenue from ERCOT Responsive Reserve over the held days, USD per MW | USD/MW | 106 |
| `foresight_2h_revenue_spin_usd_per_mw` | 2-hour battery, perfect foresight: revenue from CAISO Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `foresight_2h_revenue_total_usd_per_mw` | 2-hour battery, perfect foresight: total revenue, energy plus ancillary, over the held days, USD per MW | USD/MW | 147 |
| `foresight_4h_days_held` | 4-hour battery, perfect foresight: days solved (every hour of every price held) | count | 147 |
| `foresight_4h_days_in_month` | 4-hour battery, perfect foresight: days in the month | count | 147 |
| `foresight_4h_days_left_out` | 4-hour battery, perfect foresight: days left out (a price hour not held) | count | 147 |
| `foresight_4h_days_left_out_ancillary` | 4-hour battery, perfect foresight: days left out for an ancillary price not held | count | 147 |
| `foresight_4h_days_left_out_energy` | 4-hour battery, perfect foresight: days left out for an energy price not held | count | 147 |
| `foresight_4h_discharged_mwh_per_mw` | 4-hour battery, perfect foresight: energy delivered to the grid, MWh per MW | MWh/MW | 147 |
| `foresight_4h_revenue_ancillary_usd_per_mw` | 4-hour battery, perfect foresight: ancillary services revenue (the products summed) over the held days, USD per MW | USD/MW | 147 |
| `foresight_4h_revenue_ecrs_usd_per_mw` | 4-hour battery, perfect foresight: revenue from ERCOT Contingency Reserve Service over the held days, USD per MW | USD/MW | 41 |
| `foresight_4h_revenue_energy_usd_per_mw` | 4-hour battery, perfect foresight: energy revenue over the held days, USD per MW | USD/MW | 147 |
| `foresight_4h_revenue_nonspin_usd_per_mw` | 4-hour battery, perfect foresight: revenue from CAISO Non-Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `foresight_4h_revenue_nspin_usd_per_mw` | 4-hour battery, perfect foresight: revenue from ERCOT Non-Spin reserve over the held days, USD per MW | USD/MW | 106 |
| `foresight_4h_revenue_regdn_usd_per_mw` | 4-hour battery, perfect foresight: revenue from Regulation Down over the held days, USD per MW | USD/MW | 147 |
| `foresight_4h_revenue_regup_usd_per_mw` | 4-hour battery, perfect foresight: revenue from Regulation Up over the held days, USD per MW | USD/MW | 147 |
| `foresight_4h_revenue_rrs_usd_per_mw` | 4-hour battery, perfect foresight: revenue from ERCOT Responsive Reserve over the held days, USD per MW | USD/MW | 106 |
| `foresight_4h_revenue_spin_usd_per_mw` | 4-hour battery, perfect foresight: revenue from CAISO Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `foresight_4h_revenue_total_usd_per_mw` | 4-hour battery, perfect foresight: total revenue, energy plus ancillary, over the held days, USD per MW | USD/MW | 147 |
| `foresight_8h_days_held` | 8-hour battery, perfect foresight: days solved (every hour of every price held) | count | 147 |
| `foresight_8h_days_in_month` | 8-hour battery, perfect foresight: days in the month | count | 147 |
| `foresight_8h_days_left_out` | 8-hour battery, perfect foresight: days left out (a price hour not held) | count | 147 |
| `foresight_8h_days_left_out_ancillary` | 8-hour battery, perfect foresight: days left out for an ancillary price not held | count | 147 |
| `foresight_8h_days_left_out_energy` | 8-hour battery, perfect foresight: days left out for an energy price not held | count | 147 |
| `foresight_8h_discharged_mwh_per_mw` | 8-hour battery, perfect foresight: energy delivered to the grid, MWh per MW | MWh/MW | 147 |
| `foresight_8h_revenue_ancillary_usd_per_mw` | 8-hour battery, perfect foresight: ancillary services revenue (the products summed) over the held days, USD per MW | USD/MW | 147 |
| `foresight_8h_revenue_ecrs_usd_per_mw` | 8-hour battery, perfect foresight: revenue from ERCOT Contingency Reserve Service over the held days, USD per MW | USD/MW | 41 |
| `foresight_8h_revenue_energy_usd_per_mw` | 8-hour battery, perfect foresight: energy revenue over the held days, USD per MW | USD/MW | 147 |
| `foresight_8h_revenue_nonspin_usd_per_mw` | 8-hour battery, perfect foresight: revenue from CAISO Non-Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `foresight_8h_revenue_nspin_usd_per_mw` | 8-hour battery, perfect foresight: revenue from ERCOT Non-Spin reserve over the held days, USD per MW | USD/MW | 106 |
| `foresight_8h_revenue_regdn_usd_per_mw` | 8-hour battery, perfect foresight: revenue from Regulation Down over the held days, USD per MW | USD/MW | 147 |
| `foresight_8h_revenue_regup_usd_per_mw` | 8-hour battery, perfect foresight: revenue from Regulation Up over the held days, USD per MW | USD/MW | 147 |
| `foresight_8h_revenue_rrs_usd_per_mw` | 8-hour battery, perfect foresight: revenue from ERCOT Responsive Reserve over the held days, USD per MW | USD/MW | 106 |
| `foresight_8h_revenue_spin_usd_per_mw` | 8-hour battery, perfect foresight: revenue from CAISO Spinning Reserve over the held days, USD per MW | USD/MW | 41 |
| `foresight_8h_revenue_total_usd_per_mw` | 8-hour battery, perfect foresight: total revenue, energy plus ancillary, over the held days, USD per MW | USD/MW | 147 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/battery_stack_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
