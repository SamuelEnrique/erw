# `weather_forecast_hourly`

One airport's forecast temperature or wind speed for one hour, from the National Weather Service's hourly forecast.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the forecast hour's start (UTC); freq PT1H; about 7 days ahead. |
| Span | 2026-09-28T09:00:00Z to 2026-12-18T01:00:00Z (PT1H) |
| Rows | 26,938 in the staged file; 26,938 in coverage.csv; 26,938 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-28T10:03:28Z to 2026-12-11T14:51:51Z (each row's retrieved_at); header: Retrieved: 20261211T145132Z (UTC) by warehouse/connectors/weather_nws.py |
| Revisions | Merged by (entity, variable, ts_utc): a newer run replaces the value for the same hour (the latest forecast); vintage is the forecast's updateTime. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | degF; mph |
| Publishers | NWS |
| Source | National Weather Service (NWS, NOAA), Hourly gridpoint forecast (api.weather.gov), https://www.weather.gov/documentation/services-web-api |
| License | public (US government work; attribution: "Weather data: National Weather Service"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/weather_forecast_hourly.md |

## Cite

National Weather Service (NWS, NOAA). Hourly gridpoint forecast (api.weather.gov). Via the Energy Research Warehouse (ERW), table `weather_forecast_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: nws:<station>, one airport per ISO load center. Type: text. values: nws:KBOS, nws:KDFW, nws:KIND, nws:KLAX, nws:KLGA, nws:KOKC, nws:KPHL (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-28T09:00:00Z, latest 2026-11-23T01:00:00Z; 1327 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 102.2; 69 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degF, mph (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<the airport's state>. Type: text. values: US-CA, US-IN, US-MA, US-NY, US-OK, US-PA, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The ISO whose load center the airport stands for, not a pricing node. Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nws:forecast_hourly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.weather.gov/gridpoints/BOX/73,101/forecast/hourly?units=si, https://api.weather.gov/gridpoints/FWD/81,109/forecast/hourly?units=si, https://api.weather.gov/gridpoints/IND/54,67/forecast/hourly?units=si, https://api.weather.gov/gridpoints/LOX/149,41/forecast/hourly?units=si, https://api.weather.gov/gridpoints/OKX/37,46/forecast/hourly?units=si, https://api.weather.gov/gridpoints/OUN/94,90/forecast/hourly?units=si, https://api.weather.gov/gridpoints/PHI/48,75/forecast/hourly?units=si (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-28T10:03:28Z, latest 2026-11-16T14:38:14Z; 249 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The forecast's updateTime (UTC). Type: utc time. earliest 2026-09-28T06:26:20Z, latest 2026-11-16T14:15:32Z; 249 distinct values (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `temperature_f` | Forecast temperature for the hour | degF | 13,469 |
| `wind_speed_mph` | Forecast wind speed for the hour | mph | 13,469 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/weather_forecast_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
