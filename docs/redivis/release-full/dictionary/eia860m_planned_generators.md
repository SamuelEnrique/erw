# `eia860m_planned_generators`

One planned generator (planned or under construction) in EIA's monthly inventory, Form EIA-860M, for one vintage month, the 50 states, DC and Puerto Rico.

| | |
|---|---|
| Shape | entities (eia860m family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is EIA's month (YYYY-MM). status_date is empty (no operating month yet); planned_operation_date is the first day of EIA's planned month. |
| Span | 2026-12-11T15:03:20Z to 2026-12-11T15:03:20Z (snapshot) |
| Rows | 2,328 in the staged file; 2,328 in coverage.csv; 2,328 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-25T15:07:17Z to 2026-11-25T15:07:17Z (each row's retrieved_at); header: Retrieved: 20261211T150320Z (UTC) by warehouse/connectors/eia860.py |
| Revisions | A snapshot of one vintage; a new vintage replaces its rows. Earlier vintages are in the raw files and the archive. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW; MWh; degree |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860M, Monthly Update to the Annual Electric Generator Report, https://www.eia.gov/electricity/data/eia860m/ |
| License | public (EIA-PD). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860m_planned_generators.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860M, Monthly Update to the Annual Electric Generator Report. Via the Energy Research Warehouse (ERW), table `eia860m_planned_generators`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860:<plant id>:<generator id>. Type: text. for example eia860:1024:8, eia860:10328:GEN11, eia860:10748:FUTR1; 2361 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always generator. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: EIA's plant name. Type: text. for example 100a Swiss Dale Farm, 20525 Nordhoff PV (North), 4786A George Washington, LLC; 1610 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AK, US-AL, US-AR; 52 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest 18.134597, highest 57.9449; 1544 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest -159.45, highest -65.82234; 1542 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: EIA's nameplate capacity, the same as nameplate_mw. Unit: MW. Type: number. lowest 0.1, highest 2640.0; 518 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: planned or under_construction, mapped from EIA's code in eia_status. Type: text. values: planned, under_construction (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: Not filled: a planned generator has no operating month yet. Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: EIA's Entity Name, the utility that will operate the generator. Type: text. for example 174 Power Global Corp., 201LC 8me LLC, 229HD 8me, LLC; 1000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:860m (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860m/xls/september_generator2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T14:49:59Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: EIA's inventory month, YYYY-MM. Type: text. values: 2026-09 (read 2026-11-20). |
| `plant_id` | EIA's plant identifier | none | Type: integer. lowest 56, highest 70587; 1610 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant ID. |
| `generator_id` | EIA's generator identifier within the plant | none | Type: text. for example 02B, 03A, 03B; 2007 distinct values (read 2026-11-20). An empty cell: EIA gives no generator id (1 row). The source's name: Generator ID. |
| `utility_id` | EIA's identifier of the operating utility (its Entity ID) | none | Type: integer. lowest 189, highest 68108; 1000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Entity ID. |
| `state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AL, AR; 52 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant State. |
| `county` | The plant's county, as EIA names it | none | Type: text. for example Acadia, Ada, Adams; 643 distinct values (read 2026-11-20). An empty cell: EIA gives no county. The source's name: County. |
| `balancing_authority` | The balancing authority (the grid operator of the area) the plant is in, EIA's code | none | Type: text. for example AECI, AVA, AVRN; 46 distinct values (read 2026-11-20). An empty cell: EIA gives none, or writes NA. The source's name: Balancing Authority Code. |
| `sector` | EIA's sector of the plant: Electric Utility, IPP (independent power producer), Commercial or Industrial, each CHP (combined heat and power) or Non-CHP | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP CHP, IPP Non-CHP, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: never empty. The source's name: Sector. |
| `technology` | EIA's technology text for the generator | none | Type: text. values: All Other, Batteries, Conventional Hydroelectric, Geothermal, Hydroelectric Pumped Storage, Landfill Gas, Municipal Solid Waste, Natural Gas Fired Combined Cycle, Natural Gas Fired Combustion Turbine, Natural Gas Internal Combustion Engine, Natural Gas Steam Turbine, Nuclear, Offshore Wind Turbine, Onshore Wind Turbine, Other Waste Biomass, Petroleum Liquids, Solar Photovoltaic, Solar Thermal without Energy Storage (read 2026-11-20). An empty cell: EIA gives no technology. The source's name: Technology. |
| `technology_group` | An ERW grouping of EIA's technology text for maps and filters (solar, wind, natural_gas, storage and the others) | none | Type: text. values: biomass, geothermal, hydro, natural_gas, nuclear, other, petroleum, solar, storage, wind (read 2026-11-20). An empty cell: EIA gives no technology. |
| `prime_mover` | EIA's prime mover code: the kind of engine or turbine (GT gas turbine, PV photovoltaic, BA battery and the others) | none | Type: text. values: BA, BT, CA, CC, CE, CS, CT, GT, HY, IC, OT, PS, PV, ST, WS, WT (read 2026-11-20). An empty cell: never empty. The source's name: Prime Mover Code. |
| `prime_mover_label` | The prime mover code's meaning, from the EIA-860 instructions | none | Type: text. values: Combined cycle combustion turbine part, Combined cycle single shaft, Combined cycle steam part, Combined cycle total unit, Combustion (gas) turbine, Energy storage, battery, Energy storage, compressed air, Energy storage, reversible hydraulic turbine (pumped storage), Hydraulic turbine (conventional hydro), Internal combustion engine, Other, Photovoltaic, Steam turbine, Turbines used in a binary cycle (geothermal), Wind turbine, offshore, Wind turbine, onshore (read 2026-11-20). An empty cell: never empty. |
| `energy_source` | EIA's energy source code: the generator's main fuel or energy (NG natural gas, SUN solar, MWH electricity stored and the others) | none | Type: text. values: AB, DFO, GEO, H2, LFG, MSW, MWH, NG, NUC, OBG, OBL, OBS, OTH, SUN, WAT, WH, WND (read 2026-11-20). An empty cell: never empty. The source's name: Energy Source Code. |
| `energy_source_label` | The energy source code's meaning, from the EIA-860 instructions | none | Type: text. values: Agricultural by-products, Distillate fuel oil, Electricity used for energy storage, Geothermal, Hydrogen, Landfill gas, Municipal solid waste, Natural gas, Nuclear, Other, Other biomass gas, Other biomass liquids, Other biomass solids, Solar, Waste heat, Water, Wind (read 2026-11-20). An empty cell: never empty. |
| `nameplate_mw` | EIA's nameplate capacity: the generator's rated output | MW | Unit: MW. Type: number. lowest 0.1, highest 2640.0; 518 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Nameplate Capacity (MW). |
| `net_summer_mw` | EIA's net summer capacity: the output the generator will deliver in summer, net of its own use | MW | Unit: MW. Type: number. lowest 0.1, highest 2640.0; 518 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Net Summer Capacity (MW). |
| `net_winter_mw` | EIA's net winter capacity: the output the generator will deliver in winter, net of its own use | MW | Unit: MW. Type: number. lowest 0.1, highest 2640.0; 519 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Net Winter Capacity (MW). |
| `eia_status` | EIA's status code of a planned generator: P planned, L regulatory approvals pending, T approvals received, U and V under construction (up to or over half done), TS construction complete, not yet operating | none | Type: text. values: L, P, T, TS, U, V (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `eia_status_label` | The status code's words as EIA prints them | none | Type: text. values: Construction complete, but not yet in commercial operation, Planned for installation, but regulatory approvals not initiated, Regulatory approvals pending. Not under construction, Regulatory approvals received. Not under construction, Under construction, less than or equal to 50 percent complete, Under construction, more than 50 percent complete (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `planned_operation_date` | The first day of the month EIA reports the generator is planned to begin operation | none | Type: date. earliest 2026-09-01, latest 2039-12-01; 62 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Planned Operation Year and Month. |
| `energy_capacity_mwh` | EIA's nameplate energy capacity of a storage unit: EIA's Planned sheet carries no such column | MWh | Unit: MWh. Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Always empty: EIA's Planned sheet has no such column. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860m_planned_generators.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
