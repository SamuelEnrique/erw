# `ercot_node_transmission`

One placed ERCOT resource node with the transmission project phases of ERCOT's TPIT workbook (Transmission Project and Information Tracking) that start or end in its county.

| | |
|---|---|
| Shape | entities (ercot family; tier source) |
| Keys | entity_id |
| Time | No time column; a snapshot computed from the tables held when the builder ran. x_tpit_edition names the TPIT edition read. |
| Span | 2026-11-06T05:23:43Z to 2026-11-06T05:23:43Z (snapshot) |
| Rows | 569 in the staged file; 569 in coverage.csv; 569 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-06T05:23:43Z to 2026-11-06T05:23:43Z (each row's retrieved_at); header: n/a |
| Revisions | Rewritten whole by each run of the builder from ercot_node_places and ercot_transmission_projects; no request is made. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree; kV; miles |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT's TPIT projects by a resource node's county (docs/methods/ercot_node_transmission.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_transmission.md |
| License | ERCOT's (its terms, read 2 of license_reads.csv, allow it); the join is the ERW's. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_transmission.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT's TPIT projects by a resource node's county (docs/methods/ercot_node_transmission.md). Via the Energy Research Warehouse (ERW), table `ercot_node_transmission`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: ercot_node:<settlement point>, the same ids as ercot_node_places. Type: text. for example ercot_node:7RNCHSLR_ALL, ercot_node:A4_DGR1_RN, ercot_node:A4_DGR2_RN; 569 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: generator in every row. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The settlement point. Type: text. for example 7RNCHSLR_ALL, A4_DGR1_RN, A4_DGR2_RN; 569 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-TX in every row. Type: text. values: US-TX (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_node_transmission (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_transmission.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-06T05:23:43Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_county` | The node's county, as ercot_node_places gives it | none | Type: text. for example ANDREWS, ANGELINA, ARCHER; 148 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_zone` | The node's load zone, as ercot_node_places gives it (COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST) | none | Type: text. values: COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST (read 2026-11-20). An empty cell: never empty. |
| `x_phases_future` | TPIT project phases on the Future sheet whose start or end county is the node's county | count | Unit: count. Type: integer. lowest 0, highest 109; 33 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_phases_planned` | TPIT project phases on the Planned sheet whose start or end county is the node's county | count | Unit: count. Type: integer. values: 0, 1, 12, 2, 3, 4, 44, 5, 6, 7 (read 2026-11-20). An empty cell: never empty. |
| `x_phases_completed` | TPIT project phases on the Completed sheet whose start or end county is the node's county | count | Unit: count. Type: integer. values: 0, 1, 12, 13, 2, 3, 39, 4, 5, 6, 7 (read 2026-11-20). An empty cell: never empty. |
| `x_phases_cancelled` | TPIT project phases on the Cancelled sheet whose start or end county is the node's county | count | Unit: count. Type: integer. values: 0, 1, 2, 3, 4, 5, 6, 7, 8 (read 2026-11-20). An empty cell: never empty. |
| `x_open_projects` | Distinct TPIT project numbers among the future and planned phases touching the county | count | Unit: count. Type: integer. lowest 0, highest 153; 38 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_open_new_circuit_miles` | New circuit miles of those future and planned phases, summed | miles | Unit: miles. Type: number. lowest 0.0, highest 685.67; 82 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_open_upgraded_circuit_miles` | Upgraded circuit miles of those future and planned phases, summed | miles | Unit: miles. Type: number. lowest 0.0, highest 424.18; 115 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_open_max_kv` | The highest voltage among those future and planned phases | kV | Unit: kV. Type: integer. values: 138, 345, 69, 765 (read 2026-11-20). An empty cell: No future or planned phase touches the county. |
| `x_open_next_in_service` | The earliest projected in-service date among those future and planned phases (the owners' dates; some fall before the table's day) | none | Type: date. earliest 2025-05-01, latest 2031-06-01; 78 distinct values (read 2026-11-20). An empty cell: No future or planned phase touches the county. |
| `x_tpit_edition` | The TPIT workbook's title line, naming the edition read | none | Type: text. values: OCTOBER BASE FOR TRANSMISSION OWNER SUBMISSION FILE - TRANSMISSION PROJECT INFORMATION TRACKING (TPIT) FUTURE PROJECTS AS OF 10/1/2026 (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_node_transmission.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
