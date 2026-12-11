# `epa_needs_units`

One generating unit (a generator, or a boiler carrying the unit's capacity) of EPA's NEEDS inventory for the 2025 reference case of its power sector model (IPM), from one of four sheets.

| | |
|---|---|
| Shape | entities (epa family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is empty. vintage is the workbook's Last-Modified time (2025-12-15). |
| Span | 2026-10-24T01:59:08Z to 2026-10-24T01:59:08Z (snapshot) |
| Rows | 38,030 in the staged file; 38,030 in coverage.csv; 38,030 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:59:08Z to 2026-10-24T01:59:08Z (each row's retrieved_at); header: Retrieved: 20261024T020406Z (UTC) by warehouse/connectors/epa_needs.py; the workbook retrieved 2026-10-24T01:59:08Z |
| Revisions | A snapshot of one NEEDS version, rewritten whole by each run; a later reference case is a new address set in the code. |
| Staged from | this machine's warehouse/output |
| Units | Btu/kWh; MW; degree; lb/MMBtu; pct |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), National Electric Energy Data System (NEEDS) for the 2025 Reference Case, https://www.epa.gov/power-sector-modeling/national-electric-energy-data-system-needs |
| License | public (EPA; see license_verdicts.csv). Cite the U.S. Environmental Protection Agency, NEEDS for the 2025 Reference Case. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epa_needs_units.md |

## Cite

U.S. Environmental Protection Agency (EPA). National Electric Energy Data System (NEEDS) for the 2025 Reference Case. Via the Energy Research Warehouse (ERW), table `epa_needs_units`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: epa_needs:<EPA's UniqueID_Final> (ORIS plant code, unit kind and unit id). Type: text. for example epa_needs:0_I_1, epa_needs:10002_G_GEN1, epa_needs:10003_B_BLR1; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: generator (EPA's G, and its one I, an import) or equipment (B, a boiler). Type: text. values: equipment, generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The plant name and the unit id. Type: text. for example (3K) 59 Hetcheltown Rd P3101, 0 Hammond St CSG 0HAMP, 0 Hammond St CSG OHAMB; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> from EPA's state name. Type: text. for example US-AK, US-AL, US-AR; 52 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Not filled. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Not filled. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: EPA's Capacity (MW); for units with boilers the capacity sits on the boiler row; blank on 7 dropped units. Unit: MW. Type: number. lowest 0.0, highest 2561.2; 2293 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: active for a unit of the NEEDS_Active sheet, else blank (x_needs_sheet says which). Type: text. values: active (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: Not filled. Type: empty. no cell holds a value (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: Not filled; the owner is x_owner. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:needs_2025_reference_case (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epa.gov/system/files/documents/2025-12/needs-for-2025-reference-case.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:59:08Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified time. Type: utc time. values: 2025-12-15T18:55:14Z (read 2026-11-20). |
| `x_needs_sheet` | EPA's sheet the unit is on: active, retired_by_2028, hardwired_capacity (hard-wired into the model) or dropped_capacity (dropped from the model) | none | Type: text. values: active, dropped_capacity, hardwired_capacity, retired_by_2028 (read 2026-11-20). An empty cell: never empty. |
| `x_unique_id` | EPA's unique unit id: ORIS plant code, unit kind and unit id | none | Type: text. for example 0_I_1, 10002_G_GEN1, 10003_B_BLR1; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: UniqueID_Final. |
| `x_oris` | The plant's ORIS plant code | none | Type: integer. lowest 0, highest 68893; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: ORIS Plant Code. |
| `x_unit_kind` | The unit kind: G a generator, B a boiler, I an import (C a committed unit, none here) | none | Type: text. values: B, G, I (read 2026-11-20). An empty cell: never empty. The source's name: Boiler/Generator/Committed Unit. |
| `x_unit_id` | The unit's id within the plant | none | Type: text. for example 00001, 00003, 0000A; more than 5000 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Unit ID. |
| `x_camd_unit_id` | The unit's id in EPA's CAMD database | none | Type: integer. lowest 1, highest 91323; 3476 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: CAMD Database UnitID. |
| `x_plant_type` | EPA's plant type of the unit (Combustion Turbine, Solar PV, Hydro and 19 others) | none | Type: text. values: Biomass, Coal Steam, Combined Cycle, Combustion Turbine, Energy Storage, Fossil Waste, Fuel Cell, Geothermal, Hydro, IGCC, IMPORT, Landfill Gas, Municipal Solid Waste, Non-Fossil Waste, Nuclear, O/G Steam, Offshore Wind, Onshore Wind, Pumped Storage, Solar PV, Solar Thermal, Tires (read 2026-11-20). An empty cell: never empty. The source's name: PlantType. |
| `x_ct_ic` | EPA's Combustion Turbine/IC Engine column (only 'IC Engine', an internal combustion engine, is written) | none | Type: text. values: IC Engine (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Combustion Turbine/IC Engine. |
| `x_ipm_region` | The IPM model region of the unit | none | Type: text. for example ERC_FRNT, ERC_GWAY, ERC_PHDL; 67 distinct values (read 2026-11-20). An empty cell: Blank in 10,581 dropped units. The source's name: Region Name. |
| `x_county` | The unit's county as EPA writes it | none | Type: text. for example ANOKA, Abbeville, Acadia; 1617 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: County. |
| `x_fips5` | The county's five-digit FIPS code | none | Type: integer. lowest 1001, highest 56041; 2253 distinct values (read 2026-11-20). An empty cell: Blank in the same 10,581 dropped units. The source's name: FIPS5. |
| `x_heat_rate_btu_kwh` | The unit's heat rate (fuel heat per kWh generated); EPA writes 0 for 14,852 units | Btu/kWh | Unit: Btu/kWh. Type: integer. lowest 0, highest 40000; 2440 distinct values (read 2026-11-20). An empty cell: EPA leaves it blank (11,300 units). The source's name: Heat Rate (Btu/kWh). |
| `x_online_year` | The year the unit came on line | none | Type: integer. lowest 1891, highest 2031; 137 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: On Line Year. |
| `x_retirement_year` | The unit's retirement year (two dropped units carry 0, as EPA gives it) | none | Type: integer. lowest 0, highest 2103; 67 distinct values (read 2026-11-20). An empty cell: No retirement: EPA's 9999 written blank, or blank. The source's name: Retirement Year. |
| `x_firing` | The boiler's firing type as EPA writes it (wall, tangential, cyclone, FBC and the others) | none | Type: text. values: Cell, FBC, cell, cyclone, other, stoker/SPR, tangential, vertical, wall (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Firing. |
| `x_bottom` | EPA's Bottom column of the boiler: dry or wet | none | Type: text. values: dry, wet (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Bottom. |
| `x_cogen` | Whether the unit is a cogeneration unit: Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Cogen?. |
| `x_fuels` | The fuels EPA's model gives the unit | none | Type: text. for example Biomass, Bituminous, Bituminous, Natural Gas; 32 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Modeled Fuels. |
| `x_scrubber` | The unit's SO2 scrubber: Wet Scrubber, Dry Scrubber or Reagent Injection | none | Type: text. values: Dry Scrubber, Reagent Injection, Wet Scrubber (read 2026-11-20). An empty cell: EPA's cell is blank (no scrubber given). The source's name: Wet/DryScrubber. |
| `x_nox_comb_control` | The unit's NOx combustion controls, EPA's codes joined with '+' (for example LNB low NOx burner technology, OFA overfire air, AA advanced overfire air, LA low excess air, NH3 ammonia injection, H2O water injection), each defined in the workbook's key | none | Type: text. for example AA, AA + FR, AA + LNB; 105 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: NOx Comb Control. |
| `x_nox_post_comb_control` | The unit's NOx post-combustion control: SCR selective catalytic reduction, SNCR selective non-catalytic reduction, ReACT regenerative activated coke technology | none | Type: text. values: ReACT, SCR, SNCR (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: NOx Post-Comb Control. |
| `x_pm_control` | The unit's particulate matter controls, EPA's codes joined with '+': B baghouse, C cyclone, ESPC electrostatic precipitator cold side, ESPH electrostatic precipitator hot side, WESP electrostatic precipitator wet side, WS wet scrubber | none | Type: text. values: B, B + C, B + WS, C, ESPC, ESPC + B, ESPC + B + WS, ESPC + C, ESPC + WESP, ESPC + WS, ESPH, ESPH + B, ESPH + B + C, ESPH + B + WS, ESPH + C, ESPH + WESP, WESP + B, WS (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: PM Control. |
| `x_mercury_controls` | The unit's mercury control: ACI activated carbon injection | none | Type: text. values: ACI (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Mercury_Controls. |
| `x_so2_permit_rate` | The unit's SO2 permit rate | lb/MMBtu | Unit: lb/MMBtu. Type: number. lowest 0.00064, highest 10.0; 265 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: SO2 Permit Rate (lbs/mmBtu). |
| `x_nox_rate_mode1` | The unit's mode 1 NOx rate | lb/MMBtu | Unit: lb/MMBtu. Type: number. lowest 0.0, highest 4.79601; 3530 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Mode 1 NOx Rate (lbs/mmBtu). |
| `x_ccs` | Y when EPA marks the unit with carbon capture and storage (CCS) | none | Type: text. values: Y (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: CCS. |
| `x_c2g` | EPA's coal to gas mark of the unit (C2G, C2G (RFO), C2G/Retire) | none | Type: text. values: C2G, C2G (RFO), C2G/Retire (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: C2G. |
| `x_bart` | Yes when EPA marks the unit a BART affected unit (NEEDS's BART Affected Unit): BART is Best Available Retrofit Technology, the emission limits for visibility-impairing pollutants that the Regional Haze Regulations and Guidelines for BART Determ [...] | none | Type: text. values: Yes (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: BART Affected Unit. |
| `x_owner` | The unit's owner as EPA writes it | none | Type: text. for example 0HAM WHAM8 Solar, LLC, 1000 Mile Solar, LLC, 126 Grove Solar LLC; more than 5000 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank (one unit). The source's name: Owner Name. |
| `x_owner_percent` | The owner's share of the unit | pct | Unit: pct. Type: number. lowest 20.0, highest 100.0; 152 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank (one unit). The source's name: Owner Percent. |
| `x_holding_company` | The owner's holding company as EPA writes it | none | Type: text. for example 0HAM WHAM8 Solar, LLC, 1000 Mile Solar, LLC, 126 Grove Solar LLC; more than 5000 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank (one unit). The source's name: Holding Company. |
| `x_holding_company_percent` | The holding company's share of the unit | pct | Unit: pct. Type: number. lowest 20.0, highest 100.0; 152 distinct values (read 2026-11-20). An empty cell: EPA's cell is blank (one unit). The source's name: Holding Company Percent. |
| `x_regulatory_status` | Whether the unit is Regulated or Non-regulated | none | Type: text. values: Non-regulated, Regulated (read 2026-11-20). An empty cell: EPA's cell is blank. The source's name: Regulatory Status. |
| `x_drop_reason` | EPA's reason for dropping the unit from NEEDS | none | Type: text. values: Dropped - Lack of model plants, Dropped - Planned unit whose status does not meet NEEDS criteria, Dropped - Plant is identified as onsite because it is a net buyer of electricity in 2021, Dropped - Project has been canceled or postponed, Dropped - Retired/Planned Retirement by 06/2028, Dropped - Units whose status are "OS" or "RE" for the past 3 consecutive years, Dropped - in Alaska or in Hawaii or Puerto Rico (read 2026-11-20). An empty cell: Not on the dropped_capacity sheet. The source's name: Reasons for Dropping the Unit from NEEDS. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epa_needs_units.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
