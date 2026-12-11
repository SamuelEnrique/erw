# `ncsi_oman_electricity_annual`

One year's value of Oman's electricity production, distribution or connections by governorate, or production by source, from NCSI's Energy Statistics 2026 tables 11 and 12.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z; freq P1Y; 2023 to 2025. |
| Span | 2023-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 126 in the staged file; 126 in coverage.csv; 126 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T17:36:17Z to 2026-10-24T17:36:17Z (each row's retrieved_at); header: Retrieved: 20261024T181930Z (UTC) by warehouse/connectors/ncsi_oman_electricity.py; the bulletin retrieved 2026-10-24T17:36:17Z; last modified 2026-07-08T09:48:59Z |
| Revisions | Rewritten whole as one snapshot by each run from the saved bulletin; vintage is the PDF's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count |
| Publishers | National Centre for Statistics and Information, Oman (NCSI) |
| Source | National Centre for Statistics and Information, Oman (NCSI), Energy Statistics 2026 (Fifth Edition, data 2025), tables 11 and 12 (electricity), https://api.ncsi.gov.om/uploads/pdfs/energy_statistics_bulletin_2026_1783504139.pdf |
| License | public. NCSI's site: the contents of this website are licensed under the Open Government Licence of the Sultanate of Oman (use and redistribution, commercial included, with the source named; compatible with CC BY 4.0). Cite: National Centre for Statistics and Information (NCSI), Sultanate of Oman, Energy Statistics 2026 (Fifth Edition, data 2025), tables 11 and 12 (source: Public Services Regulatory Authority). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ncsi_oman_electricity_annual.md |

## Cite

National Centre for Statistics and Information, Oman (NCSI). Energy Statistics 2026 (Fifth Edition, data 2025), tables 11 and 12 (electricity). Via the Energy Research Warehouse (ERW), table `ncsi_oman_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ncsi:om:<governorate, others or total; or source>. Type: text. values: ncsi:om:ad_dakhiliyah, ncsi:om:al_batinah_north, ncsi:om:al_batinah_south, ncsi:om:al_buraimi, ncsi:om:al_dhahirah, ncsi:om:al_wusta, ncsi:om:ash_sharqiyah_north, ncsi:om:ash_sharqiyah_south, ncsi:om:dhofar, ncsi:om:diesel, ncsi:om:gas, ncsi:om:musandam, ncsi:om:muscat, ncsi:om:other, ncsi:om:others, ncsi:om:solar, ncsi:om:total, ncsi:om:wind (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 50973500.0; 122 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: OM on every row, whatever the governorate. Type: text. values: OM (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: NCSI's row and column, not a pricing node. Type: text. for example Ad Dakhliyah, Connections (000), Ad Dakhliyah, Distribution (GWh), Ad Dakhliyah, Production (GWh); 42 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ncsi:energy_statistics (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.ncsi.gov.om/uploads/pdfs/energy_statistics_bulletin_2026_1783504139.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T17:36:17Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The PDF's Last-Modified (UTC). Type: utc time. values: 2026-07-08T09:48:59Z (read 2026-11-20). |
| `x_label` | NCSI's row and column as printed, with the bulletin's unit (the same as node) | none | Type: text. for example Ad Dakhliyah, Connections (000), Ad Dakhliyah, Distribution (GWh), Ad Dakhliyah, Production (GWh); 42 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_table` | The bulletin's table: 11 (by governorate) or 12 (by source) | none | Type: integer. values: 11, 12 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `connections` | Electricity connections in the governorate (table 11, from thousands) | count | 36 |
| `distribution` | Electricity distributed in the governorate in the year (table 11, from GWh) | MWh | 36 |
| `production` | Electricity production in the governorate in the year (table 11, from GWh) | MWh | 36 |
| `production_by_source` | Electricity production from the source in the year (table 12, from TWh to one decimal) | MWh | 18 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ncsi_oman_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
