# `energy_charts_southeast_europe_daily`

One UTC day's energy of one of Hungary's, Romania's, Greece's or Bulgaria's public net production types, its load, residual load or cross-border trading, summed from Energy-Charts' (Fraunhofer ISE) mean power.

| | |
|---|---|
| Shape | series (energy family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the UTC day at 00:00:00Z; freq P1D. A day is summed only when its periods cover the whole day with none blank. |
| Span | 2020-01-01T00:00:00Z to 2026-10-22T00:00:00Z (P1D) |
| Rows | 128,530 in the staged file; 128,530 in coverage.csv; 128,530 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T04:22:15Z to 2026-10-24T04:26:54Z (each row's retrieved_at); header: Retrieved: 20261024T043206Z (UTC) by warehouse/connectors/energy_charts_southeast.py; the countries retrieved hu 2026-10-24T04:22:15Z, ro 2026-10-24T04:25:34Z, gr 2026-10-24T04:26:16Z, bg 2026-10-24T04:26:54Z |
| Revisions | Rewritten whole by each run, every country asked again; vintage is empty (the API sends no Last-Modified). |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Energy-Charts.info (Fraunhofer ISE) |
| Source | Energy-Charts.info (Fraunhofer ISE), Public net electricity production, Hungary, Romania, Greece and Bulgaria (API public_power), https://energy-charts.info/charts/power/chart.htm?l=en |
| License | public (CC BY 4.0, attribution to Energy-Charts.info, the API's description; see license_verdicts.csv). Source: Energy-Charts.info. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/energy_charts_southeast_europe_daily.md |

## Cite

Energy-Charts.info (Fraunhofer ISE). Public net electricity production, Hungary, Romania, Greece and Bulgaria (API public_power). Via the Energy Research Warehouse (ERW), table `energy_charts_southeast_europe_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: energy_charts:<country>:<type>, Energy-Charts' name as a slug. Type: text. for example energy_charts:bg:battery, energy_charts:bg:battery_consumption, energy_charts:bg:biomass; 58 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T00:00:00Z, latest 2026-10-22T00:00:00Z; 2487 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -68958.6, highest 215445.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: HU, RO, GR or BG (ISO 3166-1 country codes). Type: text. values: BG, GR, HU, RO (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: '<geo>: <Energy-Charts' name>', not a pricing node. Type: text. for example BG: Battery, BG: Battery Consumption, BG: Biomass; 58 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: energy_charts:public_power_southeast (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.energy-charts.info/public_power?country=bg&start=2020-01-01&end=2026-10-23, https://api.energy-charts.info/public_power?country=gr&start=2020-01-01&end=2026-10-23, https://api.energy-charts.info/public_power?country=hu&start=2020-01-01&end=2026-10-23, https://api.energy-charts.info/public_power?country=ro&start=2020-01-01&end=2026-10-23 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T04:22:15Z, 2026-10-24T04:25:34Z, 2026-10-24T04:26:16Z, 2026-10-24T04:26:54Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the API sends no Last-Modified. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_type` | Energy-Charts' name of the production type or measure (Nuclear, Fossil gas, Solar, Load, Residual load, Cross border electricity trading and the others) | none | Type: text. values: Battery, Battery Consumption, Biomass, Cross border electricity trading, Fossil brown coal / lignite, Fossil gas, Fossil hard coal, Fossil oil, Geothermal, Hydro Run-of-River, Hydro pumped storage, Hydro pumped storage consumption, Hydro water reservoir, Load, Nuclear, Other renewables, Others, Residual load, Solar, Waste, Wind onshore (read 2026-11-20). An empty cell: never empty. |
| `x_periods` | The number of periods summed into the day: 96 quarter hours, 24 hours, or 30 (Romania's 31 December 2021, 22 hours and 8 quarter hours) | count | Unit: count. Type: integer. values: 24, 30, 96 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cross_border_trading` | The day's net cross-border trading, MWh; positive is a net import | MWh | 9,948 |
| `load` | The day's load (electricity demand), MWh | MWh | 9,897 |
| `public_net_energy` | The day's public net production of the entity's production type, MWh (consumption series negative, as given) | MWh | 98,788 |
| `residual_load` | The day's residual load: load less solar and onshore wind, MWh | MWh | 9,897 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/energy_charts_southeast_europe_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
