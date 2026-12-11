# `doe_lng_export_applications`

One application to export natural gas (as LNG, CNG or CGL) in DOE's Summary of LNG Export Applications of the Lower 48 States, with its FTA and non-FTA parts.

| | |
|---|---|
| Shape | entities (doe family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the summary's date (as of 30 September 2026). |
| Span | 2026-10-23T18:41:41Z to 2026-10-23T18:41:41Z (snapshot) |
| Rows | 135 in the staged file; 135 in coverage.csv; 135 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:41:41Z to 2026-10-23T18:41:41Z (each row's retrieved_at); header: Retrieved: 20261023T184648Z (UTC) by warehouse/connectors/doe_lng_exports.py; the PDF retrieved 2026-10-23T18:41:41Z, last modified 2026-09-30T19:13:59Z |
| Revisions | A snapshot, written whole each run, so an application the Department drops leaves the table; no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | Bcf/d; MW; degree |
| Publishers | U.S. Department of Energy (DOE) |
| Source | U.S. Department of Energy (DOE), Summary of LNG Export Applications of the Lower 48 States (Hydrocarbons and Geothermal Energy Office), https://www.energy.gov/fecm/articles/summary-lng-export-applications-lower-48-states |
| License | public domain (DOE: "Government information at DOE websites is in the public domain"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/doe_lng_export_applications.md |

## Cite

U.S. Department of Energy (DOE). Summary of LNG Export Applications of the Lower 48 States (Hydrocarbons and Geothermal Energy Office). Via the Energy Research Warehouse (ERW), table `doe_lng_export_applications`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: doe_lng:<docket>, the row's FTA docket, else its non-FTA docket. Type: text. for example doe_lng:10-160-LNG, doe_lng:10-85-LNG, doe_lng:11-115-LNG; 135 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always project. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The applicant as printed. Type: text. for example Accel LNG Energy Llc, Advanced Energy Solutions, L.L.C., Air Flow North America Corp.; 112 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: The ERW's: active when either part is approved, planned when a part is under review or in abeyance and none approved, withdrawn otherwise. Type: text. values: active, planned, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The summary's date. Type: date. values: 2026-09-30 (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: doe:lng_export_applications (read 2026-11-20). |
| `x_section` | Which of the summary's three tables the row is in: lower48 (Lower-48 applications), canada_mexico (US gas exported as LNG from Canada and Mexico) or small_scale | none | Type: text. values: canada_mexico, lower48, small_scale (read 2026-11-20). An empty cell: never empty. |
| `x_quantity_as_published` | The quantity cell's text as printed | none | Type: text. for example 0.002 Bcf/d, 0.003 Bcf/d, 0.006 Bcf/d; 100 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_fta_bcfd` | The quantity applied for to export to free trade agreement (FTA) countries, billion cubic feet a day | Bcf/d | Unit: Bcf/d. Type: number. lowest 0.003, highest 5.13; 76 distinct values (read 2026-11-20). An empty cell: The application has no FTA part. |
| `x_non_fta_bcfd` | The quantity applied for to export to countries without a free trade agreement (non-FTA), billion cubic feet a day | Bcf/d | Unit: Bcf/d. Type: number. lowest 0.002, highest 5.13; 77 distinct values (read 2026-11-20). An empty cell: The application has no non-FTA part. |
| `x_fta_status` | The Department's status of the FTA part (Approved, Vacated, Under DOE Review, Withdrawn, Dismissed, n/a) | none | Type: text. values: Approved, Dismissed, Under DOE Review, Vacated, Withdrawn, n/a (read 2026-11-20). An empty cell: The summary prints no status (3 rows). |
| `x_fta_docket` | The FTA part's DOE docket number | none | Type: text. for example 10-160-LNG, 10-85-LNG, 11-115-LNG; 123 distinct values (read 2026-11-20). An empty cell: The application has no FTA docket. |
| `x_non_fta_status` | The Department's status of the non-FTA part (Approved, Approved (F), Under DOE Review, Withdrawn, Expired, Vacated, Vacated (F), Dismissed, In Abeyance, n/a) | none | Type: text. values: Approved, Approved (F), Dismissed, Expired, In Abeyance, Under DOE Review, Vacated, Vacated (F), Withdrawn, n/a (read 2026-11-20). An empty cell: The summary prints no status (1 row). |
| `x_non_fta_docket` | The non-FTA part's DOE docket number | none | Type: text. for example 10-111-LNG, 10-161-LNG, 11-128-LNG; 115 distinct values (read 2026-11-20). An empty cell: The application has no non-FTA docket. |
| `x_nepa_pending` | yes where the summary marks the application with its '*': waiting for its NEPA (environmental) review | none | Type: text. values: yes (read 2026-11-20). An empty cell: Not marked. |
| `x_footnotes` | The footnote markers printed beside the name, joined by ';' | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Every row: in this edition every marker is 7-point text, which the reader drops. |
| `x_as_of` | The date the summary is as of | none | Type: date. values: 2026-09-30 (read 2026-11-20). An empty cell: never empty. |
| `x_page` | The PDF page the row was read from | none | Type: integer. values: 1, 14, 15, 16, 2, 3, 4, 5, 6 (read 2026-11-20). An empty cell: never empty. |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.energy.gov/sites/default/files/2026-09/Summary%20of%20LNG%20Export%20Applications_9.30.26_1.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:41:41Z (read 2026-11-20). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/doe_lng_export_applications.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
