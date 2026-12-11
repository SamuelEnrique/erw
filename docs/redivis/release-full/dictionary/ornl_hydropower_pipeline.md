# `ornl_hydropower_pipeline`

One proposed U.S. hydropower or pumped storage project in permitting, licensing or exemption, or under construction, on 31 December 2025, from ORNL's U.S. Hydropower Development Pipeline, 2026.

| | |
|---|---|
| Shape | entities (ornl family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the snapshot's day, 2025-12-31; vintage is the workbook's last-modified time (UTC). |
| Span | 2026-10-23T08:33:21Z to 2026-10-23T08:33:21Z (snapshot) |
| Rows | 196 in the staged file; 196 in coverage.csv; 196 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:33:21Z to 2026-10-23T08:33:21Z (each row's retrieved_at); header: Retrieved: 20261023T083511Z (UTC) by warehouse/connectors/ornl_hydro_pipeline.py; the workbook retrieved 2026-10-23T08:33:21Z, last modified 2026-04-20T17:05:22Z |
| Revisions | A snapshot of one yearly edition, replaced whole by each run. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | Oak Ridge National Laboratory (ORNL), HydroSource |
| Source | Oak Ridge National Laboratory (ORNL), HydroSource, U.S. Hydropower Development Pipeline Data, https://hydrosource.ornl.gov/data/datasets/us-hydropower-development-pipeline-data-2026/ |
| License | HydroSource's Data Use Policy: data hosted on HydroSource is openly shared, without restriction, in accordance with the Department of Energy's Public Access Plan; cite the authors, title, publisher and DOI. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ornl_hydropower.md |

## Cite

Oak Ridge National Laboratory (ORNL), HydroSource. U.S. Hydropower Development Pipeline Data. Via the Energy Research Warehouse (ERW), table `ornl_hydropower_pipeline`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: ornl_hydro_pipeline:<FERC docket>, or ornl_hydro_pipeline:none-<project name slug> where there is no docket. Type: text. for example ornl_hydro_pipeline:CD20-8, ornl_hydro_pipeline:CD21-5*, ornl_hydro_pipeline:CD22-1; 196 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always project. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Type: text. for example A. I. Selden Dam, Aberdeen Hydroelectric Project, Allegheny Lock & Dam 2; 196 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 33 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest 31.18667, highest 60.457491; 195 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest -153.306198, highest -70.37631; 196 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: The project's proposed capacity (Capacity_MW). Unit: MW. Type: number. lowest 0.003, highest 5287.0; 123 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: under_construction where ORNL writes Under Construction, else planned (issued or pending permits, licenses and exemptions included). Type: text. values: planned, under_construction (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The snapshot's day, 2025-12-31, not the date the status took effect. Type: date. values: 2025-12-31 (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The developer (Project_developer). Type: text. for example 3R Valve, Aberdeen Hydro AE, LLC, Alaska Village Electric Cooperative, Inc.; 161 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ornl:hydro_pipeline (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://hydrosource.s3.us-east-2.amazonaws.com/files/data/datasets/us-hydropower-development-pipeline-data-2026/ORNL_US_Hydropower_DevelopmentPipeline_Data_2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:33:21Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time, UTC. Type: utc time. values: 2026-04-20T17:05:22Z (read 2026-11-20). |
| `ferc_docket` | The project's FERC docket number (P- a license or exemption, CD- a qualifying conduit), as ORNL writes it | none | Type: text. for example CD20-8, CD21-5*, CD22-1; 193 distinct values (read 2026-11-20). An empty cell: No docket: the project seeks authorization from the Bureau of Reclamation (lease of power privilege) or a preliminary lease. The source's name: FERC_docket. |
| `permit_status` | ORNL's status of the project (Issued Preliminary Permit, Issued License, Pending License, Under Construction and the others) | none | Type: text. values: Issued Exemption, Issued LOPP Authorization, Issued License, Issued Preliminary Lease, Issued Preliminary Permit, Pending Exemption, Pending License, Pending Preliminary Permit, Under Construction (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `project_type` | HY conventional hydropower or PSH pumped storage | none | Type: text. values: HY, PSH (read 2026-11-20). An empty cell: never empty. The source's name: Project_type. |
| `project_subcategory` | Whether the project is a conduit, a new stream-reach development, a non-powered dam or pumped storage | none | Type: text. values: Conduit, New Stream-Reach Development, Non-Powered Dam, Pumped Storage Hydropower (read 2026-11-20). An empty cell: never empty. The source's name: Project_subcategory. |
| `state` | The project's state, two-letter postal code | none | Type: text. for example AK, AL, AR; 33 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `county` | The project's U.S. county as ORNL writes it | none | Type: text. for example Adams, Alameda, Alleghany; 148 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: County. |
| `county_fips` | The county's FIPS (Federal Information Processing Standards) code | none | Type: integer. lowest 1023, highest 56023; 150 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FIPS_Census. |
| `developer_type` | The type of developer (Private non-utility, Investor-owned utility, Municipal, Political subdivision and the others) | none | Type: text. values: Cooperative, Investor-owned utility, Municipal, Political subdivision, Private non-utility, State (read 2026-11-20). An empty cell: never empty. The source's name: Developer_type. |
| `dam_name` | The name of the dam where the project would be located | none | Type: text. for example A.I. Selden Lock and Dam, Aberdeen Lock and Dam, Allegheny Lock & Dam 4; 89 distinct values (read 2026-11-20). An empty cell: No dam named (conduits, new stream-reach and most pumped storage projects). The source's name: Dam_Name. |
| `dam_owner` | The owner of that dam as ORNL writes it (Corps of Engineers districts by code, such as CELRP) | none | Type: text. values: Bard College, Beaver Falls Municiple Authority, Bureau of Reclamation, CELRP, CEMVK, CEMVR, CENAB, CENAO, CESAM, Central Hudson Gas & Electric Corp, Commonwealth of Kentucky, Commonwealth of Pennsylvania, Department of Environmental Protection, Kentucky River Authority, RIDEM, Reclamation, Rhode Island Department of Environmental Management, State of New York Canal Corporation, Town of Cumberland, Town of West Warwick, USACE, Village of Swanton (read 2026-11-20). An empty cell: No dam owner named. The source's name: Dam_Owner. |
| `waterway` | The water source where the project would be located | none | Type: text. for example Alabama River, Allegheny River, Antelope Valley Water Storage; 71 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: Waterway. |
| `psh_configuration` | Whether a pumped storage project would be open-loop or closed-loop | none | Type: text. values: Closed-Loop, Open-Loop (read 2026-11-20). An empty cell: Not a pumped storage project. The source's name: PSH_configuration. |
| `nerc_region` | The project's North American Electric Reliability Corporation region | none | Type: text. values: MRO, NPCC, RFC, SERC, SPP, WECC (read 2026-11-20). An empty cell: ORNL gives none. The source's name: NERC. |
| `huc` | The 12-digit hydrologic unit code (the watershed), as given | none | Type: integer. lowest 10400020505, highest 190207011806; 184 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: HUC12_All. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ornl_hydropower_pipeline.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
