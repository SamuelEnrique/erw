# `ercot_node_planned_generation`

One placed ERCOT resource node with the planned generation in its county, from ERCOT's active interconnection queue and EIA-860M's planned generators.

| | |
|---|---|
| Shape | entities (ercot family; tier source) |
| Keys | entity_id |
| Time | No time column; a snapshot computed from the tables held when the builder ran. |
| Span | 2026-10-23T10:20:32Z to 2026-10-23T10:20:32Z (snapshot) |
| Rows | 569 in the staged file; 569 in coverage.csv; 569 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T10:20:32Z to 2026-10-23T10:20:32Z (each row's retrieved_at); header: n/a |
| Revisions | Rewritten whole by each run of the builder from ercot_node_places, ercot_interconnection_queue and eia860m_planned_generators; no request is made. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree |
| Publishers | EIA; ERCOT |
| Source | Energy Research Warehouse (ERW), derived, The planned generation in a placed ERCOT node's county (docs/methods/ercot_node_planned_generation.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_planned_generation.md |
| License | ERCOT's (read 2 of license_reads.csv) and EIA's (public); the join is the ERW's. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_planned_generation.md |

## Cite

Energy Research Warehouse (ERW), derived. The planned generation in a placed ERCOT node's county (docs/methods/ercot_node_planned_generation.md). Via the Energy Research Warehouse (ERW), table `ercot_node_planned_generation`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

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
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_node_planned_generation (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_planned_generation.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T10:20:32Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_county` | The node's county, as ercot_node_places gives it | none | Type: text. for example ANDREWS, ANGELINA, ARCHER; 148 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_zone` | The node's load zone, as ercot_node_places gives it (COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST) | none | Type: text. values: COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST (read 2026-11-20). An empty cell: never empty. |
| `x_queue_projects` | The number of ERCOT's active interconnection queue projects in the node's county (not at the node) | count | Unit: count. Type: integer. values: 0, 1, 10, 11, 12, 13, 14, 15, 17, 19, 2, 20, 21, 22, 23, 25, 3, 36, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. |
| `x_queue_mw` | The capacity of those active queue projects, summed | MW | Unit: MW. Type: number. lowest 0.0, highest 16312.91; 139 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_queue_solar_mw` | Of that capacity, the solar projects' (the queue's fuel and technology beginning Solar), as the queue gives it | MW | Unit: MW. Type: number. lowest -53.3, highest 6534.3; 103 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_queue_wind_mw` | Of that capacity, the wind projects' (fuel and technology beginning Wind) | MW | Unit: MW. Type: number. lowest 0.0, highest 2287.88; 41 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_queue_storage_mw` | Of that capacity, the storage projects' (Other - Battery Energy Storage) | MW | Unit: MW. Type: number. lowest 0.0, highest 5280.63; 126 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_queue_gas_mw` | Of that capacity, the gas projects' (fuel and technology beginning Gas) | MW | Unit: MW. Type: number. lowest 0.0, highest 5886.29; 44 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_queue_other_mw` | Of that capacity, every other kind's | MW | Unit: MW. Type: number. values: 0.0, 1232.0, 132.0, 1320.0, 1336.52, 50.0, 79.63 (read 2026-11-20). An empty cell: never empty. |
| `x_queue_next_in_service` | The earliest proposed in-service date among those projects (the developers' dates; some fall before the table's day) | none | Type: date. earliest 2025-08-26, latest 2030-03-01; 100 distinct values (read 2026-11-20). An empty cell: No active queue project in the county. |
| `x_eia_planned_generators` | The number of EIA-860M's planned generators in the node's county (state TX) | count | Unit: count. Type: integer. values: 0, 1, 10, 11, 12, 13, 161, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. |
| `x_eia_planned_mw` | The nameplate capacity of those planned generators, summed | MW | Unit: MW. Type: number. lowest 0.0, highest 16147.3; 95 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_eia_solar_mw` | Of that capacity, EIA-860M's technology group solar | MW | Unit: MW. Type: number. lowest 0.0, highest 1609.6; 66 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_eia_wind_mw` | Of that capacity, EIA-860M's technology group wind | MW | Unit: MW. Type: number. values: 0.0, 110.4, 162.1, 200.0, 225.6, 265.0, 265.5, 276.0, 316.2, 355.5, 440.0, 500.0, 670.5 (read 2026-11-20). An empty cell: never empty. |
| `x_eia_storage_mw` | Of that capacity, EIA-860M's technology group storage | MW | Unit: MW. Type: number. lowest 0.0, highest 1385.9; 55 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_eia_natural_gas_mw` | Of that capacity, EIA-860M's technology group natural gas | MW | Unit: MW. Type: number. values: 0.0, 10.0, 11679.3, 121.8, 199.8, 2334.9, 43.4, 447.0, 5.0, 721.0 (read 2026-11-20). An empty cell: never empty. |
| `x_eia_nuclear_mw` | Of that capacity, EIA-860M's technology group nuclear | MW | Unit: MW. Type: number. values: 0.0, 4468.0 (read 2026-11-20). An empty cell: never empty. |
| `x_eia_petroleum_mw` | Of that capacity, EIA-860M's technology group petroleum | MW | Unit: MW. Type: number. values: 0.0, 9.9 (read 2026-11-20). An empty cell: never empty. |
| `x_eia_hydro_mw` | Of that capacity, EIA-860M's technology group hydro | MW | Unit: MW. Type: number. values: 0.0 (read 2026-11-20). An empty cell: never empty. |
| `x_eia_biomass_mw` | Of that capacity, EIA-860M's technology group biomass | MW | Unit: MW. Type: number. values: 0.0 (read 2026-11-20). An empty cell: never empty. |
| `x_eia_geothermal_mw` | Of that capacity, EIA-860M's technology group geothermal | MW | Unit: MW. Type: number. values: 0.0 (read 2026-11-20). An empty cell: never empty. |
| `x_eia_other_mw` | Of that capacity, EIA-860M's technology group other | MW | Unit: MW. Type: number. values: 0.0, 28.6, 9.9 (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_node_planned_generation.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
