# `energy_charts_belgium_hourly`

One hour's mean power of one of Belgium's public net production types, its load, residual load or cross-border trading, as Energy-Charts (Fraunhofer ISE) gives it.

| | |
|---|---|
| Shape | series (energy family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour, UTC; freq PT1H. The first hour is 23:00 UTC on 31 December 2019 (Belgian 1 January 2020). |
| Span | 2019-12-31T23:00:00Z to 2026-10-23T21:00:00Z (PT1H) |
| Rows | 908,600 in the staged file; 908,600 in coverage.csv; 908,600 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T03:46:02Z to 2026-10-24T03:49:24Z (each row's retrieved_at); header: Retrieved: 20261024T041237Z (UTC) by warehouse/connectors/energy_charts_belgium.py; the years retrieved 2020 2026-10-24T03:46:18Z, 2021 2026-10-24T03:46:55Z, 2022 2026-10-24T03:47:33Z, 2023 2026-10-24T03:48:10Z, 2024 2026-10-24T03:48:47Z, 2025 2026-10-24T03:46:02Z, 2026 2026-10-24T03:49:24Z |
| Revisions | Rewritten whole by each run, every year asked again; vintage is empty (the API sends no Last-Modified). |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Energy-Charts.info (Fraunhofer ISE) |
| Source | Energy-Charts.info (Fraunhofer ISE), Public net electricity production, Belgium (API public_power), https://energy-charts.info/charts/power/chart.htm?l=en&c=BE |
| License | public (CC BY 4.0, attribution to Energy-Charts.info, the API's description; see license_verdicts.csv). Source: Energy-Charts.info. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/energy_charts_belgium_hourly.md |

## Cite

Energy-Charts.info (Fraunhofer ISE). Public net electricity production, Belgium (API public_power). Via the Energy Research Warehouse (ERW), table `energy_charts_belgium_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: energy_charts:be:<type>, Energy-Charts' name as a slug. Type: text. values: energy_charts:be:battery, energy_charts:be:biomass, energy_charts:be:cross_border_electricity_trading, energy_charts:be:fossil_gas, energy_charts:be:fossil_oil, energy_charts:be:hydro_pumped_storage, energy_charts:be:hydro_pumped_storage_consumption, energy_charts:be:hydro_run_of_river, energy_charts:be:load, energy_charts:be:nuclear, energy_charts:be:others, energy_charts:be:residual_load, energy_charts:be:solar, energy_charts:be:waste, energy_charts:be:wind_offshore, energy_charts:be:wind_onshore (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-12-31T23:00:00Z, latest 2026-10-23T21:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -5343.2, highest 13515.7; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always BE (an ISO 3166-1 country code). Type: text. values: BE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: 'Belgium: <Energy-Charts' name>', not a pricing node. Type: text. values: Belgium: Battery, Belgium: Biomass, Belgium: Cross border electricity trading, Belgium: Fossil gas, Belgium: Fossil oil, Belgium: Hydro Run-of-River, Belgium: Hydro pumped storage, Belgium: Hydro pumped storage consumption, Belgium: Load, Belgium: Nuclear, Belgium: Others, Belgium: Residual load, Belgium: Solar, Belgium: Waste, Belgium: Wind offshore, Belgium: Wind onshore (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: energy_charts:public_power_be (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.energy-charts.info/public_power?country=be&start=2020-01-01&end=2020-12-31, https://api.energy-charts.info/public_power?country=be&start=2021-01-01&end=2021-12-31, https://api.energy-charts.info/public_power?country=be&start=2022-01-01&end=2022-12-31, https://api.energy-charts.info/public_power?country=be&start=2023-01-01&end=2023-12-31, https://api.energy-charts.info/public_power?country=be&start=2024-01-01&end=2024-12-31, https://api.energy-charts.info/public_power?country=be&start=2025-01-01&end=2025-12-31, https://api.energy-charts.info/public_power?country=be&start=2026-01-01&end=2026-10-23 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T03:46:02Z, 2026-10-24T03:46:18Z, 2026-10-24T03:46:55Z, 2026-10-24T03:47:33Z, 2026-10-24T03:48:10Z, 2026-10-24T03:48:47Z, 2026-10-24T03:49:24Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the API sends no Last-Modified. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_type` | Energy-Charts' name of the production type or measure (Biomass, Fossil gas, Nuclear, Load, Residual load, Cross border electricity trading and the others) | none | Type: text. values: Battery, Biomass, Cross border electricity trading, Fossil gas, Fossil oil, Hydro Run-of-River, Hydro pumped storage, Hydro pumped storage consumption, Load, Nuclear, Others, Residual load, Solar, Waste, Wind offshore, Wind onshore (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cross_border_trading` | The hour's mean net cross-border trading, MW; positive is a net import | MW | 59,711 |
| `load` | The hour's mean load (electricity demand), MW | MW | 59,711 |
| `public_net_power` | The hour's mean public net production of the entity's production type, MW (pumped storage consumption negative, as given) | MW | 729,467 |
| `residual_load` | The hour's mean residual load: load less solar, offshore and onshore wind, MW | MW | 59,711 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/energy_charts_belgium_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
