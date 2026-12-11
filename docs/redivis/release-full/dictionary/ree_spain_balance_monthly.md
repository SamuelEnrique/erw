# `ree_spain_balance_monthly`

One month's value of one series of Spain's electrical energy balance (generation by technology, storage, exchanges, demand at busbars), from Red Electrica's REData.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2020-01. |
| Span | 2020-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 1,890 in the staged file; 1,890 in coverage.csv; 1,890 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T03:18:21Z to 2026-10-24T03:21:03Z (each row's retrieved_at); header: Retrieved: 20261024T040931Z (UTC) by warehouse/connectors/ree_balance.py; the answers retrieved 2020 2026-10-24T03:18:54Z; 2021 2026-10-24T03:19:23Z; 2022 2026-10-24T03:19:46Z; 2023 2026-10-24T03:20:09Z; 2024 2026-10-24T03:20:34Z; 2025 2026-10-24T03:18:21Z; 2026 2026-10-24T03:21:03Z; REE's latest update in the answers 2026-10-23T07:50:22.000+02:00 |
| Revisions | Merged by (entity, variable, ts_utc): each run's months replace the same months and older ones are kept; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Red Electrica (REE) |
| Source | Red Electrica (REE), REData API, electrical energy balance (balance-electrico), a month, https://www.ree.es/en/datos/balance |
| License | public. REE's legal notice: users may publish the content on their website or in company or academic work, for information only and not for commercial purposes, naming REE as the source, not altering the meaning of the data, and giving the date of their latest update. Cite: Red Electrica, REData. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ree_spain_balance_monthly.md |

## Cite

Red Electrica (REE). REData API, electrical energy balance (balance-electrico), a month. Via the Energy Research Warehouse (ERW), table `ree_spain_balance_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ree:ES on every row. Type: text. values: ree:ES (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 81 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2876662.709, highest 25259616.550000016; 1873 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ES on every row. Type: text. values: ES (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Spain on every row, not a pricing node. Type: text. values: Spain (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ree:redata_balance_electrico (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://apidatos.ree.es/en/datos/balance/balance-electrico?start_date=2020-01-01T00:00&end_date=2020-12-31T23:59&time_trunc=month, https://apidatos.ree.es/en/datos/balance/balance-electrico?start_date=2021-01-01T00:00&end_date=2021-12-31T23:59&time_trunc=month, https://apidatos.ree.es/en/datos/balance/balance-electrico?start_date=2022-01-01T00:00&end_date=2022-12-31T23:59&time_trunc=month, https://apidatos.ree.es/en/datos/balance/balance-electrico?start_date=2023-01-01T00:00&end_date=2023-12-31T23:59&time_trunc=month, https://apidatos.ree.es/en/datos/balance/balance-electrico?start_date=2024-01-01T00:00&end_date=2024-12-31T23:59&time_trunc=month, https://apidatos.ree.es/en/datos/balance/balance-electrico?start_date=2025-01-01T00:00&end_date=2025-12-31T23:59&time_trunc=month, https://apidatos.ree.es/en/datos/balance/balance-electrico?start_date=2026-01-01T00:00&end_date=2026-12-31T23:59&time_trunc=month (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T03:18:21Z, 2026-10-24T03:18:54Z, 2026-10-24T03:19:23Z, 2026-10-24T03:19:46Z, 2026-10-24T03:20:09Z, 2026-10-24T03:20:34Z, 2026-10-24T03:21:03Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_group` | REE's group of the series: Renewable, Non-renewable, Almacenamiento (storage) or Demand | none | Type: text. values: Almacenamiento, Demand, Non-renewable, Renewable (read 2026-11-20). An empty cell: never empty. The source's name: type. |
| `x_series_id` | REE's id of the series | none | Type: integer. values: 10288, 10289, 10290, 10291, 10292, 10293, 10294, 10295, 10297, 10298, 10299, 10344, 10483, 1445, 1446, 1450, 1451, 1454, 1455, 1458, 1459, 1472, 1474, 2180, 2181 (read 2026-11-20). An empty cell: never empty. The source's name: id. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `battery_charging` | Battery charging (negative, as REE gives it) | MWh | 45 |
| `battery_delivery` | Battery delivery | MWh | 45 |
| `coal` | Coal generation | MWh | 81 |
| `cogeneration` | Cogeneration | MWh | 81 |
| `combined_cycle` | Combined cycle generation | MWh | 81 |
| `cross_border_exchange_balance` | Cross-border exchange balance (a net export negative) | MWh | 81 |
| `demand_at_busbars` | Demand at busbars | MWh | 81 |
| `diesel_engines` | Diesel engine generation | MWh | 81 |
| `fuel_gas` | Fuel and gas generation | MWh | 18 |
| `gas_turbine` | Gas turbine generation | MWh | 81 |
| `hydro` | Hydro generation | MWh | 81 |
| `hydroeolian` | Hydro-wind generation | MWh | 81 |
| `non_renewable_generation` | Non-renewable generation, REE's subtotal | MWh | 81 |
| `non_renewable_waste` | Non-renewable waste generation | MWh | 81 |
| `nuclear` | Nuclear generation | MWh | 81 |
| `other_renewables` | Other renewable generation | MWh | 81 |
| `pumping_consumption` | Pumping consumption (negative, as REE gives it) | MWh | 81 |
| `pumping_turbine` | Pumped storage turbine generation | MWh | 81 |
| `renewable_generation` | Renewable generation, REE's subtotal | MWh | 81 |
| `renewable_waste` | Renewable waste generation | MWh | 81 |
| `solar_photovoltaic` | Solar photovoltaic generation | MWh | 81 |
| `steam_turbine` | Steam turbine generation | MWh | 81 |
| `storage_balance` | Storage balance, REE's subtotal | MWh | 81 |
| `thermal_solar` | Solar thermal generation | MWh | 81 |
| `wind` | Wind generation | MWh | 81 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ree_spain_balance_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
