# `eia930_ba_demand_hourly`

One balancing authority's demand or day-ahead demand forecast in one hour, July 2018 on, from EIA's six-month files.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (the file's UTC Time at End of Hour minus one hour). |
| Span | 2018-07-01T04:00:00Z to 2026-12-12T07:00:00Z (PT1H) |
| Rows | 7,890,382 in the staged file; 7,875,574 in coverage.csv; 7,890,382 in the Redivis draft |
| Checked | draft = file; file 7,890,382 rows against coverage 7,875,574 (coverage's run 2026-12-05T19:05:29Z, to 2026-12-06T07:00:00Z; the file's run 2026-12-11T18:38:30Z, to 2026-12-12T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T183830Z (UTC) by warehouse/connectors/eia930_region_hourly.py |
| Revisions | Rebuilt whole by each run from the newest saved copies of EIA's six-month files, which EIA rewrites as authorities revise; no vintage column, x_file names each row's file. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), EIA-930 six-month files (Hourly Electric Grid Monitor), https://www.eia.gov/electricity/gridmonitor/about |
| License | public (U.S. Energy Information Administration). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_region_hourly.md |

## Cite

U.S. Energy Information Administration (EIA). EIA-930 six-month files (Hourly Electric Grid Monitor). Via the Energy Research Warehouse (ERW), table `eia930_ba_demand_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<BA>. Type: text. for example eia930:AEC, eia930:AECI, eia930:AVA; 58 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T04:00:00Z, latest 2026-11-20T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -992136, highest 466542; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:gridmonitor/sixMonthFiles (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The balancing authority's code, lowercase. Type: text. for example aec, aeci, ava; 58 distinct values (read 2026-11-20). |
| `x_region` | EIA's region the file names for the authority in that file (CAL, CAR, CENT, FLA and the others) | none | Type: text. values: CAL, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN, TEX (read 2026-11-20). An empty cell: never empty. |
| `x_basis` | What value is: adjusted (EIA's adjusted value) or reported (the value as the authority submitted it; the forecast has no adjusted column) | none | Type: text. values: adjusted, reported (read 2026-11-20). An empty cell: never empty. |
| `x_value_reported` | The value as the authority submitted it, kept as published (a few far out of range) | MW | Unit: MW. Type: integer. lowest -429490415, highest 2147480000; more than 5000 distinct values (read 2026-11-20). An empty cell: The file prints no reported value for the hour. |
| `x_value_adjusted` | EIA's adjusted value (its published series after its own checks and imputation) | MW | Unit: MW. Type: integer. lowest 0, highest 224345; more than 5000 distinct values (read 2026-11-20). An empty cell: No adjusted value: every demand_forecast_mw row (the forecast has one column). |
| `x_file` | The six-month file the row was read from (<year>_<Jan_Jun or Jul_Dec>); the header gives each file's address | none | Type: text. values: 2018_Jul_Dec, 2019_Jan_Jun, 2019_Jul_Dec, 2020_Jan_Jun, 2020_Jul_Dec, 2021_Jan_Jun, 2021_Jul_Dec, 2022_Jan_Jun, 2022_Jul_Dec, 2023_Jan_Jun, 2023_Jul_Dec, 2024_Jan_Jun, 2024_Jul_Dec, 2025_Jan_Jun, 2025_Jul_Dec, 2026_Jan_Jun, 2026_Jul_Dec (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_forecast_mw` | The authority's day-ahead demand forecast for the hour (EIA's Demand Forecast) | MW | 3,941,820 |
| `demand_mw` | Hourly demand of the balancing authority, EIA's MWh per hour | MW | 3,948,562 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_ba_demand_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
