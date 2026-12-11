# `doe_oe417_events`

One report of an electric emergency incident or disturbance in DOE's yearly summaries of Form DOE-417 (formerly OE-417), 2016 to 2025; DOE's summaries can list one event under several reports.

| | |
|---|---|
| Shape | events (doe family; tier source) |
| Keys | event_id |
| Time | No time column; event_date is the day the event began. Days and times in the x_ columns are local as printed (the summaries name no zone). |
| Span | 2016-01-04T00:00:00Z to 2025-12-30T00:00:00Z (event) |
| Rows | 3,313 in the staged file; 3,313 in coverage.csv; 3,313 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:15:05Z to 2026-10-23T18:15:16Z (each row's retrieved_at); header: Retrieved: 20261023T182108Z (UTC) by warehouse/connectors/doe_oe417.py; per row, retrieved_at and vintage (the file's Last-Modified) |
| Revisions | Built whole and replaced each run; a year's workbook already saved is reused, so a revision is not read until the raw file is gone. vintage is the workbooks' Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | U.S. Department of Energy (DOE) |
| Source | U.S. Department of Energy (DOE), Office of Cybersecurity, Energy Security, and Emergency Response (CESER), Electric Emergency Incident and Disturbance Reports (Form DOE-417): Annual Summaries, https://doe417.pnnl.gov/ |
| License | public (DOE: "Government information at DOE websites is in the public domain"; cite "U.S. Department of Energy, Form DOE-417"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/doe_oe417_events.md |

## Cite

U.S. Department of Energy (DOE). Office of Cybersecurity, Energy Security, and Emergency Response (CESER), Electric Emergency Incident and Disturbance Reports (Form DOE-417): Annual Summaries. Via the Energy Research Warehouse (ERW), table `doe_oe417_events`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: doe417:<year>-<row in the year's summary>. Type: text. for example doe417:2016-0001, doe417:2016-0002, doe417:2016-0003; 3313 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 2016-01-04, latest 2025-12-30; 1756 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: The first event type the summary lists, lower case with underscores; not_given where only the comment box's label is listed. Type: text. for example actual_physical_attack, actual_physical_attack_vandalism, actual_physical_event; 63 distinct values (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: The demand lost, where the summary prints a plain number. Unit: MW. Type: number. lowest 0.0, highest 160000.0; 357 distinct values (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: restored where a restoration day is printed, else empty. Type: text. values: restored (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: doe:oe417 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://doe417.pnnl.gov/summaries/2016_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2017_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2018_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2019_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2020_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2021_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2022_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2023_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2024_Annual_Summary.xlsx, https://doe417.pnnl.gov/summaries/2025_Annual_Summary.xlsx (read 2026-11-20). |
| `x_year` | The year of the summary the row is in | none | Type: integer. values: 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: never empty. |
| `x_row` | The row's number in the year's summary | none | Type: integer. lowest 1, highest 622; 622 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_begin_date` | The day the event began, as printed, local time | none | Type: date. earliest 2016-01-04, latest 2025-12-30; 1756 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_begin_time` | The time the event began, as printed, local time (HH:MM) | none | Type: text. for example 00:00, 00:01, 00:02; 1441 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_restoration_date` | The day service was restored, or the words as printed (as Unknown) | none | Type: text. for example - Unknown, 2016-01-05, 2016-01-11; 1648 distinct values (read 2026-11-20). An empty cell: The summary's cell is empty. |
| `x_restoration_time` | The time service was restored, as printed, local time | none | Type: text. for example - Unknown, 00:00, 00:01; 1273 distinct values (read 2026-11-20). An empty cell: The summary's cell is empty. |
| `x_area_affected` | The area affected, as printed (counties, states or utilities' areas) | none | Type: text. for example Ada County, Idaho, AitkinCounty, Minnesota, Alabama; 1366 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_nerc_region` | The NERC reliability region, as printed (not merged: RF and RFC both kept) | none | Type: text. for example FRCC, MPCC, MRO; 32 distinct values (read 2026-11-20). An empty cell: The summary prints no region: every row of 2024 and 2025, 9 of 2023 and 1 of 2016. |
| `x_alert_criteria` | The form's alert criteria the report met, as printed | none | Type: text. for example - 10. Suspected Physical Attack, Actual Physical Attack, Bulk Electric System Emergency resulting in voltage deviation on a Facility; A voltage deviation equal to or greater than 10 percent of nominal voltage sustained for greater than or equal to 15 continuous minutes.; 117 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_event_types` | Every event type the row lists, in order, lower case with underscores, joined by '; ' | none | Type: text. for example actual_physical_attack, actual_physical_attack_vandalism, actual_physical_event; 158 distinct values (read 2026-11-20). An empty cell: The row lists no type but the form's comment box label (36 rows of 2024 and 2025). |
| `x_event_type_as_published` | The event type cell's words as printed | none | Type: text. for example - Cyber event (information technology), - Failure at high voltage substation or switchyard, - Failure at high voltage substation or switchyard - Other; 211 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_demand_loss_mw_as_published` | The demand lost in MW as printed (a number, Unknown or other words) | none | Type: text. for example 0, 0.757, 1; 361 distinct values (read 2026-11-20). An empty cell: The summary's cell is empty. |
| `x_customers_affected_as_published` | The number of customers affected as printed | none | Type: text. for example 0, 1, 1,031; 830 distinct values (read 2026-11-20). An empty cell: The summary's cell is empty. |
| `x_customers_affected` | The number of customers affected, where printed as a plain number | count | Unit: count. Type: integer. lowest 0, highest 50000000; 786 distinct values (read 2026-11-20). An empty cell: Not printed as a plain number (Unknown, a range, words or empty). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:15:05Z, 2026-10-23T18:15:06Z, 2026-10-23T18:15:07Z, 2026-10-23T18:15:09Z, 2026-10-23T18:15:10Z, 2026-10-23T18:15:11Z, 2026-10-23T18:15:12Z, 2026-10-23T18:15:14Z, 2026-10-23T18:15:15Z, 2026-10-23T18:15:16Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbooks' Last-Modified time, UTC. Type: utc time. values: 2026-10-08T14:56:58Z (read 2026-11-20). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/doe_oe417_events.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
