# `ornl_npd_potential`

One existing U.S. dam without power whose estimated hydropower potential is above 1 MW, from ORNL's 2012 national assessment of non-powered dams.

| | |
|---|---|
| Shape | entities (ornl family; tier source) |
| Keys | entity_id |
| Time | No time column; the data were created in April 2012; vintage is the workbook's last-modified time (UTC). |
| Span | 2026-10-23T11:05:59Z to 2026-10-23T11:05:59Z (snapshot) |
| Rows | 597 in the staged file; 597 in coverage.csv; 597 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T11:05:59Z to 2026-10-23T11:05:59Z (each row's retrieved_at); header: Retrieved: 20261023T113110Z (UTC) by warehouse/connectors/ornl_npd.py; the workbook retrieved 2026-10-23T11:05:59Z, last modified 2024-08-29T14:41:15Z |
| Revisions | A snapshot of the one edition, replaced whole by each run. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; acre-ft; cfs; degree; ft; pct |
| Publishers | Oak Ridge National Laboratory (ORNL), HydroSource |
| Source | Oak Ridge National Laboratory (ORNL), HydroSource, U.S. Hydropower Potential from Existing Non-powered Dams (greater than 1MW), https://hydrosource.ornl.gov/data/datasets/us-hydropower-potential-existing-non-powered-dams-greater-1mw/ |
| License | HydroSource's Data Use Policy: data hosted on HydroSource is openly shared, without restriction, in accordance with the Department of Energy's Public Access Plan; cite the authors, title, publisher and DOI. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ornl_hydropower.md |

## Cite

Oak Ridge National Laboratory (ORNL), HydroSource. U.S. Hydropower Potential from Existing Non-powered Dams (greater than 1MW). Via the Energy Research Warehouse (ERW), table `ornl_npd_potential`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: ornl_npd:<National Inventory of Dams id>. Type: text. for example ornl_npd:AL00017, ornl_npd:AL00977, ornl_npd:AL01137; 597 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always project: a potential site at a dam, not a plan. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The dam's name. Type: text. for example A.I.SELDEN, ABERDEEN LK/DM (TENN-TOM, AL & MS), ADAM T. BOWER MEMORIAL; 597 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>; empty for a dam on a state border, whose pair (IL/KY) is in state. Type: text. for example US-AL, US-AR, US-AZ; 44 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest 26.78863, highest 48.950757; 597 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest -123.8, highest -71.453535; 597 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: ORNL's potential capacity: the potential annual energy over a regional capacity factor, an estimate. Unit: MW. Type: number. lowest 1.022157, highest 496.049783; 597 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: a potential, not a plan. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The dam's owner. Type: text. for example AMERGEN ENERGY CO., ANGELINA NACOGDOCHES COUNTIES WCID 1, ATLANTIC RICHFIELD CO; 238 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ornl:npd_potential (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://hydrosource.s3.us-east-2.amazonaws.com/files/data/datasets/us-hydropower-potential-existing-non-powered-dams-greater-1mw/NHAAP_NPD_FY11_1MW.XLS (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T11:05:59Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time, UTC. Type: utc time. values: 2024-08-29T14:41:15Z (read 2026-11-20). |
| `nid_id` | The dam's National Inventory of Dams identifier | none | Type: text. for example AL00017, AL00977, AL01137; 597 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: nid_id1. |
| `state` | The dam's state, two-letter postal code, or a pair for a dam on a border (IL/KY) | none | Type: text. for example AL, AL/GA, AR; 56 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: state. |
| `county` | The dam's county as ORNL writes it | none | Type: text. for example ADAMS, ALFALFA, ALLEGHANY; 376 distinct values (read 2026-11-20). An empty cell: ORNL gives no county. The source's name: county. |
| `city` | The nearest city as ORNL writes it | none | Type: text. for example ., ABERDEEN,MS, ADEL; 462 distinct values (read 2026-11-20). An empty cell: ORNL gives no city. The source's name: city. |
| `river` | The river the dam is on | none | Type: text. for example ALABAMA RIVER, ALLEGHENY RIVER, ALUM CREEK OF BIG WALNUT CRK.; 402 distinct values (read 2026-11-20). An empty cell: ORNL gives no river. The source's name: water. |
| `year_built` | The year the dam was built (0 for 21 dams, as ORNL writes it) | none | Type: integer. lowest 0, highest 2006; 120 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: btyear. |
| `storage_acre_ft` | The dam's storage, in acre-feet | acre-ft | Unit: acre-ft. Type: integer. lowest 0, highest 11100000; 503 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: stor. |
| `federal_regulator` | The dam's federal regulator as ORNL writes it (CE the Corps of Engineers, DOI BR the Bureau of Reclamation, FERC, TVA and others) | none | Type: text. values: CE, CE; FERC, CE; USDA FS, DOD USAF, DOI BIA, DOI BR, FERC, IBWC, TVA, USDA FS,DOI BR, USDA FS; DOI BR (read 2026-11-20). An empty cell: ORNL names no federal regulator. The source's name: fedreg. |
| `head_ft` | The estimated head (the height the water would fall), in feet | ft | Unit: ft. Type: integer. lowest 4, highest 320; 142 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: esth. |
| `head_source` | How the head was estimated (from the National Inventory of Dams, a lock's lift from USACE, pool elevations, Reclamation's assessment) | none | Type: text. values: Head estimated by upstream/downstream pool elevation, Head estimated from NID, Head from Reclamation Resource Assessment, Lock/Dam lift from USACE (read 2026-11-20). An empty cell: never empty. The source's name: esthfr. |
| `huc02` | The 2-digit hydrologic region of the dam | none | Type: integer. values: 1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. The source's name: huc02. |
| `flow_cfs` | The estimated annual mean flow, in cubic feet per second | cfs | Unit: cfs. Type: number. lowest 38.445518, highest 276989.9288; 595 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: qyr. |
| `potential_mwh_year` | The estimated potential annual energy | MWh | Unit: MWh. Type: number. lowest 2200.334619, highest 2084906.651; 597 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: mwhyr. |
| `capacity_factor_pct` | The regional capacity factor ORNL applies to turn the potential energy into capacity, percent | pct | Unit: pct. Type: number. values: 24.573493, 26.661058, 28.26325, 31.091212, 31.247569, 34.013302, 35.843137, 38.316111, 42.601335, 42.753157, 43.076382, 44.163864, 46.912745, 47.572699, 47.979668, 52.226725, 55.990009, 66.299637 (read 2026-11-20). An empty cell: never empty. The source's name: cf. |
| `coordinates_from` | The source of the dam's coordinates: NHD or NID (the National Inventory of Dams) | none | Type: text. values: NHD, NID (read 2026-11-20). An empty cell: never empty. The source's name: cordfrom. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ornl_npd_potential.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
