# `noaa_cpc_degree_days_daily`

The population-weighted heating or cooling degree days of one day for one of the 48 contiguous states, one census division or the contiguous U.S., as NOAA's Climate Prediction Center computes them.

| | |
|---|---|
| Shape | series (noaa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the day CPC labels, at 00:00:00Z. |
| Span | 2024-01-01T00:00:00Z to 2026-10-21T00:00:00Z (P1D) |
| Rows | 118,900 in the staged file; 118,900 in coverage.csv; 118,900 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T15:21:37Z to 2026-10-23T15:22:04Z (each row's retrieved_at); header: Retrieved: 20261023T163023Z (UTC) by warehouse/connectors/noaa_cpc_degree_days.py; the latest file retrieved 2026-10-23T15:22:04Z |
| Revisions | Merged by (entity, variable, ts_utc); the current year's files grow each day and are fetched again on each run, earlier years' are kept. vintage is the Last-Modified of the file the row came from. |
| Staged from | this machine's warehouse/output |
| Units | degF-day |
| Publishers | NWS |
| Source | NOAA National Weather Service, Climate Prediction Center, Degree Days Statistics: population-weighted daily heating and cooling degree days, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/ |
| License | public (National Weather Service: "in the public domain, unless specifically noted otherwise"; cite "NOAA Climate Prediction Center"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/noaa_cpc_degree_days_daily.md |

## Cite

NOAA National Weather Service, Climate Prediction Center. Degree Days Statistics: population-weighted daily heating and cooling degree days. Via the Energy Research Warehouse (ERW), table `noaa_cpc_degree_days_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cpc_dd:<state> (the 48 contiguous states), cpc_dd:division_<n> (a census division as CPC numbers it, 1 to 9) or cpc_dd:conus. Type: text. for example cpc_dd:AL, cpc_dd:AR, cpc_dd:AZ; 58 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2024-01-01T00:00:00Z, latest 2026-10-21T00:00:00Z; 1025 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 84.0; 84 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degF-day (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, US for the contiguous U.S., empty for a census division. Type: text. for example US, US-AL, US-AR; 49 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The region as CPC's file writes it (a state code, a division number), not a pricing node. Type: text. for example 1, 2, 3; 58 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: noaa:cpc_degree_days (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2024/Population.Cooling.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2024/Population.Heating.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2024/StatesCONUS.Cooling.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2024/StatesCONUS.Heating.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2025/Population.Cooling.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2025/Population.Heating.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2025/StatesCONUS.Cooling.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2025/StatesCONUS.Heating.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2026/Population.Cooling.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2026/Population.Heating.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2026/StatesCONUS.Cooling.txt, https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/2026/StatesCONUS.Heating.txt (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T15:21:37Z, 2026-10-23T15:21:39Z, 2026-10-23T15:21:40Z, 2026-10-23T15:21:53Z, 2026-10-23T15:21:54Z, 2026-10-23T15:21:56Z, 2026-10-23T15:21:57Z, 2026-10-23T15:21:58Z, 2026-10-23T15:22:00Z, 2026-10-23T15:22:01Z, 2026-10-23T15:22:02Z, 2026-10-23T15:22:04Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified of CPC's yearly file the row came from. Type: utc time. values: 2025-01-02T08:12:21Z, 2025-01-02T08:12:22Z, 2026-01-02T08:09:54Z, 2026-10-23T08:07:00Z (read 2026-11-20). |
| `x_regions` | CPC's set of regions the row comes from: StatesCONUS (the states) or Population (the census divisions and the contiguous U.S.) | none | Type: text. values: Population, StatesCONUS (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cdd` | Cooling degree days of the day at a base of 65 F, weighted by population as CPC computes them, degF-day | degF-day | 59,450 |
| `hdd` | Heating degree days of the day at a base of 65 F, weighted by population as CPC computes them, degF-day | degF-day | 59,450 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_cpc_degree_days_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
