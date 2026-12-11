# `energy_charts_central_europe`

One hour's mean power of one of Austria's, Switzerland's or Czechia's public net production types, its load, residual load or cross-border trading, as Energy-Charts (Fraunhofer ISE) gives it.

| | |
|---|---|
| Shape | series (energy family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour, UTC; freq PT1H. A quarter-hour answer's four values are averaged, the hour kept only when all four are given. From 23:00 UTC on 31 December 2022. |
| Span | 2022-12-31T23:00:00Z to 2026-10-23T21:00:00Z (PT1H) |
| Rows | 1,419,805 in the staged file; 1,419,805 in coverage.csv; 1,419,805 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T04:07:03Z to 2026-10-24T04:14:11Z (each row's retrieved_at); header: Retrieved: 20261024T052929Z (UTC) by warehouse/connectors/energy_charts_central.py; the requests retrieved at 2023 2026-10-24T04:07:03Z; at 2024 2026-10-24T04:07:43Z; at 2025 2026-10-24T04:08:23Z; at 2026 2026-10-24T04:09:04Z; ch 2023 2026-10-24T04:09:42Z; ch 2024 2026-10-24T04:10:20Z; ch 2025 2026-10-24T04:10:57Z; ch 2026 2026-10-24T04:11:34Z; cz 2023 2026-10-24T04:12:12Z; cz 2024 2026-10-24T04:12:50Z; cz 2025 2026-10-24T04:13:30Z; cz 2026 2026-10-24T04:14:11Z |
| Revisions | Rewritten whole by each run from the yearly answers; vintage is blank (the answers carry no date of their own). |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Energy-Charts.info (Fraunhofer ISE) |
| Source | Energy-Charts.info (Fraunhofer ISE), Public net electricity production, Austria, Switzerland and Czechia (API public_power), https://energy-charts.info/charts/power/chart.htm?l=en |
| License | public (CC BY 4.0, attribution to Energy-Charts.info, the API's description; the verdict recorded by chain 102). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/energy_charts_central_europe.md |

## Cite

Energy-Charts.info (Fraunhofer ISE). Public net electricity production, Austria, Switzerland and Czechia (API public_power). Via the Energy Research Warehouse (ERW), table `energy_charts_central_europe`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: energy_charts:<at/ch/cz>:<type>, Energy-Charts' name as a slug. Type: text. for example energy_charts:at:biomass, energy_charts:at:cross_border_electricity_trading, energy_charts:at:fossil_gas; 43 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2022-12-31T23:00:00Z, latest 2026-10-23T21:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -8812.9, highest 12234.1; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: AT, CH or CZ (ISO 3166-1 country codes). Type: text. values: AT, CH, CZ (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: '<Country>: <Energy-Charts' name>', not a pricing node. Type: text. for example Austria: Biomass, Austria: Cross border electricity trading, Austria: Fossil gas; 43 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: energy_charts:public_power_at_ch_cz (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.energy-charts.info/public_power?country=at&start=2023-01-01&end=2023-12-31, https://api.energy-charts.info/public_power?country=at&start=2024-01-01&end=2024-12-31, https://api.energy-charts.info/public_power?country=at&start=2025-01-01&end=2025-12-31, https://api.energy-charts.info/public_power?country=at&start=2026-01-01&end=2026-10-23, https://api.energy-charts.info/public_power?country=ch&start=2023-01-01&end=2023-12-31, https://api.energy-charts.info/public_power?country=ch&start=2024-01-01&end=2024-12-31, https://api.energy-charts.info/public_power?country=ch&start=2025-01-01&end=2025-12-31, https://api.energy-charts.info/public_power?country=ch&start=2026-01-01&end=2026-10-23, https://api.energy-charts.info/public_power?country=cz&start=2023-01-01&end=2023-12-31, https://api.energy-charts.info/public_power?country=cz&start=2024-01-01&end=2024-12-31, https://api.energy-charts.info/public_power?country=cz&start=2025-01-01&end=2025-12-31, https://api.energy-charts.info/public_power?country=cz&start=2026-01-01&end=2026-10-23 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T04:07:03Z, 2026-10-24T04:07:43Z, 2026-10-24T04:08:23Z, 2026-10-24T04:09:04Z, 2026-10-24T04:09:42Z, 2026-10-24T04:10:20Z, 2026-10-24T04:10:57Z, 2026-10-24T04:11:34Z, 2026-10-24T04:12:12Z, 2026-10-24T04:12:50Z, 2026-10-24T04:13:30Z, 2026-10-24T04:14:11Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the answers carry no date of their own. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_type` | Energy-Charts' name of the production type or measure (Biomass, Fossil gas, Nuclear, Load, Residual load, Cross border electricity trading and the others) | none | Type: text. values: Biomass, Cross border electricity trading, Fossil brown coal / lignite, Fossil coal-derived gas, Fossil gas, Fossil hard coal, Fossil oil, Geothermal, Hydro Run-of-River, Hydro pumped storage, Hydro pumped storage consumption, Hydro water reservoir, Load, Nuclear, Other renewables, Others, Residual load, Solar, Waste, Wind onshore (read 2026-11-20). An empty cell: never empty. |
| `x_resolution` | The spacing of the API answer the hour came from: PT15M (a quarter hour, averaged to the hour) or PT1H | none | Type: text. values: PT15M, PT1H (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cross_border_trading` | The hour's mean net cross-border trading, MW; negative in hours of net export | MW | 100,221 |
| `load` | The hour's mean load (electricity demand) as Energy-Charts gives it, MW | MW | 100,220 |
| `public_net_power` | The hour's mean public net production of the entity's production type, MW (pumped storage consumption negative: the power the pumps draw) | MW | 1,119,144 |
| `residual_load` | The hour's mean residual load as Energy-Charts gives it, MW | MW | 100,220 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/energy_charts_central_europe.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
