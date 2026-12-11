# `ornl_eha_hydropower_units`

One U.S. hydropower or pumped storage generating unit, from ORNL's Existing Hydropower Assets (EHA) Unit Database, 2026.

| | |
|---|---|
| Shape | entities (ornl family; tier source) |
| Keys | entity_id |
| Time | No time column; the table is a snapshot of the 2026 edition; vintage is the workbook's last-modified time (UTC). |
| Span | 2026-10-23T11:18:37Z to 2026-10-23T11:18:37Z (snapshot) |
| Rows | 5,362 in the staged file; 5,362 in coverage.csv; 5,362 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T11:18:37Z to 2026-10-23T11:18:37Z (each row's retrieved_at); header: Retrieved: 20261023T111946Z (UTC) by warehouse/connectors/ornl_eha_units.py; the workbook retrieved 2026-10-23T11:18:37Z, last modified 2026-06-24T16:53:31Z |
| Revisions | A snapshot of one yearly edition, replaced whole by each run. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; ft; hp; rpm |
| Publishers | Oak Ridge National Laboratory (ORNL), HydroSource |
| Source | Oak Ridge National Laboratory (ORNL), HydroSource, Existing Hydropower Assets (EHA) Unit Database, https://hydrosource.ornl.gov/data/datasets/eha-unit-2026/ |
| License | HydroSource's Data Use Policy: data hosted on HydroSource is openly shared, without restriction, in accordance with the Department of Energy's Public Access Plan; cite the authors, title, publisher and DOI. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ornl_hydropower.md |

## Cite

Oak Ridge National Laboratory (ORNL), HydroSource. Existing Hydropower Assets (EHA) Unit Database. Via the Energy Research Warehouse (ERW), table `ornl_eha_hydropower_units`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: ornl_eha_unit:<EHA_PtGnID>. Type: text. for example ornl_eha_unit:hc0001_p01_1, ornl_eha_unit:hc0001_p01_2, ornl_eha_unit:hc0002_p01_1; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always generator. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: '<plant name>, unit <EHA unit id>'. Type: text. for example 29 Mile Creek Diversion, unit 1, 45 Mile Hydroelectric Project, unit 1, 45 Mile Hydroelectric Project, unit 2; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: the sheet gives no state; the plant's state is in ornl_eha_hydropower_plants, joined by eha_plant_id. Type: empty. no cell holds a value (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: The plant's. Unit: degree. Type: number. lowest 18.017, highest 61.6; 2184 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: The plant's. Unit: degree. Type: number. lowest -174.197, highest -65.794; 2193 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: The unit's capacity. Unit: MW. Type: number. lowest 0.0, highest 805.0; 680 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: Not filled: the plant's owner is in plant_owner. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ornl:eha_unit (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://hydrosource.s3.us-east-2.amazonaws.com/files/data/datasets/eha-unit-2026/ORNL_EHAHydroUnit_PublicFY2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T11:18:37Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time, UTC. Type: utc time. values: 2026-06-24T16:53:31Z (read 2026-11-20). |
| `eha_plant_id` | ORNL's EHA identifier of the unit's plant, the key to ornl_eha_hydropower_plants | none | Type: text. for example hc0001_p01, hc0002_p01, hc0003_p01; 2258 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: EHA_PtID. |
| `plant_owner` | The owner of the plant facility (where the plant is not in EIA's data, the original licensed or exempted owner, which may be out of date) | none | Type: text. for example 2C Land & Cattle Company, LLC, 5440 Hydro, Inc., 8 CHURCH LANE, LLC.; 1049 distinct values (read 2026-11-20). An empty cell: ORNL names no owner. The source's name: Pt_Own. |
| `unit_type` | The type of unit: HY conventional hydro or PS pumped storage | none | Type: text. values: HY, PS (read 2026-11-20). An empty cell: never empty. The source's name: Type. |
| `eia_plant_id` | EIA's plant identification code | none | Type: integer. lowest 2, highest 69673; 1622 distinct values (read 2026-11-20). An empty cell: ORNL gives no EIA plant id. The source's name: EIA_PtID. |
| `eia_generator_id` | EIA's identification code of the unit (generator) | none | Type: text. for example 1, 10, 10A; 673 distinct values (read 2026-11-20). An empty cell: ORNL gives no EIA generator id. The source's name: EIA_GnID. |
| `eha_unit_id` | ORNL's EHA identification code of the unit within its plant | none | Type: text. for example 1, 10, 11; 74 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: EHA_GnID. |
| `ferc_plant_id` | FERC's plant identification code, as ORNL writes it | none | Type: text. for example 01 - 29 Mile Creek, 01 - A J Allen, 01 - A-Plant Powerhouse; 1738 distinct values (read 2026-11-20). An empty cell: ORNL gives no FERC plant id. The source's name: FC_PtID. |
| `first_year` | The year the unit came online | none | Type: integer. lowest 1891, highest 2025; 132 distinct values (read 2026-11-20). An empty cell: ORNL gives no year. The source's name: OpYear. |
| `refurbished_year` | The year the unit was refurbished or rehabilitated, or Unknown as ORNL writes it (most units) | none | Type: text. for example 1950, 1956, 1971; 49 distinct values (read 2026-11-20). An empty cell: ORNL's cell is blank (16 units). The source's name: RhYear. |
| `turbine_type` | The original turbine type (Francis, Kaplan, Pelton, Pump, Unknown and others) | none | Type: text. values: 10TR2, 5TR2, Archimedes Screw, Centrifugal, Francis, Horizontal Impulse, Horizontal Pump, Kaplan, Pelton, Pump, Unknown, Vertical (read 2026-11-20). An empty cell: ORNL's cell is blank (1 unit). The source's name: TbType. |
| `turbine_maker` | The manufacturer of the turbine | none | Type: text. for example A & D, ABNER DOBLE COMPANY ENGINEERS, ALSTH; 165 distinct values (read 2026-11-20). An empty cell: ORNL names no maker. The source's name: Maker. |
| `speed_rpm` | The turbine's speed, revolutions per minute | rpm | Unit: rpm. Type: number. lowest 54.5, highest 1730.0; 50 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: Speed_rpm. |
| `head_ft` | The turbine's rated head (the height the water falls), in feet | ft | Unit: ft. Type: number. lowest 1.08, highest 2558.0; 628 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: Head_ft. |
| `power_hp` | The turbine's power, in horsepower | hp | Unit: hp. Type: number. lowest 0.24, highest 960000.0; 1104 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: Power_hp. |
| `min_load_mw` | The unit's minimum load | MW | Unit: MW. Type: number. lowest 0.0, highest 320.0; 195 distinct values (read 2026-11-20). An empty cell: ORNL gives none. The source's name: MinMW. |
| `start_time` | The time from cold shutdown to full load as given: M minutes, H hours (10M, 1H, 12H) | none | Type: text. values: 1, 10M, 12H, 1H, OVER (read 2026-11-20). An empty cell: ORNL gives none. The source's name: StTime. |
| `huc` | The 12-digit hydrologic unit code (the watershed), as given | none | Type: number. lowest 10100040901.0, highest 210100050202.0; 1621 distinct values (read 2026-11-20). An empty cell: ORNL gives none (3 units). The source's name: HUC12_All. |
| `county_fips` | The county's FIPS (Federal Information Processing Standards) code | none | Type: integer. lowest 1001, highest 56039; 639 distinct values (read 2026-11-20). An empty cell: ORNL gives no code. The source's name: FIPS_Census. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ornl_eha_hydropower_units.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
