# `eia_mecs_manufacturing`

One industry's (by NAICS code, or all manufacturing) figure in the nation or one census region, from EIA's 2022 Manufacturing Energy Consumption Survey (fuel consumption by source, or an electricity component).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the survey year (2022) at 00:00:00Z (freq P1Y). |
| Span | 2022-01-01T00:00:00Z to 2022-01-01T00:00:00Z (P1Y) |
| Rows | 5,363 in the staged file; 5,363 in coverage.csv; 5,363 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:28:00Z to 2026-10-23T18:28:03Z (each row's retrieved_at); header: Retrieved: 20261023T183331Z (UTC) by warehouse/connectors/eia_mecs.py; the latest file retrieved 2026-10-23T18:28:03Z |
| Revisions | Written whole each run (write_snapshot) from the saved workbooks; EIA's revision is taken only when the saved copy is gone. vintage is each workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh; TBtu |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), 2022 Manufacturing Energy Consumption Survey (MECS), Tables 3.2, 11.1 and 11.3, https://www.eia.gov/consumption/manufacturing/data/2022/ |
| License | public (EIA: U.S. government publications are in the public domain). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_mecs_manufacturing.md |

## Cite

U.S. Energy Information Administration (EIA). 2022 Manufacturing Energy Consumption Survey (MECS), Tables 3.2, 11.1 and 11.3. Via the Energy Research Warehouse (ERW), table `eia_mecs_manufacturing`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: mecs:<region>_<naics>, region us, northeast, midwest, south or west; naics the code or total. Type: text. for example mecs:midwest_311, mecs:midwest_3112, mecs:midwest_311221; 405 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2022-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1.0, highest 932709000.0; 1251 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, TBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US for the nation; empty for a census region (no single ISO code). Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The industry as the table names it. Type: text. for example Aerospace Product and Parts, Aircraft, All Other Basic Organic Chemical Manufacturing; 82 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:mecs (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/consumption/manufacturing/data/2022/xls/Table11_1.xlsx, https://www.eia.gov/consumption/manufacturing/data/2022/xls/Table11_3.xlsx, https://www.eia.gov/consumption/manufacturing/data/2022/xls/Table3_2.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:28:00Z, 2026-10-23T18:28:02Z, 2026-10-23T18:28:03Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2025-07-28T15:37:19Z, 2025-07-28T15:43:31Z, 2026-02-27T15:15:37Z (read 2026-11-20). |
| `x_naics` | The industry's NAICS code (North American Industry Classification System), or total for all manufacturing | none | Type: text. for example 311, 3112, 311221; 81 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_region` | The region as the table names it (Total United States or a census region) | none | Type: text. values: Midwest Census Region, Northeast Census Region, South Census Region, Total United States, West Census Region (read 2026-11-20). An empty cell: never empty. |
| `x_table` | The MECS table the figure is read from (Table 3.2, 11.1 or 11.3) | none | Type: text. values: Table 11.1, Table 11.3, Table 3.2 (read 2026-11-20). An empty cell: never empty. |
| `x_mark` | The letter EIA prints beside the figure: h where EIA marks it revised data | none | Type: text. values: h (read 2026-11-20). An empty cell: EIA prints no mark beside the figure. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `elec_net_demand` | Net demand for electricity (purchases plus transfers in plus onsite generation less sales and transfers offsite), MWh (Table 11.1) | MWh | 394 |
| `elec_onsite_generation` | Electricity generated onsite, MWh (Table 11.1) | MWh | 315 |
| `elec_purchases` | Electricity purchased, MWh (Table 11.1, million kWh times 1,000) | MWh | 397 |
| `elec_sales_transfers_offsite` | Electricity sold or transferred offsite, MWh (Table 11.1) | MWh | 331 |
| `elec_transfers_in` | Electricity transferred in, MWh (Table 11.1) | MWh | 366 |
| `fuel_coal` | Coal consumed as fuel, trillion Btu (Table 3.2) | TBtu | 382 |
| `fuel_coke_and_breeze` | Coke and breeze consumed as fuel, trillion Btu (Table 3.2) | TBtu | 391 |
| `fuel_distillate_fuel_oil` | Distillate fuel oil consumed as fuel, trillion Btu (Table 3.2) | TBtu | 124 |
| `fuel_hgl` | Hydrocarbon gas liquids consumed as fuel, trillion Btu (Table 3.2) | TBtu | 78 |
| `fuel_hydrogen` | Hydrogen consumed as fuel, trillion Btu (Table 3.2; national only, inside other in a region) | TBtu | 50 |
| `fuel_natural_gas` | Natural gas consumed as fuel, trillion Btu (Table 3.2) | TBtu | 367 |
| `fuel_net_electricity` | Net electricity consumed as fuel, trillion Btu (Table 3.2) | TBtu | 348 |
| `fuel_other` | Other fuels consumed, trillion Btu (Table 3.2) | TBtu | 203 |
| `fuel_residual_fuel_oil` | Residual fuel oil consumed as fuel, trillion Btu (Table 3.2) | TBtu | 340 |
| `fuel_total` | Total fuel consumption of the industry, trillion Btu (Table 3.2) | TBtu | 372 |
| `gen_cogeneration` | Onsite generation by cogeneration, MWh (Table 11.3) | MWh | 324 |
| `gen_other` | Other onsite generation, MWh (Table 11.3) | MWh | 294 |
| `gen_renewable` | Onsite generation from renewables other than wood and other biomass, MWh (Table 11.3) | MWh | 287 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_mecs_manufacturing.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
