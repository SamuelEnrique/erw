# `hifld_transmission_lines`

One electric transmission line of 230 kV and above in HIFLD's Electric Power Transmission Lines layer.

| | |
|---|---|
| Shape | entities (other_sources family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is HIFLD's SOURCEDATE of the line (a date); the table is a snapshot as read on its retrieved_at. |
| Span | 2026-11-20T02:48:53Z to 2026-11-20T02:48:53Z (snapshot) |
| Rows | 10,692 in the staged file; 10,692 in coverage.csv; 10,692 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-20T02:48:53Z to 2026-11-20T02:48:53Z (each row's retrieved_at); header: Retrieved: 20261120T024853Z (UTC) by warehouse/connectors/hifld_lines.py get; built 20261120T030904Z (UTC) by its build |
| Revisions | One row a line, rewritten whole as one snapshot by each build; vintage holds HIFLD's source date. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; kV; km |
| Publishers | Homeland Infrastructure Foundation-Level Data (HIFLD), served by Penn State PASDA |
| Source | Homeland Infrastructure Foundation-Level Data (HIFLD), served by Penn State PASDA, Electric Power Transmission Lines, HIFLD open data layer, PASDA map service HIFLD_FEMA layer 178, https://mapservices.pasda.psu.edu/server/rest/services/pasda/HIFLD_FEMA/MapServer/178 |
| License | public (HIFLD's metadata: public use; PASDA: free public access) ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/map_layers.md |

## Cite

Homeland Infrastructure Foundation-Level Data (HIFLD), served by Penn State PASDA. Electric Power Transmission Lines, HIFLD open data layer, PASDA map service HIFLD_FEMA layer 178. Via the Energy Research Warehouse (ERW), table `hifld_transmission_lines`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: hifld:transmission_line:<HIFLD ID>. Type: text. for example hifld:transmission_line:100019, hifld:transmission_line:100024, hifld:transmission_line:100029; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: transmission_line on every row. Type: text. values: transmission_line (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: <SUB_1> to <SUB_2> where HIFLD names both ends, else empty. Type: text. for example 11TH AVENUE to STADIUM, 137TH AVENUE to NEWTON, 137TH AVENUE to UNKNOWN177419; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: a line crosses states. Type: empty. no cell holds a value (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: The line's midpoint. Unit: degree. Type: number. lowest 17.94672, highest 61.43109; more than 5000 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: The line's midpoint. Unit: degree. Type: number. lowest -150.54138, highest -65.85667; more than 5000 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled: HIFLD gives no capacity. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: operating for HIFLD's IN SERVICE, under_construction for UNDER CONSTRUCTION, else empty (HIFLD's word in x_status). Type: text. values: operating, under_construction (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: HIFLD's OWNER as printed; empty where HIFLD prints NOT AVAILABLE. Type: text. for example AEP, AEP TEXAS CENTRAL, AEP TEXAS CENTRAL CO.; 294 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: hifld:transmission_lines (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://mapservices.pasda.psu.edu/server/rest/services/pasda/HIFLD_FEMA/MapServer/178 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-20T02:48:53Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: HIFLD's SOURCEDATE, a date (YYYY-MM-DD). Type: date. earliest 1996-01-01, latest 2024-09-26; 752 distinct values (read 2026-11-20). |
| `x_hifld_id` | HIFLD's ID of the line | none | Type: integer. lowest 100019, highest 400541; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: ID. |
| `x_voltage_kv` | The line's voltage as HIFLD prints it | kV | Unit: kV. Type: integer. values: 1000, 230, 232, 236, 238, 240, 245, 250, 273, 275, 287, 345, 348, 400, 450, 500, 765 (read 2026-11-20). An empty cell: never empty (a code below zero would be left blank). The source's name: VOLTAGE. |
| `x_volt_class` | HIFLD's voltage class: a kV range (220-287, 345, 500, 735 AND ABOVE) or DC | none | Type: text. values: 220-287, 345, 500, 735 AND ABOVE, DC (read 2026-11-20). An empty cell: never empty. The source's name: VOLT_CLASS. |
| `x_type` | HIFLD's line type: AC or DC, overhead or underground, as printed | none | Type: text. values: AC; OVERHEAD, AC; UNDERGROUND, DC; OVERHEAD, OVERHEAD (read 2026-11-20). An empty cell: HIFLD prints NOT AVAILABLE or nothing. The source's name: TYPE. |
| `x_inferred` | HIFLD's INFERRED: whether the line's VOLTAGE and/or VOLT_CLASS were inferred (Y) or not (N); an inferred voltage was populated from an indirect source, by identifying substation bus connectivity from imagery, analysing the substation and transm [...] | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. The source's name: INFERRED. |
| `x_status` | HIFLD's status word as printed (IN SERVICE, INACTIVE, UNDER CONSTRUCTION) | none | Type: text. values: IN SERVICE, INACTIVE, UNDER CONSTRUCTION (read 2026-11-20). An empty cell: HIFLD prints NOT AVAILABLE or nothing. The source's name: STATUS. |
| `x_sub_1` | The substation HIFLD names at one end of the line | none | Type: text. for example 11TH AVENUE, 137TH AVENUE, 230-KV WEST; 4622 distinct values (read 2026-11-20). An empty cell: HIFLD prints NOT AVAILABLE or nothing. The source's name: SUB_1. |
| `x_sub_2` | The substation HIFLD names at the other end of the line | none | Type: text. for example 11TH AVENUE, 3 MILE KNOLL, 40TH STREET; 3955 distinct values (read 2026-11-20). An empty cell: HIFLD prints NOT AVAILABLE or nothing. The source's name: SUB_2. |
| `x_length_km` | The drawn line's length on a sphere of radius 6,371.0088 km | km | Unit: km. Type: number. lowest 0.01, highest 1359.74; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_source` | HIFLD's SOURCE: the source HIFLD names for the line, as printed | none | Type: text. for example Arizona Corporation Commission http://preview.tinyurl.com/nkregtd, California Energy Commission, California Energy Commission http://www.energy.ca.gov/maps/; 358 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: SOURCE. |
| `x_source_date` | HIFLD's source date of the line | none | Type: date. earliest 1996-01-01, latest 2024-09-26; 752 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: SOURCEDATE. |
| `x_val_date` | HIFLD's validation date of the line | none | Type: date. earliest 2014-06-06, latest 2024-08-02; 635 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VAL_DATE. |
| `x_raw_sha256` | The SHA-256 of the raw GeoJSON file the row was read from | none | Type: text. values: ba039a3a2b7259dc6b474d2ffcf408f3bd3f628dfd7cab5ef5e7cf513094de10 (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/hifld_transmission_lines.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
