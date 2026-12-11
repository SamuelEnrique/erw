# `eia860_emission_controls`

One piece of emissions control equipment at a power plant (a scrubber, baghouse, precipitator, catalytic reduction unit and the like) in Form EIA-860's environmental schedules for data year 2025.

| | |
|---|---|
| Shape | entities (eia860 family; tier source) |
| Keys | entity_id |
| Time | No time column; vintage is the data year (2025). status_date is the first day of the month in service (operating) or of retirement (retired), else empty. |
| Span | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (snapshot) |
| Rows | 5,375 in the staged file; 5,375 in coverage.csv; 5,375 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T03:33:49Z to 2026-10-23T03:33:49Z (each row's retrieved_at); header: Retrieved: 20261023T062130Z (UTC) by warehouse/connectors/eia860_environment.py (the zip retrieved 2026-10-23T03:33:49Z) |
| Revisions | A snapshot; each run replaces the table whole with the newest final year EIA's page links, so an earlier year is not kept. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; thousand USD |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-860 Annual Electric Generator Report, emissions control equipment, https://www.eia.gov/electricity/data/eia860/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-860"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia860_environment.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-860 Annual Electric Generator Report, emissions control equipment. Via the Energy Research Warehouse (ERW), table `eia860_emission_controls`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity_id` | The identifier of the thing, as namespace:native_id | none | Here: eia860_control:<plant code>:<equipment type>:<control ids>, each id written <kind>_<id> and joined with '+'; ends in ':' for the 24 controls with no id. Type: text. for example eia860_control:10003:BP:particulate_matter_BLR3+mercury_BLR3, eia860_control:10003:BP:particulate_matter_BVLR5+mercury_BVLR5, eia860_control:10003:OT:particulate_matter_BLR4+mercury_BLR4; more than 5000 distinct values (read 2026-11-20). |
| `entity_type` | What kind of thing the row is (plant, generator, project, datacenter, utility, company and the others the standard lists) | none | Here: Always equipment (Decision 54). Type: text. values: equipment (read 2026-11-20). |
| `name` | The thing's name, as the publisher writes it | none | Here: The plant's name and the equipment type. Type: text. for example ACI, BP, BR; 2615 distinct values (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<plant state>, or US for the 27 controls at plants no boiler, standards or cooling sheet names. Type: text. for example US, US-AK, US-AL; 51 distinct values (read 2026-11-20). |
| `lat` | Latitude, in decimal degrees (WGS84) | degree | Here: Not filled. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `lon` | Longitude, in decimal degrees (WGS84) | degree | Here: Not filled. Unit: degree. Type: empty. no cell holds a value (read 2026-11-20). |
| `capacity_mw` | Nameplate capacity, in megawatts, as the publisher states it | MW | Here: Not filled. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: EIA's equipment status code (x_eia_status) as the standard's word: OP, SB, OS, SC, OZ operating; PL planned; CO, TS under_construction; RE retired; CN withdrawn; empty for the one row with no code. Type: text. values: operating, planned, retired, under_construction, withdrawn (read 2026-11-20). |
| `status_date` | The date the status took effect, or was reported where the effective date is unknown | none | Here: The first day of the month in service (operating) or of retirement (retired); empty for 72 retired controls with no retirement date and the others. Type: date. earliest 1950-06-01, latest 2026-12-01; 633 distinct values (read 2026-11-20). |
| `operator` | The operator or owner, as the publisher writes it | none | Here: EIA's Utility Name; empty for the 27 controls at plants no other sheet names. Type: text. for example AES Alamitos LLC, AES Huntington Beach LLC, AES Indiana; 692 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia860:emission_controls (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T03:33:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data year, 2025. Type: integer. values: 2025 (read 2026-11-20). |
| `x_plant_code` | EIA's plant code | none | Type: integer. lowest 3, highest 68493; 1101 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Plant Code. |
| `x_state` | The plant's state, two-letter postal code, taken from the plant's rows in the boiler, standards and cooling sheets | none | Type: text. for example AK, AL, AR; 50 distinct values (read 2026-11-20). An empty cell: The plant is in none of those sheets (27 controls). |
| `x_eia_status` | EIA's status code of the equipment, kept as given: OP operating, SB standby, OS out of service, SC cold standby, OZ operated only in the ozone season, PL planned, CO under construction, TS operating under test, RE retired, CN canceled | none | Type: text. values: CN, CO, OP, OS, OZ, PL, RE, SB, SC, TS (read 2026-11-20). An empty cell: EIA gives none (1 row). The source's name: Status. |
| `x_utility_id` | EIA's identifier of the utility that operates the plant | none | Type: integer. lowest 7, highest 67826; 697 distinct values (read 2026-11-20). An empty cell: The plant is in none of the boiler, standards or cooling sheets (27 controls). The source's name: Utility ID. |
| `x_plant_name` | The plant's name | none | Type: text. for example A B Brown, AES Alamitos LLC, AES Huntington Beach LLC; 1094 distinct values (read 2026-11-20). An empty cell: The plant is in none of the boiler, standards or cooling sheets (27 controls). The source's name: Plant Name. |
| `x_equipment_type` | The type of emissions control equipment, EIA's code (SR selective catalytic reduction, SN selective noncatalytic reduction, EK and the other E codes electrostatic precipitators, BP, BR, BS baghouses, ACI activated carbon injection, DSI dry sorb [...] | none | Type: text. for example ACI, BP, BR; 26 distinct values (read 2026-11-20). An empty cell: EIA gives none (1 row). The source's name: Equipment Type. |
| `x_particulate_matter_control_id` | EIA's particulate matter control id of the equipment | none | Type: text. for example 0001, 01, 0100; 712 distinct values (read 2026-11-20). An empty cell: The equipment carries no particulate control id. The source's name: Particulate Matter Control ID. |
| `x_so2_control_id` | EIA's sulfur dioxide control id of the equipment | none | Type: text. for example 0001, 01, 02; 296 distinct values (read 2026-11-20). An empty cell: The equipment carries no sulfur dioxide control id. The source's name: SO2 Control ID. |
| `x_nox_control_id` | EIA's nitrogen oxides control id of the equipment | none | Type: text. for example #1NOX, #2NOX, #3NOX; 494 distinct values (read 2026-11-20). An empty cell: The equipment carries no nitrogen oxides control id. The source's name: NOx Control ID. |
| `x_mercury_control_id` | EIA's mercury control id of the equipment | none | Type: text. for example #1CARB, #2CARB, #3CARB; 382 distinct values (read 2026-11-20). An empty cell: The equipment carries no mercury control id. The source's name: Mercury Control ID. |
| `x_acid_gas_control` | Y when the equipment controls acid (HCl) gas | none | Type: text. values: Y (read 2026-11-20). An empty cell: EIA's cell is empty (no N is given). The source's name: Acid Gas Control?. |
| `x_status` | EIA's equipment status code as EIA gives it (the same code as x_eia_status) | none | Type: text. values: CN, CO, OP, OS, OZ, PL, RE, SB, SC, TS (read 2026-11-20). An empty cell: EIA gives none (1 row). The source's name: Status. |
| `x_inservice_month` | The month the equipment began commercial operation | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: EIA gives none. The source's name: Inservice Month. |
| `x_inservice_year` | The year the equipment began commercial operation | none | Type: integer. lowest 1937, highest 2028; 84 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Inservice Year. |
| `x_retirement_month` | The month the equipment retired | none | Type: integer. values: 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Not retired, or no retirement month given (72 retired controls). The source's name: Retirement Month. |
| `x_retirement_year` | The year the equipment retired | none | Type: integer. lowest 1991, highest 2067; 40 distinct values (read 2026-11-20). An empty cell: Not retired, or no retirement year given. The source's name: Retirement Year. |
| `x_total_cost_thousand_dollars` | The nominal installed cost of existing equipment, or the expected cost to bring planned equipment into service | thousand USD | Unit: thousand USD. Type: integer. lowest 0, highest 709100; 2095 distinct values (read 2026-11-20). An empty cell: EIA gives none. The source's name: Total Cost (Thousand Dollars). |
| `x_steam_plant_type` | EIA's steam plant type of the plant: 1 combustible-fueled steam capacity of 100 MW or more, 2 of 10 to 100 MW, 3 nuclear, combined cycle without duct firing or solar thermal steam of 100 MW or more, 4 the others (wind, PV, turbines, engines) | none | Type: integer. values: 1, 2, 3, 4 (read 2026-11-20). An empty cell: The plant is in none of the boiler, standards or cooling sheets (27 controls). The source's name: Steam Plant Type. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia860_emission_controls.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
