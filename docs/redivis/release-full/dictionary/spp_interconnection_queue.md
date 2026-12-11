# `spp_interconnection_queue`

One position in SPP's Generation Interconnection Queue summary, a project asking to connect generation or storage to SPP's grid.

| | |
|---|---|
| Shape | entities (spp family; tier source) |
| Keys | entity_id |
| Time | No time column. Dates are SPP's, YYYY-MM-DD; vintage is the retrieval day. The table is a snapshot of the queue as read on its retrieved_at. |
| Span | 2026-12-07T14:54:27Z to 2026-12-07T14:54:27Z (snapshot) |
| Rows | 3,081 in the staged file; 3,081 in coverage.csv; 3,081 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-07T14:54:27Z to 2026-12-07T14:54:27Z (each row's retrieved_at); header: Retrieved: 20261207T145333Z (UTC) by warehouse/connectors/iso_queues.py via gridstatus 0.36.0 SPP.get_interconnection_queue |
| Revisions | A snapshot rewritten whole by each run (Mondays); earlier snapshots stay in the raw files and the archive. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261207T161138Z-github (2026-12-07T16:11:38Z) |
| Units | MW; degree |
| Publishers | SPP |
| Source | Southwest Power Pool (SPP), Generation Interconnection Queue summary, https://opsportal.spp.org/Studies/GIActive |
| License | public (ISO public queue report). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/spp_interconnection_queue.md |

## Cite

Southwest Power Pool (SPP). Generation Interconnection Queue summary. Via the Energy Research Warehouse (ERW), table `spp_interconnection_queue`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: spp_queue:<GEN number>. Type: text. for example spp_queue:2017-G2, spp_queue:2018-G6, spp_queue:2019-G1; 3079 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: project in every row. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: Empty in every row. Type: empty. no cell holds a value (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> from SPP's state; empty where no single two-letter state is given (one row has TX/OK). Type: text. values: US-AR, US-AZ, US-CO, US-IA, US-KS, US-LA, US-MN, US-MO, US-MT, US-ND, US-NE, US-NM, US-OK, US-SD, US-TX, US-WY (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: SPP's requested capacity as gridstatus reads it. Unit: MW. Type: number. lowest 0.0, highest 4000.0; 642 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: active, withdrawn, completed or suspended, mapped from SPP's status (IA FULLY EXECUTED/ON SUSPENSION is suspended); empty on 34 rows with no status in SPP's file. Type: text. values: active, completed, suspended, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The withdrawn date of a withdrawn row, the commercial operation date of a completed row where given. Type: date. earliest 2002-01-01, latest 2026-10-19; 749 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: Empty in every row. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: spp:interconnection_queue (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://opsportal.spp.org/Studies/GenerateSummaryCSV (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-05T23:22:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The retrieval day (YYYY-MM-DD), not a date SPP prints. Type: date. values: 2026-11-05 (read 2026-11-20). |
| `queue_id` | SPP's GEN number of the request (2019-G1, GEN-2023-172 and others) | none | Type: text. for example 2017-G2, 2018-G6, 2019-G1; 3079 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Queue ID. |
| `county` | The county or place of the project as SPP writes it | none | Type: text. for example 8 Sites, Aberdeen, Abernathy; 949 distinct values (read 2026-11-20). An empty cell: SPP gives no county. The source's name: County. |
| `state` | The state of the project as SPP writes it (a two-letter code, or a pair such as TX/OK) | none | Type: text. values: AR, AZ, CO, IA, KS, LA, MN, MO, MT, ND, NE, NM, OK, SD, TX, TX/OK, WY (read 2026-11-20). An empty cell: SPP gives no state. The source's name: State. |
| `poi` | The point of interconnection: the substation or line where the project would connect | none | Type: text. for example 115 kV Fort Dodge Substation, 115kV Monolith Substation, 115kV North Fort Dodge Substation; 1885 distinct values (read 2026-11-20). An empty cell: SPP gives no location. The source's name: Interconnection Location. |
| `zone` | The zone of the project | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Empty in every row: SPP's file does not give it. The source's name: Zone. |
| `transmission_owner` | The transmission owner the project connects to, SPP's code (SPS, OGE, AEP, NPPD, WERE and others) | none | Type: text. for example AECC, AECI, AEP; 74 distinct values (read 2026-11-20). An empty cell: SPP gives none. The source's name: Transmission Owner. |
| `fuel_technology` | The project's generation type in SPP's words (Wind, Solar, Battery/Storage, Hybrid - Solar/Storage, Thermal - Gas and others, some under two spellings) | none | Type: text. for example Battery/Storage, Battery/Storage - Battery, Hybrid; 44 distinct values (read 2026-11-20). An empty cell: SPP gives no type. The source's name: Generation Type. |
| `iso_status` | SPP's own status of the request, its Status (Original) text (DISIS STAGE, IA PENDING, IA FULLY EXECUTED/COMMERCIAL OPERATION, WITHDRAWN and others) | none | Type: text. values: DISIS STAGE, FACILITY STUDY STAGE, IA FULLY EXECUTED/COMMERCIAL OPERATION, IA FULLY EXECUTED/ON SCHEDULE, IA FULLY EXECUTED/ON SUSPENSION, IA PENDING, ICS, SPECIAL STUDY, TERMINATED, WITHDRAWN (read 2026-11-20). An empty cell: No status in SPP's file (affected-system requests). The source's name: Status (Original). |
| `queue_date` | The date the request entered the queue | none | Type: date. earliest 1999-09-20, latest 2026-09-09; 916 distinct values (read 2026-11-20). An empty cell: SPP gives no queue date. The source's name: Queue Date. |
| `proposed_in_service_date` | The date the project proposes to begin operating | none | Type: date. earliest 2002-01-01, latest 2035-02-01; 582 distinct values (read 2026-11-20). An empty cell: SPP gives no date. The source's name: Proposed Completion Date. |
| `actual_in_service_date` | SPP's Commercial Operation Date, which equals proposed_in_service_date on every row (not a completed project's date; some lie in the future) | none | Type: date. earliest 2002-01-01, latest 2035-02-01; 582 distinct values (read 2026-11-20). An empty cell: SPP gives no date. The source's name: Commercial Operation Date. |
| `withdrawn_date` | The date the request was withdrawn | none | Type: date. earliest 2002-03-04, latest 2026-10-19; 534 distinct values (read 2026-11-20). An empty cell: Not withdrawn, or withdrawn with no date given. The source's name: Withdrawn Date. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/spp_interconnection_queue.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
