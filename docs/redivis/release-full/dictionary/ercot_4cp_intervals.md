# `ercot_4cp_intervals`

One of ERCOT's four coincident peaks of a year (the 15-minute interval of the system's highest load in each summer month, June to September) with ERCOT's load in it.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the interval's start in UTC, 15 minutes before the time ERCOT prints, read as the interval's end in Central prevailing time. |
| Span | 2018-06-27T21:45:00Z to 2025-09-04T22:15:00Z (PT15M) |
| Rows | 28 in the staged file; 28 in coverage.csv; 28 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-20T10:12:39Z to 2026-10-20T10:12:47Z (each row's retrieved_at); header: Retrieved: 20261020T102319Z (UTC) by warehouse/connectors/ercot_4cp.py |
| Revisions | Each write deletes the file and builds the table again from every saved workbook. vintage is the list's posting date at 00:00:00Z; empty for the years of the 1996-2020 zip. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Four Coincident Peak Calculations (NP9-83-M; the years before 2021 from the page's 1996-2020 zip), https://www.ercot.com/mktinfo/data_agg/4cp |
| License | public. ERCOT's terms of use (https://www.ercot.com/help/terms): raw data in public portions of the website may be used, reproduced and redistributed in compilations, charts and analyses. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_4cp_intervals.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Four Coincident Peak Calculations (NP9-83-M; the years before 2021 from the page's 1996-2020 zip). Via the Energy Research Warehouse (ERW), table `ercot_4cp_intervals`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:system in every row: ERCOT's whole system. Type: text. values: ercot:system (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-06-27T21:45:00Z, latest 2025-09-04T22:15:00Z; 28 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 64692.523772, highest 85636.884588; 28 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT15M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_4cp in every row: the four coincident peak calculation. Type: text. values: ercot_4cp (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ERCOT in every row, not a price node. Type: text. values: ERCOT (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP9-83-M (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/files/docs/2022/01/13/1996-2020_FourCoincidentPeakCalculations.zip, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1055377059, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1164129560, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=879528147, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=961277079 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-20T10:12:39Z, 2026-10-20T10:12:41Z, 2026-10-20T10:12:43Z, 2026-10-20T10:12:45Z, 2026-10-20T10:12:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: ERCOT's posting date of the workbook at 00:00:00Z; empty for the years of the 1996-2020 zip, which states none. Type: utc time. values: 2022-11-28T00:00:00Z, 2023-11-27T00:00:00Z, 2024-11-25T00:00:00Z, 2025-11-24T00:00:00Z (read 2026-11-20). |
| `x_year` | The year of the summer whose peaks the row is one of | none | Type: integer. values: 2018, 2019, 2020, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: never empty. |
| `x_month` | The month of the peak, YYYY-MM | none | Type: text. for example 2018-06, 2018-07, 2018-08; 28 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_interval_local` | The time ERCOT prints for the interval, read as the interval's end in Central prevailing time | none | Type: text. for example 2018-06-27 17:00, 2018-07-19 17:00, 2018-08-23 16:45; 28 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_published` | ERCOT's posting date of the workbook (the date part of the list's PublishDate) | none | Type: date. values: 2022-11-28, 2023-11-27, 2024-11-25, 2025-11-24 (read 2026-11-20). An empty cell: The years of the 1996-2020 zip, which states no posting date. |
| `x_document` | The file name of the workbook the row is read from | none | Type: text. values: ERCOTFourCoincidentPeakLoadCalculation2018.xlsx, ERCOTFourCoincidentPeakLoadCalculation2019.xlsx, ERCOTFourCoincidentPeakLoadCalculation2020.xlsx, rpt.00013037.0000000000000000.20221128.090923347.4CP20221128.xlsx, rpt.00013037.0000000000000000.20231127.102940992.4CP20231127.xlsx, rpt.00013037.0000000000000000.20241125.121105134.4CP20241125.xlsx, rpt.00013037.0000000000000000.20251124.083820245.4CP20251124.xlsx (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cp4_load_mw` | ERCOT's coincident peak load of the month: the Total row of its Four Coincident Peak Load Calculation, the sum of the load entities' load in the interval (DC tie exports, block load transfer exports and wholesale storage load excluded), MW | MW | 28 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_4cp_intervals.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
