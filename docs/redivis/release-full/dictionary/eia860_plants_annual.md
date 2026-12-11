# `eia860_plants_annual`

One power plant in Form EIA-860's plant file for data year 2025, with its place, operator, balancing authority, NERC region, grid voltage and transmission or distribution system owner.

| | |
|---|---|
| Shape | entities (eia860 family; tier source) |
| Keys | entity_id |
| Time | No time column; status_date is the data year's 1 January and vintage the data year. |
| Span | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (snapshot) |
| Rows | 17,349 in the staged file; 17,349 in coverage.csv; 17,349 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (each row's retrieved_at); header: Retrieved: 20261023T033416Z (UTC) by warehouse/connectors/eia860_plants.py (the zip retrieved 2026-10-23T03:33:49Z) |
| Revisions | A snapshot; each run replaces the table whole with the newest final year EIA's page links, so an earlier year is not kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; kV |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860 Annual Electric Generator Report, plant file, https://www.eia.gov/electricity/data/eia860/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-860"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860_plants_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860 Annual Electric Generator Report, plant file. Via the Energy Research Warehouse (ERW), table `eia860_plants_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860_plant:<plant code>. Type: text. for example eia860_plant:1, eia860_plant:10, eia860_plant:100; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always plant. Type: text. values: plant (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The plant's name. Type: text. for example (3K) 59 Hetcheltown Rd, 0 Hammond St CSG, 0 Middle; more than 5000 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest 18.9742, highest 71.292; more than 5000 distinct values (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Unit: degree. Type: number. lowest -171.712439, highest -67.4012; more than 5000 distinct values (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: the plant sheet gives no status. Type: empty. no cell holds a value (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The data year's 1 January. Type: date. values: 2025-01-01 (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: The utility's name. Type: text. for example 0HAM WHAM8 Solar, LLC, 1000 Mile Solar, LLC, 1001 Ebenezer Church Solar, LLC; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia860:plant (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T03:33:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data year. Type: integer. values: 2025 (read 2026-11-20). |
| `x_state` | The plant's state, two-letter postal code | none | Type: text. for example AK, AL, AR; 51 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_utility_id` | EIA's identifier of the operating utility | none | Type: integer. lowest 7, highest 68045; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_street_address` | The plant's street address as EIA gives it | none | Type: text. for example #1 800 State Rt 13, #1 Chessen Lane, #1 Dixie Valley Rd; more than 5000 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_city` | The plant's city as EIA gives it | none | Type: text. for example Abbott, Abbottstown, Abercrombie; more than 5000 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_zip` | The plant's ZIP code as EIA gives it | none | Type: integer. lowest 0, highest 99929; more than 5000 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_county` | The plant's county as EIA gives it | none | Type: text. for example Abbeville, Acadia, Accomack; 1542 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_nerc_region` | The NERC reliability region of the plant (WECC, SERC, NPCC, RFC, MRO, TRE and one REC) | none | Type: text. values: MRO, NPCC, REC, RFC, SERC, TRE, WECC (read 2026-11-20). An empty cell: EIA gives none. |
| `x_balancing_authority_code` | The code of the balancing authority (the grid operator of the area) the plant is in | none | Type: text. for example AECI, AVA, AVRN; 67 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_balancing_authority_name` | The name of that balancing authority | none | Type: text. for example Alcoa Power Generating, Inc. - Yadkin Division, Arizona Public Service Company, Arlington Valley, LLC - AVBA; 69 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_name_of_water_source` | The name of the plant's water source as EIA gives it | none | Type: text. for example Advanced Wastewater, Agua Fria River, Air Cooled Condensor; 1553 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_primary_purpose_naics_code` | The NAICS code of the plant's primary purpose, as EIA gives it | none | Type: integer. lowest 22, highest 562213; 84 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_regulatory_status` | Whether the plant is regulated (RE) or non-regulated (NR), EIA's code | none | Type: text. values: NR, RE (read 2026-11-20). An empty cell: never empty. The source's name: Regulatory Status. |
| `x_sector` | EIA's sector number of the plant (1 to 7; x_sector_name gives its words) | none | Type: integer. values: 1, 2, 3, 4, 5, 6, 7 (read 2026-11-20). An empty cell: never empty. |
| `x_sector_name` | EIA's sector of the plant: Electric Utility, IPP (independent power producer), Commercial or Industrial, each CHP (combined heat and power) or Non-CHP | none | Type: text. values: Commercial CHP, Commercial Non-CHP, Electric Utility, IPP CHP, IPP Non-CHP, Industrial CHP, Industrial Non-CHP (read 2026-11-20). An empty cell: never empty. |
| `x_ferc_cogeneration_status` | EIA's flag of FERC cogeneration status, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_ferc_cogeneration_docket_number` | The FERC cogeneration docket number, as EIA gives it | none | Type: text. for example 00-32-000, 00-64-000, 00-79-000; 440 distinct values (read 2026-11-20). An empty cell: No FERC cogeneration status (N). |
| `x_ferc_small_power_producer_status` | EIA's flag of FERC small power producer status, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_ferc_small_power_producer_docket_number` | The FERC small power producer docket number, as EIA gives it | none | Type: text. for example #12-470, #F770091, -7502; more than 5000 distinct values (read 2026-11-20). An empty cell: No small power producer status (N). |
| `x_ferc_exempt_wholesale_generator_status` | EIA's flag of FERC exempt wholesale generator status, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_ferc_exempt_wholesale_generator_docket_number` | The FERC exempt wholesale generator docket number, as EIA gives it | none | Type: text. for example "pending", #F770091, 'pending'; 1346 distinct values (read 2026-11-20). An empty cell: No exempt wholesale generator status (N). |
| `x_ash_impoundment` | EIA's flag of whether the plant has an ash impoundment, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA gives none. |
| `x_ash_impoundment_lined` | EIA's flag of whether the ash impoundment is lined: Y, N or X, as EIA gives it | none | Type: text. values: N, X, Y (read 2026-11-20). An empty cell: EIA gives none. |
| `x_ash_impoundment_status` | EIA's status code of the ash impoundment (OP, OS, OA, SB) | none | Type: text. values: OA, OP, OS, SB (read 2026-11-20). An empty cell: No ash impoundment, or EIA gives none. |
| `x_transmission_or_distribution_system_owner` | The owner of the transmission or distribution system the plant connects to (its wires owner) | none | Type: text. for example 3000 Energy Corp, 4 Rivers Electric Cooperative, Inc., 4-County Electric Power Assn; 1192 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_transmission_or_distribution_system_owner_id` | EIA's identifier of that wires owner | none | Type: integer. lowest 34, highest 67840; 1102 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_transmission_or_distribution_system_owner_state` | The wires owner's state | none | Type: text. for example AK, AL, AR; 51 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_grid_voltage_kv` | The plant's (first) grid voltage | kV | Unit: kV. Type: number. lowest 0.0, highest 765.0; 356 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_grid_voltage_2_kv` | The plant's second grid voltage | kV | Unit: kV. Type: number. lowest 0.28, highest 765.0; 79 distinct values (read 2026-11-20). An empty cell: EIA gives none (no second connection voltage). |
| `x_grid_voltage_3_kv` | The plant's third grid voltage | kV | Unit: kV. Type: number. lowest 0.48, highest 500.0; 38 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_energy_storage` | EIA's flag of whether the plant has energy storage, Y or N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA gives none. |
| `x_natural_gas_ldc_name` | The natural gas local distribution company (LDC) named for the plant | none | Type: text. for example 5P GAS PIPELINE CO, ALBANY MUN GAS SYS, ALBANY WTR GAS LT COMM; 182 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_natural_gas_pipeline_name_1` | The first natural gas pipeline named for the plant | none | Type: text. for example ACADIAN GAS P L SYS, ALABAMA GAS CORP, ALASKA PIPELINE COMPANY; 146 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_natural_gas_pipeline_name_2` | The second natural gas pipeline named for the plant | none | Type: text. for example ACADIAN GAS P L SYS, ALGONQUIN GAS TRANSMISSION COMPANY, ALLIANCE PIPELINE LP; 71 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_natural_gas_pipeline_name_3` | The third natural gas pipeline named for the plant | none | Type: text. for example ALLIANCE PIPELINE LP, ANR PIPELINE COMPANY, BOARDWALK FIELD SERVICES LLC; 29 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_pipeline_notes` | EIA's pipeline notes for the plant | none | Type: text. for example - For plants that receive natural gas only, 16a. None. We only use natural gas for startup., 16a. XCEL ENERGY (is LDC) 16b. Public Service Company of Colorado (pipeline owner.); 223 distinct values (read 2026-11-20). An empty cell: EIA gives none. |
| `x_natural_gas_storage` | EIA's natural gas storage flag: Y, N or X, as EIA gives it | none | Type: text. values: N, X, Y (read 2026-11-20). An empty cell: EIA gives none. |
| `x_liquefied_natural_gas_storage` | EIA's liquefied natural gas storage flag: Y, N or X, as EIA gives it | none | Type: text. values: N, X, Y (read 2026-11-20). An empty cell: EIA gives none. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860_plants_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
