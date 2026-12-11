# `eia861_demand_response`

One utility's figure for its demand response programs (customers enrolled, savings or costs) in one state, balancing authority and customer sector, for one year, from Form EIA-861's demand response file.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 77,073 in the staged file; 77,073 in coverage.csv; 77,073 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T031259Z (UTC) by warehouse/connectors/eia861_programs.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. Two rows under one key with different values are both left out (named in the header). |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, demand response, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_programs.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, demand response. Via the Energy Research Warehouse (ERW), table `eia861_demand_response`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_dr:<utility number>:<state>:<balancing authority>; ends in a colon before 2017 (no balancing authority column) and where EIA gives none. Type: text. for example eia861_dr:10000:KS:, eia861_dr:10000:KS:SWPP, eia861_dr:10000:MO:; 1005 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 168553000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example A & N Electric Coop, AEP Texas Central Company, AEP Texas North Company; 569 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:demand_response (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 84, highest 66867; 533 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state, two-letter postal code | none | Type: text. for example AK, AL, AR; 51 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority (the grid operator of the area) code EIA gives for the row | none | Type: text. for example AEC, AECI, AZPS; 46 distinct values (read 2026-11-20). An empty cell: Before 2017, when EIA added the column, and where EIA gives none. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `actual_peak_savings_commercial` | Actual peak demand savings, commercial sector, MW | MW | 2,629 |
| `actual_peak_savings_industrial` | Actual peak demand savings, industrial sector, MW | MW | 2,245 |
| `actual_peak_savings_residential` | Actual peak demand savings, residential sector, MW | MW | 2,937 |
| `actual_peak_savings_total` | Actual peak demand savings, all sectors, MW | MW | 3,655 |
| `actual_peak_savings_transportation` | Actual peak demand savings, transportation sector, MW | MW | 1,347 |
| `customer_incentives_commercial` | Incentives paid to commercial customers, USD | USD | 2,570 |
| `customer_incentives_industrial` | Incentives paid to industrial customers, USD | USD | 2,121 |
| `customer_incentives_residential` | Incentives paid to residential customers, USD (EIA's thousand dollars times 1,000) | USD | 2,966 |
| `customer_incentives_total` | Incentives paid to all customers, USD | USD | 3,561 |
| `customer_incentives_transportation` | Incentives paid to transportation customers, USD | USD | 1,333 |
| `customers_enrolled_commercial` | Commercial customers enrolled in demand response programs, count | count | 3,006 |
| `customers_enrolled_industrial` | Industrial customers enrolled in demand response programs, count | count | 2,601 |
| `customers_enrolled_residential` | Residential customers enrolled in demand response programs, count | count | 3,292 |
| `customers_enrolled_total` | All customers enrolled in demand response programs, count | count | 4,137 |
| `customers_enrolled_transportation` | Transportation customers enrolled in demand response programs, count | count | 1,411 |
| `energy_savings_commercial` | Energy saved by demand response, commercial sector, MWh | MWh | 2,309 |
| `energy_savings_industrial` | Energy saved by demand response, industrial sector, MWh | MWh | 2,000 |
| `energy_savings_residential` | Energy saved by demand response, residential sector, MWh | MWh | 2,619 |
| `energy_savings_total` | Energy saved by demand response, all sectors, MWh | MWh | 3,105 |
| `energy_savings_transportation` | Energy saved by demand response, transportation sector, MWh | MWh | 1,325 |
| `other_costs_commercial` | All other program costs, commercial sector, USD | USD | 2,435 |
| `other_costs_industrial` | All other program costs, industrial sector, USD | USD | 2,004 |
| `other_costs_residential` | All other program costs, residential sector, USD (EIA's thousand dollars times 1,000) | USD | 2,821 |
| `other_costs_total` | All other program costs, all sectors, USD | USD | 3,283 |
| `other_costs_transportation` | All other program costs, transportation sector, USD | USD | 1,318 |
| `potential_peak_savings_commercial` | Potential peak demand savings, commercial sector, MW | MW | 2,902 |
| `potential_peak_savings_industrial` | Potential peak demand savings, industrial sector, MW | MW | 2,531 |
| `potential_peak_savings_residential` | Potential peak demand savings, residential sector, MW | MW | 3,195 |
| `potential_peak_savings_total` | Potential peak demand savings, all sectors, MW | MW | 4,050 |
| `potential_peak_savings_transportation` | Potential peak demand savings, transportation sector, MW | MW | 1,365 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_demand_response.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
