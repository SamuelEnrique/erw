# `boem_offshore_platforms`

One structure of an oil and gas platform complex on the Outer Continental Shelf, installed or removed, with its place, dates and its complex's fields, from BOEM's Platform Structures, Locations and Masters files.

| | |
|---|---|
| Shape | entities (boem family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the removal date where BOEM gives one, else the install date. |
| Span | 2026-10-23T15:24:58Z to 2026-10-23T15:24:58Z (snapshot) |
| Rows | 7,092 in the staged file; 7,092 in coverage.csv; 7,092 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T15:24:58Z to 2026-10-23T15:24:58Z (each row's retrieved_at); header: Retrieved: 20261023T163216Z (UTC) by warehouse/connectors/boem_platforms.py; the structures file retrieved 2026-10-23T15:24:58Z, last modified 2026-10-01T15:03:11Z |
| Revisions | A snapshot; each run replaces the table whole. vintage is the structures file's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree; ft; nautical mile |
| Publishers | Bureau of Ocean Energy Management (BOEM) |
| Source | Bureau of Ocean Energy Management (BOEM), Data Center: Platform Structures, Platform Locations and Platform Masters, https://www.data.boem.gov/Main/Platform.aspx |
| License | public (BOEM: "materials produced by federal agencies are in the public domain"; cite "Bureau of Ocean Energy Management"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/boem_offshore_platforms.md |

## Cite

Bureau of Ocean Energy Management (BOEM). Data Center: Platform Structures, Platform Locations and Platform Masters. Via the Energy Research Warehouse (ERW), table `boem_offshore_platforms`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: boem_platform:<complex id>-<structure number>. Type: text. for example boem_platform:10-1, boem_platform:10001-1, boem_platform:10002-1; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always platform. Type: text. values: platform (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The structure's name (one has none). Type: text. for example #1, #1(A), #13; 979 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US (federal waters). Type: text. values: US (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: From the locations file; empty for 8 structures with no location row. Unit: degree. Type: number. lowest 26.035697, highest 30.194974; more than 5000 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: From the locations file; empty for 8 structures with no location row. Unit: degree. Type: number. lowest -97.113264, highest -87.757633; more than 5000 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: retired where BOEM gives a removal date, else active. Type: text. values: active, retired (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The removal date, else the install date. Type: date. earliest 1949-01-01, latest 2026-09-21; 4065 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: Not filled: BOEM gives a company number (x_company_num), not a name. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: boem:platforms (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.data.boem.gov/Platform/Files/platstrufixed.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T15:24:58Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The structures file's last-modified time. Type: utc time. values: 2026-10-01T15:03:11Z (read 2026-11-20). |
| `x_complex_id` | BOEM's complex identifier (leading zeros dropped) | none | Type: integer. lowest 2, highest 90028; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Complex Id Num. |
| `x_structure_number` | The structure's number within its complex (leading zeros dropped) | none | Type: integer. values: 1, 10, 11, 12, 13, 14, 15, 16, 17, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. The source's name: Structure Number. |
| `x_area_code` | BOEM's code of the offshore area | none | Type: text. for example AC, BA, BM; 35 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Area Code. |
| `x_block_number` | The block number within the area | none | Type: text. for example 1, 10, 100; 940 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Block Number. |
| `x_district` | BOEM's district code, from the locations file | none | Type: integer. values: 1, 2, 3, 4, 5 (read 2026-11-20). An empty cell: No location row (8 structures). The source's name: District Code. |
| `x_structure_type` | BOEM's structure type code, as BOEM's field definitions pair them: FIXED fixed leg platform, CAIS caisson, WP well protector, SEMI semi submersible (column stabilized unit) floating production system, SPAR SPAR platform (a floating production s [...] | none | Type: text. values: CAIS, CT, FIXED, FPSO, MOPU, MTLP, SEMI, SPAR, SSTMP, TLP, WP (read 2026-11-20). An empty cell: never empty. The source's name: Structure Type Code. |
| `x_install_date` | The date the structure was installed | none | Type: date. earliest 1942-01-01, latest 2025-07-17; 1894 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Install Date. |
| `x_removal_date` | The date the structure was removed | none | Type: date. earliest 1973-12-31, latest 2026-09-21; 3701 distinct values (read 2026-11-20). An empty cell: Not removed (active). The source's name: Removal Date. |
| `x_deck_count` | The structure's number of decks | count | Unit: count. Type: integer. values: 0, 1, 2, 3, 4, 5, 6, 7 (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Deck Count. |
| `x_slot_count` | The structure's number of slots | count | Unit: count. Type: integer. lowest 0, highest 62; 43 distinct values (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Slot Count. |
| `x_major_structure` | BOEM's major structure flag, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. The source's name: Major Structure Flag. |
| `x_authority_status` | BOEM's authority status code of the structure (TERMIN, RELINQ, UNIT, PROD and the others), as BOEM writes it | none | Type: text. values: ACT, Approved, EXP, EXPIR, NO-ISS, PRIMRY, PROD, RELINQ, RELQ, SOP, TERMIN, UNIT (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Authority Status. |
| `x_company_num` | BOEM's company number of the complex's company (no name given) | none | Type: integer. lowest 1, highest 3748; 333 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Mms Company Num. |
| `x_water_depth_ft` | The complex's water depth | ft | Unit: ft. Type: integer. lowest 1, highest 9560; 474 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Water Depth. |
| `x_distance_to_shore_nmi` | The complex's distance to shore | nautical mile | Unit: nautical mile. Type: integer. lowest 0, highest 180; 143 distinct values (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Distance To Shore. |
| `x_lease_number` | The lease named on the complex's masters row | none | Type: text. for example 00016, 00018, 00019; 2808 distinct values (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Lease Number. |
| `x_field_name_code` | BOEM's field name code of the complex | none | Type: text. for example 313, 829A, AC025; 1114 distinct values (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Field Name Code. |
| `x_production` | BOEM's production flag of the complex, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Production Flag. |
| `x_oil_production` | BOEM's oil production flag of the complex, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Oil Prod Flag. |
| `x_gas_production` | BOEM's gas production flag of the complex, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Gas Prod Flag. |
| `x_manned_24h` | Whether the complex is manned 24 hours, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Manned 24 Hr Fl. |
| `x_to_be_removed` | BOEM's abandon flag (to be removed), Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: BOEM gives none. The source's name: Abandon Flag. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/boem_offshore_platforms.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
