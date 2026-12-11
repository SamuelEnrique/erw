# `eia930_region_fuel_hourly`

One of EIA's regions of the lower 48 and one hour, its net generation from one energy source, summed over the region's balancing authorities, July 2018 on.

| | |
|---|---|
| Shape | series (eia930 family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (the file's UTC Time at End of Hour minus one hour). |
| Span | 2018-07-01T04:00:00Z to 2026-12-11T07:00:00Z (PT1H) |
| Rows | 6,787,715 in the staged file; 6,774,499 in coverage.csv; 6,787,715 in the Redivis draft |
| Checked | draft = file; file 6,787,715 rows against coverage 6,774,499 (coverage's run 2026-12-05T19:09:22Z, to 2026-12-05T07:00:00Z; the file's run 2026-12-11T18:41:13Z, to 2026-12-11T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T184113Z (UTC) by warehouse/connectors/eia930_region_fuel_hourly.py, from the copies warehouse/connectors/eia930_region_hourly.py saved (no request) |
| Revisions | Rebuilt whole by a full run from the saved six-month files; a run with --files merges that file's rows into the table and keeps the rest. No vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), EIA-930 six-month files (Hourly Electric Grid Monitor), https://www.eia.gov/electricity/gridmonitor/about |
| License | public (U.S. Energy Information Administration). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_region_fuel_hourly.md |

## Cite

U.S. Energy Information Administration (EIA). EIA-930 six-month files (Hourly Electric Grid Monitor). Via the Energy Research Warehouse (ERW), table `eia930_region_fuel_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<region> (CAL, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN). Type: text. values: eia930:CAL, eia930:CAR, eia930:CENT, eia930:FLA, eia930:MIDA, eia930:MIDW, eia930:NE, eia930:NW, eia930:NY, eia930:SE, eia930:SW, eia930:TEN, eia930:TEX (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: text. for example 2018-07-11 07:00:00+00:00, 2018-07-11 08:00:00+00:00, 2018-07-11 09:00:00+00:00; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -11553, highest 75926; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:gridmonitor/sixMonthFiles (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The region's code, lowercase. Type: text. values: cal, car, cent, fla, mida, midw, ne, nw, ny, se, sw, ten, tex (read 2026-11-20). |
| `x_bas` | How many balancing authorities were summed for the region-hour | count | Unit: count. Type: integer. values: 1, 10, 2, 20, 21, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. |
| `x_file` | The six-month BALANCE file the row was read from (<year>_<Jan_Jun or Jul_Dec>) | none | Type: text. values: 2018_Jul_Dec, 2019_Jan_Jun, 2019_Jul_Dec, 2020_Jan_Jun, 2020_Jul_Dec, 2021_Jan_Jun, 2021_Jul_Dec, 2022_Jan_Jun, 2022_Jul_Dec, 2023_Jan_Jun, 2023_Jul_Dec, 2024_Jan_Jun, 2024_Jul_Dec, 2025_Jan_Jun, 2025_Jul_Dec, 2026_Jan_Jun, 2026_Jul_Dec (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_generation_coal_mw` | Net generation from coal | MW | 930,308 |
| `net_generation_hydro_mw` | Net generation from hydropower and pumped storage | MW | 930,308 |
| `net_generation_natural_gas_mw` | Net generation from natural gas (EIA's Natural Gas columns) | MW | 930,308 |
| `net_generation_nuclear_mw` | Net generation from nuclear | MW | 930,308 |
| `net_generation_other_mw` | Net generation from petroleum, other and unknown fuel sources (from July 2024 geothermal too; before then batteries too) | MW | 930,308 |
| `net_generation_solar_mw` | Net generation from solar (from July 2024, solar without and with integrated battery storage) | MW | 930,308 |
| `net_generation_storage_mw` | Net generation from battery, other and unknown energy storage, negative while charging (from July 2024 only) | MW | 275,559 |
| `net_generation_wind_mw` | Net generation from wind (from July 2024, wind without and with integrated battery storage) | MW | 930,308 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_region_fuel_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
