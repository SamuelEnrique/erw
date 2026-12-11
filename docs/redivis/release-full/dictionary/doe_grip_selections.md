# `doe_grip_selections`

One project selected in the first two rounds of DOE's Grid Resilience and Innovation Partnerships (GRIP) program, as the Office of Electricity's GRIP Program Projects page lists it.

| | |
|---|---|
| Shape | events (doe family; tier source) |
| Keys | event_id |
| Time | No time column; event_date is the round's announcement date for the program, as the program's page prints it. |
| Span | 2023-10-18T00:00:00Z to 2024-10-18T00:00:00Z (event) |
| Rows | 105 in the staged file; 105 in coverage.csv; 105 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T19:08:05Z to 2026-10-23T19:08:05Z (each row's retrieved_at); header: Retrieved: 20261023T192455Z (UTC) by warehouse/connectors/doe_grip.py; the projects page retrieved 2026-10-23T19:08:05Z |
| Revisions | A snapshot, written whole each run, all four pages asked fresh; no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW; USD; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | U.S. Department of Energy (DOE) |
| Source | U.S. Department of Energy (DOE), Grid Resilience and Innovation Partnerships (GRIP) Program Projects (Office of Electricity), https://www.energy.gov/oe/grid-resilience-and-innovation-partnerships-grip-program-projects |
| License | public domain (DOE: "Government information at DOE websites is in the public domain"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/doe_grip_selections.md |

## Cite

U.S. Department of Energy (DOE). Grid Resilience and Innovation Partnerships (GRIP) Program Projects (Office of Electricity). Via the Energy Research Warehouse (ERW), table `doe_grip_selections`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: doe_grip:<round>:<12 hex of the SHA-1 of program/applicant/project>, the ERW's own (DOE gives none). Type: text. for example doe_grip:first:0ab9829b115d, doe_grip:first:0d5c5da6f61c, doe_grip:first:0da2c3abc8a7; 105 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. values: 2023-10-18, 2024-08-06, 2024-10-18 (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: Always grip_selection. Type: text. values: grip_selection (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: The applicant or selectee. Type: text. for example Alaska Energy Authority, Algonquin Power Fund America Inc., Allete Inc.; 100 distinct values (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: DOE's status, lower-cased: awarded, selected or withdrawn. Type: text. values: awarded, selected, withdrawn (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: doe:grip_selections (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.energy.gov/oe/grid-resilience-and-innovation-partnerships-grip-program-projects (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T19:08:05Z (read 2026-11-20). |
| `x_project` | The project's title as DOE lists it | none | Type: text. for example AEP Advance Distribution Management System and Distributed Energy Resource Management System (ADMS &amp; DERMS) Initiative, AI Grid-Enabled Transportation Electrification in America’s Automotive Heartland, Accelerating Building Thermal Electrification While Managing System Impacts; 105 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Project. |
| `x_program` | The GRIP program: Grid Resilience Utility and Industry Grants, Smart Grid Grants or Grid Innovation Program | none | Type: text. values: Grid Innovation Program, Grid Resilience Utility and Industry Grants, Smart Grid Grants (read 2026-11-20). An empty cell: never empty. The source's name: program. |
| `x_round` | The selection round: first or second | none | Type: text. values: first, second (read 2026-11-20). An empty cell: never empty. The source's name: Round. |
| `x_federal_usd` | The federal cost share | USD | Unit: USD. Type: integer. lowest 1116174, highest 700000000; 90 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Federal Cost Share. |
| `x_recipient_usd` | The recipient's cost share | USD | Unit: USD. Type: integer. lowest 1116174, highest 3209440351; 104 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Recipient Cost Share. |
| `x_states` | The postal codes of the project's states, joined by ';' | none | Type: text. for example AK, AL, AL;GA;KY;MO;MS;NC;TN;VA; 65 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Locations. |
| `x_state_names` | DOE's names of the project's states, as listed | none | Type: text. for example Alabama, Alabama, Georgia, Kentucky, Missouri, Mississippi, North Carolina, Tennessee, Virginia, Alaska; 65 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: StateFull. |
| `x_announced_on` | The round's announcement date for the program (the same as event_date) | none | Type: date. values: 2023-10-18, 2024-08-06, 2024-10-18 (read 2026-11-20). An empty cell: never empty. |
| `x_dates_from` | The program page the announcement date was read from | none | Type: text. values: https://www.energy.gov/oe/grid-innovation-program, https://www.energy.gov/oe/grid-resilience-utility-and-industry-grants, https://www.energy.gov/oe/smart-grid-grants (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/doe_grip_selections.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
