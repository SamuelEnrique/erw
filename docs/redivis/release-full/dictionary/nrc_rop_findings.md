# `nrc_rop_findings`

One inspection finding or violation the NRC issued at an operating reactor site under its Reactor Oversight Process.

| | |
|---|---|
| Shape | events (nrc family; tier source) |
| Keys | event_id |
| Time | event_date is the issue date (a date). |
| Span | 1999-07-29T00:00:00Z to 2025-05-12T00:00:00Z (event) |
| Rows | 18,240 in the staged file; 18,240 in coverage.csv; 18,240 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:29:36Z to 2026-10-24T01:29:36Z (each row's retrieved_at); header: Retrieved: 20261024T023813Z (UTC) by warehouse/connectors/nrc_rop_findings.py; the workbook retrieved 2026-10-24T01:29:36Z |
| Revisions | A snapshot, written whole by each run from the NRC's workbook (updated at the same address). |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | NRC |
| Source | U.S. Nuclear Regulatory Commission (NRC), NRC Data: Reactor Oversight Process findings and violations, https://www.nrc.gov/documents-reports/nrc-data |
| License | the NRC's (see license_verdicts.csv). Cite the U.S. Nuclear Regulatory Commission. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nrc_rop_findings.md |

## Cite

U.S. Nuclear Regulatory Commission (NRC). NRC Data: Reactor Oversight Process findings and violations. Via the Energy Research Warehouse (ERW), table `nrc_rop_findings`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: nrc_rop:<first 14 hex digits of a SHA-1 hash of docket, report number, issue date, procedure, title, type and cornerstone attribute>. Type: text. for example nrc_rop:000222b5adbf9c, nrc_rop:0003eb1212b4b0, nrc_rop:0005c1f6beeec2; more than 5000 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 1999-07-29, latest 2025-05-12; 3630 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: The NRC's type in lower case: ncv (non-cited violation), fin (finding), vio (violation), nov (notice of violation), ncviv and noviv (the same at severity IV), av (apparent violation). Type: text. values: av, fin, ncv, ncviv, nov, noviv, vio (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: The site as the NRC names it. Type: text. for example Arkansas Nuclear One, Beaver Valley, Braidwood; 66 distinct values (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: nrc_reactor:<docket>. Type: text. for example nrc_reactor:05000206, nrc_reactor:05000219, nrc_reactor:05000220; 108 distinct values (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: The significance color in lower case: green, white, yellow, red, greater than green. Type: text. values: greater than green, green, red, white, yellow (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nrc:rop_findings_violations (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.nrc.gov/sites/default/files/doc_library/cdn/data/reactors/operating/dataset/findings-violations.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:29:36Z (read 2026-11-20). |
| `x_procedure` | The NRC inspection procedure the finding came from | none | Type: text. for example 2201/004, 2515/140, 2515/148; 148 distinct values (read 2026-11-20). An empty cell: The NRC gives none (1 row). The source's name: Procedure. |
| `x_report_number` | The inspection report number | none | Type: integer. lowest 1999003, highest 2025420; 613 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Report Number. |
| `x_cornerstone` | The Reactor Oversight Process cornerstone the finding falls under (Mitigating Systems, Initiating Events, Security, Barrier Integrity and the others) | none | Type: text. values: Barrier Integrity, Emergency Preparedness, Initiating Events, Misc, Mitigating Systems, Occupational Radiation Safety, Public Radiation Safety, Security (read 2026-11-20). An empty cell: never empty. The source's name: Cornerstone. |
| `x_cornerstone_code` | The cornerstone's code (MS, IE, SEC, BI, ORS, EP, PRS, Misc) | none | Type: text. values: BI, EP, IE, MS, Misc, ORS, PRS, SEC (read 2026-11-20). An empty cell: never empty. The source's name: CornerstoneCode. |
| `x_title` | The finding's title | none | Type: text. for example "1A" PSW Pump High Vibration Failure, "A" CONTROL ROOM VENTILATION (CRV) TRIPPED DUE TO DIFFERENTIAL PRESSURE SWITCH SETPOINT DRIFT., "A" ESW Pump Power Supply Cables Submerged in Water; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Title. |
| `x_site_code` | The NRC's code of the site | none | Type: text. for example ANO, BF, BRAI; 66 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Site Code. |
| `x_cross_cutting_aspect` | The cross-cutting aspect the NRC assigns, code and words (H.1 - Resources and the like); None or N where none | none | Type: text. values: H.1 - Resources, H.10 - Bases for Decisions, H.11 - Challenge the Unknown, H.12 - Avoid Complacency, H.13 - Consistent Process, H.14 - Conservative Bias, H.2 - Field Presence, H.3 - Change Management, H.4 - Teamwork, H.5 - Work Management, H.6 - Design Margins, H.7 - Documentation, H.8 - Procedure Adherence, H.9 - Training, N, None, P.1 - Identification, P.2 - Evaluation, P.3 - Resolution, P.4 - Trending, P.5 - Operating Experience, P.6 - Self-Assessment, S.1 - SCWE Policy, U, X.12 - Accountability for Decisions (read 2026-11-20). An empty cell: never empty. The source's name: CrossCuttingAspect. |
| `x_cross_cutting_area` | The cross-cutting area code as the NRC prints it (H, P, N, U, S, X) | none | Type: text. values: H, N, P, S, U, X (read 2026-11-20). An empty cell: never empty. The source's name: CrossCutting Area. |
| `x_identified_by` | Who identified the finding: NRC - Identified or Self - Revealed | none | Type: text. values: NRC - Identified, Self - Revealed (read 2026-11-20). An empty cell: The NRC gives none (4 rows). The source's name: Idby. |
| `x_region` | The NRC region (1 to 4) of the site | none | Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: never empty. The source's name: Region. |
| `x_accession` | The ADAMS (NRC document library) accession number of the report, as printed; some hold a note instead | none | Type: text. for example M22217A111, ML000000000, ML003690419; more than 5000 distinct values (read 2026-11-20). An empty cell: The NRC gives none. The source's name: Accession Number. |
| `x_traditional_enforcement` | Whether the item is handled under traditional enforcement (True or False) | none | Type: boolean. values: False, True (read 2026-11-20). An empty cell: never empty. The source's name: IsTraditionalEnforcement. |
| `x_severity` | The item's severity level (III, IV, V), or None | none | Type: text. values: III, IV, None, V (read 2026-11-20). An empty cell: never empty. The source's name: Item Severity Type Code. |
| `x_cornerstone_attribute` | The cornerstone attribute (Equipment Performance, Design Control, Human Performance and the others), or None | none | Type: text. values: Access Authorization, Access Control, Cladding Performance, Configuration Control, Cyber Security, Design Control, ERO Performance, ERO Readiness, Equipment Performance, Facilities and Equipment, Human Performance, Material Control and Accounting, None, Offsite EP, Physical Protection System, Plant Facilities/Equipment and Instrumentation, Procedure Quality, Program & Process, Protection Against External Factors, Protection of Safeguards Information, RCS Equipment and Barrier Performance, Response to Contingency Events, SSC Performance, SSC and Barrier Performance (read 2026-11-20). An empty cell: never empty. The source's name: Cornerstone Attribute Type. |
| `x_year` | The NRC's year of the finding (the year of event_date in every row) | none | Type: integer. lowest 1999, highest 2025; 27 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Year. |
| `x_quarter` | The NRC's quarter of the finding (1 to 4) | none | Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: never empty. The source's name: Quarter. |
| `x_link` | The NRC's link to the report (https://www.nrc.gov/docs/ and the accession), as printed; some hold a space or tab | none | Type: text. for example https://www.nrc.gov/docs/, https://www.nrc.gov/docs/ ML24093A260, https://www.nrc.gov/docs/ ML22286A160; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty (bare https://www.nrc.gov/docs/ where no accession is given). The source's name: Link. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nrc_rop_findings.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
