# `ercot_interconnection_queue`

One position in ERCOT's Generation Interconnection Status (GIS) report, a project asking to connect generation or storage to ERCOT's grid.

| | |
|---|---|
| Shape | entities (ercot family; tier source) |
| Keys | entity_id |
| Time | No time column. Dates are ERCOT's, YYYY-MM-DD; vintage is the retrieval date. The table is a snapshot of the report as read on its retrieved_at. |
| Span | 2026-12-07T14:53:34Z to 2026-12-07T14:53:34Z (snapshot) |
| Rows | 1,747 in the staged file; 1,747 in coverage.csv; 1,747 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-07T14:53:34Z to 2026-12-07T14:53:34Z (each row's retrieved_at); header: Retrieved: 20261207T145333Z (UTC) by warehouse/connectors/iso_queues.py via gridstatus 0.36.0 Ercot.get_interconnection_queue |
| Revisions | A snapshot rewritten whole by each run (Mondays); earlier queues stay in the archive and the raw files. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261207T161138Z-github (2026-12-07T16:11:38Z) |
| Units | MW; degree |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Generation Interconnection Status (GIS) report, https://www.ercot.com/mp/data-products/data-product-details?id=PG7-200-ER |
| License | public (ISO public queue report). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_interconnection_queue.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Generation Interconnection Status (GIS) report. Via the Energy Research Warehouse (ERW), table `ercot_interconnection_queue`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: ercot_queue:<queue id>. Type: text. for example ercot_queue:15INR0064b, ercot_queue:16INR0049, ercot_queue:16INR0081; 1736 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example 18-ALPHA BESS, 18-BRAVO BESS, 2 Cedar Wind; 1736 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-TX in every row. Type: text. values: US-TX (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: ERCOT's requested capacity as gridstatus reads it (Capacity (MW)). Unit: MW. Type: number. lowest -53.3, highest 2992.0; 1206 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: active or completed; ERCOT's report lists no withdrawn positions. Type: text. values: active, completed (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The in-service date of a completed row where one is given. Type: date. earliest 2017-12-20, latest 2026-10-23; 96 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The interconnecting entity, filled on every row. Type: text. for example 174 Power Global Properties, 174 Power Global Properties, LLC, 180 Wind LLC; 1295 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:interconnection_queue (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1293955078 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-05T23:21:53Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The retrieval date (YYYY-MM-DD), not a publication date. Type: date. values: 2026-11-05 (read 2026-11-20). |
| `queue_id` | ERCOT's identifier of the interconnection request (INR number) | none | Type: text. for example 15INR0064b, 16INR0049, 16INR0081; 1736 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Queue ID. |
| `county` | The county of the project | none | Type: text. for example Anderson, Andrews, Angelina; 193 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: County. |
| `state` | The state of the project (TX) | none | Type: text. values: TX (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `poi` | The point of interconnection: the substation or line where the project would connect | none | Type: text. for example # 38900 Hidden Lakes - # 42015 PHR 138 KV, # 7044 Marion 345kV, # 79601 Stillman Substation 138 kV; 1386 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Interconnection Location. |
| `zone` | The zone of the project | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Empty in every row: ERCOT's report does not give it. The source's name: Zone. |
| `transmission_owner` | The transmission owner the project connects to | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Empty in every row: ERCOT's report does not give it. The source's name: Transmission Owner. |
| `fuel_technology` | The fuel and technology in ERCOT's words (Other - Battery Energy Storage, Solar - Photovoltaic Solar, Wind - Wind Turbine, Gas - Combined-Cycle and others) | none | Type: text. values: Fuel Oil - Other, Gas - Combined-Cycle, Gas - Combustion (gas) Turbine, but not part of a Combined-Cycle, Gas - Internal Combustion Engine, eg. Reciprocating, Gas - Steam Turbine other than Combined-Cycle, Hydrogen - Other, Nuclear - Steam Turbine other than Combined-Cycle, Other - Battery Energy Storage, Other - Other, Solar - Photovoltaic Solar, Water - Other, Wind - Wind Turbine (read 2026-11-20). An empty cell: ERCOT gives no generation type (one row). The source's name: Generation Type. |
| `iso_status` | The status as gridstatus reads ERCOT's report: Completed where the IA Signed day is filled (a signed interconnection agreement, not a plant in operation), else Active | none | Type: text. values: Active, Completed (read 2026-11-20). An empty cell: never empty. The source's name: Status (gridstatus). |
| `queue_date` | The date the request entered the queue | none | Type: date. earliest 2013-11-27, latest 2026-10-22; 411 distinct values (read 2026-11-20). An empty cell: ERCOT gives no queue date. The source's name: Queue Date. |
| `proposed_in_service_date` | The date the project proposes to begin operating | none | Type: date. earliest 2025-03-27, latest 2033-06-15; 526 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Proposed Completion Date. |
| `actual_in_service_date` | The date the project began operating (ERCOT's Approved for Synchronization date, as gridstatus copies it) | none | Type: date. earliest 2017-12-20, latest 2026-10-23; 100 distinct values (read 2026-11-20). An empty cell: No date given. The source's name: Actual Completion Date (gridstatus). |
| `withdrawn_date` | The date the request was withdrawn | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Empty in every row: ERCOT's report lists no withdrawn positions. The source's name: Withdrawn Date. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_interconnection_queue.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
