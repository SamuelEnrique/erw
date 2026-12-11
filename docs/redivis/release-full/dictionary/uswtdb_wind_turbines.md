# `uswtdb_wind_turbines`

One utility-scale land-based or offshore wind turbine in the USGS U.S. Wind Turbine Database.

| | |
|---|---|
| Shape | entities (other_sources family; tier source) |
| Keys | entity_id |
| Time | No time column; project_year is the project's year, not the turbine's; image_date the date of the image it was located on. |
| Span | 2026-10-21T18:33:12Z to 2026-10-21T18:33:12Z (snapshot) |
| Rows | 77,839 in the staged file; 77,839 in coverage.csv; 77,839 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T18:33:12Z to 2026-10-21T18:33:12Z (each row's retrieved_at); header: Retrieved: 20261021T183312Z (UTC) by warehouse/connectors/uswtdb.py; 8 requests of 30 |
| Revisions | Rewritten whole as one snapshot by each run from the database's API; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree; kW; m; m2 |
| Publishers | U.S. Geological Survey (USGS) |
| Source | U.S. Geological Survey (USGS), with LBNL and ACP, U.S. Wind Turbine Database (API v1), https://energywind.usgs.gov/uswtdb/ |
| License | public (USGS data are in the U.S. public domain; cite "U.S. Wind Turbine Database, USGS, LBNL and ACP"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/uswtdb_wind_turbines.md |

## Cite

U.S. Geological Survey (USGS), with LBNL and ACP. U.S. Wind Turbine Database (API v1). Via the Energy Research Warehouse (ERW), table `uswtdb_wind_turbines`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: uswtdb:<case_id>. Type: text. for example uswtdb:3000001, uswtdb:3000003, uswtdb:3000008; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: generator on every row (a turbine). Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The project's name (p_name) and turbine <case_id>. Type: text. for example 25 Mile Creek turbine 3118873, 25 Mile Creek turbine 3119095, 25 Mile Creek turbine 3119490; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AR, US-AZ; 48 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: The turbine's position (ylat). Unit: degree. Type: number. lowest 13.38938, highest 70.20971; more than 5000 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: The turbine's position (xlong). Unit: degree. Type: number. lowest -171.71307, highest 144.72266; more than 5000 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: The turbine's rated capacity. Unit: MW. Type: number. lowest 0.05, highest 14.0; 109 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: the database lists installed turbines. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usgs:uswtdb (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://energy.usgs.gov/api/uswtdb/v1/turbines (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T18:33:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `case_id` | The database's id of the turbine | none | Type: integer. lowest 3000001, highest 3154451; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: case_id. |
| `eia_plant_id` | EIA's plant id | none | Type: integer. lowest 90, highest 69327; 1348 distinct values (read 2026-11-20). An empty cell: No EIA plant id given. The source's name: eia_id. |
| `project_name` | The project's name | none | Type: text. for example 25 Mile Creek, 251 Wind, 30 MW Iowa DG Portfolio; 1805 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_name. |
| `project_year` | The project's year (not the turbine's) | none | Type: integer. lowest 1982, highest 2026; 42 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: p_year. |
| `project_turbines` | The number of turbines in the project | count | Unit: count. Type: integer. lowest 1, highest 664; 190 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: p_tnum. |
| `project_capacity_mw` | The project's capacity | MW | Unit: MW. Type: number. lowest 0.05, highest 1055.6; 845 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: p_cap. |
| `state` | The turbine's state, postal code | none | Type: text. for example AK, AR, AZ; 48 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: t_state. |
| `county` | The turbine's county | none | Type: text. for example Adair County, Adams County, Addison County; 587 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: t_county. |
| `fips_county` | The county's five-digit FIPS code | none | Type: text. for example 02013, 02016, 02020; 722 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: t_fips. |
| `manufacturer` | The turbine's manufacturer | none | Type: text. for example AAER, AOC, AWE; 62 distinct values (read 2026-11-20). An empty cell: USGS gives no maker. The source's name: t_manu. |
| `model` | The turbine's model | none | Type: text. for example 1.5-70.5, 1.5-77, 1.5_74; 329 distinct values (read 2026-11-20). An empty cell: USGS gives no model. The source's name: t_model. |
| `turbine_capacity_kw` | The turbine's rated capacity | kW | Unit: kW. Type: integer. lowest 50, highest 14000; 109 distinct values (read 2026-11-20). An empty cell: USGS gives no rated capacity. The source's name: t_cap. |
| `hub_height_m` | The turbine's hub height | m | Unit: m. Type: number. lowest 19.0, highest 140.0; 104 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: t_hh. |
| `rotor_diameter_m` | The rotor diameter | m | Unit: m. Type: number. lowest 13.4, highest 222.0; 108 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: t_rd. |
| `rotor_swept_area_m2` | The rotor's swept area | m2 | Unit: m2. Type: number. lowest 141.03, highest 38707.56; 108 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: t_rsa. |
| `total_height_m` | The turbine's total height | m | Unit: m. Type: number. lowest 30.5, highest 247.5; 226 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: t_ttlh. |
| `confidence_attributes` | USGS's confidence in the turbine's attributes: 1 none (no attribute data beyond total height and year), 2 partial (incomplete information or substantial conflict between sources), 3 full (complete information, consistent across several sources) | none | Type: integer. values: 1, 2, 3 (read 2026-11-20). An empty cell: never empty. The source's name: t_conf_atr. |
| `confidence_location` | USGS's confidence in the turbine's location: 1 no turbine shown in the image (or clouds, or imagery older than the turbine), 2 partial (a developed pad with a concrete base or turbine parts on the ground), 3 full (an installed turbine shown) | none | Type: integer. values: 1, 2, 3 (read 2026-11-20). An empty cell: never empty. The source's name: t_conf_loc. |
| `image_date` | The date of the image the turbine was located on (rewritten from M/D/YYYY to YYYY-MM-DD) | none | Type: date. earliest 2010-01-01, latest 2026-08-21; 1597 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: t_img_date. |
| `image_source` | The image's source (Vantor, Planet, NAIP, Bing Maps Aerial, Google Earth) | none | Type: text. values: Bing Maps Aerial, Google Earth, NAIP, Planet, Vantor (read 2026-11-20). An empty cell: never empty. The source's name: t_img_src. |
| `retrofit` | 1 where the turbine was retrofitted, else 0 | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. The source's name: t_retrofit. |
| `retrofit_year` | The year of the retrofit | none | Type: integer. values: 2015, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: Not retrofitted. The source's name: t_retro_yr. |
| `offshore` | 1 for an offshore turbine, else 0 | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. The source's name: t_offshore. |
| `faa_ors` | The turbine's identifier in the Federal Aviation Administration's digital obstacle files (for cross-reference) | none | Type: text. for example 02-000669, 02-020007, 02-020012; more than 5000 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: faa_ors. |
| `faa_asn` | The turbine's identifier in the FAA's obstruction evaluation and airport airspace analysis dataset (for cross-reference) | none | Type: text. for example 1987-AGL-900-OE, 1997-ACE-1545-OE, 1997-ACE-1546-OE; more than 5000 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: faa_asn. |
| `usgs_project_id` | USGS's project id, as published | none | Type: integer. lowest 1, highest 49135; more than 5000 distinct values (read 2026-11-20). An empty cell: USGS leaves it blank. The source's name: usgs_pr_id. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/uswtdb_wind_turbines.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
