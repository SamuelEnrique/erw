# `eia860m_retired_generators`

One generator retired in the vintage year or the year before, from EIA's monthly inventory, Form EIA-860M, for one vintage month.

| | |
|---|---|
| Shape | entities (eia860m family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is EIA's month (YYYY-MM). retirement_date and status_date are the first day of EIA's retirement month. |
| Span | 2026-12-11T15:03:20Z to 2026-12-11T15:03:20Z (snapshot) |
| Rows | 265 in the staged file; 265 in coverage.csv; 265 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-25T15:07:17Z to 2026-11-25T15:07:17Z (each row's retrieved_at); header: Retrieved: 20261211T150320Z (UTC) by warehouse/connectors/eia860.py |
| Revisions | A snapshot of one vintage; a new vintage replaces its rows. Earlier vintages are in the raw files and the archive. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW; MWh; degree |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860M, Monthly Update to the Annual Electric Generator Report, https://www.eia.gov/electricity/data/eia860m/ |
| License | public (EIA-PD). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860m_retired_generators.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860M, Monthly Update to the Annual Electric Generator Report. Via the Energy Research Warehouse (ERW), table `eia860m_retired_generators`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860:<plant id>:<generator id>. Type: text. for example eia860:10004:TG1, eia860:1073:1, eia860:113:1; 260 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always generator. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: EIA's plant name. Type: text. for example Aera San Ardo Cogen Facility, Allen, Alliant SBG 9802 Toyota; 117 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AK, US-AZ, US-CA; 40 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest 18.454087, highest 66.837778; 117 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest -163.7291, highest -66.14353; 116 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: EIA's nameplate capacity, the same as nameplate_mw. Unit: MW. Type: number. lowest 0.1, highest 820.0; 79 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Always retired. Type: text. values: retired (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The first day of EIA's retirement month (the same as retirement_date). Type: date. values: 2025-01-01, 2025-02-01, 2025-03-01, 2025-04-01, 2025-05-01, 2025-06-01, 2025-07-01, 2025-08-01, 2025-09-01, 2025-10-01, 2025-11-01, 2025-12-01, 2026-01-01, 2026-02-01, 2026-03-01, 2026-05-01, 2026-06-01, 2026-07-01, 2026-08-01, 2026-09-01 (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: EIA's Entity Name, the utility that operated the generator. Type: text. for example AES Distributed Energy, Acciona Energy USA Global, LLC, Aera Energy LLC-San Ardo; 110 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:860m (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860m/xls/september_generator2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T14:49:59Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: EIA's inventory month, YYYY-MM. Type: text. values: 2026-09 (read 2026-11-20). |
| `plant_id` | EIA's plant identifier | none | Type: integer. lowest 113, highest 69979; 117 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant ID. |
| `generator_id` | EIA's generator identifier within the plant | none | Type: text. for example 0002, 01, 0385; 140 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Generator ID. |
| `utility_id` | EIA's identifier of the operating utility (its Entity ID) | none | Type: integer. lowest 221, highest 67818; 110 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Entity ID. |
| `state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AZ, CA; 40 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant State. |
| `county` | The plant's county, as EIA names it | none | Type: text. for example Adams, Allegany, Anne Arundel; 99 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: County. |
| `balancing_authority` | The balancing authority (the grid operator of the area) the plant was in, EIA's code | none | Type: text. for example AZPS, BANC, BPAT; 30 distinct values (read 2026-11-20). An empty cell: EIA gives none, or writes NA. The source's name: Balancing Authority Code. |
| `sector` | EIA's sector of the plant: Electric Utility, IPP (independent power producer), Commercial or Industrial, each CHP (combined heat and power) or Non-CHP | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP CHP, IPP Non-CHP, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: never empty. The source's name: Sector. |
| `technology` | EIA's technology text for the generator | none | Type: text. values: All Other, Batteries, Conventional Hydroelectric, Conventional Steam Coal, Geothermal, Landfill Gas, Natural Gas Fired Combined Cycle, Natural Gas Fired Combustion Turbine, Natural Gas Internal Combustion Engine, Natural Gas Steam Turbine, Onshore Wind Turbine, Other Gases, Other Waste Biomass, Petroleum Liquids, Solar Photovoltaic, Wood/Wood Waste Biomass (read 2026-11-20). An empty cell: never empty. The source's name: Technology. |
| `technology_group` | An ERW grouping of EIA's technology text for maps and filters (solar, wind, natural_gas, storage and the others) | none | Type: text. values: biomass, coal, geothermal, hydro, natural_gas, other, petroleum, solar, storage, wind (read 2026-11-20). An empty cell: never empty. |
| `prime_mover` | EIA's prime mover code: the kind of engine or turbine (GT gas turbine, PV photovoltaic, BA battery and the others) | none | Type: text. values: BA, BT, CA, CT, GT, HY, IC, PV, ST, WT (read 2026-11-20). An empty cell: never empty. The source's name: Prime Mover Code. |
| `prime_mover_label` | The prime mover code's meaning, from the EIA-860 instructions | none | Type: text. values: Combined cycle combustion turbine part, Combined cycle steam part, Combustion (gas) turbine, Energy storage, battery, Hydraulic turbine (conventional hydro), Internal combustion engine, Photovoltaic, Steam turbine, Turbines used in a binary cycle (geothermal), Wind turbine, onshore (read 2026-11-20). An empty cell: never empty. |
| `energy_source` | EIA's energy source code: the generator's main fuel or energy (NG natural gas, SUN solar, MWH electricity stored and the others) | none | Type: text. values: BIT, BLQ, DFO, GEO, LFG, MWH, NG, OBG, OG, SUB, SUN, WAT, WDS, WH, WND (read 2026-11-20). An empty cell: never empty. The source's name: Energy Source Code. |
| `energy_source_label` | The energy source code's meaning, from the EIA-860 instructions | none | Type: text. values: Bituminous coal, Black liquor, Distillate fuel oil, Electricity used for energy storage, Geothermal, Landfill gas, Natural gas, Other biomass gas, Other gas, Solar, Subbituminous coal, Waste heat, Water, Wind, Wood/wood waste solids (read 2026-11-20). An empty cell: never empty. |
| `nameplate_mw` | EIA's nameplate capacity: the generator's rated output | MW | Unit: MW. Type: number. lowest 0.1, highest 820.0; 79 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Nameplate Capacity (MW). |
| `net_summer_mw` | EIA's net summer capacity: the output the generator could deliver in summer, net of its own use | MW | Unit: MW. Type: number. lowest 0.0, highest 900.0; 87 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Net Summer Capacity (MW). |
| `net_winter_mw` | EIA's net winter capacity: the output the generator could deliver in winter, net of its own use | MW | Unit: MW. Type: number. lowest 0.0, highest 900.0; 89 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Net Winter Capacity (MW). |
| `eia_status` | EIA's status code: always RE, retired | none | Type: text. values: RE (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `eia_status_label` | The status code's words as EIA prints them | none | Type: text. values: Retired (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `retirement_date` | The first day of the month the generator retired, as EIA gives it | none | Type: date. values: 2025-01-01, 2025-02-01, 2025-03-01, 2025-04-01, 2025-05-01, 2025-06-01, 2025-07-01, 2025-08-01, 2025-09-01, 2025-10-01, 2025-11-01, 2025-12-01, 2026-01-01, 2026-02-01, 2026-03-01, 2026-05-01, 2026-06-01, 2026-07-01, 2026-08-01, 2026-09-01 (read 2026-11-20). An empty cell: never empty. The source's name: Retirement Year and Month. |
| `operating_year` | The year the generator began commercial operation, as EIA gives it | none | Type: integer. lowest 1908, highest 2024; 67 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Operating Year. |
| `operating_month` | The month (1 to 12) the generator began commercial operation, as EIA gives it | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. The source's name: Operating Month. |
| `energy_capacity_mwh` | EIA's nameplate energy capacity: the energy a storage unit held | MWh | Unit: MWh. Type: number. values: 0.5, 1200, 16, 2, 4.1, 5, 8 (read 2026-11-20). An empty cell: EIA gives none (not a storage unit, mostly). The source's name: Nameplate Energy Capacity (MWh). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860m_retired_generators.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
