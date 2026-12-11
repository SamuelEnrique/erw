# `ba_boundaries`

One balancing authority area of the United States (and its Canadian neighbours) as a polygon of HIFLD's Control Areas layer, keyed to its EIA-930 code.

| | |
|---|---|
| Shape | entities (ba family; tier derived) |
| Keys | entity_id |
| Time | No time column. vintage is HIFLD's SOURCEDATE of the polygon (a date); the table is a snapshot as read on its retrieved_at. |
| Span | 2026-11-19T10:37:55Z to 2026-11-19T10:37:55Z (snapshot) |
| Rows | 71 in the staged file; 71 in coverage.csv; 71 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-19T10:37:55Z to 2026-11-19T10:37:55Z (each row's retrieved_at); header: Retrieved: 20261119T103755Z (UTC) by warehouse/connectors/hifld_control_areas.py get; built 20261119T104210Z (UTC) by its build |
| Revisions | One row a polygon, rewritten whole by each run; vintage holds HIFLD's source date, so a redrawn polygon replaces the old. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree; km2 |
| Publishers | Homeland Infrastructure Foundation-Level Data (HIFLD), served by Penn State PASDA |
| Source | Homeland Infrastructure Foundation-Level Data (HIFLD), served by Penn State PASDA, Control Areas (balancing authority areas), HIFLD open data layer, PASDA map service HIFLD_FEMA layer 26, https://mapservices.pasda.psu.edu/server/rest/services/pasda/HIFLD_FEMA/MapServer/26 |
| License | public (HIFLD's metadata: Limitations of use: None (Public Use); PASDA: free public access; EIA data are in the public domain) ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ba_boundaries.md |

## Cite

Homeland Infrastructure Foundation-Level Data (HIFLD), served by Penn State PASDA. Control Areas (balancing authority areas), HIFLD open data layer, PASDA map service HIFLD_FEMA layer 26. Via the Energy Research Warehouse (ERW), table `ba_boundaries`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia930:<code>, or hifld:control_area:<HIFLD ID> where EIA-861 pairs the ID with no EIA-930 code (4 polygons). Type: text. for example eia930:AEC, eia930:AECI, eia930:AVA; 71 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Type: text. values: balancing_authority (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example ALCOA POWER GENERATING, INC. - YADKIN DIVISION, ARIZONA PUBLIC SERVICE COMPANY, ARLINGTON VALLEY, LLC - AVBA; 71 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The ISO 3166-2 code of the authority's address state (HIFLD's STATE), not its whole area. Type: text. for example CA-NB, US-AK, US-AL; 29 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: The polygon's centroid. Unit: degree. Type: number. lowest 21.4547, highest 60.30734; 71 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: The polygon's centroid. Unit: degree. Type: number. lowest -157.96851, highest -68.34041; 71 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: hifld:control_areas (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://mapservices.pasda.psu.edu/server/rest/services/pasda/HIFLD_FEMA/MapServer/26 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T10:37:55Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: HIFLD's SOURCEDATE, a date (YYYY-MM-DD). Type: date. values: 2018-10-12, 2019-06-20, 2021-06-21 (read 2026-11-20). |
| `x_hifld_id` | HIFLD's ID of the control area, which is EIA's entity identifier of the authority | none | Type: integer. lowest 1, highest 59504; 71 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: ID. |
| `x_eia930_code` | The authority's EIA-930 code, paired with HIFLD's ID through EIA-861's Balancing_Authority files | none | Type: text. for example AEC, AECI, AVA; 70 distinct values (read 2026-11-20). An empty cell: No EIA-930 code pairs with the ID (nothing is matched by name). The source's name: BA Code (EIA-930 reference tables). |
| `x_eia930_name` | The authority's name in EIA-930's reference tables | none | Type: text. for example Alcoa Power Generating, Inc. - Yadkin Division, Arizona Public Service Company, Arlington Valley, LLC; 67 distinct values (read 2026-11-20). An empty cell: No EIA-930 code pairs with the ID. The source's name: BA Name. |
| `x_region` | EIA-930's region of the authority (CAL, TEX, MIDW and the others) | none | Type: text. values: CAL, CAN, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN, TEX (read 2026-11-20). An empty cell: No EIA-930 code pairs with the ID. The source's name: Region/Country Code. |
| `x_area_km2` | The polygon's area on a sphere of radius 6,371.0088 km, before simplification | km2 | Unit: km2. Type: number. lowest 8.0, highest 1677182.9; 71 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_parts` | The number of parts of the polygon | count | Unit: count. Type: integer. lowest 1, highest 1326; 37 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_vertices` | The number of vertices of the polygon as HIFLD serves it | count | Unit: count. Type: integer. lowest 4, highest 305771; 71 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_source_date` | HIFLD's source date of the polygon | none | Type: date. values: 2018-10-12, 2019-06-20, 2021-06-21 (read 2026-11-20). An empty cell: never empty. The source's name: SOURCEDATE. |
| `x_val_date` | HIFLD's validation date of the polygon | none | Type: date. values: 2019-05-01, 2020-05-15, 2022-06-03 (read 2026-11-20). An empty cell: never empty. The source's name: VAL_DATE. |
| `x_year` | The year of HIFLD's load figures | none | Type: integer. values: 2017, 2018, 2020 (read 2026-11-20). An empty cell: HIFLD's YEAR is not a year. The source's name: YEAR. |
| `x_peak_load_mw` | The authority's peak load as HIFLD prints it | MW | Unit: MW. Type: number. lowest 0.0, highest 144530.0; 58 distinct values (read 2026-11-20). An empty cell: HIFLD printed -999 or nothing. The source's name: PEAK_LOAD. |
| `x_total_cap_mw` | The authority's total capacity as HIFLD prints it | MW | Unit: MW. Type: number. lowest 0.0, highest 163030.0; 59 distinct values (read 2026-11-20). An empty cell: HIFLD printed -999 or nothing. The source's name: TOTAL_CAP. |
| `x_raw_sha256` | The SHA-256 of the raw GeoJSON file the row was read from | none | Type: text. values: 7baf60e617f9d3364c9e49dea9f3bc8a1d4dc32c6bc0cf206cac1613145ec57d (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ba_boundaries.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
