# `eia861_operational_data`

One utility's peak demand, one source or disposition of its energy, or one kind of its revenue, in one state, for one year, from Form EIA-861's operational data file.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 367,768 in the staged file; 367,768 in coverage.csv; 367,768 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T043123Z (UTC) by warehouse/connectors/eia861_operations.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. EIA's aggregates 88888 and 99999 left out; a '.' cell has no row. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, operational data, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_operations.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, operational data. Via the Energy Research Warehouse (ERW), table `eia861_operational_data`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_op:<utility number>:<state>, with no balancing authority; ends in a colon where EIA gives no state. Type: text. for example eia861_op:10000:MO, eia861_op:10005:KS, eia861_op:10009:TX; 3628 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2114200000.0, highest 59322890000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, territories included; US where EIA gives no state. Type: text. for example US, US-AK, US-AL; 58 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example 3 Phases Renewables, 3 Phases Renewables Inc, 3000 Energy Corp; 3770 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:operational_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 34, highest 67932; 3556 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state or territory, two-letter postal code | none | Type: text. for example AK, AL, AR; 57 distinct values (read 2026-11-20). An empty cell: EIA gives no state (150 rows; geo is then US). |
| `x_ownership` | EIA's ownership type (Municipal, Cooperative, Investor Owned, Retail Power Marketer and others) | none | Type: text. values: Behind the Meter, Community Choice Aggregator, Cooperative, Federal, Investor Owned, Municipal, Municipal Mktg Authority, Political Subdivision, Retail Power Marketer, State, Transmission, Unknown, Wholesale Power Marketer (read 2026-11-20). An empty cell: never empty. The source's name: Ownership Type. |
| `x_nerc_region` | The NERC reliability region as EIA writes it, not cleaned (some rows hold two regions or lower case) | none | Type: text. for example 5-MISE, AK, AS; 35 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: NERC Region. |
| `x_data_type` | EIA's data type, O observed or I imputed; every row is O | none | Type: text. values: O (read 2026-11-20). An empty cell: never empty. The source's name: Data Type. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumed_without_charge` | Disposition: energy consumed by the utility itself without charge, MWh | MWh | 12,647 |
| `energy_losses` | Disposition: total energy losses, MWh | MWh | 19,246 |
| `exchange_delivered` | Source of energy: exchange energy delivered, MWh | MWh | 7,178 |
| `exchange_net` | Source of energy: net power exchanged, MWh (can be negative) | MWh | 22,177 |
| `exchange_received` | Source of energy: exchange energy received, MWh | MWh | 8,631 |
| `furnished_without_charge` | Disposition: energy furnished without charge, MWh | MWh | 8,841 |
| `net_generation` | Source of energy: net generation, MWh | MWh | 11,438 |
| `retail_sales` | Disposition: retail sales (EIA's Sales to Ultimate Customers in 2025), MWh | MWh | 21,073 |
| `revenue_credits_adjustments` | Revenue from credits or adjustments, USD (can be negative) | USD | 8,024 |
| `revenue_delivery_customers` | Revenue from delivery customers, USD | USD | 5,429 |
| `revenue_other` | Other revenue, USD (can be negative) | USD | 16,363 |
| `revenue_retail_sales` | Revenue from retail sales, USD (EIA's thousand dollars times 1,000) | USD | 21,099 |
| `revenue_sales_for_resale` | Revenue from sales for resale, USD | USD | 11,070 |
| `revenue_total` | Total revenue, USD | USD | 22,730 |
| `revenue_transmission` | Revenue from transmission, USD | USD | 9,313 |
| `sales_for_resale` | Disposition: sales for resale, MWh | MWh | 10,968 |
| `summer_peak_demand` | Summer peak demand, MW | MW | 20,181 |
| `total_disposition` | Total disposition of energy, MWh | MWh | 22,596 |
| `total_sources` | Total sources of energy, MWh | MWh | 22,627 |
| `transmission_by_others_losses` | Source of energy: losses of transmission by others, MWh (can be negative) | MWh | 7,013 |
| `wheeled_delivered` | Source of energy: wheeled power delivered, MWh | MWh | 7,364 |
| `wheeled_net` | Source of energy: net wheeled power, MWh (can be negative) | MWh | 22,177 |
| `wheeled_received` | Source of energy: wheeled power received, MWh | MWh | 7,413 |
| `wholesale_purchases` | Source of energy: wholesale power purchases, MWh | MWh | 21,991 |
| `winter_peak_demand` | Winter peak demand, MW | MW | 20,179 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_operational_data.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
