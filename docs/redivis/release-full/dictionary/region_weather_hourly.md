# `region_weather_hourly`

One EIA region's population-weighted mean temperature in one hour, written only for an hour every one of its stations holds.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start, UTC; freq PT1H. |
| Span | 2018-07-01T00:00:00Z to 2026-11-07T14:00:00Z (PT1H) |
| Rows | 879,553 in the staged file; 879,553 in coverage.csv; 879,553 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261118T024559Z (UTC) by warehouse/connectors/noaa_region_weather.py |
| Revisions | Rewritten whole as one snapshot by each run of the connector. |
| Staged from | this machine's warehouse/output |
| Units | degF |
| Publishers | the ERW's own work |
| Source | Energy Research Warehouse, Region temperature, population weighted, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/region_weather.md |
| License | public (derived by the ERW from NOAA, Census Bureau and EIA data). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/region_weather.md |

## Cite

Energy Research Warehouse. Region temperature, population weighted. Via the Energy Research Warehouse (ERW), table `region_weather_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<region>, EIA-930's region code. Type: text. values: eia930:CAL, eia930:CAR, eia930:CENT, eia930:FLA, eia930:MIDA, eia930:MIDW, eia930:NE, eia930:NW, eia930:NY, eia930:SE, eia930:SW, eia930:TEN, eia930:TEX (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T00:00:00Z, latest 2026-11-07T14:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -10.44, highest 114.22; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degF (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:region_weather_hourly (read 2026-11-20). |
| `x_stations` | The region's stations whose temperatures the hour's weighted mean is over | count | Unit: count. Type: integer. values: 12, 14, 16, 17, 19, 20, 21, 22, 5 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `temperature_f` | The weighted mean of the region's stations' temperatures, stations weighted by county population | degF | 879,553 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/region_weather_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
