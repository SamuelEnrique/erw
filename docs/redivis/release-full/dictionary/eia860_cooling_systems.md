# `eia860_cooling_systems`

One cooling system at a power plant in Form EIA-860's environmental schedules for data year 2025, with its type, water source and discharge, intake, ponds, towers and costs.

| | |
|---|---|
| Shape | entities (eia860 family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is the data year (2025). status_date is the first day of the month in service of an operating system; a retired one has none (the sheet gives no retirement month). |
| Span | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (snapshot) |
| Rows | 1,797 in the staged file; 1,797 in coverage.csv; 1,797 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (each row's retrieved_at); header: Retrieved: 20261023T062130Z (UTC) by warehouse/connectors/eia860_environment.py (the zip retrieved 2026-10-23T03:33:49Z) |
| Revisions | A snapshot; each run replaces the table whole with the newest final year EIA's page links, so an earlier year is not kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; acre; acre-ft; degree; ft; gal/min; ratio; thousand USD |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860 Annual Electric Generator Report, cooling systems, https://www.eia.gov/electricity/data/eia860/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-860"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860_environment.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860 Annual Electric Generator Report, cooling systems. Via the Energy Research Warehouse (ERW), table `eia860_cooling_systems`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860_cooling:<plant code>:<cooling id>. Type: text. for example eia860_cooling:10017:CT01, eia860_cooling:1001:1, eia860_cooling:1001:2; 1797 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always equipment (Decision 54). Type: text. values: equipment (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The plant's name, the word cooling and the cooling id. Type: text. for example A B Brown cooling 1, A B Brown cooling 2, AES Alamitos Energy Center cooling ACC1Z; 1797 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AL, US-AR, US-AZ; 48 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Not filled. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Not filled. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: EIA's cooling status code (x_eia_status) as the standard's word: OP, SB, OS, SC operating; PL planned; CO under_construction; RE retired; CN withdrawn. Type: text. values: operating, planned, retired, under_construction, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The first day of the month in service (operating); empty for a retired system, as the sheet gives no retirement month. Type: date. earliest 1932-06-01, latest 2024-04-01; 563 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: EIA's Utility Name. Type: text. for example AES Alamitos Energy, LLC, AES Alamitos LLC, AES Huntington Beach Energy, LLC; 452 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia860:cooling (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T03:33:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data year, 2025. Type: integer. values: 2025 (read 2026-11-20). |
| `x_plant_code` | EIA's plant code | none | Type: integer. lowest 3, highest 68635; 923 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant Code. |
| `x_state` | The plant's state, two-letter postal code | none | Type: text. for example AL, AR, AZ; 48 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `x_eia_status` | EIA's status code of the cooling system, kept as given: OP operating, SB standby, OS out of service, SC cold standby, PL planned, CO under construction, RE retired, CN canceled | none | Type: text. values: CN, CO, OP, OS, PL, RE, SB, SC (read 2026-11-20). An empty cell: never empty. The source's name: Cooling Status. |
| `x_utility_id` | EIA's identifier of the utility that operates the plant | none | Type: integer. lowest 25, highest 67826; 452 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Utility ID. |
| `x_plant_name` | The plant's name | none | Type: text. for example A B Brown, AES Alamitos Energy Center, AES Alamitos LLC; 923 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant Name. |
| `x_cooling_id` | EIA's cooling system identifier within the plant | none | Type: text. for example 0, 001, 002; 488 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Cooling ID. |
| `x_cooling_status` | EIA's cooling system status code as EIA gives it (the same code as x_eia_status) | none | Type: text. values: CN, CO, OP, OS, PL, RE, SB, SC (read 2026-11-20). An empty cell: never empty. The source's name: Cooling Status. |
| `x_inservice_month` | The actual or projected month the cooling system entered service | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: EIA gives none. The source's name: Inservice Month. |
| `x_inservice_year` | The actual or projected year the cooling system entered service | none | Type: integer. lowest 1922, highest 2030; 94 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Inservice Year. |
| `x_cooling_type_1` | The type of cooling system, EIA's code (ON once through without ponds, OC with ponds, RI, RF, RN recirculating with induced, forced or natural draft towers, RC recirculating with ponds, DC dry air cooling, HR... hybrids, HT helper tower, OT other) | none | Type: text. values: DC, HRI, OC, ON, OT, RC, RF, RI, RN (read 2026-11-20). An empty cell: EIA gives none. The source's name: Cooling Type 1. |
| `x_cooling_type_2` | A second type of the cooling system, EIA's code (as x_cooling_type_1) | none | Type: text. values: DC, HRI, HT, OC, ON, OT, RC, RI (read 2026-11-20). An empty cell: No second type. The source's name: Cooling Type 2. |
| `x_cooling_type_3` | A third type of the cooling system, EIA's code (as x_cooling_type_1) | none | Type: text. values: HT (read 2026-11-20). An empty cell: No third type. The source's name: Cooling Type 3. |
| `x_cooling_type_4` | A fourth type of the cooling system, EIA's code (as x_cooling_type_1) | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Always empty: no system has a fourth type. The source's name: Cooling Type 4. |
| `x_percent_dry_cooling` | The share of the cooling load served by dry cooling, as a fraction (1 is all) | ratio | Unit: ratio. Type: number. values: 0, 0.2, 0.37, 0.4, 0.5, 0.54, 0.6, 1 (read 2026-11-20). An empty cell: EIA gives none. The source's name: Percent Dry Cooling. |
| `x_cooling_water_source` | The name of the river, lake or other source of the cooling water | none | Type: text. for example AWT, Alabama River, Albany Municipal Sewer Plant; 475 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Cooling Water Source. |
| `x_cooling_water_discharge` | The name of the water body the cooling water is discharged into | none | Type: text. for example (this is a zero discharge site), 3M Settling Pond, ALLEGHENY RIVER; 453 distinct values (read 2026-11-20). An empty cell: Blank when the discharge goes to the same water body as the source (EIA's rule), or none given. The source's name: Cooling Water Discharge. |
| `x_water_source_code` | The type of cooling water source: SW surface water, GW ground water, PD plant discharge water (such as treated wastewater), OT other | none | Type: text. values: GW, OT, PD, SW (read 2026-11-20). An empty cell: EIA gives none. The source's name: Water Source Code. |
| `x_water_type_code` | The type of cooling water: FR fresh, BR brackish, SA saline, BE reclaimed, OT other | none | Type: text. values: BE, BR, FR, OT, SA (read 2026-11-20). An empty cell: EIA gives none. The source's name: Water Type Code. |
| `x_intake_rate_at_100_gallons_per_minute` | Design cooling water flow at the intake at 100 percent load | gal/min | Unit: gal/min. Type: number. lowest 49.0, highest 3000000.0; 897 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Intake Rate at 100% (Gallons per Minute). |
| `x_chlorine_inservice_month` | The actual or projected month the chlorine discharge control equipment entered service | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: No chlorine discharge control reported. The source's name: Chlorine Inservice Month. |
| `x_chlorine_inservice_year` | The actual or projected year the chlorine discharge control equipment entered service | none | Type: integer. lowest 1938, highest 2026; 78 distinct values (read 2026-11-20). An empty cell: No chlorine discharge control reported. The source's name: Chlorine Inservice Year. |
| `x_pond_inservice_month` | The actual or projected month the cooling ponds entered service | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: No cooling pond reported. The source's name: Pond Inservice Month. |
| `x_pond_inservice_year` | The actual or projected year the cooling ponds entered service | none | Type: integer. lowest 1921, highest 2026; 47 distinct values (read 2026-11-20). An empty cell: No cooling pond reported. The source's name: Pond Inservice Year. |
| `x_pond_surface_area_acres` | The total surface area of the cooling pond | acre | Unit: acre. Type: number. lowest 1.74, highest 26800.0; 91 distinct values (read 2026-11-20). An empty cell: No cooling pond reported. The source's name: Pond Surface Area (Acres). |
| `x_pond_volume_acre_feet` | The total volume of water in the cooling pond | acre-ft | Unit: acre-ft. Type: number. lowest 4.3, highest 490000.0; 97 distinct values (read 2026-11-20). An empty cell: No cooling pond reported. The source's name: Pond Volume (Acre Feet). |
| `x_tower_inservice_month` | The actual or projected month the cooling towers entered service | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: No cooling tower reported. The source's name: Tower Inservice Month. |
| `x_tower_inservice_year` | The actual or projected year the cooling towers entered service | none | Type: integer. lowest 1943, highest 2030; 81 distinct values (read 2026-11-20). An empty cell: No cooling tower reported. The source's name: Tower Inservice Year. |
| `x_tower_type_1` | The type of cooling tower: MW mechanical draft wet, MD mechanical draft dry, NW natural draft wet, ND natural draft dry, WD wet and dry, OT other | none | Type: text. values: MD, MW, NW, WD (read 2026-11-20). An empty cell: No cooling tower reported. The source's name: Tower Type 1. |
| `x_tower_type_2` | A second type of cooling tower, EIA's code (as x_tower_type_1) | none | Type: text. values: MW, NW (read 2026-11-20). An empty cell: No second tower type. The source's name: Tower Type 2. |
| `x_tower_type_3` | A third type of cooling tower, EIA's code (as x_tower_type_1) | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Always empty: no system has a third tower type. The source's name: Tower Type 3. |
| `x_tower_type_4` | A fourth type of cooling tower, EIA's code (as x_tower_type_1) | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Always empty: no system has a fourth tower type. The source's name: Tower Type 4. |
| `x_tower_water_rate_gallons_per_minute` | The maximum design water flow through the cooling towers at 100 percent load | gal/min | Unit: gal/min. Type: number. lowest 578.99, highest 2480241.04; 564 distinct values (read 2026-11-20). An empty cell: No cooling tower reported, or none given. The source's name: Tower Water Rate (Gallons per Minute). |
| `x_power_requirement_mw` | The maximum power the cooling towers need at 100 percent load | MW | Unit: MW. Type: number. lowest 0.002, highest 95.0; 218 distinct values (read 2026-11-20). An empty cell: No cooling tower reported, or none given. The source's name: Power Requirement (MW). |
| `x_cost_total_thousand_dollars` | The installed cost of the existing cooling system, or the expected cost to bring a planned one into service | thousand USD | Unit: thousand USD. Type: integer. lowest 10, highest 340000; 1040 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Cost Total (Thousand Dollars). |
| `x_cost_ponds_thousand_dollars` | The installed (or expected) cost of the cooling ponds | thousand USD | Unit: thousand USD. Type: integer. lowest 10, highest 167000; 106 distinct values (read 2026-11-20). An empty cell: No pond cost given. The source's name: Cost Ponds (Thousand Dollars). |
| `x_cost_towers_thousand_dollars` | The installed (or expected) cost of the cooling towers | thousand USD | Unit: thousand USD. Type: integer. lowest 2, highest 278173; 563 distinct values (read 2026-11-20). An empty cell: No tower cost given. The source's name: Cost Towers (Thousand Dollars). |
| `x_cost_chlorine_equipment_thousand_dollars` | The installed (or expected) cost of the chlorine discharge control system | thousand USD | Unit: thousand USD. Type: integer. lowest 2, highest 18776; 107 distinct values (read 2026-11-20). An empty cell: No chlorine equipment cost given. The source's name: Cost Chlorine Equipment (Thousand Dollars). |
| `x_intake_distance_shore_feet` | The maximum distance from shore to the water intake | ft | Unit: ft. Type: number. lowest 0.0, highest 10000.0; 162 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Intake Distance Shore (Feet). |
| `x_outlet_distance_shore_feet` | The maximum distance from shore to the water outlet | ft | Unit: ft. Type: number. lowest 0.0, highest 10000.0; 143 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Outlet Distance Shore (Feet). |
| `x_intake_distance_surface_feet` | The average depth of the water intake below the surface | ft | Unit: ft. Type: number. lowest 0.0, highest 350.0; 77 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Intake Distance Surface (Feet). |
| `x_outlet_distance_surface_feet` | The average depth of the water outlet below the surface | ft | Unit: ft. Type: number. lowest 0.0, highest 300.0; 62 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Outlet Distance Surface (Feet). |
| `x_steam_plant_type` | EIA's steam plant type of the plant: 1 combustible-fueled steam capacity of 100 MW or more, 2 of 10 to 100 MW, 3 nuclear, combined cycle without duct firing or solar thermal steam of 100 MW or more, 4 the others (wind, PV, turbines, engines) | none | Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: never empty. The source's name: Steam Plant Type. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860_cooling_systems.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
