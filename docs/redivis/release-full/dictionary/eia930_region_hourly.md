# `eia930_region_hourly`

One of EIA's regions of the lower 48 and one hour, its demand, demand forecast, net generation or total interchange, the sum of its balancing authorities, July 2018 on.

| | |
|---|---|
| Shape | series (eia930 family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (the file's UTC Time at End of Hour minus one hour). |
| Span | 2018-07-01T04:00:00Z to 2026-12-12T07:00:00Z (PT1H) |
| Rows | 3,087,387 in the staged file; 3,081,891 in coverage.csv; 3,087,387 in the Redivis draft |
| Checked | draft = file; file 3,087,387 rows against coverage 3,081,891 (coverage's run 2026-12-05T19:05:29Z, to 2026-12-06T07:00:00Z; the file's run 2026-12-11T18:38:30Z, to 2026-12-12T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T183830Z (UTC) by warehouse/connectors/eia930_region_hourly.py |
| Revisions | Rebuilt whole by each run from the newest saved copies of EIA's six-month files; no vintage column, x_file names each row's file. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), EIA-930 six-month files (Hourly Electric Grid Monitor), https://www.eia.gov/electricity/gridmonitor/about |
| License | public (U.S. Energy Information Administration). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_region_hourly.md |

## Cite

U.S. Energy Information Administration (EIA). EIA-930 six-month files (Hourly Electric Grid Monitor). Via the Energy Research Warehouse (ERW), table `eia930_region_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<region> (CAL, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN). Type: text. values: eia930:CAL, eia930:CAR, eia930:CENT, eia930:FLA, eia930:MIDA, eia930:MIDW, eia930:NE, eia930:NW, eia930:NY, eia930:SE, eia930:SW, eia930:TEN, eia930:TEX (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T04:00:00Z, latest 2026-11-20T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -206006, highest 412224; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:gridmonitor/sixMonthFiles (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The region's code, lowercase. Type: text. values: cal, car, cent, fla, mida, midw, ne, nw, ny, se, sw, ten, tex (read 2026-11-20). |
| `x_basis` | adjusted when every summed value was EIA's adjusted value; reported for the forecast, which has only the reported column | none | Type: text. values: adjusted, reported (read 2026-11-20). An empty cell: never empty. |
| `x_value_reported` | The sum of the authorities' reported values, where every authority has that column | MW | Unit: MW. Type: integer. lowest -429455278, highest 2147480000; more than 5000 distinct values (read 2026-11-20). An empty cell: An authority of the region has no reported value for the hour. |
| `x_value_adjusted` | The sum of the authorities' adjusted values, where every authority has that column | MW | Unit: MW. Type: integer. lowest -17109, highest 224345; more than 5000 distinct values (read 2026-11-20). An empty cell: No adjusted column: every demand_forecast_mw row. |
| `x_bas` | How many balancing authorities were summed | count | Unit: count. Type: integer. values: 1, 10, 2, 20, 21, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. |
| `x_file` | The six-month BALANCE file the row was read from (<year>_<Jan_Jun or Jul_Dec>) | none | Type: text. values: 2018_Jul_Dec, 2019_Jan_Jun, 2019_Jul_Dec, 2020_Jan_Jun, 2020_Jul_Dec, 2021_Jan_Jun, 2021_Jul_Dec, 2022_Jan_Jun, 2022_Jul_Dec, 2023_Jan_Jun, 2023_Jul_Dec, 2024_Jan_Jun, 2024_Jul_Dec, 2025_Jan_Jun, 2025_Jul_Dec, 2026_Jan_Jun, 2026_Jul_Dec (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_forecast_mw` | The region's day-ahead demand forecast, the sum of its authorities' | MW | 605,713 |
| `demand_mw` | The region's hourly demand, the sum of its authorities' | MW | 613,048 |
| `net_generation_mw` | The region's hourly net generation, the sum of its authorities' | MW | 938,321 |
| `total_interchange_mw` | The region's total interchange, the sum of its authorities' totals | MW | 930,305 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_region_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
