# `blm_ca_renewable_rows`

One renewable energy right-of-way on public lands in California (verified or preliminary), from the Bureau of Land Management's California renewable energy projects layers.

| | |
|---|---|
| Shape | entities (other_sources family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the effective date; the table is a snapshot as read on its retrieved_at. |
| Span | 2026-10-23T12:41:42Z to 2026-10-23T12:41:42Z (snapshot) |
| Rows | 57 in the staged file; 57 in coverage.csv; 57 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:41:42Z to 2026-10-23T12:41:42Z (each row's retrieved_at); header: Retrieved: 20261023T124332Z (UTC) by warehouse/connectors/blm_renewable.py; the layers retrieved 2026-10-23T12:41:42Z |
| Revisions | Rewritten whole as one snapshot by each run from BLM's two layers; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; acre; degree |
| Publishers | U.S. Department of the Interior, Bureau of Land Management (BLM) |
| Source | U.S. Department of the Interior, Bureau of Land Management (BLM), BLM CA Renewable Energy Projects (verified and preliminary renewable energy rights-of-way), https://gis.blm.gov/caarcgis/rest/services/RenewableEnergy/BLM_CA_Renewable_Energy_Projects/FeatureServer |
| License | the service's notice: data provided as is; cite BLM as the source; describe modifications; do not imply BLM approved changes. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/blm_ca_renewable_rows.md |

## Cite

U.S. Department of the Interior, Bureau of Land Management (BLM). BLM CA Renewable Energy Projects (verified and preliminary renewable energy rights-of-way). Via the Energy Research Warehouse (ERW), table `blm_ca_renewable_rows`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: blm_row:<BLM serial number, spaces removed>. Type: text. for example blm_row:CACA009501, blm_row:CACA009755, blm_row:CACA011688A; 57 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: project on every row. Type: text. values: project (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: BLM's project name (the holder or applicant as BLM writes it). Type: text. for example Aero Power, LLC - Campo, Alta East X, LLC, Alta Windpower Dev. LLC - Alta 1; 55 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-CA on every row. Type: text. values: US-CA (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled: BLM gives no capacity. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: BLM's disposition is in x_disposition. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The right-of-way's effective date. Type: date. earliest 1982-12-08, latest 2014-03-21; 32 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: blm:ca_renewable_energy_projects (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://gis.blm.gov/caarcgis/rest/services/RenewableEnergy/BLM_CA_Renewable_Energy_Projects/FeatureServer/0/query?where=1%3D1&outFields=*&returnGeometry=false&f=json, https://gis.blm.gov/caarcgis/rest/services/RenewableEnergy/BLM_CA_Renewable_Energy_Projects/FeatureServer/1/query?where=1%3D1&outFields=*&returnGeometry=false&f=json (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:41:42Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_layer` | BLM's layer: verified (layer 0) or preliminary (layer 1) renewable energy rights-of-way | none | Type: text. values: preliminary, verified (read 2026-11-20). An empty cell: never empty. |
| `x_serial_number` | BLM's serial number of the case | none | Type: text. for example CACA 009501, CACA 009755, CACA 011688A; 57 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_disposition` | BLM's disposition: Authorized, Pending or Closed | none | Type: text. values: Authorized, Closed, Pending (read 2026-11-20). An empty cell: never empty. The source's name: Disposition. |
| `x_case_type` | BLM's case type (ROW-SOLAR DEV FAC solar development, ROW-WIND DEV FAC wind development, ROW-WIND PROJ TEST wind testing) | none | Type: text. values: ROW-SOLAR DEV FAC, ROW-WIND DEV FAC, ROW-WIND PROJ TEST (read 2026-11-20). An empty cell: never empty. The source's name: CaseType. |
| `x_case_type_code` | BLM's code of the case type | none | Type: integer. values: 283002, 283003, 283103 (read 2026-11-20). An empty cell: never empty. The source's name: CaseTypeCode. |
| `x_commodity` | BLM's commodity (solar or wind energy facilities), as written | none | Type: text. values: SOLAR ENERGY FACILITIES, Solar Energy Facilities, Wind Energy Facilities (read 2026-11-20). An empty cell: never empty. The source's name: Commodity. |
| `x_project_type` | BLM's project type (CSP, PV, testing, turbines) | none | Type: text. values: CSP, PV, testing, turbines (read 2026-11-20). An empty cell: BLM leaves the field blank. The source's name: ProjectType. |
| `x_application_date` | The application date | none | Type: date. earliest 1981-03-19, latest 2016-05-23; 50 distinct values (read 2026-11-20). An empty cell: BLM leaves the field blank. The source's name: ApplicationDate. |
| `x_effective_date` | The effective date | none | Type: date. earliest 1982-12-08, latest 2014-03-21; 32 distinct values (read 2026-11-20). An empty cell: BLM leaves the field blank. The source's name: EffectiveDate. |
| `x_expiration_date` | The expiration date | none | Type: date. values: 2013-01-25, 2013-03-30, 2013-09-06, 2014-03-30, 2014-06-01, 2014-09-30, 2015-06-25, 2015-12-31, 2017-10-25, 2022-12-27, 2027-02-25, 2027-04-01, 2028-01-31, 2028-12-31, 2037-12-14, 2038-12-08, 2038-12-31, 2039-12-31, 2040-12-31, 2041-12-31, 2042-12-31, 2043-12-31 (read 2026-11-20). An empty cell: BLM leaves the field blank. The source's name: ExpirationDate. |
| `x_expiration_year` | The expiration year | none | Type: integer. values: 2013, 2014, 2015, 2017, 2022, 2027, 2028, 2037, 2038, 2039, 2040, 2041, 2042, 2043 (read 2026-11-20). An empty cell: BLM leaves the field blank. The source's name: ExpirationYear. |
| `x_project_acres` | The project's acres | acre | Unit: acre. Type: integer. lowest 20, highest 30810; 36 distinct values (read 2026-11-20). An empty cell: BLM leaves the field blank. The source's name: ProjectAcres. |
| `x_blm_acres` | The acres on BLM land | acre | Unit: acre. Type: integer. lowest 13, highest 37219; 53 distinct values (read 2026-11-20). An empty cell: BLM leaves the field blank. The source's name: BLMAcres. |
| `x_data_source` | BLM's data source field as written (Application, LR2000, a map, a shapefile) | none | Type: text. values: A. Shaffer legals, App. Map, Application, Application Map, ApplicationM&B, LR2000, MTP Drawing, MTP map, legals, POD, Shapefile-company (read 2026-11-20). An empty cell: never empty. The source's name: DataSource. |
| `x_remarks` | BLM's remarks | none | Type: text. for example 5/28/10Deleted Sec26&27l;4/28/11enXcoverbal2 incl. samelands; Amended 8/11, 6.5 sections of LWCF land within project; within 29Palms Base expansionzone, Amended 1/15/2008; Amended via POD 2/2011; 42 distinct values (read 2026-11-20). An empty cell: BLM leaves the field blank. The source's name: Remarks. |
| `x_in_time` | not documented by the source | none | Type: text. values: 1st (read 2026-11-20). An empty cell: never empty. The source's name: InTime. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/blm_ca_renewable_rows.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
