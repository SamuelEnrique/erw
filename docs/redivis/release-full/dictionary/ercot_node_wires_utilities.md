# `ercot_node_wires_utilities`

One placed ERCOT resource node with the wires utilities EIA-861 lists as serving its county, Texas's delivery-only companies named apart.

| | |
|---|---|
| Shape | entities (ercot family; tier source) |
| Keys | entity_id |
| Time | No time column; a snapshot computed from the tables held when the builder ran. vintage names the EIA-861 year. |
| Span | 2026-10-23T11:28:45Z to 2026-10-23T11:28:45Z (snapshot) |
| Rows | 569 in the staged file; 569 in coverage.csv; 569 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T11:28:45Z to 2026-10-23T11:28:45Z (each row's retrieved_at); header: n/a |
| Revisions | Rewritten whole by each run of the builder from ercot_node_places, utility_service_territories, eia861_delivery_only and eia861_utility_data; no request is made. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree |
| Publishers | EIA; ERCOT |
| Source | Energy Research Warehouse (ERW), derived, The wires utilities in a placed ERCOT node's county (docs/methods/ercot_node_wires_utilities.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_wires_utilities.md |
| License | EIA's (public) and ERCOT's (read 2 of license_reads.csv); the join is the ERW's. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_wires_utilities.md |

## Cite

Energy Research Warehouse (ERW), derived. The wires utilities in a placed ERCOT node's county (docs/methods/ercot_node_wires_utilities.md). Via the Energy Research Warehouse (ERW), table `ercot_node_wires_utilities`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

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
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_node_wires_utilities (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_node_wires_utilities.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T11:28:45Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The text 'EIA-861 <year>' (EIA-861 2025 in every row), the data year read, not a publication time. Type: text. values: EIA-861 2025 (read 2026-11-20). |
| `x_county` | The node's county, as ercot_node_places gives it | none | Type: text. for example ANDREWS, ANGELINA, ARCHER; 148 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_zone` | The node's load zone, as ercot_node_places gives it (COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST) | none | Type: text. values: COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST (read 2026-11-20). An empty cell: never empty. |
| `x_utilities_n` | The number of utilities EIA-861 lists as serving the node's county (state TX) | count | Unit: count. Type: integer. values: 1, 2, 3, 4, 5, 6, 7, 8 (read 2026-11-20). An empty cell: never empty. |
| `x_utilities` | Those utilities, each '<name> (<EIA utility number>)', sorted, joined by '; ' | none | Type: text. for example AEP Texas Central Company (3278); Bandera Electric Coop, Inc (1175); Medina Electric Coop, Inc (12268); Rio Grande Electric Coop, Inc (16057), AEP Texas Central Company (3278); Bluebonnet Electric Coop, Inc (1892); CenterPoint Energy (8901); City of Weimar - (TX) (20331); Fayette Electric Coop, Inc (6183); San Bernard Electric Coop, Inc (16638); Wharton County Elec Coop, Inc (20472), AEP Texas Central Company (3278); Bluebonnet Electric Coop, Inc (1892); City of Lockhart - (TX) (11119); City of Luling - (TX) (11316); Guadalupe Valley Elec Coop Inc (7752); Pedernales Electric Coop, Inc (14626); 139 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_delivery_only_n` | The number of delivery-only companies (wires companies that sell no power, as eia861_delivery_only holds them for Texas) among those utilities | count | Unit: count. Type: integer. values: 0, 1, 2, 3 (read 2026-11-20). An empty cell: never empty. |
| `x_delivery_only` | Those delivery-only companies, each '<name> (<EIA utility number>)', joined by '; ' | none | Type: text. values: AEP Texas Central Company (3278), AEP Texas Central Company (3278); CenterPoint Energy (8901), AEP Texas Central Company (3278); CenterPoint Energy (8901); Texas-New Mexico Power Co (40051), AEP Texas Central Company (3278); Nueces Electric Cooperative (13830), AEP Texas Central Company (3278); Oncor Electric Delivery Company LLC (44372), AEP Texas North Company (20404), AEP Texas North Company (20404); Oncor Electric Delivery Company LLC (44372), AEP Texas North Company (20404); Oncor Electric Delivery Company LLC (44372); Texas-New Mexico Power Co (40051), AEP Texas North Company (20404); Texas-New Mexico Power Co (40051), CenterPoint Energy (8901), CenterPoint Energy (8901); Texas-New Mexico Power Co (40051), Oncor Electric Delivery Company LLC (44372), Oncor Electric Delivery Company LLC (44372); Texas-New Mexico Power Co (40051), Texas-New Mexico Power Co (40051) (read 2026-11-20). An empty cell: No delivery-only company serves the county. |
| `x_outside_tre_n` | The number of those utilities whose EIA-861 utility data names a NERC region but not Texas RE (so part of the county is outside ERCOT's reliability region) | count | Unit: count. Type: integer. values: 0, 1, 2, 3, 4 (read 2026-11-20). An empty cell: never empty. |
| `x_outside_tre` | Those utilities outside Texas RE, each '<name> (<EIA utility number>)', joined by '; ' | none | Type: text. values: Bailey County Elec Coop Assn (1169); Deaf Smith Electric Coop, Inc (4939); Lamb County Electric Coop, Inc (10625); Southwestern Public Service Co (17718), Bailey County Elec Coop Assn (1169); Deaf Smith Electric Coop, Inc (4939); Southwestern Public Service Co (17718), Deaf Smith Electric Coop, Inc (4939); Rita Blanca Electric Coop, Inc (16063); Southwestern Public Service Co (17718), Deaf Smith Electric Coop, Inc (4939); Southwestern Public Service Co (17718), El Paso Electric Co (5701), Entergy Texas Inc. (55937), Greenbelt Electric Coop, Inc (7561), Greenbelt Electric Coop, Inc (7561); North Plains Electric Coop Inc (13757); Southwestern Public Service Co (17718), Greenbelt Electric Coop, Inc (7561); Southwestern Public Service Co (17718), Jasper-Newton Elec Coop, Inc (9668); Sam Houston Electric Coop Inc (16613), Lamb County Electric Coop, Inc (10625); Southwestern Public Service Co (17718), Rusk County Electric Coop, Inc (16461), Rusk County Electric Coop, Inc (16461); Upshur Rural Elec Coop Corp (19579), Southwestern Public Service Co (17718), Wood County Electric Coop, Inc (20927) (read 2026-11-20). An empty cell: No utility of the county is outside Texas RE. |
| `x_short_form_n` | The number of those utilities filing EIA's short form, whose utility data gives no region | count | Unit: count. Type: integer. values: 0, 1, 2, 3 (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_node_wires_utilities.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
