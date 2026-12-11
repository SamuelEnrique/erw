# `weather_forecast_issued_hourly`

One NWS hourly forecast value (temperature or wind) for one airport and one forecast hour, as one issue gave it; the variable names the lead in days (the hour's UTC date less the issue's).

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the forecast hour's start (UTC, freq PT1H); vintage is the issue's updateTime. |
| Span | 2026-11-26T12:00:00Z to 2026-12-18T01:00:00Z (PT1H) |
| Rows | 34,092 in the staged file; 34,092 in coverage.csv; 34,092 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-26T12:04:36Z to 2026-12-11T14:51:51Z (each row's retrieved_at); header: Retrieved: 20261211T145132Z (UTC) by warehouse/connectors/weather_nws.py |
| Revisions | Appended run to run and never replaced across leads: a later issue writes another variable (another lead); of two issues read on one UTC day for the same lead, the later is kept. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | degF; mph |
| Publishers | NWS |
| Source | National Weather Service (NWS, NOAA), Hourly gridpoint forecast (api.weather.gov), https://www.weather.gov/documentation/services-web-api |
| License | public (US government work; attribution: "Weather data: National Weather Service"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | n/a |

## Cite

National Weather Service (NWS, NOAA). Hourly gridpoint forecast (api.weather.gov). Via the Energy Research Warehouse (ERW), table `weather_forecast_issued_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. values: nws:KBOS, nws:KDFW, nws:KIND, nws:KLAX, nws:KLGA, nws:KOKC, nws:KPHL (read 2026-11-26). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-26). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-11-26T12:00:00Z, latest 2026-12-02T23:00:00Z; 156 distinct values (read 2026-11-26). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 82.4; 72 distinct values (read 2026-11-26). |
| `unit` | The unit of the row's value | none | Type: text. values: degF, mph (read 2026-11-26). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-26). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA, US-IN, US-MA, US-NY, US-OK, US-PA, US-TX (read 2026-11-26). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-26). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP (read 2026-11-26). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nws:forecast_hourly (read 2026-11-26). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.weather.gov/gridpoints/BOX/73,101/forecast/hourly?units=si, https://api.weather.gov/gridpoints/FWD/81,109/forecast/hourly?units=si, https://api.weather.gov/gridpoints/IND/54,67/forecast/hourly?units=si, https://api.weather.gov/gridpoints/LOX/149,41/forecast/hourly?units=si, https://api.weather.gov/gridpoints/OKX/37,46/forecast/hourly?units=si, https://api.weather.gov/gridpoints/OUN/94,90/forecast/hourly?units=si, https://api.weather.gov/gridpoints/PHI/48,75/forecast/hourly?units=si (read 2026-11-26). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-26T12:04:36Z, 2026-11-26T12:04:37Z, 2026-11-26T12:04:39Z, 2026-11-26T12:04:41Z, 2026-11-26T12:04:43Z, 2026-11-26T12:04:45Z, 2026-11-26T12:04:47Z (read 2026-11-26). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2026-11-26T06:26:58Z, 2026-11-26T09:07:45Z, 2026-11-26T09:14:54Z, 2026-11-26T09:37:47Z, 2026-11-26T11:11:43Z, 2026-11-26T11:21:09Z, 2026-11-26T11:45:22Z (read 2026-11-26). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `temperature_f_lead0d` | not labelled in the codebook yet | degF | 1,115 |
| `temperature_f_lead1d` | not labelled in the codebook yet | degF | 2,616 |
| `temperature_f_lead2d` | not labelled in the codebook yet | degF | 2,616 |
| `temperature_f_lead3d` | not labelled in the codebook yet | degF | 2,616 |
| `temperature_f_lead4d` | not labelled in the codebook yet | degF | 2,616 |
| `temperature_f_lead5d` | not labelled in the codebook yet | degF | 2,616 |
| `temperature_f_lead6d` | not labelled in the codebook yet | degF | 2,588 |
| `temperature_f_lead7d` | not labelled in the codebook yet | degF | 263 |
| `wind_speed_mph_lead0d` | not labelled in the codebook yet | mph | 1,115 |
| `wind_speed_mph_lead1d` | not labelled in the codebook yet | mph | 2,616 |
| `wind_speed_mph_lead2d` | not labelled in the codebook yet | mph | 2,616 |
| `wind_speed_mph_lead3d` | not labelled in the codebook yet | mph | 2,616 |
| `wind_speed_mph_lead4d` | not labelled in the codebook yet | mph | 2,616 |
| `wind_speed_mph_lead5d` | not labelled in the codebook yet | mph | 2,616 |
| `wind_speed_mph_lead6d` | not labelled in the codebook yet | mph | 2,588 |
| `wind_speed_mph_lead7d` | not labelled in the codebook yet | mph | 263 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/weather_forecast_issued_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
