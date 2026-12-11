# `eia861_delivery_only`

One Texas delivery-only company's (a transmission and distribution utility's) delivery revenue, energy delivered or customers in one customer sector for one year, from Form EIA-861.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2020-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 546 in the staged file; 546 in coverage.csv; 546 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:48:40Z (each row's retrieved_at); header: Retrieved: 20261023T023345Z (UTC) by warehouse/connectors/eia861_delivery.py (the zips as saved by earlier runs) |
| Revisions | A run writes the years it is given as a snapshot; vintage is not filled. Observed rows only; a '.' cell has no row. |
| Staged from | this machine's warehouse/output |
| Units | MWh; USD; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, delivery companies, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_delivery_only.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, delivery companies. Via the Energy Research Warehouse (ERW), table `eia861_delivery_only`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861:<utility number>:TX:C:ERCO, the same form as eia861_utility_sales. Type: text. values: eia861:11292:TX:C:ERCO, eia861:13830:TX:C:ERCO, eia861:20404:TX:C:ERCO, eia861:3278:TX:C:ERCO, eia861:40051:TX:C:ERCO, eia861:44372:TX:C:ERCO, eia861:8901:TX:C:ERCO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 5319153000.0; 469 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US-TX. Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The company's name, not a pricing node. Type: text. values: AEP Texas Central Company, AEP Texas North Company, CenterPoint Energy, City of Lubbock - (TX), Nueces Electric Cooperative, Oncor Electric Delivery Company LLC, Texas-New Mexico Power Co (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:delivery_companies (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. values: 11292, 13830, 20404, 3278, 40051, 44372, 8901 (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state, always TX | none | Type: text. values: TX (read 2026-11-20). An empty cell: never empty. |
| `x_part` | The part of Form EIA-861, always C (delivery only) | none | Type: text. values: C (read 2026-11-20). An empty cell: never empty. |
| `x_service_type` | EIA's service type, always Delivery | none | Type: text. values: Delivery (read 2026-11-20). An empty cell: never empty. |
| `x_ownership` | EIA's ownership class of the company (Investor Owned, Cooperative, Municipal) | none | Type: text. values: Cooperative, Investor Owned, Municipal (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority code EIA gives, always ERCO (ERCOT) | none | Type: text. values: ERCO (read 2026-11-20). An empty cell: never empty. |
| `x_data_type` | EIA's data type, always O (observed, not imputed) | none | Type: text. values: O (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `commercial_customers` | Commercial customers, count | count | 38 |
| `commercial_revenue` | Delivery revenue from commercial customers in the year, USD | USD | 38 |
| `commercial_sales` | Energy delivered to commercial customers in the year, MWh | MWh | 38 |
| `industrial_customers` | Industrial customers, count | count | 38 |
| `industrial_revenue` | Delivery revenue from industrial customers in the year, USD | USD | 38 |
| `industrial_sales` | Energy delivered to industrial customers in the year, MWh | MWh | 38 |
| `residential_customers` | Residential customers, count | count | 38 |
| `residential_revenue` | Delivery revenue from residential customers in the year, USD (EIA's thousand dollars times 1,000) | USD | 38 |
| `residential_sales` | Energy delivered to residential customers in the year, MWh | MWh | 38 |
| `total_customers` | All customers, count | count | 38 |
| `total_revenue` | Delivery revenue from all customers in the year, USD | USD | 38 |
| `total_sales` | Energy delivered to all customers in the year, MWh | MWh | 38 |
| `transportation_customers` | Transportation customers, count | count | 30 |
| `transportation_revenue` | Delivery revenue from transportation customers in the year, USD | USD | 30 |
| `transportation_sales` | Energy delivered to transportation customers in the year, MWh | MWh | 30 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_delivery_only.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
