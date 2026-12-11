# `eia861_utility_sales`

One utility's retail sales, revenue or customers in one state, one part of Form EIA-861, one balancing authority and one customer sector, for one year.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 433,115 in the staged file; 433,115 in coverage.csv; 433,115 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T002436Z (UTC) by warehouse/connectors/eia861_sales.py |
| Revisions | A run writes one data year; the table is merged on (entity, variable, ts_utc), a later run replacing a row with the same key and keeping every other row. vintage is not filled. Observed rows only (imputed rows, EIA's 88888 and 99999 aggregates and '.' cells are not taken). |
| Staged from | this machine's warehouse/output |
| Units | MWh; USD; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_utility_sales.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report. Via the Energy Research Warehouse (ERW), table `eia861_utility_sales`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861:<utility number>:<state>:<part>:<balancing authority code>; ends in a colon where EIA gives no balancing authority. Type: text. for example eia861:10000:KS:A:SWPP, eia861:10000:MO:A:SWPP, eia861:10005:KS:A:SWPP; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -250000.0, highest 16995705000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 56 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example 3 Phases Renewables, 3 Phases Renewables Inc, 3000 Energy Corp; 3529 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 34, highest 67932; 3339 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state of the sales, two-letter postal code | none | Type: text. for example AK, AL, AR; 56 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_part` | The part of Form EIA-861: A bundled service, B energy only, C delivery only, D bundled by a power marketer | none | Type: text. values: A, B, C, D (read 2026-11-20). An empty cell: never empty. |
| `x_service_type` | EIA's service type: Bundled, Energy or Delivery | none | Type: text. values: Bundled, Delivery, Energy (read 2026-11-20). An empty cell: never empty. |
| `x_ownership` | EIA's ownership class (Investor Owned, Cooperative, Municipal, Retail Power Marketer, Behind the Meter and others) | none | Type: text. values: Behind the Meter, Community Choice Aggregator, Cooperative, Federal, Investor Owned, Municipal, Political Subdivision, Retail Power Marketer, State, Wholesale Power Marketer (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority (the grid operator of the area) code EIA gives for the row | none | Type: text. for example AEC, AECI, AMPL; 62 distinct values (read 2026-11-20). An empty cell: EIA gives no balancing authority. |
| `x_data_type` | EIA's data type, always O (observed; imputed rows are not taken) | none | Type: text. values: O (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `commercial_customers` | Commercial customers, count | count | 31,730 |
| `commercial_revenue` | Revenue from commercial customers in the year, USD | USD | 31,730 |
| `commercial_sales` | Retail sales to commercial customers in the year, MWh | MWh | 31,727 |
| `industrial_customers` | Industrial customers, count | count | 28,910 |
| `industrial_revenue` | Revenue from industrial customers in the year, USD | USD | 28,938 |
| `industrial_sales` | Retail sales to industrial customers in the year, MWh | MWh | 28,921 |
| `residential_customers` | Residential customers, count | count | 32,135 |
| `residential_revenue` | Revenue from residential customers in the year, USD (EIA's thousand dollars times 1,000) | USD | 32,138 |
| `residential_sales` | Retail sales to residential customers in the year, MWh | MWh | 32,136 |
| `total_customers` | All customers, count | count | 32,982 |
| `total_revenue` | Revenue from all customers in the year, USD | USD | 32,981 |
| `total_sales` | Retail sales to all customers in the year, MWh | MWh | 32,981 |
| `transportation_customers` | Transportation customers, count | count | 18,546 |
| `transportation_revenue` | Revenue from transportation customers in the year, USD | USD | 18,661 |
| `transportation_sales` | Retail sales to transportation customers in the year, MWh | MWh | 18,599 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_utility_sales.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
