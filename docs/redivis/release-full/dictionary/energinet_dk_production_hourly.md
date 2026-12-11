# `energinet_dk_production_hourly`

One Danish price area's (DK1 or DK2) value of one production, consumption or exchange measure in one hour, from Energinet's settlement data.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC (Energinet's HourUTC); freq PT1H; x_hour_dk is the same hour in Danish time. |
| Span | 2024-12-31T23:00:00Z to 2026-10-13T23:00:00Z (PT1H) |
| Rows | 607,311 in the staged file; 607,311 in coverage.csv; 607,311 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:51:11Z to 2026-10-24T01:51:11Z (each row's retrieved_at); header: Retrieved: 20261024T021832Z (UTC) by warehouse/connectors/energinet_production.py; the answer retrieved 2026-10-24T01:51:11Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's hours replace the same hours (settlement data revised for up to two years) and older ones are kept; vintage is the answer's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Energinet (Energi Data Service) |
| Source | Energinet (Energi Data Service), Energi Data Service, Production and Consumption - Settlement (ProductionConsumptionSettlement), https://www.energidataservice.dk/tso-electricity/ProductionConsumptionSettlement |
| License | public, CC BY 4.0. Source: Energinet (www.energidataservice.dk). The records are reshaped from wide to long; no value is changed. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/energinet_dk_production_hourly.md |

## Cite

Energinet (Energi Data Service). Energi Data Service, Production and Consumption - Settlement (ProductionConsumptionSettlement). Via the Energy Research Warehouse (ERW), table `energinet_dk_production_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: energinet:DK1 or energinet:DK2, the price area. Type: text. values: energinet:DK1, energinet:DK2 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2024-12-31T23:00:00Z, latest 2026-10-13T23:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -3472.49, highest 4870.058475; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: DK on every row. Type: text. values: DK (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The price area (DK1 or DK2), not a pricing node. Type: text. values: DK1, DK2 (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: energinet:production_consumption_settlement (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.energidataservice.dk/dataset/ProductionConsumptionSettlement?start=2025-01-01T00:00&end=2026-10-15T00:00&limit=0&sort=HourUTC%20ASC (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:51:11Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The API answer's Last-Modified (UTC). Type: utc time. values: 2026-10-24T01:51:12Z (read 2026-11-20). |
| `x_hour_dk` | The hour in Danish local time (Energinet's HourDK) | none | Type: text. for example 2025-01-01T00:00:00, 2025-01-01T01:00:00, 2025-01-01T02:00:00; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: HourDK. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `central_power` | Energinet's CentralPowerMWh: production by central power plants | MWh | 31,250 |
| `commercial_power` | Energinet's CommercialPowerMWh: commercial power production | MWh | 31,250 |
| `commercial_power_self_con` | Energinet's LocalPowerSelfConMWh: self-consumption of local power, very uncertain by Energinet's word; ends 1 September 2026 | MWh | 29,186 |
| `exchange_gb` | Exchange with Great Britain (negative an export) | MWh | 15,625 |
| `exchange_ge` | Exchange with Germany (negative an export) | MWh | 31,250 |
| `exchange_great_belt` | Exchange over the Great Belt link between DK1 and DK2 (negative an export) | MWh | 31,250 |
| `exchange_nl` | Exchange with the Netherlands (negative an export) | MWh | 15,625 |
| `exchange_no` | Exchange with Norway (negative an export) | MWh | 15,625 |
| `exchange_se` | Exchange with Sweden (negative an export) | MWh | 31,250 |
| `gross_consumption` | Gross consumption: Energinet's sum of production and exchange | MWh | 31,250 |
| `hydro_power` | Hydro power production | MWh | 31,250 |
| `local_power` | Energinet's LocalPowerMWh: production by local power plants | MWh | 31,250 |
| `offshore_wind_ge100mw` | Offshore wind production, turbines of 100 MW or more | MWh | 31,250 |
| `offshore_wind_lt100mw` | Offshore wind production, turbines under 100 MW | MWh | 31,250 |
| `onshore_wind_ge50kw` | Onshore wind production, turbines of 50 kW or more | MWh | 31,250 |
| `onshore_wind_lt50kw` | Onshore wind production, turbines under 50 kW | MWh | 31,250 |
| `solar_power_ge10lt40kw` | Solar power production, installations of 10 to 40 kW | MWh | 31,250 |
| `solar_power_ge40kw` | Solar power production, installations of 40 kW or more | MWh | 31,250 |
| `solar_power_lt10kw` | Solar power production, installations under 10 kW | MWh | 31,250 |
| `solar_power_self_con` | Self-consumption of solar power | MWh | 31,250 |
| `unknown_prod` | Production of unknown type | MWh | 31,250 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/energinet_dk_production_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
