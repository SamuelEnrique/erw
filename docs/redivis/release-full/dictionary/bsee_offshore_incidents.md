# `bsee_offshore_incidents`

One incident on the US outer continental shelf reported to the Bureau of Safety and Environmental Enforcement, from its calendar-year workbooks.

| | |
|---|---|
| Shape | events (other_sources family; tier source) |
| Keys | event_id |
| Time | event_date is the incident's date; x_time its time as BSEE writes it. |
| Span | 2018-01-02T00:00:00Z to 2024-12-31T00:00:00Z (event) |
| Rows | 4,818 in the staged file; 4,818 in coverage.csv; 4,818 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:54:22Z to 2026-10-24T01:00:09Z (each row's retrieved_at); header: Retrieved: 20261024T023320Z (UTC) by warehouse/connectors/bsee_incidents.py |
| Revisions | Rewritten whole as one snapshot by each run from BSEE's workbooks; the table has no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; ft; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | U.S. Department of the Interior, Bureau of Safety and Environmental Enforcement (BSEE) |
| Source | U.S. Department of the Interior, Bureau of Safety and Environmental Enforcement (BSEE), Offshore Incident Statistics: incidents for public use, by calendar year, https://www.bsee.gov/stats-facts/offshore-incident-statistics |
| License | public (BSEE's workbooks: Public Access Level: Public; the Department of the Interior's notice, see license_verdicts.csv). Cite the Bureau of Safety and Environmental Enforcement. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/bsee_offshore_incidents.md |

## Cite

U.S. Department of the Interior, Bureau of Safety and Environmental Enforcement (BSEE). Offshore Incident Statistics: incidents for public use, by calendar year. Via the Energy Research Warehouse (ERW), table `bsee_offshore_incidents`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: bsee_incident:<serial>. Type: text. for example bsee_incident:-25871, bsee_incident:-25874, bsee_incident:-25878; 4818 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 2018-01-02, latest 2024-12-31; 1921 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: offshore_incident on every row. Type: text. values: offshore_incident (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: The operator. Type: text. for example ANKOR Energy LLC, Anadarko Petroleum Corporation, Apache Corporation; 95 distinct values (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: lease:<number>. Type: text. for example lease:00016, lease:00019, lease:00020; 683 distinct values (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: bsee:offshore_incidents (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.bsee.gov/sites/bsee.gov/files/2023-03/cy-2021-excel-spreadsheet.xlsx, https://www.bsee.gov/sites/bsee.gov/files/2024-02/cy-2022-excel-spreadsheet.xlsx, https://www.bsee.gov/sites/bsee.gov/files/2024-10/cy-2023-excel-spreadsheet.xlsx, https://www.bsee.gov/sites/bsee.gov/files/2026-04/cy-2024-excel-spreadsheet.xlsx, https://www.bsee.gov/sites/bsee.gov/files/cy-2020-offshore-incident-statistics-excel-spreadsheet.xlsx, https://www.bsee.gov/sites/bsee.gov/files/cy2018-public-release-01-17-2020.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:54:22Z, 2026-10-24T00:59:41Z, 2026-10-24T01:00:04Z, 2026-10-24T01:00:05Z, 2026-10-24T01:00:07Z, 2026-10-24T01:00:09Z (read 2026-11-20). |
| `x_year` | The workbook's calendar year (the year of event_date) | none | Type: integer. values: 2018, 2020, 2021, 2022, 2023, 2024 (read 2026-11-20). An empty cell: never empty. |
| `x_time` | The incident's time as BSEE writes it, a 24-hour hhmm number without leading zeros | none | Type: integer. lowest 0, highest 2359; 718 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Time. |
| `x_region` | BSEE's OCS region as written (Gulf of Mexico, Gulf of America from 2024, Pacific, Alaska) | none | Type: text. values: Alaska, Gulf of America, Gulf of Mexico, Pacific (read 2026-11-20). An empty cell: never empty. The source's name: OCS Region. |
| `x_district` | BSEE's district name | none | Type: text. values: Anchorage District, California, California District, Houma District, Lafayette District, Lake Charles District, Lake Jackson District, New Orleans District, Santa Maria District (read 2026-11-20). An empty cell: BSEE leaves the cell blank (one row). The source's name: District Name. |
| `x_area` | The offshore area's name | none | Type: text. for example Alaminos Canyon, Atwater Valley, BAY MARCHAND AREA; 66 distinct values (read 2026-11-20). An empty cell: BSEE leaves the cell blank (2022 and 2023). The source's name: Area Name. |
| `x_block` | The offshore block | none | Type: text. for example 10, 100, 1000; 495 distinct values (read 2026-11-20). An empty cell: BSEE leaves the cell blank. The source's name: Block. |
| `x_water_depth_ft` | The water depth, as BSEE gives it | ft | Unit: ft. Type: integer. lowest 5, highest 60817; 726 distinct values (read 2026-11-20). An empty cell: BSEE leaves the cell blank. The source's name: Water Depth (feet). |
| `x_structure` | The structure's name | none | Type: text. for example "A" Sump, #5, #8; 290 distinct values (read 2026-11-20). An empty cell: BSEE leaves the cell blank. The source's name: Structure Name. |
| `x_structure_type` | The structure's type as written (fixed platform, caisson, FPSO, tension leg platform and others) | none | Type: text. values: CAIS, CT, Caisson, Compliant Tower, FIXED, FPSO, Fixed Leg Platform, Floating Production, Storage, And Offloading, MOPU, MTLP, Mini Tension Leg Platform, Mobile Production Unit, SEMI, SPAR, Semi Submersible (Column Stabilized Unit) Floating Production System, Spar Platform - Floating Production System, TLP, Tension Leg Platform, WP (read 2026-11-20). An empty cell: BSEE leaves the cell blank. The source's name: Structure Type. |
| `x_rig` | The rig's name | none | Type: text. for example * BARGE RIG TO BE DETERMINED, * BARGE TO BE DETERMINED, * COIL TUBING UNIT; 104 distinct values (read 2026-11-20). An empty cell: BSEE leaves the cell blank. The source's name: Rig Name. |
| `x_fatalities` | Fatalities, every fatality column summed (operator and contractor) | count | Unit: count. Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. |
| `x_injuries` | Injuries, every injury column summed (operator and contractor, each injury class) | count | Unit: count. Type: integer. values: 0, 1, 2 (read 2026-11-20). An empty cell: never empty. |
| `x_fire` | Y when the incident involved a fire, else N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. The source's name: Fire. |
| `x_explosion` | Y when the incident involved an explosion, else N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. The source's name: Explosion. |
| `x_loss_of_well_control` | Y when the incident involved a loss of well control (any of BSEE's four kinds), else N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_collision` | Y when the incident involved a collision (major or minor), else N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_lifting` | Y when the incident involved a crane or other lifting device, else N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_gas_release` | Y when the incident involved a reportable H2S release or a shut-down gas release, else N | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: never empty. |
| `x_summary` | BSEE's summary of the incident in its own words, spaces run together | none | Type: text. for example "06.27.2024: [REDACTED_NAME], As per 30 CFR 250.190, Talos Third Coast LLC respectfully submits the final investigation report as a follow up to the initial submittal of a crane / material handling incident at the MP-138G (G16500) facility on 06.14.2024 at 12:45 hours. After reviewing the report and corrective actions, if further clarification is necessary, Talos Operations and HSE can schedule a call into the New Orleans District office at the district's convenience. Total Cost: $200.00 USD, repair light fixture wiring and replace safety cage. 06.14.2024 As required by 30 CFR 250.188(a)(8), Talos Third Coast LLC submits the initial notification of a crane / material handling incident that occurred on MP-138G (G16500) at 12:45hours on 06/14/2024. Incident Description: While operating the crane on a blind lift from boat to production deck, crane operator bumped light fixture with tool box load breaking the coupling and casing light to fall. No personnel were injured in the incident. Talos Third Coast LLC. will provide a written follow up report upon completion of the incident investigation as required by 30 CFR 250.190. ", "This is initial and final report." Event During backloading operations, the handrail of a gangway contacted a suspended 550-gallon tote tank of engine oil. Event Description - Sequence / Timeline On February 8, 2023, backloading operations were underway utilizing Drill side crane of the EI 314 A Facility. . At approximately 08:00HRS; the marine vessel (M/V) Wildcat transitioned from EI 314 A Production side, under crane, to the Drill side crane. . During the transition the rigger attached the hook of the Drill side crane to a full 550-gallon tote tank of engine oil. . The crane operator then hoisted the tote tank and positioned it over the water awaiting the M/V to move into position to receive it. . While the load was held in position the M/V began to reverse toward the platform and under the load. . Once in position [...] |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/bsee_offshore_incidents.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
