# `eia860_solar_generators`

One solar generator from Form EIA-860's solar schedule (3_3) for data year 2025, sheets Operable, Retired and Canceled, with its tracking, panel materials, angles, DC capacity and net metering.

| | |
|---|---|
| Shape | entities (eia860 family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is the data year (2025). status_date is the first day of the month of operation (operable) or of retirement (retired), empty for the canceled and the indefinitely postponed. |
| Span | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (snapshot) |
| Rows | 8,520 in the staged file; 8,520 in coverage.csv; 8,520 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (each row's retrieved_at); header: Retrieved: 20261023T071356Z (UTC) by warehouse/connectors/eia860_schedules.py (the zip retrieved 2026-10-23T03:33:49Z) |
| Revisions | A snapshot; each run replaces the table whole with the newest final year EIA's page links, so an earlier year is not kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860 Annual Electric Generator Report, solar generators' details, https://www.eia.gov/electricity/data/eia860/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-860"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860_schedules.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860 Annual Electric Generator Report, solar generators' details. Via the Energy Research Warehouse (ERW), table `eia860_solar_generators`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860_solar:<plant code>:<generator id>; EIA-860M's tables name the same generator eia860:<plant code>:<generator id>. Type: text. for example eia860_solar:10029:PV, eia860_solar:1016:10, eia860_solar:10224:SOLAR; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always generator. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The plant's name. Type: text. for example (3K) 59 Hetcheltown Rd, 0 Hammond St CSG, 0 Middle; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AK, US-AL, US-AR; 50 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Not filled: the plant's coordinates are in eia860_plants_annual. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Not filled: the plant's coordinates are in eia860_plants_annual. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: EIA's nameplate capacity (AC). Unit: MW. Type: number. lowest 0.1, highest 2250.0; 552 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: EIA's code (x_eia_status) as the standard's word: OP, OA, OS operating; RE retired; CN withdrawn; IP suspended (the solar file has no Proposed sheet). Type: text. values: operating, retired, suspended, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The first day of the month of operation (operable) or of retirement (retired); empty for the canceled and postponed. Type: date. earliest 2001-05-01, latest 2025-12-01; 223 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The reporting utility's name (EIA's Utility Name). Type: text. for example 0HAM WHAM8 Solar, LLC, 1001 Ebenezer Church Solar, LLC, 1008 Matthews Solar, LLC; 2703 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia860:solar (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T03:33:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data year, 2025. Type: integer. values: 2025 (read 2026-11-20). |
| `x_plant_code` | EIA's plant code | none | Type: integer. lowest 116, highest 70438; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant Code. |
| `x_generator_id` | EIA's generator identifier within the plant | none | Type: text. for example 0000A, 0000B, 0000D; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Generator ID. |
| `x_state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AL, AR; 50 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `x_eia_status` | EIA's status code of the generator, kept as given (OP, SB, OA, OS operating or standby; P, L, T planned; U, V, TS under construction; RE retired; CN canceled; IP indefinitely postponed) | none | Type: text. values: CN, IP, OA, OP, OS, RE (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `x_sheet` | The sheet of EIA's workbook the row came from (Operable, or Retired and Canceled) | none | Type: text. values: Operable, Retired and Canceled (read 2026-11-20). An empty cell: never empty. |
| `x_utility_id` | EIA's identifier of the reporting utility, the one responsible for the generator's day-to-day operation | none | Type: integer. lowest 195, highest 68026; 2705 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Utility ID. |
| `x_county` | The plant's county as EIA gives it | none | Type: text. for example Accomack, Ada, Adair; 950 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: County. |
| `x_technology` | EIA's high-level description of the technology the generator uses | none | Type: text. values: Solar Photovoltaic, Solar Thermal with Energy Storage, Solar Thermal without Energy Storage (read 2026-11-20). An empty cell: never empty. The source's name: Technology. |
| `x_prime_mover` | EIA's prime mover code: PV photovoltaic, ST steam turbine (solar thermal), CP concentrated solar power storage, OT other | none | Type: text. values: CP, OT, PV, ST (read 2026-11-20). An empty cell: never empty. The source's name: Prime Mover. |
| `x_sector_name` | EIA's sector of the plant: Electric Utility, IPP (independent power producer), Commercial or Industrial, each CHP (combined heat and power) or Non-CHP | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP CHP, IPP Non-CHP, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: never empty. |
| `x_sector` | EIA's sector number of the plant (1 electric utility, 2 and 3 IPP non-CHP and CHP, 4 and 5 commercial, 6 and 7 industrial; x_sector_name gives its words) | none | Type: integer. values: 1, 2, 3, 4, 5, 6, 7 (read 2026-11-20). An empty cell: never empty. |
| `x_summer_capacity_mw` | EIA's net summer capacity of the generator | MW | Unit: MW. Type: number. lowest 0.06, highest 2250.0; 593 distinct values (read 2026-11-20). An empty cell: EIA gives none (1 row). The source's name: Summer Capacity (MW). |
| `x_winter_capacity_mw` | EIA's net winter capacity of the generator | MW | Unit: MW. Type: number. lowest 0.06, highest 2250.0; 605 distinct values (read 2026-11-20). An empty cell: EIA gives none (5 rows). The source's name: Winter Capacity (MW). |
| `x_operating_month` | The month the generator began commercial operation | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Never operated (canceled or postponed). The source's name: Operating Month. |
| `x_operating_year` | The year the generator began commercial operation | none | Type: integer. lowest 1984, highest 2025; 32 distinct values (read 2026-11-20). An empty cell: Never operated (canceled or postponed). The source's name: Operating Year. |
| `x_lenses_mirrors` | Whether lenses or mirrors are used at this solar unit, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Lenses / Mirrors?. |
| `x_single_axis_tracking` | Whether single-axis tracking (panels turning on one axis to follow the sun) is used, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Single-Axis Tracking?. |
| `x_dual_axis_tracking` | Whether dual-axis tracking is used, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Dual-Axis Tracking?. |
| `x_fixed_tilt` | Whether fixed tilt (panels that do not move) is used, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Fixed Tilt?. |
| `x_bifacial` | Whether bifacial panels (taking light on both faces) are used, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Bifacial. |
| `x_east_west_fixed_tilt` | Whether east-west fixed tilt is used, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: East West Fixed Tilt?. |
| `x_parabolic_trough` | Whether parabolic trough (solar thermal) technology is used, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Parabolic Trough?. |
| `x_linear_fresnel` | Whether linear Fresnel (solar thermal) technology is used, Y or N | none | Type: text. values: N (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Linear Fresnel?. |
| `x_power_tower` | Whether a power tower (solar thermal) is used, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Power Tower?. |
| `x_dish_engine` | Whether dish engines are used, Y or N | none | Type: text. values: N (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Dish Engine?. |
| `x_other_solar_technology` | Whether another solar technology is used, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Other Solar Technology?. |
| `x_azimuth_angle` | The azimuth angle (compass direction faced) of a fixed tilt or single-axis unit | degree | Unit: degree. Type: number. lowest -90.0, highest 360.0; 264 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Azimuth Angle. |
| `x_tilt_angle` | The tilt angle of a fixed tilt or single-axis unit | degree | Unit: degree. Type: number. lowest -60.0, highest 90.0; 106 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Tilt Angle. |
| `x_dc_net_capacity_mw` | The net capacity of this photovoltaic generator in direct current under standard test conditions (1000 W/m2, 25 C) | MW | Unit: MW. Type: number. lowest 0.1, highest 966.8; 1312 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: DC Net Capacity (MW). |
| `x_crystalline_silicon` | Whether any panels are crystalline silicon, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Crystalline Silicon?. |
| `x_thin_film_cdte` | Whether any panels are thin-film cadmium telluride (CdTe), Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Thin-Film (CdTe)?. |
| `x_thin_film_a_si` | Whether any panels are thin-film amorphous silicon (A-Si), Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Thin-Film (A-Si)?. |
| `x_thin_film_cigs` | Whether any panels are thin-film CIGS, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Thin-Film (CIGS)?. |
| `x_thin_film_other` | Whether any panels are of another thin-film material, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Thin-Film (Other)?. |
| `x_other_materials` | Whether any panels are of other materials, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Other Materials?. |
| `x_net_metering_agreement` | Whether the generator's output is part of a net metering agreement: Y, N, or X as EIA gives it | none | Type: text. values: N, X, Y (read 2026-11-20). An empty cell: EIA gives none. The source's name: Net Metering Agreement?. |
| `x_net_metering_dc_capacity_mw` | The DC capacity that is part of a net metering agreement | MW | Unit: MW. Type: number. lowest 0.1, highest 250.0; 115 distinct values (read 2026-11-20). An empty cell: No net metering capacity given. The source's name: Net Metering DC Capacity (MW). |
| `x_virtual_net_metering_agreement` | Whether the output is part of a virtual net metering agreement: Y, N, or X as EIA gives it | none | Type: text. values: N, X, Y (read 2026-11-20). An empty cell: EIA gives none. The source's name: Virtual Net Metering Agreement?. |
| `x_virtual_net_metering_dc_capacity_mw` | The DC capacity that is part of a virtual net metering agreement | MW | Unit: MW. Type: number. lowest 0.1, highest 231.7; 104 distinct values (read 2026-11-20). An empty cell: No virtual net metering capacity given. The source's name: Virtual Net Metering DC Capacity (MW). |
| `x_retirement_month` | The month the generator retired | none | Type: integer. values: 1, 10, 11, 12, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Not retired. The source's name: Retirement Month. |
| `x_retirement_year` | The year the generator retired | none | Type: integer. values: 2001, 2011, 2013, 2014, 2015, 2016, 2018, 2019, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: Not retired. The source's name: Retirement Year. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860_solar_generators.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
