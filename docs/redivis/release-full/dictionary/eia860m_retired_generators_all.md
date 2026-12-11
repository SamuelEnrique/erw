# `eia860m_retired_generators_all`

One generator EIA lists as retired in its monthly inventory, Form EIA-860M (sheets Retired and Retired_PR), whatever its retirement year, for one vintage month.

| | |
|---|---|
| Shape | entities (eia860m family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is EIA's month (YYYY-MM). retirement_date and status_date are the first day of EIA's retirement month; EIA gives months, not days. |
| Span | 2026-10-06T09:55:47Z to 2026-10-06T09:55:47Z (snapshot) |
| Rows | 7,334 in the staged file; 7,334 in coverage.csv; 7,334 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T09:55:47Z to 2026-10-06T09:55:47Z (each row's retrieved_at); header: Retrieved: 20261006T095425Z (UTC) by warehouse/connectors/eia860m_retired_all.py |
| Revisions | A snapshot of one vintage; a new vintage replaces the rows, but only when someone runs the connector (no schedule runs it). |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860M, Monthly Update to the Annual Electric Generator Report: the Retired sheets, every year, https://www.eia.gov/electricity/data/eia860m/ |
| License | public (EIA-PD). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860m_retired_generators_all.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860M, Monthly Update to the Annual Electric Generator Report: the Retired sheets, every year. Via the Energy Research Warehouse (ERW), table `eia860m_retired_generators_all`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860:<plant id>:<generator id>. Type: text. for example eia860:10002:GEN1, eia860:10003:VBPT, eia860:10004:TG1; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always generator. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: EIA's plant name. Type: text. for example 1420 Coil Av #C, 1515 S Caron Road, 2 AC Station; 2654 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AK, US-AL, US-AR; 52 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest 18.003, highest 71.292; 2603 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest -171.7124, highest -65.6952; 2598 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: EIA's nameplate capacity, equal to nameplate_mw in every row. Unit: MW. Type: number. lowest 0.1, highest 1425.6; 776 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Always retired. Type: text. values: retired (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The first day of EIA's retirement month (equal to retirement_date in every row). Type: date. earliest 1972-11-01, latest 2026-08-01; 309 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: EIA's Entity Name, the utility that operated the generator. Type: text. for example 3 MW LLC, 31st Street Energy LLC, 5 Research Parkway Wallingford LLC; 1721 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:860m:retired (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860m/xls/august_generator2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-06T09:55:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: EIA's inventory month, YYYY-MM. Type: text. values: 2026-08 (read 2026-11-20). |
| `plant_id` | EIA's plant identifier | none | Type: integer. lowest 1, highest 69979; 2662 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant ID. |
| `generator_id` | EIA's generator identifier within the plant | none | Type: text. for example 00001, 0001, 0002; 1743 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Generator ID. |
| `utility_id` | EIA's identifier of the operating utility (its Entity ID) | none | Type: integer. lowest 25, highest 67826; 1728 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Entity ID. |
| `state` | The plant's state, two-letter postal code (the 50 states, DC and PR) | none | Type: text. for example AK, AL, AR; 52 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant State. |
| `county` | The plant's county, as EIA names it | none | Type: text. for example ANOKA, Ada, Adair; 927 distinct values (read 2026-11-20). An empty cell: EIA gives no county (2 rows). The source's name: County. |
| `balancing_authority` | The balancing authority (the grid operator of the area) the plant was in, EIA's code | none | Type: text. for example AECI, AVA, AZPS; 58 distinct values (read 2026-11-20). An empty cell: EIA gives none (1,425 generators, most retired before 2010). The source's name: Balancing Authority Code. |
| `sector` | EIA's sector of the plant: Electric Utility, IPP (independent power producer), Commercial or Industrial, each CHP (combined heat and power) or Non-CHP | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP CHP, IPP Non-CHP, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: EIA gives no sector (4 rows). The source's name: Sector. |
| `technology` | EIA's technology text for the generator (23 values) | none | Type: text. values: All Other, Batteries, Conventional Hydroelectric, Conventional Steam Coal, Flywheels, Geothermal, Hydroelectric Pumped Storage, Landfill Gas, Municipal Solid Waste, Natural Gas Fired Combined Cycle, Natural Gas Fired Combustion Turbine, Natural Gas Internal Combustion Engine, Natural Gas Steam Turbine, Nuclear, Onshore Wind Turbine, Other Gases, Other Natural Gas, Other Waste Biomass, Petroleum Coke, Petroleum Liquids, Solar Photovoltaic, Solar Thermal without Energy Storage, Wood/Wood Waste Biomass (read 2026-11-20). An empty cell: never empty. The source's name: Technology. |
| `technology_group` | An ERW grouping of EIA's technology text for maps and filters (coal, natural_gas, storage and the others) | none | Type: text. values: biomass, coal, geothermal, hydro, natural_gas, nuclear, other, petroleum, solar, storage, wind (read 2026-11-20). An empty cell: never empty. |
| `prime_mover` | EIA's prime mover code: the kind of engine or turbine (GT gas turbine, IC internal combustion, BA battery and the others) | none | Type: text. values: BA, BT, CA, CS, CT, FC, FW, GT, HY, IC, OT, PS, PV, ST, WT (read 2026-11-20). An empty cell: never empty. The source's name: Prime Mover Code. |
| `prime_mover_label` | The prime mover code's meaning, from the EIA-860 instructions | none | Type: text. values: Combined cycle combustion turbine part, Combined cycle single shaft, Combined cycle steam part, Combustion (gas) turbine, Energy storage, battery, Energy storage, flywheel, Energy storage, reversible hydraulic turbine (pumped storage), Fuel cell, Hydraulic turbine (conventional hydro), Internal combustion engine, Other, Photovoltaic, Steam turbine, Turbines used in a binary cycle (geothermal), Wind turbine, onshore (read 2026-11-20). An empty cell: never empty. |
| `energy_source` | EIA's energy source code: the generator's main fuel or energy (BIT bituminous coal, DFO distillate fuel oil and the others) | none | Type: text. for example AB, BFG, BIT; 34 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Energy Source Code. |
| `energy_source_label` | The energy source code's meaning, from the EIA-860 instructions | none | Type: text. for example Agricultural by-products, Bituminous coal, Black liquor; 34 distinct values (read 2026-11-20). An empty cell: never empty. |
| `nameplate_mw` | EIA's nameplate capacity: the generator's rated output | MW | Unit: MW. Type: number. lowest 0.1, highest 1425.6; 776 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Nameplate Capacity (MW). |
| `net_summer_mw` | EIA's net summer capacity: the output the generator could deliver in summer, net of its own use | MW | Unit: MW. Type: number. lowest 0.0, highest 1305.0; 804 distinct values (read 2026-11-20). An empty cell: EIA gives none (56 rows). The source's name: Net Summer Capacity (MW). |
| `net_winter_mw` | EIA's net winter capacity: the output the generator could deliver in winter, net of its own use | MW | Unit: MW. Type: number. lowest 0.0, highest 1333.0; 806 distinct values (read 2026-11-20). An empty cell: EIA gives none (57 rows). The source's name: Net Winter Capacity (MW). |
| `eia_status` | EIA's status code: always RE, retired | none | Type: text. values: RE (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `eia_status_label` | The status code's words as EIA prints them (always Retired) | none | Type: text. values: Retired (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `retirement_date` | The first day of the month the generator retired, as EIA gives it | none | Type: date. earliest 1972-11-01, latest 2026-08-01; 309 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Retirement Year and Month. |
| `operating_year` | The year the generator began commercial operation, as EIA gives it | none | Type: integer. lowest 1898, highest 2024; 124 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Operating Year. |
| `operating_month` | The month (1 to 12) the generator began commercial operation, as EIA gives it; 0 in 44 rows | none | Type: integer. values: 0, 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 88, 9, 99 (read 2026-11-20). An empty cell: never empty. The source's name: Operating Month. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860m_retired_generators_all.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
