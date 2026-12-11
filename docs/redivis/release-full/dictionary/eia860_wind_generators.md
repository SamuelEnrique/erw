# `eia860_wind_generators`

One wind generator from Form EIA-860's wind schedule (3_2) for data year 2025, sheets Operable, Retired and Canceled, with its turbines, their maker, model, design wind speed, wind class and hub height.

| | |
|---|---|
| Shape | entities (eia860 family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is the data year (2025). status_date is the first day of the month of operation (operable) or of retirement (retired), empty for the canceled and the indefinitely postponed. |
| Span | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (snapshot) |
| Rows | 1,745 in the staged file; 1,745 in coverage.csv; 1,745 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (each row's retrieved_at); header: Retrieved: 20261023T071356Z (UTC) by warehouse/connectors/eia860_schedules.py (the zip retrieved 2026-10-23T03:33:49Z) |
| Revisions | A snapshot; each run replaces the table whole with the newest final year EIA's page links, so an earlier year is not kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree; ft; mph |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860 Annual Electric Generator Report, wind generators' details, https://www.eia.gov/electricity/data/eia860/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-860"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860_schedules.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860 Annual Electric Generator Report, wind generators' details. Via the Energy Research Warehouse (ERW), table `eia860_wind_generators`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860_wind:<plant code>:<generator id>; EIA-860M's tables name the same generator eia860:<plant code>:<generator id>. Type: text. for example eia860_wind:10005:WTGS, eia860_wind:10191:EXIS, eia860_wind:10191:PLAN; 1745 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always generator. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The plant's name. Type: text. for example 1370 Shannon, 25 Mile Creek, 631-56 Airport Owner, LLC; 1471 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AK, US-AR, US-AZ; 44 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Not filled: the plant's coordinates are in eia860_plants_annual. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Not filled: the plant's coordinates are in eia860_plants_annual. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: EIA's nameplate capacity. Unit: MW. Type: number. lowest 0.1, highest 1215.0; 700 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: EIA's code (x_eia_status) as the standard's word: OP, OA, OS operating; RE retired; CN withdrawn; IP suspended (the wind file has no Proposed sheet). Type: text. values: operating, retired, suspended, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The first day of the month of operation (operable) or of retirement (retired); empty for the canceled and postponed. Type: date. earliest 1981-12-01, latest 2025-12-01; 302 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The reporting utility's name (EIA's Utility Name). Type: text. for example 1370 Shannon LLC, 631-56 Airport Owner, LLC, AEM Wind LLC; 770 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia860:wind (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T03:33:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data year, 2025. Type: integer. values: 2025 (read 2026-11-20). |
| `x_plant_code` | EIA's plant code | none | Type: integer. lowest 1, highest 69327; 1471 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant Code. |
| `x_generator_id` | EIA's generator identifier within the plant | none | Type: text. for example 0001, 0002, 001; 833 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Generator ID. |
| `x_state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AR, AZ; 44 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `x_eia_status` | EIA's status code of the generator, kept as given (OP, SB, OA, OS operating or standby; P, L, T planned; U, V, TS under construction; RE retired; CN canceled; IP indefinitely postponed) | none | Type: text. values: CN, IP, OA, OP, OS, RE (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `x_sheet` | The sheet of EIA's workbook the row came from (Operable, or Retired and Canceled) | none | Type: text. values: Operable, Retired and Canceled (read 2026-11-20). An empty cell: never empty. |
| `x_utility_id` | EIA's identifier of the reporting utility, the one responsible for the generator's day-to-day operation | none | Type: integer. lowest 219, highest 67873; 770 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Utility ID. |
| `x_county` | The plant's county as EIA gives it | none | Type: text. for example Adair, Adams, Alameda; 464 distinct values (read 2026-11-20). An empty cell: EIA gives none (4 rows). The source's name: County. |
| `x_technology` | EIA's high-level description of the technology the generator uses | none | Type: text. values: Offshore Wind Turbine, Onshore Wind Turbine (read 2026-11-20). An empty cell: never empty. The source's name: Technology. |
| `x_prime_mover` | EIA's prime mover code: WT onshore wind turbine, WS offshore wind turbine | none | Type: text. values: WS, WT (read 2026-11-20). An empty cell: never empty. The source's name: Prime Mover. |
| `x_sector_name` | EIA's sector of the plant: Electric Utility, IPP (independent power producer), Commercial or Industrial, each CHP (combined heat and power) or Non-CHP | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP Non-CHP, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: never empty. |
| `x_sector` | EIA's sector number of the plant (1 electric utility, 2 and 3 IPP non-CHP and CHP, 4 and 5 commercial, 6 and 7 industrial; x_sector_name gives its words) | none | Type: integer. values: 1, 2, 4, 5, 6, 7 (read 2026-11-20). An empty cell: never empty. |
| `x_summer_capacity_mw` | EIA's net summer capacity of the generator | MW | Unit: MW. Type: number. lowest 0.1, highest 1215.0; 702 distinct values (read 2026-11-20). An empty cell: EIA gives none (2 rows). The source's name: Summer Capacity (MW). |
| `x_winter_capacity_mw` | EIA's net winter capacity of the generator | MW | Unit: MW. Type: number. lowest 0.1, highest 1215.0; 705 distinct values (read 2026-11-20). An empty cell: EIA gives none (2 rows). The source's name: Winter Capacity (MW). |
| `x_operating_month` | The month the generator began commercial operation | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Never operated (canceled or postponed). The source's name: Operating Month. |
| `x_operating_year` | The year the generator began commercial operation | none | Type: integer. lowest 1981, highest 2025; 43 distinct values (read 2026-11-20). An empty cell: Never operated (canceled or postponed). The source's name: Operating Year. |
| `x_number_of_turbines` | The number of wind turbines (or hydrokinetic buoys) of the generator | count | Unit: count. Type: integer. lowest 0, highest 460; 192 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Turbines, or Hydrokinetic Buoys. |
| `x_predominant_turbine_manufacturer` | The predominant maker of the generator's turbines | none | Type: text. for example AOC, Acciona, Alstom; 41 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Predominant Turbine Manufacturer. |
| `x_predominant_turbine_model_number` | The predominant model number of the generator's turbines | none | Type: text. for example 1.5 S, 1.5 SE, 1.5 SLE; 207 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Predominant Turbine Model Number. |
| `x_design_wind_speed_mph` | The design average annual wind speed of the turbines (the most representative where they differ) | mph | Unit: mph. Type: number. lowest 0.0, highest 35.0; 113 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Design Wind Speed (mph). |
| `x_wind_quality_class` | The wind class the turbines are built for: 1 high wind (10 m/s annual average), 2 medium (8.5), 3 low (7.5), 4 very low (6) | none | Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: EIA gives none. The source's name: Wind Quality Class. |
| `x_turbine_hub_height_feet` | The hub height of the turbines (the most representative where they differ) | ft | Unit: ft. Type: number. lowest 60.0, highest 489.0; 211 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Turbine Hub Height (Feet). |
| `x_retirement_month` | The month the generator retired | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Not retired. The source's name: Retirement Month. |
| `x_retirement_year` | The year the generator retired | none | Type: integer. values: 2003, 2005, 2006, 2007, 2008, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: Not retired. The source's name: Retirement Year. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860_wind_generators.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
