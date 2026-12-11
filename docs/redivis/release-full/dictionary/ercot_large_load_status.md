# `ercot_large_load_status`

One figure stated in words in one of ERCOT's monthly Large Load Interconnection Status Update reports.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the day on the report's first page at 00:00:00Z; the month the sentence names is in x_month_as_written. |
| Span | 2025-05-28T00:00:00Z to 2026-06-19T00:00:00Z (P1M) |
| Rows | 38 in the staged file; 38 in coverage.csv; 38 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-11T18:20:10Z to 2026-12-11T18:20:10Z (each row's retrieved_at); header: Retrieved: 20261211T182010Z (UTC) by warehouse/connectors/ercot_large_load_status.py |
| Revisions | Merged by (entity, variable, ts_utc); vintage is the report's date at 00:00:00Z. |
| Staged from | this machine's warehouse/output |
| Units | MW; count |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Large Load Interconnection Status Update (the Large Load Integration team's monthly report to TAC and the LLWG), https://www.ercot.com/committees/tac/llwg |
| License | public. ERCOT's terms (https://www.ercot.com/help/terms): "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_large_load_status.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Large Load Interconnection Status Update (the Large Load Integration team's monthly report to TAC and the LLWG). Via the Energy Research Warehouse (ERW), table `ercot_large_load_status`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:large_load in every row: ERCOT's large loads together. Type: text. values: ercot:large_load (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-05-28T00:00:00Z, 2025-07-30T00:00:00Z, 2025-08-27T00:00:00Z, 2025-10-17T00:00:00Z, 2025-11-19T00:00:00Z, 2026-01-21T00:00:00Z, 2026-02-25T00:00:00Z, 2026-03-13T00:00:00Z, 2026-03-26T00:00:00Z, 2026-04-24T00:00:00Z, 2026-05-21T00:00:00Z, 2026-06-19T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 137.0, highest 140000.0; 32 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:large_load_status_update (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/files/docs/2025/05/27/11.-LLWG-Report.zip#LLI Queue Status Update - 2025-5.pdf, https://www.ercot.com/files/docs/2025/07/29/12.-LLWG-Report.zip#LLI Queue Status Update - 2025-07-21.pdf, https://www.ercot.com/files/docs/2025/08/26/13.-LLWG-Report.zip#LLI Queue Status Update - 2025-08-27.pdf, https://www.ercot.com/files/docs/2025/10/21/11.-LLWG-Report.zip#October TAC Report.pptx, https://www.ercot.com/files/docs/2025/11/18/11-LLWG-Report.zip#November TAC Report.pdf, https://www.ercot.com/files/docs/2026/01/20/16.-Large-Load-Issues.zip#January TAC Report.pdf, https://www.ercot.com/files/docs/2026/03/05/February-TAC-Report.pdf, https://www.ercot.com/files/docs/2026/03/12/March-TAC-Report.pdf, https://www.ercot.com/files/docs/2026/03/27/March-TAC-Report-Updated_03262026.pptx, https://www.ercot.com/files/docs/2026/04/24/April-24-LLWG-Report_042426.pptx, https://www.ercot.com/files/docs/2026/05/21/May-21-LLWG-Report.pptx, https://www.ercot.com/files/docs/2026/06/18/June-19-LLWG-Report.pptx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T17:45:38Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The day on the report's first page at 00:00:00Z. Type: utc time. values: 2025-05-28T00:00:00Z, 2025-07-30T00:00:00Z, 2025-08-27T00:00:00Z, 2025-10-17T00:00:00Z, 2025-11-19T00:00:00Z, 2026-01-21T00:00:00Z, 2026-02-25T00:00:00Z, 2026-03-13T00:00:00Z, 2026-03-26T00:00:00Z, 2026-04-24T00:00:00Z, 2026-05-21T00:00:00Z, 2026-06-19T00:00:00Z (read 2026-11-20). |
| `x_month_as_written` | The month the report's sentence names, as ERCOT wrote it | none | Type: text. values: August 2025, February 2025, January 2025, July 2025, June 2026, March 2025, March 2026, May 2025, May 2026, November 2025, October 2025 (read 2026-11-20). An empty cell: The sentence names no month (the approved-to-energize and new-submission figures). |
| `x_document` | The file name of the report | none | Type: text. values: April-24-LLWG-Report_042426.pptx, February-TAC-Report.pdf, January TAC Report.pdf, June-19-LLWG-Report.pptx, LLI Queue Status Update - 2025-07-21.pdf, LLI Queue Status Update - 2025-08-27.pdf, LLI Queue Status Update - 2025-5.pdf, March-TAC-Report-Updated_03262026.pptx, March-TAC-Report.pdf, May-21-LLWG-Report.pptx, November TAC Report.pdf, October TAC Report.pptx (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `approved_to_energize_mw` | MW of large load that has received ERCOT's Approval to Energize | MW | 12 |
| `new_submissions_count` | New large load interconnection submissions ERCOT had recently received | count | 1 |
| `new_submissions_mw` | The approximate MW of those new submissions, by ERCOT's preliminary review | MW | 1 |
| `observed_nonsimultaneous_peak_mw` | The sum of each approved load's own highest consumption in the month: how much approved load ERCOT believes is operational, MW | MW | 12 |
| `observed_simultaneous_peak_mw` | The highest consumption of all the large loads together at one point in the month, MW | MW | 12 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_large_load_status.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
