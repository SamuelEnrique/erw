# `eia_recs_households`

One category of homes (by a household or housing characteristic, or all homes) and one figure from EIA's 2020 Residential Energy Consumption Survey tables CE4.1 and CE4.11.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the survey year (2020) at 00:00:00Z (freq P1Y). |
| Span | 2020-01-01T00:00:00Z to 2020-01-01T00:00:00Z (P1Y) |
| Rows | 2,802 in the staged file; 2,802 in coverage.csv; 2,802 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:37:29Z to 2026-10-23T18:37:30Z (each row's retrieved_at); header: Retrieved: 20261023T192740Z (UTC) by warehouse/connectors/eia_buildings.py; the latest file retrieved 2026-10-23T18:37:30Z |
| Revisions | Written whole each run (write_snapshot) from the saved workbooks; EIA's revision is taken only when the saved copy is gone. vintage is each workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | TBtu; USD; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), 2020 Residential Energy Consumption Survey (RECS): consumption and expenditures, Tables CE4.1, CE4.11, https://www.eia.gov/consumption/residential/data/2020/ |
| License | public (EIA: U.S. government publications are in the public domain). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_buildings_surveys.md |

## Cite

U.S. Energy Information Administration (EIA). 2020 Residential Energy Consumption Survey (RECS): consumption and expenditures, Tables CE4.1, CE4.11. Via the Energy Research Warehouse (ERW), table `eia_recs_households`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: recs:<heading>_<category>, slugged; recs:all for all homes. Type: text. for example recs:2020_annual_household_income_100_000_to_149_999, recs:2020_annual_household_income_10_000_to_19_999, recs:2020_annual_household_income_150_000_or_more; 77 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2020-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0, highest 232760000000.0; 1260 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: TBtu, USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row (census regions are categories). Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The category as EIA prints it. Type: text. for example $10,000 to $19,999, $100,000 to $149,999, $150,000 or more; 73 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:recs_2020 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/consumption/residential/data/2020/c&e/xls/ce4.1.xlsx, https://www.eia.gov/consumption/residential/data/2020/c&e/xls/ce4.11.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:37:29Z, 2026-10-23T18:37:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2024-03-18T20:38:32Z, 2024-03-26T12:42:35Z (read 2026-11-20). |
| `x_heading` | The heading the category sits under (for example Housing unit type), as EIA prints it | none | Type: text. values: 2020 annual household income, Census region and division, Census urban/rural classificatione, Climate regionf, Housing unit type, Main heating fuel, Number of household members, Ownership of housing unit, Payment method for energy bills, Total square footageh, Year of construction (read 2026-11-20). An empty cell: The all-homes row, which sits under no heading. |
| `x_level` | The category's indent: 0 a category, 1 a part of the category above it, 2 a part of that (add level-0 rows only) | none | Type: integer. values: 0, 1, 2 (read 2026-11-20). An empty cell: never empty. |
| `x_parent` | The category a level-1 or level-2 row is a part of | none | Type: text. values: Midwest, Mountain, Northeast, Owned, Rentedg, South, Urban, West (read 2026-11-20). An empty cell: A level-0 row (a part of no other category). |
| `x_table` | The RECS table the figure is read from (CE4.1 consumption, CE4.11 expenditures) | none | Type: text. values: CE4.1, CE4.11 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption_electricity_air_conditioning` | Electricity consumption for air conditioning, trillion Btu (CE4.1) | TBtu | 76 |
| `consumption_electricity_other` | Electricity consumption for other end uses, trillion Btu (CE4.1) | TBtu | 77 |
| `consumption_electricity_refrigerators` | Electricity consumption by refrigerators, trillion Btu (CE4.1) | TBtu | 76 |
| `consumption_electricity_space_heating` | Electricity consumption for space heating, trillion Btu (CE4.1) | TBtu | 75 |
| `consumption_electricity_total` | Electricity consumption, all end uses, trillion Btu (CE4.1) | TBtu | 77 |
| `consumption_electricity_water_heating` | Electricity consumption for water heating, trillion Btu (CE4.1) | TBtu | 76 |
| `consumption_fuel_oil_kerosene_other` | Fuel oil and kerosene consumption for other end uses, trillion Btu (CE4.1) | TBtu | 44 |
| `consumption_fuel_oil_kerosene_space_heating` | Fuel oil and kerosene consumption for space heating, trillion Btu (CE4.1) | TBtu | 65 |
| `consumption_fuel_oil_kerosene_total` | Fuel oil and kerosene consumption, all end uses, trillion Btu (CE4.1) | TBtu | 66 |
| `consumption_fuel_oil_kerosene_water_heating` | Fuel oil and kerosene consumption for water heating, trillion Btu (CE4.1) | TBtu | 56 |
| `consumption_natural_gas_other` | Natural gas consumption for other end uses, trillion Btu (CE4.1) | TBtu | 76 |
| `consumption_natural_gas_space_heating` | Natural gas consumption for space heating, trillion Btu (CE4.1) | TBtu | 73 |
| `consumption_natural_gas_total` | Natural gas consumption, all end uses, trillion Btu (CE4.1) | TBtu | 77 |
| `consumption_natural_gas_water_heating` | Natural gas consumption for water heating, trillion Btu (CE4.1) | TBtu | 76 |
| `consumption_propane_other` | Propane consumption for other end uses, trillion Btu (CE4.1) | TBtu | 71 |
| `consumption_propane_space_heating` | Propane consumption for space heating, trillion Btu (CE4.1) | TBtu | 74 |
| `consumption_propane_total` | Propane consumption, all end uses, trillion Btu (CE4.1) | TBtu | 75 |
| `consumption_propane_water_heating` | Propane consumption for water heating, trillion Btu (CE4.1) | TBtu | 74 |
| `consumption_total` | Site energy consumption of all fuels, trillion Btu (CE4.1) | TBtu | 77 |
| `expenditure_electricity_air_conditioning` | Expenditure on electricity for air conditioning, USD (CE4.11) | USD | 77 |
| `expenditure_electricity_other` | Expenditure on electricity for other end uses, USD (CE4.11) | USD | 77 |
| `expenditure_electricity_refrigerators` | Expenditure on electricity for refrigerators, USD (CE4.11) | USD | 77 |
| `expenditure_electricity_space_heating` | Expenditure on electricity for space heating, USD (CE4.11) | USD | 76 |
| `expenditure_electricity_total` | Expenditure on electricity, all end uses, USD (CE4.11) | USD | 77 |
| `expenditure_electricity_water_heating` | Expenditure on electricity for water heating, USD (CE4.11) | USD | 76 |
| `expenditure_fuel_oil_kerosene_other` | Expenditure on fuel oil and kerosene for other end uses, USD (CE4.11) | USD | 44 |
| `expenditure_fuel_oil_kerosene_space_heating` | Expenditure on fuel oil and kerosene for space heating, USD (CE4.11) | USD | 65 |
| `expenditure_fuel_oil_kerosene_total` | Expenditure on fuel oil and kerosene, all end uses, USD (CE4.11) | USD | 65 |
| `expenditure_fuel_oil_kerosene_water_heating` | Expenditure on fuel oil and kerosene for water heating, USD (CE4.11) | USD | 56 |
| `expenditure_natural_gas_other` | Expenditure on natural gas for other end uses, USD (CE4.11) | USD | 76 |
| `expenditure_natural_gas_space_heating` | Expenditure on natural gas for space heating, USD (CE4.11) | USD | 74 |
| `expenditure_natural_gas_total` | Expenditure on natural gas, all end uses, USD (CE4.11) | USD | 77 |
| `expenditure_natural_gas_water_heating` | Expenditure on natural gas for water heating, USD (CE4.11) | USD | 76 |
| `expenditure_propane_other` | Expenditure on propane for other end uses, USD (CE4.11) | USD | 73 |
| `expenditure_propane_space_heating` | Expenditure on propane for space heating, USD (CE4.11) | USD | 73 |
| `expenditure_propane_total` | Expenditure on propane, all end uses, USD (CE4.11) | USD | 75 |
| `expenditure_propane_water_heating` | Expenditure on propane for water heating, USD (CE4.11) | USD | 73 |
| `expenditure_total` | Expenditure on all fuels, USD (CE4.11, billion dollars times 1,000,000,000) | USD | 77 |
| `housing_units` | Number of housing units (CE4.1, million housing units times 1,000,000) | count | 77 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_recs_households.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
