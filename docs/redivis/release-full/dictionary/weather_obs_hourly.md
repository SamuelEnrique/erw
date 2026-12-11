# `weather_obs_hourly`

One airport's mean observed temperature or wind speed in one hour, from the National Weather Service API.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the UTC hour's start; freq PT1H; an hour with no observation is absent. |
| Span | 2026-09-21T09:00:00Z to 2026-12-11T13:00:00Z (PT1H) |
| Rows | 26,819 in the staged file; 26,819 in coverage.csv; 26,819 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-28T10:03:28Z to 2026-12-11T14:51:50Z (each row's retrieved_at); header: Retrieved: 20261211T145132Z (UTC) by warehouse/connectors/weather_nws.py |
| Revisions | Merged by (entity, variable, ts_utc): each run asks the last 30 days, replaces the hours it reads again and keeps the older ones; vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | degF; mph |
| Publishers | NWS |
| Source | National Weather Service (NWS, NOAA), Station observations (api.weather.gov), https://www.weather.gov/documentation/services-web-api |
| License | public (US government work; attribution: "Weather data: National Weather Service"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/weather_obs_hourly.md |

## Cite

National Weather Service (NWS, NOAA). Station observations (api.weather.gov). Via the Energy Research Warehouse (ERW), table `weather_obs_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: nws:<station>, one airport per ISO load center. Type: text. values: nws:KBOS, nws:KDFW, nws:KIND, nws:KLAX, nws:KLGA, nws:KOKC, nws:KPHL (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-21T09:00:00Z, latest 2026-11-16T13:00:00Z; 1338 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 100.4; 859 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degF, mph (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA, US-IN, US-MA, US-NY, US-OK, US-PA, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The ISO whose load center the airport stands for, not a pricing node. Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nws:observations (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://api.weather.gov/stations/KBOS/observations?cursor=eyJzIjoiMjAyNi0wOS0yM1QwODo1NTowMCswMDowMCJ9, https://api.weather.gov/stations/KBOS/observations?cursor=eyJzIjoiMjAyNi0wOS0yMVQxNjoxNTowMCswMDowMCJ9, https://api.weather.gov/stations/KBOS/observations?cursor=eyJzIjoiMjAyNi0wOS0yMlQwNzozMDowMCswMDowMCJ9; 465 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-28T10:03:28Z, latest 2026-11-16T14:38:13Z; 362 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `temperature_f` | Mean of the station's temperature observations in the hour | degF | 13,490 |
| `wind_speed_mph` | Mean of the station's wind speed observations in the hour | mph | 13,329 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/weather_obs_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
