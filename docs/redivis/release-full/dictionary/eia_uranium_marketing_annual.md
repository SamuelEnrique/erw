# `eia_uranium_marketing_annual`

One year's figure of EIA's Uranium Marketing Annual Report summary tables for the U.S. (uranium bought by reactor owners and operators and its price, feed, enrichment, loadings, foreign trade or inventories).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the delivery year at 00:00:00Z (freq P1Y). |
| Span | 2003-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 763 in the staged file; 763 in coverage.csv; 763 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T06:59:52Z to 2026-10-23T06:59:53Z (each row's retrieved_at); header: Retrieved: 20261023T070136Z (UTC) by warehouse/connectors/eia_uranium_marketing.py |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | SWU; USD/SWU; USD/lb; lb |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Uranium Marketing Annual Report (Form EIA-858), summary tables, https://www.eia.gov/uranium/marketing/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Uranium Marketing Annual Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_uranium_marketing_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Uranium Marketing Annual Report (Form EIA-858), summary tables. Via the Energy Research Warehouse (ERW), table `eia_uranium_marketing_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_uranium:us. Type: text. values: eia_uranium:us (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 170000000.0; 707 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: SWU, USD/SWU, USD/lb, lb (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's heading. Type: text. for example Average price (US$ per SWU), Feed deliveries by owners and operators of U.S. civilian nuclear power reactors, Foreign purchases by U.S. suppliers; 31 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:uranium_marketing_annual (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/uranium/marketing/xls/umartableS1afigureS1.xlsx, https://www.eia.gov/uranium/marketing/xls/umartableS1bfigureS2.xlsx, https://www.eia.gov/uranium/marketing/xls/umartableS2figuresS3n4.xlsx, https://www.eia.gov/uranium/marketing/xls/umartableS3afigureS5.xlsx, https://www.eia.gov/uranium/marketing/xls/umartableS3bfigureS6.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T06:59:52Z, 2026-10-23T06:59:53Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `broker_purchases_from_foreign` | U.S. broker and trader purchases from foreign suppliers, pounds U3O8 equivalent (S3a) | lb | 21 |
| `enrichment_foreign_origin` | Enrichment services purchased, of foreign origin, separative work units (S2) | SWU | 23 |
| `enrichment_price` | Average price of enrichment services, USD per separative work unit (S2) | USD/SWU | 20 |
| `enrichment_total` | Enrichment services purchased, in all, separative work units (S2) | SWU | 23 |
| `enrichment_us_origin` | Enrichment services purchased, of U.S. origin, separative work units (S2; EIA's million SWU times 1,000,000) | SWU | 23 |
| `feed_deliveries` | Feed deliveries by the owners and operators (uranium delivered for enrichment), pounds U3O8 equivalent (S2) | lb | 23 |
| `foreign_purchases_owners` | Foreign purchases by owners and operators, pounds U3O8 equivalent (S3a) | lb | 23 |
| `foreign_purchases_total` | Foreign purchases in all, pounds U3O8 equivalent (S3a) | lb | 23 |
| `foreign_purchases_us_suppliers` | Foreign purchases by U.S. suppliers, pounds U3O8 equivalent (S3a) | lb | 23 |
| `foreign_sales` | Foreign sales, pounds U3O8 equivalent (S3a) | lb | 23 |
| `inventories_owners` | Uranium inventories owned by owners and operators, pounds U3O8 equivalent (S3a) | lb | 23 |
| `inventories_total` | Total commercial uranium inventories, pounds U3O8 equivalent (S3a) | lb | 23 |
| `inventories_us_suppliers` | Uranium inventories owned by U.S. suppliers, pounds U3O8 equivalent (S3a) | lb | 23 |
| `price_broker_purchases_from_foreign` | Weighted-average price of U.S. broker and trader purchases from foreign suppliers, USD per pound (S3b) | USD/lb | 21 |
| `price_foreign_purchases_owners` | Weighted-average price of foreign purchases by owners and operators, USD per pound (S3b) | USD/lb | 23 |
| `price_foreign_purchases_total` | Weighted-average price of foreign purchases in all, USD per pound (S3b) | USD/lb | 23 |
| `price_foreign_purchases_us_suppliers` | Weighted-average price of foreign purchases by U.S. suppliers, USD per pound (S3b) | USD/lb | 23 |
| `price_foreign_sales` | Weighted-average price of foreign sales, USD per pound (S3b) | USD/lb | 23 |
| `price_purchased_foreign_origin` | Weighted-average price of uranium of foreign origin, USD per pound (S1b) | USD/lb | 20 |
| `price_purchased_from_foreign_suppliers` | Weighted-average price of uranium bought from foreign suppliers, USD per pound (S1b) | USD/lb | 23 |
| `price_purchased_from_other_owners_suppliers` | Weighted-average price of uranium bought from other owners and operators and suppliers, USD per pound (S1b) | USD/lb | 7 |
| `price_purchased_from_us_brokers_traders` | Weighted-average price of uranium bought from U.S. brokers and traders, USD per pound (S1b) | USD/lb | 18 |
| `price_purchased_from_us_producers` | Weighted-average price of uranium bought from U.S. producers, USD per pound (S1b) | USD/lb | 8 |
| `price_purchased_long_term` | Weighted-average price of uranium bought under long-term contracts, USD per pound (S1b) | USD/lb | 23 |
| `price_purchased_spot` | Weighted-average price of uranium bought under spot contracts, USD per pound (S1b) | USD/lb | 23 |
| `price_purchased_total` | Weighted-average price of uranium bought, in all, USD per pound U3O8 equivalent (S1b) | USD/lb | 23 |
| `price_purchased_us_origin` | Weighted-average price of uranium of U.S. origin, USD per pound (S1b) | USD/lb | 20 |
| `purchased_foreign_origin` | Uranium bought by the owners and operators, of foreign origin, pounds U3O8 equivalent (S1a) | lb | 20 |
| `purchased_from_foreign_suppliers` | Uranium the owners and operators bought from foreign suppliers, pounds U3O8 equivalent (S1a) | lb | 23 |
| `purchased_from_other_owners_suppliers` | Uranium the owners and operators bought from other owners and operators and suppliers, pounds U3O8 equivalent (S1a) | lb | 9 |
| `purchased_from_us_brokers_traders` | Uranium the owners and operators bought from U.S. brokers and traders, pounds U3O8 equivalent (S1a) | lb | 19 |
| `purchased_from_us_producers` | Uranium the owners and operators bought from U.S. producers, pounds U3O8 equivalent (S1a) | lb | 8 |
| `purchased_long_term` | Uranium bought by the owners and operators under long-term contracts, pounds U3O8 equivalent (S1a) | lb | 23 |
| `purchased_spot` | Uranium bought by the owners and operators under spot contracts, pounds U3O8 equivalent (S1a) | lb | 23 |
| `purchased_total` | Uranium bought by owners and operators of U.S. civilian nuclear power reactors, in all, pounds U3O8 equivalent (S1a) | lb | 23 |
| `purchased_us_origin` | Uranium bought by the owners and operators, of U.S. origin, pounds U3O8 equivalent (S1a) | lb | 20 |
| `uranium_loaded` | Uranium in fuel assemblies loaded into U.S. civilian nuclear power reactors, pounds U3O8 equivalent (S2) | lb | 23 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_uranium_marketing_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
