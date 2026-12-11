# `energy_charts_italy_power`

One interval's mean power of one of Italy's public net production types, its load or its cross-border trading, as Energy-Charts' API gives it.

| | |
|---|---|
| Shape | series (energy family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the interval, UTC; freq PT1H to the end of 2025, PT15M from 2025-12-31T23:00:00Z. |
| Span | 2019-12-31T23:00:00Z to 2026-10-22T21:45:00Z (PT15M;PT1H) |
| Rows | 1,329,375 in the staged file; 1,329,375 in coverage.csv; 1,329,375 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T04:58:12Z to 2026-10-24T05:01:39Z (each row's retrieved_at); header: Retrieved: 20261024T050358Z (UTC) by warehouse/connectors/energy_charts_italy.py; the answers retrieved 2020 2026-10-24T04:58:12Z; 2021 2026-10-24T04:58:47Z; 2022 2026-10-24T04:59:21Z; 2023 2026-10-24T04:59:55Z; 2024 2026-10-24T05:00:30Z; 2025 2026-10-24T05:01:04Z; 2026 2026-10-24T05:01:39Z |
| Revisions | Merged by (entity, variable, ts_utc), a changed value replacing the old; an interval later given as null writes no row, so the earlier value stays. vintage is blank. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Energy-Charts.info (Fraunhofer ISE) |
| Source | Energy-Charts.info (Fraunhofer ISE), Energy-Charts API, public_power, Italy, https://api.energy-charts.info/ |
| License | public, CC BY 4.0 (the API's description). Source: Energy-Charts.info. The values are reshaped from wide to long; none is changed. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/energy_charts_italy_power.md |

## Cite

Energy-Charts.info (Fraunhofer ISE). Energy-Charts API, public_power, Italy. Via the Energy Research Warehouse (ERW), table `energy_charts_italy_power`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: Always energy_charts:IT. Type: text. values: energy_charts:IT (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-12-31T23:00:00Z, latest 2026-10-22T21:45:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -4779.0, highest 52503.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT15M, PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always IT (an ISO 3166-1 country code). Type: text. values: IT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Always Italy, not a pricing node. Type: text. values: Italy (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: energy_charts:public_power_it (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.energy-charts.info/public_power?country=it&start=2020-01-01&end=2020-12-31, https://api.energy-charts.info/public_power?country=it&start=2021-01-01&end=2021-12-31, https://api.energy-charts.info/public_power?country=it&start=2022-01-01&end=2022-12-31, https://api.energy-charts.info/public_power?country=it&start=2023-01-01&end=2023-12-31, https://api.energy-charts.info/public_power?country=it&start=2024-01-01&end=2024-12-31, https://api.energy-charts.info/public_power?country=it&start=2025-01-01&end=2025-12-31, https://api.energy-charts.info/public_power?country=it&start=2026-01-01&end=2026-10-22 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T04:58:12Z, 2026-10-24T04:58:47Z, 2026-10-24T04:59:21Z, 2026-10-24T04:59:55Z, 2026-10-24T05:00:30Z, 2026-10-24T05:01:04Z, 2026-10-24T05:01:39Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the answers carry no Last-Modified. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `battery` | Public net production from batteries (discharge), MW | MW | 20,354 |
| `battery_consumption` | Power drawn by batteries to charge, MW, 0 or negative | MW | 20,353 |
| `biomass` | Public net production from biomass, MW | MW | 80,924 |
| `cross_border_electricity_trading` | Net cross-border trading, MW; positive is a net import | MW | 80,924 |
| `fossil_coal_derived_gas` | Public net production from coal-derived gas, MW | MW | 78,182 |
| `fossil_gas` | Public net production from natural gas, MW | MW | 80,924 |
| `fossil_hard_coal` | Public net production from hard coal, MW | MW | 78,575 |
| `fossil_oil` | Public net production from oil, MW | MW | 79,691 |
| `geothermal` | Public net production from geothermal plants, MW | MW | 70,185 |
| `hydro_pumped_storage` | Public net production from pumped storage hydro plants, MW | MW | 62,671 |
| `hydro_pumped_storage_consumption` | Power drawn by pumped storage plants' pumps, MW, 0 or negative | MW | 62,671 |
| `hydro_run_of_river` | Public net production from run-of-river hydro, MW | MW | 80,924 |
| `hydro_water_reservoir` | Public net production from reservoir hydro, MW | MW | 80,900 |
| `load` | Load (electricity demand), MW | MW | 80,924 |
| `other_renewables` | Public net production from other renewables, MW | MW | 4,060 |
| `others` | Public net production from other sources (Energy-Charts' Others), MW | MW | 80,924 |
| `solar` | Public net production from solar, MW | MW | 80,922 |
| `waste` | Public net production from waste, MW | MW | 64,597 |
| `wind_offshore` | Public net production from offshore wind, MW | MW | 59,757 |
| `wind_onshore` | Public net production from onshore wind, MW | MW | 80,913 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/energy_charts_italy_power.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
