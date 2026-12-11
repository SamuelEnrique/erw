# `eia861m_utility_sales_monthly`

One sampled utility's retail sales, revenue or customers in one state and sector in one month, from Form EIA-861M.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2017-01. |
| Span | 2017-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 1,051,488 in the staged file; 1,051,488 in coverage.csv; 1,051,488 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T19:29:43Z to 2026-10-21T20:26:19Z (each row's retrieved_at); header: Retrieved: 20261023T001808Z (UTC) by warehouse/connectors/eia861m_sales.py; files' Last-Modified 2017: Tue, 29 Jan 2019 17:09:19 GMT; 2018: Tue, 29 Oct 2019 13:27:31 GMT; 2019: Thu, 29 Oct 2020 17:20:25 GMT; 2020: Mon, 29 Nov 2021 19:11:20 GMT; 2021: Wed, 23 Nov 2022 16:44:36 GMT; 2022: Wed, 01 Nov 2023 13:37:25 GMT; 2023: Mon, 25 Nov 2024 18:08:15 GMT; 2024: Mon, 27 Oct 2025 14:30:51 GMT; 2025: Tue, 24 Feb 2026 16:55:28 GMT; 2026: Thu, 24 Sep 2026 13:48:22 GMT |
| Revisions | Rewritten whole as one snapshot by each run from EIA's yearly files; vintage is not filled; x_data_status marks preliminary years. |
| Staged from | this machine's warehouse/output |
| Units | MWh; USD; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861M, monthly sales to ultimate customers, https://www.eia.gov/electricity/data/eia861m/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861M"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861m_utility_sales_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861M, monthly sales to ultimate customers. Via the Energy Research Warehouse (ERW), table `eia861m_utility_sales_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861m:<EIA utility number>:<state>. Type: text. for example eia861m:10000:KS, eia861m:10000:MO, eia861m:10005:KS; 763 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2017-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 115 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1926363000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example 4-County Electric Power Assn, A & N Electric Coop, AES Indiana; 402 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861m (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861m/archive/xls/retail_sales_2017.xlsx, https://www.eia.gov/electricity/data/eia861m/archive/xls/retail_sales_2018.xlsx, https://www.eia.gov/electricity/data/eia861m/archive/xls/retail_sales_2019.xlsx, https://www.eia.gov/electricity/data/eia861m/archive/xls/retail_sales_2020.xlsx, https://www.eia.gov/electricity/data/eia861m/archive/xls/sales_ult_cust_2021.xlsx, https://www.eia.gov/electricity/data/eia861m/archive/xls/sales_ult_cust_2022.xlsx, https://www.eia.gov/electricity/data/eia861m/archive/xls/sales_ult_cust_2023.xlsx, https://www.eia.gov/electricity/data/eia861m/archive/xls/sales_ult_cust_2024.xlsx, https://www.eia.gov/electricity/data/eia861m/archive/xls/sales_ult_cust_2025.xlsx, https://www.eia.gov/electricity/data/eia861m/xls/sales_ult_cust_2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T19:29:43Z, 2026-10-21T19:29:44Z, 2026-10-21T20:26:09Z, 2026-10-21T20:26:10Z, 2026-10-21T20:26:12Z, 2026-10-21T20:26:13Z, 2026-10-21T20:26:15Z, 2026-10-21T20:26:16Z, 2026-10-21T20:26:18Z, 2026-10-21T20:26:19Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility number | none | Type: integer. lowest 84, highest 67121; 369 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state, two-letter code | none | Type: text. for example AK, AL, AR; 52 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ownership` | EIA's ownership type of the utility (Investor Owned, Cooperative, Municipal, Federal, State, Political Subdivision, Retail Power Marketer, Behind the Meter) | none | Type: text. values: Behind the Meter, Cooperative, Federal, Investor Owned, Municipal, Political Subdivision, Retail Power Marketer, State (read 2026-11-20). An empty cell: EIA leaves the ownership blank. |
| `x_data_status` | EIA's data status: Final or Preliminary | none | Type: text. values: Final, Preliminary (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `commercial_customers` | Commercial customers | count | 70,152 |
| `commercial_revenue` | Revenue from commercial customers (EIA's thousand dollars times 1,000) | USD | 70,147 |
| `commercial_sales` | Retail sales to commercial customers | MWh | 70,148 |
| `industrial_customers` | Industrial customers | count | 70,121 |
| `industrial_revenue` | Revenue from industrial customers (EIA's thousand dollars times 1,000) | USD | 70,109 |
| `industrial_sales` | Retail sales to industrial customers | MWh | 70,109 |
| `residential_customers` | Residential customers | count | 69,916 |
| `residential_revenue` | Revenue from residential customers (EIA's thousand dollars times 1,000) | USD | 69,905 |
| `residential_sales` | Retail sales to residential customers | MWh | 69,908 |
| `total_customers` | Customers, all sectors | count | 70,181 |
| `total_revenue` | Revenue, all sectors (EIA's thousand dollars times 1,000) | USD | 70,181 |
| `total_sales` | Retail sales, all sectors | MWh | 70,180 |
| `transportation_customers` | Transportation customers | count | 70,143 |
| `transportation_revenue` | Revenue from transportation customers (EIA's thousand dollars times 1,000) | USD | 70,145 |
| `transportation_sales` | Retail sales to transportation customers | MWh | 70,143 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861m_utility_sales_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
