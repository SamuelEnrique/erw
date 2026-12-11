# `ercot_node_places`

One ERCOT resource node (a settlement point where a generating or storage resource is settled) placed in a county and load zone by the CDR units at its station.

| | |
|---|---|
| Shape | entities (ercot family; tier source) |
| Keys | entity_id |
| Time | No time column; a snapshot computed from the tables held when the builder ran. |
| Span | 2026-10-23T06:46:36Z to 2026-10-23T06:46:36Z (snapshot) |
| Rows | 569 in the staged file; 569 in coverage.csv; 569 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T06:46:36Z to 2026-10-23T06:46:36Z (each row's retrieved_at); header: n/a |
| Revisions | Rebuilt whole from node_basis_daily and ercot_cdr_units by each run of the builder; no request is made. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT's resource nodes with the county and zone of their CDR units (docs/methods/ercot_node_places.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_places.md |
| License | ERCOT's (its terms, read 2 of license_reads.csv, allow it); the match is the ERW's. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_places.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT's resource nodes with the county and zone of their CDR units (docs/methods/ercot_node_places.md). Via the Energy Research Warehouse (ERW), table `ercot_node_places`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: ercot_node:<settlement point>. Type: text. for example ercot_node:7RNCHSLR_ALL, ercot_node:A4_DGR1_RN, ercot_node:A4_DGR2_RN; 569 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: generator: the resource ERCOT settles at the node. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The settlement point's name. Type: text. for example 7RNCHSLR_ALL, A4_DGR1_RN, A4_DGR2_RN; 569 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-TX in every row. Type: text. values: US-TX (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_node_places (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_places.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T06:46:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_station` | The settlement point's name up to the first underscore, the station code (7RNCHSLR_ALL gives 7RNCHSLR) | none | Type: text. for example 7RNCHSLR, A4, ADL; 496 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_county` | The county ERCOT's CDR gives every unit at that station | none | Type: text. for example ANDREWS, ANGELINA, ARCHER; 148 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_zone` | The load zone ERCOT's CDR gives every unit at that station (COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST) | none | Type: text. values: COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST (read 2026-11-20). An empty cell: never empty. |
| `x_class` | The node's class in node_basis_daily (gas, wind, solar, storage, mixed, other) | none | Type: text. values: gas, mixed, other, solar, storage, wind (read 2026-11-20). An empty cell: never empty. |
| `x_resource_type` | ERCOT's resource type of the node as node_basis_daily holds it (CCGT90, CLLIG, DSL and others) | none | Type: text. for example CCGT90, CCLE90, CLLIG; 26 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_cdr_units` | The CDR units matched to the station, joined with ; | none | Type: text. for example 7RNCHSLR_UNIT1;7RNCHSLR_UNIT2;7RNCHSLR_UNIT3, A4_DGR1;A4_DGR2, ADL_SOLAR1; 496 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_cdr_units_n` | The number of CDR units matched | count | Unit: count. Type: integer. values: 1, 10, 12, 17, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_node_places.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
