# `uspvdb_solar_facilities`

One large-scale solar photovoltaic facility in the USGS U.S. Large-Scale Solar Photovoltaic Database.

| | |
|---|---|
| Shape | entities (other_sources family; tier source) |
| Keys | entity_id |
| Time | No time column; project_year is the year of operation; image_date the date of the image it was drawn from. |
| Span | 2026-10-23T05:19:06Z to 2026-10-23T05:19:06Z (snapshot) |
| Rows | 6,611 in the staged file; 6,611 in coverage.csv; 6,611 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T05:19:06Z to 2026-10-23T05:19:06Z (each row's retrieved_at); header: Retrieved: 20261023T053532Z (UTC) by warehouse/connectors/uspvdb.py; 1 pages of 10 |
| Revisions | Rewritten whole as one snapshot by each run from the database's API; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; m2 |
| Publishers | U.S. Geological Survey (USGS) |
| Source | U.S. Geological Survey (USGS), with LBNL, U.S. Large-Scale Solar Photovoltaic Database (API v1), https://energy.usgs.gov/uspvdb/ |
| License | public (USGS data are in the U.S. public domain; cite "U.S. Large-Scale Solar Photovoltaic Database, USGS and LBNL"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/uspvdb_solar_facilities.md |

## Cite

U.S. Geological Survey (USGS), with LBNL. U.S. Large-Scale Solar Photovoltaic Database (API v1). Via the Energy Research Warehouse (ERW), table `uspvdb_solar_facilities`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: uspvdb:<case_id>. Type: text. for example uspvdb:400004, uspvdb:400005, uspvdb:400008; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: plant on every row. Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The facility's name (p_name). Type: text. for example (3K) 59 Hetcheltown Rd, 0 Hammond St (CSG), 1 Commercial; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 50 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: The outline's centroid (ylat). Unit: degree. Type: number. lowest 19.6558, highest 66.8385; more than 5000 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: The outline's centroid (xlong). Unit: degree. Type: number. lowest -162.5531, highest -67.4623; more than 5000 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: The facility's AC capacity (p_cap_ac). Unit: MW. Type: number. lowest 0.2, highest 690.0; 475 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: the database lists facilities in operation. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usgs:uspvdb (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://energy.usgs.gov/api/uspvdb/v1/projects (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T05:19:06Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `case_id` | The database's id of the facility | none | Type: integer. lowest 400004, highest 407577; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: case_id. |
| `eia_plant_id` | EIA's plant id | none | Type: integer. lowest 645, highest 69098; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: eia_id. |
| `project_name` | The facility's name | none | Type: text. for example (3K) 59 Hetcheltown Rd, 0 Hammond St (CSG), 1 Commercial; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_name. |
| `project_year` | The year of operation (the newest year not complete) | none | Type: integer. values: 1985, 1990, 2002, 2003, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: never empty. The source's name: p_year. |
| `state` | The state, postal code | none | Type: text. for example AK, AL, AR; 50 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_state. |
| `county` | The county | none | Type: text. for example Accomack, Ada, Adair; 880 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_county. |
| `power_region` | The power region (PJM, MISO, ISNE, CISO, ERCO and others) | none | Type: text. for example AECI, AK, AVA; 53 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: p_pwr_reg. |
| `capacity_ac_mw` | The facility's AC capacity | MW | Unit: MW. Type: number. lowest 0.2, highest 690.0; 475 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_cap_ac. |
| `capacity_dc_mw` | The facility's DC capacity | MW | Unit: MW. Type: number. lowest 1.0, highest 788.2; 857 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_cap_dc. |
| `area_m2` | The outline's area | m2 | Unit: m2. Type: integer. lowest 869, highest 18802490; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_area. |
| `technology_primary` | The primary technology (PV on every row) | none | Type: text. values: PV (read 2026-11-20). An empty cell: never empty. The source's name: p_tech_pri. |
| `technology_secondary` | The secondary technology (c-si crystalline silicon, thin-film, cpv concentrating PV, other) | none | Type: text. values: c-si, c-si,cpv, c-si,cpv,thin-film, c-si,thin-film, cpv, other, thin-film (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: p_tech_sec. |
| `axis` | The tracking: single-axis, fixed-tilt, dual-axis, or more than one | none | Type: text. values: dual-axis, dual-axis,fixed-tilt,single-axis, fixed-tilt, fixed-tilt,single-axis, single-axis (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: p_axis. |
| `azimuth_deg` | The panels' azimuth | degree | Unit: degree. Type: integer. lowest 0, highest 360; 185 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: p_azimuth. |
| `tilt_deg` | The panels' tilt | degree | Unit: degree. Type: integer. lowest 0, highest 90; 54 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: p_tilt. |
| `battery` | batteries where the facility has them | none | Type: text. values: batteries (read 2026-11-20). An empty cell: The facility has no battery listed. The source's name: p_battery. |
| `agrivoltaic` | non-agrivoltaic, or es, grazing, crop and their combinations, as USGS gives them | none | Type: text. values: crop, crop,es, crop,grazing, crop,grazing,es, es, es,grazing, grazing, non-agrivoltaic (read 2026-11-20). An empty cell: never empty. The source's name: p_agrivolt. |
| `site_type` | USGS's general category of the facility's site (p_type): greenfield (land that may have been wildland, urbanized, cultivated or reclaimed); RCRA (a Resource Conservation and Recovery Act site, a facility that treats, stores or disposes of hazar [...] | none | Type: text. values: AML, PCSC, RCRA, greenfield, landfill, landfill named, superfund (read 2026-11-20). An empty cell: never empty. The source's name: p_type. |
| `system_type` | The system type: ground, rooftop, canopy, floating, or more than one | none | Type: text. values: canopy, canopy,ground, canopy,ground,rooftop, canopy,rooftop, floating, ground, ground,rooftop, rooftop (read 2026-11-20). An empty cell: never empty. The source's name: p_sys_type. |
| `image_date` | The image's date, YYYY-MM-DD | none | Type: date. earliest 2009-04-17, latest 2026-02-08; 1573 distinct values (read 2026-11-20). An empty cell: USGS's date is no calendar date (one row: 20240231). The source's name: p_img_date. |
| `digitizing_confidence` | The digitizing confidence (1 to 4) | none | Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: never empty. The source's name: p_dig_conf. |
| `zscore` | USGS's z-score of the facility's DC capacity over its area (p_cap_dc / p_area): how many standard deviations the record lies from the mean of all records; a high or low value may mean an error in the capacity or the area | none | Type: number. lowest -1.04, highest 58.18; 339 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_zscore. |
| `multi_polygon` | single or multi: whether the facility's outline is one polygon or several, as USGS gives it | none | Type: text. values: multi, single (read 2026-11-20). An empty cell: never empty. The source's name: multi_poly. |
| `comments` | USGS's comments (community solar) | none | Type: text. values: community solar (read 2026-11-20). An empty cell: USGS gives no comment. The source's name: p_comm. |
| `image_date_usgs` | The image date as USGS gives it (YYYYMMDD) | none | Type: integer. lowest 20090417, highest 20260208; 1574 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_img_date. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/uspvdb_solar_facilities.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
