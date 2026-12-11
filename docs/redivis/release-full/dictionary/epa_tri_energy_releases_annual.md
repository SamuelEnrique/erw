# `epa_tri_energy_releases_annual`

One Toxics Release Inventory form (one facility's report of one chemical, a document control number) of the five energy industries in one reporting year, 2015 to 2023, with one of its three release totals.

| | |
|---|---|
| Shape | series (epa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the reporting year's 1 January (UTC), naming the calendar year; freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2023-01-01T00:00:00Z (P1Y) |
| Rows | 384,483 in the staged file; 384,483 in coverage.csv; 384,483 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T22:33:49Z to 2026-10-23T22:41:56Z (each row's retrieved_at); header: Retrieved: 20261023T233041Z (UTC) by warehouse/connectors/epa_tri_energy.py; the files retrieved 2015 2026-10-23T22:37:06Z; 2016 2026-10-23T22:37:43Z; 2017 2026-10-23T22:38:25Z; 2018 2026-10-23T22:39:07Z; 2019 2026-10-23T22:39:47Z; 2020 2026-10-23T22:40:30Z; 2021 2026-10-23T22:41:11Z; 2022 2026-10-23T22:41:56Z; 2023 2026-10-23T22:33:49Z |
| Revisions | Merged by (entity, variable, ts_utc): a run replaces each form's rows and keeps rows it does not restate. vintage is not filled (the service gave no last-modified time). |
| Staged from | this machine's warehouse/output |
| Units | g; lb |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), Toxics Release Inventory (TRI) basic data files, US, by reporting year, https://www.epa.gov/toxics-release-inventory-tri-program/tri-basic-data-files-calendar-years-1987-present |
| License | public (a work of the U.S. government). Cite: U.S. EPA, Toxics Release Inventory, basic data files, reporting years 2015 to 2023. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epa_tri_energy_releases_annual.md |

## Cite

U.S. Environmental Protection Agency (EPA). Toxics Release Inventory (TRI) basic data files, US, by reporting year. Via the Energy Research Warehouse (ERW), table `epa_tri_energy_releases_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: tri:<TRIFD>:<TRI chemical id>:<document control number>, one form. Type: text. for example tri:00612PRPCMPR681:0000091203:1315213976006, tri:00612PRPCMPR681:0000091203:1316215151085, tri:00612PRPCMPR681:0000091203:1317216110027; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 73621326.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: g, lb (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the facility, territories included. Type: text. for example US-AK, US-AL, US-AR; 55 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The facility's name, not a pricing node. Type: text. for example 50 BUTTES, ACA SHAD HMA PLANT, ACA SOUTEL HMA PLANT; 2624 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:tri_basic (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2015_US/csv, https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2016_US/csv, https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2017_US/csv, https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2018_US/csv, https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2019_US/csv, https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2020_US/csv, https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2021_US/csv, https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2022_US/csv, https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2023_US/csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T22:33:49Z, 2026-10-23T22:37:06Z, 2026-10-23T22:37:43Z, 2026-10-23T22:38:25Z, 2026-10-23T22:39:07Z, 2026-10-23T22:39:47Z, 2026-10-23T22:40:30Z, 2026-10-23T22:41:11Z, 2026-10-23T22:41:56Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_trifd` | The facility's TRI facility id (TRIFD) | none | Type: text. for example 00612PRPCMPR681, 00619CRBBNLUCHE, 00624CLCTRRD337; 2856 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: 2. TRIFD. |
| `x_frs_id` | The facility's id in EPA's Facility Registry Service, shared with epa_ghgrp_facility_emissions' x_frs_id | none | Type: integer. lowest 110000307800, highest 110071821104; 2846 distinct values (read 2026-11-20). An empty cell: EPA gives no FRS id (72 rows). The source's name: 3. FRS ID. |
| `x_chemical_id` | EPA's TRI chemical or compound id | none | Type: text. for example 0000050000, 0000056235, 0000060355; 193 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: 39. TRI CHEMICAL/COMPOUND ID. |
| `x_chemical` | The chemical's name | none | Type: text. for example 1,1,1,2-Tetrachloroethane, 1,1,1-Trichloroethane, 1,1,2,2-Tetrachloroethane; 208 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: 37. CHEMICAL. |
| `x_cas` | The chemical's CAS registry number as EPA gives it | none | Type: text. for example 100-02-7, 100-41-4, 100-42-5; 193 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: 40. CAS#. |
| `x_sector` | EPA's TRI industry sector: Electric Utilities, Petroleum, Petroleum Bulk Terminals, Natural Gas Processing or Coal Mining | none | Type: text. values: Coal Mining, Electric Utilities, Natural Gas Processing, Petroleum, Petroleum Bulk Terminals (read 2026-11-20). An empty cell: never empty. The source's name: 23. INDUSTRY SECTOR. |
| `x_sector_code` | EPA's TRI industry sector code (2211, 324, 4247, 211, 2121) | none | Type: integer. values: 211, 2121, 2211, 324, 4247 (read 2026-11-20). An empty cell: never empty. The source's name: 22. INDUSTRY SECTOR CODE. |
| `x_naics` | The form's primary NAICS (industry classification) code | none | Type: integer. values: 211111, 211112, 211130, 212111, 212112, 212114, 212115, 221111, 221112, 221113, 221117, 221118, 221121, 221122, 324110, 324121, 324122, 324191, 324199, 424710 (read 2026-11-20). An empty cell: never empty. The source's name: 30. PRIMARY NAICS. |
| `x_county` | The facility's county as EPA writes it | none | Type: text. for example ACADIA PARISH, ACCOMACK, ADA; 832 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: 7. COUNTY. |
| `x_latitude` | The facility's latitude, decimal degrees as EPA gives it | degree | Unit: degree. Type: number. lowest 13.38531, highest 70.19975; 2812 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: 12. LATITUDE. |
| `x_longitude` | The facility's longitude, decimal degrees as EPA gives it (west negative) | degree | Unit: degree. Type: number. lowest -166.535932, highest 145.764563; 2811 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: 13. LONGITUDE. |
| `x_parent` | The facility's parent company, EPA's standardized name | none | Type: text. for example A TEICHERT & SON INC, ABH ENTERPRISES INC, ADAMS RESOURCES & ENERGY INC; 583 distinct values (read 2026-11-20). An empty cell: EPA gives no parent company (282 rows). The source's name: 17. STANDARD PARENT CO NAME. |
| `x_carcinogen` | Whether the chemical is a carcinogen: YES or NO | none | Type: text. values: NO, YES (read 2026-11-20). An empty cell: never empty. The source's name: 46. CARCINOGEN. |
| `x_pbt` | EPA's flag of a persistent, bioaccumulative and toxic (PBT) chemical (column 47 of the TRI basic data file): YES the chemical is a PBT, NO it is not; a facility may not report a PBT's quantities by range codes (EPA's Appendix B lists the PBT ch [...] | none | Type: text. values: NO, YES (read 2026-11-20). An empty cell: never empty. The source's name: 47. PBT. |
| `x_pfas` | Whether the chemical is a PFAS: YES or NO | none | Type: text. values: NO, YES (read 2026-11-20). An empty cell: never empty. The source's name: 48. PFAS. |
| `x_form_type` | The form type: R, or A (EPA's short form, which reports no quantities, so its totals are 0) | none | Type: text. values: A, R (read 2026-11-20). An empty cell: never empty. The source's name: 49. FORM TYPE. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `off_site_release_total` | The form's off-site releases: transferred off site for disposal or release (EPA's OFF-SITE RELEASE TOTAL) | g | 2,995 |
| `off_site_release_total` | The form's off-site releases: transferred off site for disposal or release (EPA's OFF-SITE RELEASE TOTAL) | lb | 125,166 |
| `on_site_release_total` | The form's on-site releases: to air, water, underground injection and land (EPA's ON-SITE RELEASE TOTAL) | g | 2,995 |
| `on_site_release_total` | The form's on-site releases: to air, water, underground injection and land (EPA's ON-SITE RELEASE TOTAL) | lb | 125,166 |
| `total_releases` | The form's total releases: on-site and off-site disposal or other releases (EPA's TOTAL RELEASES), in lb, or g for dioxins | g | 2,995 |
| `total_releases` | The form's total releases: on-site and off-site disposal or other releases (EPA's TOTAL RELEASES), in lb, or g for dioxins | lb | 125,166 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epa_tri_energy_releases_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
