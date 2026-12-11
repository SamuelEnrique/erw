# `desnz_uk_interconnector_flows_annual`

The UK's electricity imports, exports, net imports or utilisation over one interconnector border in one year, or the transfers between Scotland and England or Northern Ireland, 1998 to 2025 (DUKES table 5.13).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1998-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 642 in the staged file; 642 in coverage.csv; 642 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T17:13:14Z to 2026-10-25T17:13:14Z (each row's retrieved_at); header: Retrieved: 20261025T182339Z (UTC) by warehouse/connectors/desnz_dukes_interconnectors.py; the workbook retrieved 2026-10-25T17:13:14Z; last modified 2026-07-29T17:20:53Z |
| Revisions | Rewritten whole by each run (a snapshot of the DUKES edition read, here 2026); vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh; ratio |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Digest of UK Energy Statistics (DUKES) 2026, table 5.13, Net imports and utilisation of interconnectors, https://www.gov.uk/government/statistics/electricity-chapter-5-digest-of-united-kingdom-energy-statistics-dukes |
| License | Open Government Licence v3.0. Credit: Department for Energy Security and Net Zero (from National Grid's demand data, and EirGrid's for Ireland and Northern Ireland). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_interconnector_flows_annual.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Digest of UK Energy Statistics (DUKES) 2026, table 5.13, Net imports and utilisation of interconnectors. Via the Energy Research Warehouse (ERW), table `desnz_uk_interconnector_flows_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: desnz_ic:<pair>: seven interconnector borders, uk_total, and the transfers scotland_england and scotland_northern_ireland (Moyle). Type: text. values: desnz_ic:belgium, desnz_ic:denmark, desnz_ic:france, desnz_ic:ireland_northern_ireland, desnz_ic:ireland_wales, desnz_ic:netherlands, desnz_ic:norway, desnz_ic:scotland_england, desnz_ic:scotland_northern_ireland, desnz_ic:uk_total (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1998-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 28 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -9983570.5, highest 43929487.9; 621 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always GB, standing for the UK. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The sheet's heading, not a pricing node. Type: text. for example Exports (Northern Ireland to Ireland), Exports (UK to Belgium), Exports (UK to Denmark); 37 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:dukes_5_13_interconnectors (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6a6a3675bf4a7aca8f8976c3/DUKES_5.13.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T17:13:14Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-07-29T17:20:53Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exports` | Electricity exported over the border in the year, MWh | MWh | 130 |
| `imports` | Electricity imported over the border in the year, MWh (the sheet's GWh times 1,000) | MWh | 130 |
| `net_imports` | Imports less exports, MWh (negative a net export) | MWh | 130 |
| `net_transfers` | Net transfer between the two parts of the UK in the year, MWh | MWh | 50 |
| `transfers_to_england` | Electricity sent from Scotland to England in the year, MWh | MWh | 26 |
| `transfers_to_northern_ireland` | Electricity sent from Scotland to Northern Ireland in the year, MWh | MWh | 24 |
| `transfers_to_scotland` | Electricity sent to Scotland (from England or Northern Ireland) in the year, MWh | MWh | 50 |
| `utilisation` | The year's imports and exports over the possible flow at the interconnector's capacity (table 5.13A), ratio | ratio | 102 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_interconnector_flows_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
