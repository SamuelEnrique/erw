# `noaa_region_station_hourly_2025`

The temperature at one station chosen for EIA's regions' weather in one UTC hour of 2025.

| | |
|---|---|
| Shape | series (noaa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour in UTC; the reading is ISD-Lite's before 2025-08-01 and, from it, the Local Climatological Data v2 report put on ISD-Lite's hour rule (from ten minutes before the hour up to it, the closest to it), its local standard time moved to UTC. |
| Span | 2025-01-01T00:00:00Z to 2025-12-31T23:00:00Z (PT1H) |
| Rows | 1,853,441 in the staged file; 1,853,441 in coverage.csv; 1,853,441 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261118T024559Z (UTC) by warehouse/connectors/noaa_region_weather.py |
| Revisions | A snapshot written whole by each run of the connector (one table a UTC year); not in the daily run. No vintage column. |
| Staged from | this machine's warehouse/output |
| Units | degF |
| Publishers | NOAA NCEI |
| Source | NOAA National Centers for Environmental Information, ISD-Lite (Integrated Surface Database, hourly), https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database; NOAA National Centers for Environmental Information, Local Climatological Data v2, https://www.ncei.noaa.gov/products/land-based-station/local-climatological-data |
| License | public (U.S. Government data, NOAA NCEI). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/region_weather.md |

## Cite

NOAA National Centers for Environmental Information. ISD-Lite (Integrated Surface Database, hourly); Local Climatological Data v2. Via the Energy Research Warehouse (ERW), table `noaa_region_station_hourly_2025`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: noaa:<USAF-WBAN>, the station (the node of noaa_region_stations). Type: text. for example noaa:720306-53879, noaa:720307-63804, noaa:720308-04992; 216 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-01-01T00:00:00Z, latest 2025-12-31T23:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -18.94, highest 190.4; 1809 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degF (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Here: noaa:isd_lite for hours before 2025-08-01, noaa:lcd_v2 (Local Climatological Data v2) from it. Type: text. values: noaa:isd_lite, noaa:lcd_v2 (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `temperature_f` | The station's temperature in the hour, degrees F; runs of at most three missing hours between two measured hours are interpolated on a straight line | degF | 1,853,441 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_region_station_hourly_2025.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
