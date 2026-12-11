# `eia_uranium_facilities`

One U.S. uranium mill or heap leach facility (Table 3) or in-situ recovery plant (Table 4) of EIA's Domestic Uranium Production Report, with its owner, place, capacity and operating status by period.

| | |
|---|---|
| Shape | entities (eia family; tier source) |
| Keys | entity_id |
| Time | No time column. Each x_status_ column holds EIA's status for one period; vintage is the workbook's last-modified time. |
| Span | 2026-10-23T12:52:16Z to 2026-10-23T12:52:16Z (snapshot) |
| Rows | 24 in the staged file; 24 in coverage.csv; 24 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T12:52:16Z to 2026-10-23T12:52:16Z (each row's retrieved_at); header: Retrieved: 20261023T125503Z (UTC) by warehouse/connectors/eia_uranium_production.py; the workbooks retrieved 2026-10-23T12:52:16Z |
| Revisions | Rewritten whole by each run (write_snapshot). |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; short tons of ore per day or pounds U3O8 per year |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Domestic Uranium Production Report (Quarterly), https://www.eia.gov/uranium/production/quarterly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Domestic Uranium Production Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_uranium_production.md |

## Cite

U.S. Energy Information Administration (EIA). Domestic Uranium Production Report (Quarterly). Via the Energy Research Warehouse (ERW), table `eia_uranium_facilities`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia_uranium_facility:<name>. Type: text. values: eia_uranium_facility:alta_mesa_project, eia_uranium_facility:burke_hollow, eia_uranium_facility:crow_butte_operation, eia_uranium_facility:dewey_burdock_project, eia_uranium_facility:goliad_isr_uranium_project, eia_uranium_facility:hobson_isr_plant, eia_uranium_facility:jab_and_antelope, eia_uranium_facility:kingsville_dome_project, eia_uranium_facility:la_palangana, eia_uranium_facility:lost_creek_project, eia_uranium_facility:moore_ranch, eia_uranium_facility:nichols_ranch_isr_project, eia_uranium_facility:pathfinder_shirley_basin, eia_uranium_facility:reno_creek, eia_uranium_facility:rosita_project, eia_uranium_facility:ross_cpp, eia_uranium_facility:sheep_mountain, eia_uranium_facility:shootaring_canyon_uranium_mill, eia_uranium_facility:smith_ranch_highland_operation, eia_uranium_facility:sweetwater_uranium_inc, eia_uranium_facility:sweetwater_uranium_inc_isr, eia_uranium_facility:vasquez_project, eia_uranium_facility:white_mesa_mill, eia_uranium_facility:willow_creek_project_ludeman_christensen_ranch_and_irigaray (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: plant on every row. Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The facility's name as EIA writes it. Type: text. values: Alta Mesa Project, Burke Hollow, Crow Butte Operation, Dewey Burdock Project, Goliad Isr Uranium Project, Hobson Isr Plant, Jab And Antelope, Kingsville Dome Project, La Palangana, Lost Creek Project, Moore Ranch, Nichols Ranch Isr Project, Pathfinder Shirley Basin, Reno Creek, Rosita Project, Ross Cpp, Sheep Mountain, Shootaring Canyon Uranium Mill, Smith Ranch-Highland Operation, Sweetwater Uranium Inc., Sweetwater Uranium Inc. Isr, Vasquez Project, White Mesa Mill, Willow Creek Project (Ludeman, Christensen Ranch And Irigaray) (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the facility. Type: text. values: US-NE, US-SD, US-TX, US-UT, US-WY (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled: the capacity is in ore or pounds, in x_capacity. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: EIA's status of each period is in the x_status_ columns. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The owner, as EIA writes it. Type: text. values: Anfield Energy Inc., Cameco, Encore Alta Mesa, Llc, Encore Energy Corporation, Energy Fuels Resources (Usa) Inc., Lost Creek Isr Llc, Pathfinder Mines Company, Power Resources, Inc. Dba Cameco Resources, Strata Energy, Inc., Uranerz Energy Corporation Db For Energy Fuels, Uranium Energy Corp., Uranium Energy Corporation (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:uranium_production_quarterly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/uranium/production/quarterly/xls/qupd_tbl3.xlsx, https://www.eia.gov/uranium/production/quarterly/xls/qupd_tbl4.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T12:52:16Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2026-08-19T13:52:39Z, 2026-08-19T13:54:03Z (read 2026-11-20). |
| `x_kind` | mill (a mill or heap leach facility) or isr (an in-situ recovery plant) | none | Type: text. values: isr, mill (read 2026-11-20). An empty cell: never empty. |
| `x_location` | The facility's county and state as EIA writes them | none | Type: text. values: Bee, Texas, Brooks, Texas, Campbell and Johnson, Wyoming, Campbell, Wyoming, Carbon, Wyoming, Converse, Wyoming, Crook, Wyoming, Dawes, Nebraska, Duval, Texas, Fall River and Custer, South Dakota, Fremont, Wyoming, Garfield, Utah, Goliad, Texas, Johnson and Campbell, Wyoming, Karnes, Texas, Kleberg, Texas, San Juan, Utah, Sweetwater, Wyoming (read 2026-11-20). An empty cell: never empty. |
| `x_capacity` | The facility's capacity as EIA gives it, in x_capacity_unit | short tons of ore per day or pounds U3O8 per year | Unit: short tons of ore per day or pounds U3O8 per year. Type: integer. values: 0, 1000000, 1300000, 1400000, 1500000, 2000, 2000000, 3000, 3000000, 4000000, 4100000, 5500000, 725, 750, 800000 (read 2026-11-20). An empty cell: never empty. |
| `x_capacity_unit` | The unit of x_capacity: short tons of ore a day for a mill, pounds of U3O8 a year for a plant | none | Type: text. values: pounds U3O8 per year, short tons of ore per day (read 2026-11-20). An empty cell: never empty. |
| `x_status_2025` | EIA's operating status of the facility in 2025 (operating, standby, developing and the others) | none | Type: text. values: developing, operating, partially permitted and licensed, permitted and licensed, reclamation, restoration, standby, undeveloped (read 2026-11-20). An empty cell: EIA writes - or nothing. |
| `x_status_first_quarter_2026` | EIA's operating status of the facility in the first quarter of 2026 | none | Type: text. values: developing, inactive, operating, partially permitted and licensed, permitted and licensed, reclamation, restoration, standby, under construction, undeveloped (read 2026-11-20). An empty cell: EIA writes - or nothing. |
| `x_status_second_quarter_2026` | EIA's operating status of the facility in the second quarter of 2026 | none | Type: text. values: developing, inactive, operating, partially permitted and licensed, permitted and licensed, reclamation, restoration, standby, undeveloped (read 2026-11-20). An empty cell: EIA writes - or nothing. |
| `x_status_third_quarter_2026` | EIA's operating status of the facility in the third quarter of 2026 | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: EIA writes - or nothing (the quarter not yet reported in this release: no cell holds a value). |
| `x_status_fourth_quarter_2026` | EIA's operating status of the facility in the fourth quarter of 2026 | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: EIA writes - or nothing (the quarter not yet reported in this release: no cell holds a value). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_uranium_facilities.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
