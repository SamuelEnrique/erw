# `energy_charts_portugal_power`

One hour's mean power of one of Portugal's public net production types, its load or its cross-border trading, as Energy-Charts' API gives it.

| | |
|---|---|
| Shape | series (energy family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour, UTC; freq PT1H (every answer is hourly). |
| Span | 2020-01-01T00:00:00Z to 2026-10-22T22:00:00Z (PT1H) |
| Rows | 725,799 in the staged file; 725,799 in coverage.csv; 725,799 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T05:08:12Z to 2026-10-24T05:11:38Z (each row's retrieved_at); header: Retrieved: 20261024T051350Z (UTC) by warehouse/connectors/energy_charts_portugal.py; the answers retrieved 2020 2026-10-24T05:08:12Z; 2021 2026-10-24T05:08:46Z; 2022 2026-10-24T05:09:20Z; 2023 2026-10-24T05:09:55Z; 2024 2026-10-24T05:10:29Z; 2025 2026-10-24T05:11:03Z; 2026 2026-10-24T05:11:38Z |
| Revisions | Merged by (entity, variable, ts_utc), a changed value replacing the old; an interval later given as null writes no row, so the earlier value stays. vintage is blank. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Energy-Charts.info (Fraunhofer ISE) |
| Source | Energy-Charts.info (Fraunhofer ISE), Energy-Charts API, public_power, Portugal, https://api.energy-charts.info/ |
| License | public, CC BY 4.0 (the API's description). Source: Energy-Charts.info. The values are reshaped from wide to long; none is changed. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/energy_charts_portugal_power.md |

## Cite

Energy-Charts.info (Fraunhofer ISE). Energy-Charts API, public_power, Portugal. Via the Energy Research Warehouse (ERW), table `energy_charts_portugal_power`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: Always energy_charts:PT. Type: text. values: energy_charts:PT (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T00:00:00Z, latest 2026-10-22T22:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -4410.0, highest 10176.6; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always PT (an ISO 3166-1 country code). Type: text. values: PT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Always Portugal, not a pricing node. Type: text. values: Portugal (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: energy_charts:public_power_pt (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.energy-charts.info/public_power?country=pt&start=2020-01-01&end=2020-12-31, https://api.energy-charts.info/public_power?country=pt&start=2021-01-01&end=2021-12-31, https://api.energy-charts.info/public_power?country=pt&start=2022-01-01&end=2022-12-31, https://api.energy-charts.info/public_power?country=pt&start=2023-01-01&end=2023-12-31, https://api.energy-charts.info/public_power?country=pt&start=2024-01-01&end=2024-12-31, https://api.energy-charts.info/public_power?country=pt&start=2025-01-01&end=2025-12-31, https://api.energy-charts.info/public_power?country=pt&start=2026-01-01&end=2026-10-22 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T05:08:12Z, 2026-10-24T05:08:46Z, 2026-10-24T05:09:20Z, 2026-10-24T05:09:55Z, 2026-10-24T05:10:29Z, 2026-10-24T05:11:03Z, 2026-10-24T05:11:38Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the answers carry no Last-Modified. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `biomass` | Public net production from biomass, MW | MW | 59,687 |
| `cross_border_electricity_trading` | Net cross-border trading, MW; positive is a net import | MW | 59,687 |
| `fossil_gas` | Public net production from natural gas, MW | MW | 59,687 |
| `fossil_hard_coal` | Public net production from hard coal, MW (to November 2021) | MW | 16,080 |
| `hydro_pumped_storage` | Public net production from pumped storage hydro plants, MW (not REN's pumped-storage production) | MW | 59,687 |
| `hydro_pumped_storage_consumption` | Power drawn by pumped storage plants' pumps, MW, 0 or negative | MW | 59,687 |
| `hydro_run_of_river` | Public net production from run-of-river hydro, MW | MW | 59,687 |
| `hydro_water_reservoir` | Public net production from reservoir hydro, MW | MW | 59,687 |
| `load` | Load (electricity demand), MW | MW | 59,687 |
| `others` | Public net production from other sources (Energy-Charts' Others), MW | MW | 59,687 |
| `solar` | Public net production from solar, MW | MW | 59,687 |
| `wind_offshore` | Public net production from offshore wind, MW | MW | 53,162 |
| `wind_onshore` | Public net production from onshore wind, MW | MW | 59,687 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/energy_charts_portugal_power.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
