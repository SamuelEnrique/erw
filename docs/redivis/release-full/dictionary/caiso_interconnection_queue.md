# `caiso_interconnection_queue`

One position in CAISO's Public Queue Report, a project asking to connect generation or storage to CAISO's grid.

| | |
|---|---|
| Shape | entities (caiso family; tier source) |
| Keys | entity_id |
| Time | No time column. Dates are CAISO's, YYYY-MM-DD; vintage is the retrieval day. The table is a snapshot of the report as read on its retrieved_at. |
| Span | 2026-12-07T14:53:35Z to 2026-12-07T14:53:35Z (snapshot) |
| Rows | 2,278 in the staged file; 2,278 in coverage.csv; 2,278 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-07T14:53:35Z to 2026-12-07T14:53:35Z (each row's retrieved_at); header: Retrieved: 20261207T145333Z (UTC) by warehouse/connectors/iso_queues.py via gridstatus 0.36.0 CAISO.get_interconnection_queue |
| Revisions | A snapshot rewritten whole by each run (Mondays); earlier snapshots stay in the raw files and the archive. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261207T161138Z-github (2026-12-07T16:11:38Z) |
| Units | MW; degree |
| Publishers | CAISO |
| Source | California Independent System Operator (CAISO), Public Queue Report, http://www.caiso.com/PublishedDocuments/PublicQueueReport.xlsx |
| License | public (ISO public queue report). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_interconnection_queue.md |

## Cite

California Independent System Operator (CAISO). Public Queue Report. Via the Energy Research Warehouse (ERW), table `caiso_interconnection_queue`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: caiso_queue:<queue id>. Type: text. for example caiso_queue:10, caiso_queue:100, caiso_queue:1000; 2278 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: project in every row. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example 20 MW SOLAR PROJECT #1, 819 HANFORD SOLAR I, ACACIA; 2270 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for any two-letter state CAISO gives, so CAISO's MX (Mexico) gives US-MX on 18 rows; empty where no state is given. Type: text. values: US-AZ, US-CA, US-ID, US-NM, US-NV, US-WY (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Empty in every row. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Empty in every row. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: CAISO's requested capacity as gridstatus reads it. Unit: MW. Type: number. lowest 0.0, highest 3200.0; 535 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: active, withdrawn or completed, mapped one to one from iso_status; no suspended status. Type: text. values: active, completed, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The withdrawn date of a withdrawn row, the in-service date of a completed row where given; empty on every active row. Type: date. earliest 2005-09-30, latest 2026-10-06; 1057 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: Empty in every row. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:interconnection_queue (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.caiso.com/documents/publicqueuereport.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-05T23:21:54Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The retrieval day (YYYY-MM-DD), not a date CAISO prints. Type: date. values: 2026-11-05 (read 2026-11-20). |
| `queue_id` | CAISO's queue position number of the request | none | Type: text. for example 10, 100, 1000; 2278 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Queue ID. |
| `county` | The county of the project as CAISO writes it | none | Type: text. for example ALAMEDA, ALAMEDA COUNTY, AMADOR; 100 distinct values (read 2026-11-20). An empty cell: CAISO gives no county. The source's name: County. |
| `state` | The state of the project as CAISO writes it (a two-letter code; MX for Mexico) | none | Type: text. values: AZ, CA, ID, MX, NM, NV, WY (read 2026-11-20). An empty cell: CAISO gives no state. The source's name: State. |
| `poi` | The point of interconnection: the substation or line where the project would connect | none | Type: text. for example 0.2 miles from Monsrate Tap on the Monsrate Tap-Pala 69 kV line, 0.2-mile from Moro hill tap on the Moro Hill Tap - Monserate 69 kV line, 115 KV Panoche Sub; 1661 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Interconnection Location. |
| `zone` | The zone of the project | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Empty in every row: CAISO's report does not give it. The source's name: Zone. |
| `transmission_owner` | The transmission owner the project connects to, CAISO's code (PGAE, SCE, SDGE, GLW, VEA and others) | none | Type: text. values: DCRT, DSLK, GLW, IID, PGAE, SCE, SDGE, VEA (read 2026-11-20). An empty cell: CAISO gives none (2 rows). The source's name: Transmission Owner. |
| `fuel_technology` | The project's generation type in CAISO's words (Photovoltaic, Storage, Wind Turbine, Steam Turbine, combinations and others) | none | Type: text. for example Cogeneration, Combined Cycle, Combined Cycle + Combined Cycle; 41 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Generation Type. |
| `iso_status` | CAISO's own status of the request (ACTIVE, WITHDRAWN, COMPLETED) | none | Type: text. values: ACTIVE, COMPLETED, WITHDRAWN (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `queue_date` | The date the request entered the queue | none | Type: date. earliest 1999-11-01, latest 2023-03-02; 411 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Queue Date. |
| `proposed_in_service_date` | The date the project proposes to begin operating | none | Type: date. earliest 2005-12-08, latest 2036-05-05; 723 distinct values (read 2026-11-20). An empty cell: CAISO gives no proposed date. The source's name: Proposed Completion Date. |
| `actual_in_service_date` | The date the project began operating | none | Type: date. earliest 2005-09-30, latest 2026-09-14; 204 distinct values (read 2026-11-20). An empty cell: Not in service, or no date given. The source's name: Actual Completion Date (gridstatus). |
| `withdrawn_date` | The date the request was withdrawn | none | Type: date. earliest 2006-01-11, latest 2026-10-06; 888 distinct values (read 2026-11-20). An empty cell: Not withdrawn, or withdrawn with no date given. The source's name: Withdrawn Date. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_interconnection_queue.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
