# `eia_cbecs_commercial_buildings`

One category of commercial buildings (by a building characteristic, or all buildings) and one figure from EIA's 2018 Commercial Buildings Energy Consumption Survey tables C1, C2 and E1.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the survey year (2018) at 00:00:00Z (freq P1Y). |
| Span | 2018-01-01T00:00:00Z to 2018-01-01T00:00:00Z (P1Y) |
| Rows | 5,944 in the staged file; 5,944 in coverage.csv; 5,944 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:37:24Z to 2026-10-23T18:37:27Z (each row's retrieved_at); header: Retrieved: 20261023T192740Z (UTC) by warehouse/connectors/eia_buildings.py; the latest file retrieved 2026-10-23T18:37:27Z |
| Revisions | Written whole each run (write_snapshot) from the saved workbooks; EIA's revision is taken only when the saved copy is gone. vintage is each workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | TBtu; USD; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), 2018 Commercial Buildings Energy Consumption Survey (CBECS): consumption and expenditures, Tables C1, C2, E1, https://www.eia.gov/consumption/commercial/data/2018/ |
| License | public (EIA: U.S. government publications are in the public domain). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_buildings_surveys.md |

## Cite

U.S. Energy Information Administration (EIA). 2018 Commercial Buildings Energy Consumption Survey (CBECS): consumption and expenditures, Tables C1, C2, E1. Via the Energy Research Warehouse (ERW), table `eia_cbecs_commercial_buildings`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cbecs:<heading>_<category>, slugged; cbecs:all for all buildings. Type: text. for example cbecs:all, cbecs:building_floorspace_square_feet_100_001_to_200_000, cbecs:building_floorspace_square_feet_10_001_to_25_000; 270 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2018-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 141238000000.0; 2552 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: TBtu, USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row (census regions are categories). Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The category as EIA prints it. Type: text. for example 0, 1, 1 elevator; 231 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:cbecs_2018 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/consumption/commercial/data/2018/ce/xls/c1.xlsx, https://www.eia.gov/consumption/commercial/data/2018/ce/xls/c2.xlsx, https://www.eia.gov/consumption/commercial/data/2018/ce/xls/e1.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:37:24Z, 2026-10-23T18:37:26Z, 2026-10-23T18:37:27Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2022-12-15T11:32:48Z, 2022-12-16T16:51:21Z, 2023-07-28T13:37:19Z (read 2026-11-20). |
| `x_heading` | The heading the category sits under (for example Principal building activity), a footnote letter set aside | none | Type: text. for example Building floorspace (square feet), Census region and division, Climate zone; 42 distinct values (read 2026-11-20). An empty cell: The all-buildings row, which sits under no heading. |
| `x_level` | The category's indent: 0 a category, 1 a part of the category above it (add level-0 rows only) | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. |
| `x_parent` | The category a level-1 row is a part of | none | Type: text. values: Any elevators, Any refrigeration, Any type of renovation, Desktop computers, Government owned, Health care, Mercantile, Midwest, Nongovernment owned, Northeast, South, West (read 2026-11-20). An empty cell: A level-0 row (a part of no other category). |
| `x_table` | The CBECS table the figure is read from (C1, C2 or E1) | none | Type: text. values: C1, C2, E1 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `buildings` | Number of buildings (C1, thousand buildings times 1,000) | count | 270 |
| `consumption_district_heat` | District heat consumed, trillion Btu (C1) | TBtu | 212 |
| `consumption_electricity_primary` | Electricity consumed, counted as the primary energy used to make it, trillion Btu (C1) | TBtu | 269 |
| `consumption_electricity_site` | Electricity consumed, at the site, trillion Btu (C1) | TBtu | 269 |
| `consumption_fuel_oil` | Fuel oil consumed, trillion Btu (C1) | TBtu | 233 |
| `consumption_natural_gas` | Natural gas consumed, trillion Btu (C1) | TBtu | 263 |
| `consumption_sum_major_fuels` | Consumption of the major fuels together, trillion Btu (C1) | TBtu | 269 |
| `enduse_computing` | Major fuels' consumption for computing, trillion Btu (E1) | TBtu | 258 |
| `enduse_cooking` | Major fuels' consumption for cooking, trillion Btu (E1) | TBtu | 262 |
| `enduse_cooling` | Major fuels' consumption for cooling, trillion Btu (E1) | TBtu | 266 |
| `enduse_lighting` | Major fuels' consumption for lighting, trillion Btu (E1) | TBtu | 267 |
| `enduse_office_equipment` | Major fuels' consumption for office equipment, trillion Btu (E1) | TBtu | 261 |
| `enduse_other` | Major fuels' consumption for other end uses, trillion Btu (E1) | TBtu | 266 |
| `enduse_refrigeration` | Major fuels' consumption for refrigeration, trillion Btu (E1) | TBtu | 264 |
| `enduse_space_heating` | Major fuels' consumption for space heating, trillion Btu (E1) | TBtu | 267 |
| `enduse_total` | Major fuels' consumption for all end uses, trillion Btu (E1) | TBtu | 269 |
| `enduse_ventilation` | Major fuels' consumption for ventilation, trillion Btu (E1) | TBtu | 267 |
| `enduse_water_heating` | Major fuels' consumption for water heating, trillion Btu (E1) | TBtu | 260 |
| `expenditure_district_heat` | Expenditure on district heat, USD (C2) | USD | 213 |
| `expenditure_electricity` | Expenditure on electricity, USD (C2) | USD | 269 |
| `expenditure_fuel_oil` | Expenditure on fuel oil, USD (C2) | USD | 237 |
| `expenditure_natural_gas` | Expenditure on natural gas, USD (C2) | USD | 264 |
| `expenditure_sum_major_fuels` | Expenditure on the major fuels together, USD (C2, million dollars times 1,000,000) | USD | 269 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_cbecs_commercial_buildings.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
