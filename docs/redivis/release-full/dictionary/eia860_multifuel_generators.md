# `eia860_multifuel_generators`

One generator that can burn more than one fuel, cofire fuels or switch between oil and gas, from Form EIA-860's multifuel schedule (3_5) for data year 2025, sheets Operable, Proposed, Retired and Canceled.

| | |
|---|---|
| Shape | entities (eia860 family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is the data year (2025). status_date is the first day of the month of operation (operable) or of retirement (retired), empty for the proposed, the canceled and the indefinitely postponed. |
| Span | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (snapshot) |
| Rows | 3,785 in the staged file; 3,785 in coverage.csv; 3,785 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (each row's retrieved_at); header: Retrieved: 20261023T071356Z (UTC) by warehouse/connectors/eia860_schedules.py (the zip retrieved 2026-10-23T03:33:49Z) |
| Revisions | A snapshot; each run replaces the table whole with the newest final year EIA's page links, so an earlier year is not kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860 Annual Electric Generator Report, multifuel generators' fuels and switching, https://www.eia.gov/electricity/data/eia860/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-860"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860_schedules.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860 Annual Electric Generator Report, multifuel generators' fuels and switching. Via the Energy Research Warehouse (ERW), table `eia860_multifuel_generators`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860_multifuel:<plant code>:<generator id>; EIA-860M's tables name the same generator eia860:<plant code>:<generator id>. Type: text. for example eia860_multifuel:10008:TG-2, eia860_multifuel:10008:TG-3, eia860_multifuel:10008:TG-4; 3785 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always generator. Type: text. values: generator (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The plant's name. Type: text. for example 2 AC Station, 491 E 48th Street, 59th Street; 1064 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>. Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Not filled: the plant's coordinates are in eia860_plants_annual. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Not filled: the plant's coordinates are in eia860_plants_annual. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: EIA's nameplate capacity. Unit: MW. Type: number. lowest 0.2, highest 1245.6; 746 distinct values (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: EIA's code (x_eia_status) as the standard's word: OP, SB, OA, OS operating; P, L, T, OT planned; U, V, TS under_construction; RE retired; CN withdrawn; IP suspended. Type: text. values: operating, planned, retired, suspended, under_construction, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The first day of the month of operation (operable) or of retirement (retired); empty for the proposed, canceled and postponed. Type: date. earliest 1915-01-01, latest 2025-12-01; 792 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The reporting utility's name (EIA's Utility Name). Type: text. for example AES Indiana, AG Energy LP, AGC Division of APGI Inc; 727 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia860:multifuel (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T03:33:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data year, 2025. Type: integer. values: 2025 (read 2026-11-20). |
| `x_plant_code` | EIA's plant code | none | Type: integer. lowest 10, highest 69890; 1064 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant Code. |
| `x_generator_id` | EIA's generator identifier within the plant | none | Type: text. for example 0001, 0002, 0003; 770 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Generator ID. |
| `x_state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AL, AR; 51 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: State. |
| `x_eia_status` | EIA's status code of the generator, kept as given (OP, SB, OA, OS operating or standby; P, L, T planned; U, V, TS under construction; RE retired; CN canceled; IP indefinitely postponed) | none | Type: text. values: CN, IP, L, OA, OP, OS, P, RE, SB, T, U, V (read 2026-11-20). An empty cell: never empty. The source's name: Status. |
| `x_sheet` | The sheet of EIA's workbook the row came from (Operable, Proposed, or Retired and Canceled) | none | Type: text. values: Operable, Proposed, Retired and Canceled (read 2026-11-20). An empty cell: never empty. |
| `x_utility_id` | EIA's identifier of the reporting utility, the one responsible for the generator's day-to-day operation | none | Type: integer. lowest 25, highest 67826; 733 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Utility ID. |
| `x_county` | The plant's county as EIA gives it | none | Type: text. for example Adams, Addison, Aiken; 564 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: County. |
| `x_technology` | EIA's high-level description of the technology the generator uses | none | Type: text. values: All Other, Coal Integrated Gasification Combined Cycle, Conventional Steam Coal, Landfill Gas, Municipal Solid Waste, Natural Gas Fired Combined Cycle, Natural Gas Fired Combustion Turbine, Natural Gas Internal Combustion Engine, Natural Gas Steam Turbine, Other Gases, Other Waste Biomass, Petroleum Coke, Petroleum Liquids, Wood/Wood Waste Biomass (read 2026-11-20). An empty cell: never empty. The source's name: Technology. |
| `x_prime_mover` | EIA's prime mover code: the engine or turbine that drives the generator (GT combustion turbine, IC internal combustion engine, ST steam turbine, CT and CA combined cycle parts and the others) | none | Type: text. values: CA, CC, CS, CT, GT, IC, OT, ST (read 2026-11-20). An empty cell: never empty. The source's name: Prime Mover. |
| `x_sector_name` | EIA's sector of the plant: Electric Utility, IPP (independent power producer), Commercial or Industrial, each CHP (combined heat and power) or Non-CHP | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP CHP, IPP Non-CHP, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: never empty. |
| `x_sector` | EIA's sector number of the plant (1 electric utility, 2 and 3 IPP non-CHP and CHP, 4 and 5 commercial, 6 and 7 industrial; x_sector_name gives its words) | none | Type: integer. values: 1, 2, 3, 4, 5, 6, 7 (read 2026-11-20). An empty cell: never empty. |
| `x_summer_capacity_mw` | EIA's net summer capacity of the generator | MW | Unit: MW. Type: number. lowest 0.1, highest 1110.0; 866 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Summer Capacity (MW). |
| `x_winter_capacity_mw` | EIA's net winter capacity of the generator | MW | Unit: MW. Type: number. lowest 0.1, highest 1110.0; 839 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Winter Capacity (MW). |
| `x_operating_month` | The month the generator began commercial operation (0 in 6 rows, as EIA gives it) | none | Type: integer. values: 0, 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 88, 9 (read 2026-11-20). An empty cell: Not yet operating (proposed or canceled), or EIA gives none. The source's name: Operating Month. |
| `x_operating_year` | The year the generator began commercial operation | none | Type: integer. lowest 1915, highest 2025; 100 distinct values (read 2026-11-20). An empty cell: Not yet operating (proposed or canceled), or EIA gives none. The source's name: Operating Year. |
| `x_energy_source_1` | The generator's most predominant energy source, EIA's code (NG natural gas, DFO distillate fuel oil, LFG landfill gas, BIT bituminous coal and the others) | none | Type: text. values: AB, BFG, BIT, BLQ, DFO, KER, LFG, LIG, MSW, NG, OBG, OBL, OBS, OG, OTH, PC, RC, RFO, SGC, SUB, TDF, WC, WDL, WDS, WH (read 2026-11-20). An empty cell: never empty. The source's name: Energy Source 1. |
| `x_energy_source_2` | The generator's second most predominant energy source, EIA's code | none | Type: text. for example AB, BFG, BIT; 29 distinct values (read 2026-11-20). An empty cell: No second energy source given. The source's name: Energy Source 2. |
| `x_multiple_fuels` | Whether the generator can burn multiple fuels, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA gives none. The source's name: Multiple Fuels?. |
| `x_cofire_fuels` | Whether the generator can co-fire fuels (burn two at once), Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA gives none. The source's name: Cofire Fuels?. |
| `x_cofire_energy_source_1` | A fuel the generator co-fires, EIA's energy source code (the first of up to six) | none | Type: text. values: AB, BFG, BIT, BLQ, DFO, LFG, LIG, MSW, NG, OBG, OBL, OBS, OG, OTH, PC, RC, RFO, SGC, SUB, TDF, WC, WDL, WDS (read 2026-11-20). An empty cell: No co-fired fuel given. The source's name: Cofire Energy Source 1. |
| `x_cofire_energy_source_2` | A second co-fired fuel, EIA's energy source code | none | Type: text. values: AB, BFG, BIT, BLQ, DFO, LFG, MSW, NG, OBG, OBL, OBS, OG, PC, PG, RFO, SUB, TDF, WC, WDS, WO (read 2026-11-20). An empty cell: No second co-fired fuel. The source's name: Cofire Energy Source 2. |
| `x_cofire_energy_source_3` | A third co-fired fuel, EIA's energy source code | none | Type: text. values: AB, BIT, BLQ, DFO, LFG, LIG, NG, OBG, OBL, OBS, OTH, PC, PG, RFO, SLW, SUB, TDF, WDS, WO (read 2026-11-20). An empty cell: No third co-fired fuel. The source's name: Cofire Energy Source 3. |
| `x_cofire_energy_source_4` | A fourth co-fired fuel, EIA's energy source code | none | Type: text. values: AB, BFG, BIT, BLQ, DFO, NG, OBG, OBL, OBS, OG, OTH, PC, RFO, SLW, SUB, TDF, WDS, WO (read 2026-11-20). An empty cell: No fourth co-fired fuel. The source's name: Cofire Energy Source 4. |
| `x_cofire_energy_source_5` | A fifth co-fired fuel, EIA's energy source code | none | Type: text. values: AB, BFG, BIT, BLQ, DFO, MSW, NG, OBL, OBS, RFO, SLW, SUB, TDF, WDS, WO (read 2026-11-20). An empty cell: No fifth co-fired fuel. The source's name: Cofire Energy Source 5. |
| `x_cofire_energy_source_6` | A sixth co-fired fuel, EIA's energy source code | none | Type: text. values: BIT, BLQ, DFO, NG, OBS, OTH, PC, PG, RFO, SLW, TDF, WDS, WO (read 2026-11-20). An empty cell: No sixth co-fired fuel. The source's name: Cofire Energy Source 6. |
| `x_switch_between_oil_and_natural_gas` | Whether the generator can switch between oil and natural gas, Y or N (one U, as EIA gives it) | none | Type: text. values: N, U, Y (read 2026-11-20). An empty cell: EIA gives none. The source's name: Switch Between Oil and Natural Gas?. |
| `x_switch_when_operating` | Whether the fuel-switching generator can switch while operating, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA gives none (mostly generators that do not switch). The source's name: Switch When Operating?. |
| `x_net_summer_capacity_with_natural_gas_mw` | The maximum net summer output when running on natural gas | MW | Unit: MW. Type: number. lowest 0.0, highest 987.3; 656 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Net Summer Capacity with Natural Gas (MW). |
| `x_net_winter_capacity_with_natural_gas_mw` | The maximum net winter output when running on natural gas | MW | Unit: MW. Type: number. lowest 0.0, highest 968.3; 598 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Net Winter Capacity with Natural Gas (MW). |
| `x_net_summer_capacity_with_oil_mw` | The maximum net summer output when running on oil | MW | Unit: MW. Type: number. lowest 0.0, highest 987.3; 616 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Net Summer Capacity with Oil (MW). |
| `x_net_winter_capacity_with_oil_mw` | The maximum net winter output when running on oil | MW | Unit: MW. Type: number. lowest 0.0, highest 968.3; 580 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Net Winter Capacity with Oil (MW). |
| `x_time_to_switch_from_gas_to_oil` | The time to switch from 100 percent natural gas to 100 percent oil: 1H up to 1 hour, 6H 1 to 6 hours, 24H 6 to 24 hours, 72H 24 to 72 hours, OVER over 72 hours, UNK unknown | none | Type: text. values: 1H, 24H, 6H, 72H, OVER, UNK (read 2026-11-20). An empty cell: EIA gives none. The source's name: Time to Switch From Gas to Oil. |
| `x_time_to_switch_from_oil_to_gas` | The time to switch from 100 percent oil to 100 percent natural gas, in the same codes as x_time_to_switch_from_gas_to_oil | none | Type: text. values: 1H, 24H, 6H, 72H, UNK (read 2026-11-20). An empty cell: EIA gives none. The source's name: Time to Switch From Oil to Gas. |
| `x_factors_that_limit_switching` | Whether factors limit the generator's ability to switch between oil and natural gas, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA gives none. The source's name: Fuel Switching Limiting Factors?. |
| `x_storage_limits` | Y when limited on-site fuel storage limits switching between oil and natural gas | none | Type: text. values: Y (read 2026-11-20). An empty cell: EIA's cell is empty (no N is given). The source's name: Storage Limits?. |
| `x_air_permit_limits` | Y when air permit limits restrict switching between oil and natural gas | none | Type: text. values: Y (read 2026-11-20). An empty cell: EIA's cell is empty (no N is given). The source's name: Air Permit Limits?. |
| `x_other_limits` | Y when other factors limit switching between oil and natural gas | none | Type: text. values: Y (read 2026-11-20). An empty cell: EIA's cell is empty (no N is given). The source's name: Other Limits?. |
| `x_current_month` | A proposed generator's most recently updated planned month of starting operation | none | Type: integer. values: 1, 10, 11, 12, 2, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Not a proposed generator, or EIA gives none. The source's name: Current Month. |
| `x_current_year` | A proposed generator's most recently updated planned year of starting operation | none | Type: integer. values: 2026, 2027, 2028, 2029, 2030 (read 2026-11-20). An empty cell: Not a proposed generator, or EIA gives none. The source's name: Current Year. |
| `x_retirement_month` | The month the generator retired | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Not retired. The source's name: Retirement Month. |
| `x_retirement_year` | The year the generator retired | none | Type: integer. lowest 1990, highest 2025; 31 distinct values (read 2026-11-20). An empty cell: Not retired. The source's name: Retirement Year. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860_multifuel_generators.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
