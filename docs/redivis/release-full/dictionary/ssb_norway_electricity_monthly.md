# `ssb_norway_electricity_monthly`

One month's value of one line of Norway's electricity balance (generation by source, trade, consumption by industry and households, losses), from Statistics Norway's table 14091.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 1993-01. |
| Span | 1993-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 5,550 in the staged file; 5,550 in coverage.csv; 5,550 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T02:25:07Z to 2026-10-24T02:25:07Z (each row's retrieved_at); header: Retrieved: 20261024T023926Z (UTC) by warehouse/connectors/ssb_electricity.py; the query answered 2026-10-24T02:25:07Z |
| Revisions | Rewritten whole as one snapshot by each run from SSB's JSON-stat answer; vintage is SSB's updated time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Norway (SSB) |
| Source | Statistics Norway (SSB), Table 14091: Electricity balance (MWh), https://www.ssb.no/en/statbank/table/14091 |
| License | public (CC BY 4.0, as www.ssb.no/api states for SSB's APIs). Source: Statistics Norway, table 14091. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ssb_norway_electricity_monthly.md |

## Cite

Statistics Norway (SSB). Table 14091: Electricity balance (MWh). Via the Energy Research Warehouse (ERW), table `ssb_norway_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ssb:norway on every row. Type: text. values: ssb:norway (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1993-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 405 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 92.0, highest 17782573.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: NO on every row. Type: text. values: NO (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The line's name as SSB writes it, not a pricing node. Type: text. for example Consumption in cottages and holiday houses, Consumption in dwellings, Consumption in electricity supply, WSW, construction; 26 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ssb:14091 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://data.ssb.no/api/v0/en/table/14091 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T02:25:07Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: SSB's updated time of the table (UTC). Type: utc time. values: 2026-10-19T06:00:00Z (read 2026-11-20). |
| `x_code` | SSB's code for the line (1, 1.1, ..., 7.42: its place in the balance) | none | Type: number. lowest 1.0, highest 7.42; 26 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption_in_cottages_and_holiday_houses` | Consumption in cottages and holiday houses | MWh | 81 |
| `consumption_in_dwellings` | Consumption in dwellings | MWh | 81 |
| `consumption_in_electricity_supply_wsw_construction` | Consumption in electricity supply, water, sewerage and waste, and construction, as SSB names the line | MWh | 81 |
| `consumption_in_extraction_of_crude_petroleum_and_natural_gas` | Consumption in extraction of crude petroleum and natural gas | MWh | 201 |
| `consumption_in_households` | Consumption in households | MWh | 81 |
| `consumption_in_manufacturing_excluding_power_intensive_manufacturing` | Consumption in manufacturing excluding power-intensive manufacturing | MWh | 81 |
| `consumption_in_mining_industries` | Consumption in mining industries | MWh | 81 |
| `consumption_in_power_intensive_manufacturing` | Consumption in power-intensive manufacturing | MWh | 405 |
| `consumption_in_primary_industries` | Consumption in primary industries | MWh | 81 |
| `consumption_in_production_of_aluminium_and_other_metals` | Consumption in production of aluminium and other metals | MWh | 201 |
| `consumption_in_production_of_industrial_chemicals` | Consumption in production of industrial chemicals | MWh | 201 |
| `consumption_in_production_of_iron_steel_and_ferro_alloys` | Consumption in production of iron, steel and ferro-alloys | MWh | 201 |
| `consumption_in_production_of_pulp_paper_and_cardboard` | Consumption in production of pulp, paper and cardboard | MWh | 201 |
| `consumption_in_secondary_industries` | Consumption in secondary industries | MWh | 81 |
| `consumption_in_tertiary_industries` | Consumption in tertiary industries | MWh | 81 |
| `export` | Exports | MWh | 405 |
| `grid_loss_and_statistical_difference` | Grid loss and statistical difference | MWh | 81 |
| `gross_electricity_consumption` | Gross electricity consumption | MWh | 405 |
| `hydro_power_generation` | Hydro power generation | MWh | 405 |
| `import` | Imports | MWh | 405 |
| `net_electricity_consumption` | Net electricity consumption | MWh | 81 |
| `pump_storage_consumption` | Pump storage consumption | MWh | 405 |
| `solar_power_generation` | Solar power generation | MWh | 81 |
| `thermal_power_generation` | Thermal power generation | MWh | 405 |
| `total_electricity_generation` | Total electricity generation | MWh | 405 |
| `wind_power_generation` | Wind power generation | MWh | 333 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ssb_norway_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
