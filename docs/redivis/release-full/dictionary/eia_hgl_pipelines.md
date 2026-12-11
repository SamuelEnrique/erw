# `eia_hgl_pipelines`

One pipeline segment of EIA's Hydrocarbon Gas Liquids (HGL) Pipelines map layer (updated January 2020).

| | |
|---|---|
| Shape | entities (eia family; tier source) |
| Keys | entity_id |
| Time | No time column. vintage is EIA's update month of the layer (2020-01); the table is a snapshot as read on its retrieved_at. |
| Span | 2026-11-20T02:49:04Z to 2026-11-20T02:49:04Z (snapshot) |
| Rows | 133 in the staged file; 133 in coverage.csv; 133 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-20T02:49:04Z to 2026-11-20T02:49:04Z (each row's retrieved_at); header: Retrieved: 20261120T024904Z (UTC) by warehouse/connectors/hifld_lines.py get; built 20261120T030904Z (UTC) by its build |
| Revisions | Rewritten whole by each run (write_snapshot). |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; km |
| Publishers | EIA |
| Source | U.S. Energy Information Administration, served by Penn State PASDA, HGL Pipelines (updated January 2020), PASDA map service HIFLD_FEMA layer 47, https://mapservices.pasda.psu.edu/server/rest/services/pasda/HIFLD_FEMA/MapServer/47 |
| License | public (EIA's data are in the public domain; PASDA: free public access) ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/map_layers.md |

## Cite

U.S. Energy Information Administration, served by Penn State PASDA. HGL Pipelines (updated January 2020), PASDA map service HIFLD_FEMA layer 47. Via the Energy Research Warehouse (ERW), table `eia_hgl_pipelines`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia:hgl_pipeline:<OBJECTID>. Type: text. for example eia:hgl_pipeline:1, eia:hgl_pipeline:10, eia:hgl_pipeline:100; 133 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: pipeline on every row. Type: text. values: pipeline (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: EIA's Pipename. Type: text. for example AEGS - East Leg, AEGS - North Leg, AEGS - West Leg; 70 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: The line's midpoint. Unit: degree. Type: number. lowest 26.63288, highest 53.11971; 132 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: The line's midpoint. Unit: degree. Type: number. lowest -114.48627, highest -77.4049; 132 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled: EIA gives no capacity. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: EIA's Opername. Type: text. values: BUCKEYE PARTNERS, DCP MIDSTREAM, ENBRIDGE, ENERGY TRANSFER, ENLINK MIDSTREAM, ENTERPRISE PRODUCTS, EPIC, FLINT HILLS RESOURCES, KINDER MORGAN, MARATHON, MARKWEST LIBERTY, MIDAMERICAN MIDSTREAM, MPLX, NGL LOGISTICS, NUSTAR ENERGY, ONEOK, PHILLIPS 66 PIPELINE, SUNOCO LOGISTICS, TARGA RESOURCES, VANTAGE PIPELINE, VERESEN, WILLIAMS (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:hgl_pipelines (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://mapservices.pasda.psu.edu/server/rest/services/pasda/HIFLD_FEMA/MapServer/47 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-20T02:49:04Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: EIA's update month of the layer (2020-01), not a UTC time. Type: text. values: 2020-01 (read 2026-11-20). |
| `x_objectid` | The layer's object identifier of the segment | none | Type: integer. lowest 1, highest 133; 133 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: OBJECTID. |
| `x_length_km` | The line's length on a sphere of radius 6,371.0088 km, summed over its parts | km | Unit: km. Type: number. lowest 2.74, highest 2594.2; 132 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_raw_sha256` | The SHA-256 of the raw GeoJSON file the row was read from | none | Type: text. values: 9e3a5b3a06958a436d3ef6c34e192f11ba8824502006e9ba0b41728ca2a7256b (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_hgl_pipelines.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
