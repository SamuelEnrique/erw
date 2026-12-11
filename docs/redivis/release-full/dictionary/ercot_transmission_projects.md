# `ercot_transmission_projects`

One phase of a transmission project the transmission owners report to ERCOT's Transmission Project and Information Tracking (TPIT) workbook, future, planned, completed or cancelled.

| | |
|---|---|
| Shape | events (ercot family; tier source) |
| Keys | event_id |
| Time | event_date is the actual in-service date where ERCOT gives one, else the projected one (x_date_kind says which). |
| Span | 2023-05-25T00:00:00Z to 2033-12-15T00:00:00Z (event) |
| Rows | 2,203 in the staged file; 2,203 in coverage.csv; 2,203 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261106T052312Z (UTC) by warehouse/connectors/ercot_tpit.py (the workbook retrieved 2026-11-06T05:23:12Z) |
| Revisions | A snapshot replaced whole by each run with the workbook ERCOT's planning page names; earlier editions are not kept. |
| Staged from | this machine's warehouse/output |
| Units | MVA; MW; Mvar; kV; miles; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Transmission Project and Information Tracking (TPIT), https://www.ercot.com/gridinfo/planning |
| License | public (ERCOT, licenses.md #2; cite "ERCOT, Transmission Project and Information Tracking"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_transmission_projects.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Transmission Project and Information Tracking (TPIT). Via the Energy Research Warehouse (ERW), table `ercot_transmission_projects`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: ercot_tpit:<ERCOT project number>:<phase number>. Type: text. for example ercot_tpit:07TPIT0069:10446, ercot_tpit:100018:100019, ercot_tpit:100020:100021; 2203 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Here: The actual in-service date, else the projected one; ERCOT's 9999-01-01 is no date. Type: date. earliest 2023-05-25, latest 2033-12-15; 511 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: transmission_project in every row. Type: text. values: transmission_project (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: The transmission owner as ERCOT names it. Type: text. for example AEN, AEP, AEP TCC; 55 distinct values (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: The sheet the project is on: future, planned, completed, cancelled. Type: text. values: cancelled, completed, future, planned (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:tpit (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/files/docs/2022/03/02/ERCOT-October-TPIT-No-Cost-100126.xlsx (read 2026-11-20). |
| `x_project_number` | ERCOT's project number | none | Type: text. for example 07TPIT0069, 100018, 100020; 2203 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: ERCOT Project Number. |
| `x_phase` | ERCOT's phase number | none | Type: integer. lowest 8143, highest 116033; 2203 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Phase Number. |
| `x_title` | The project's title, ERCOT's text | none | Type: text. for example 138kV Flewellen to Fort Bend Ckt 09G-60E Upgrades, 138kV transmission upgrade to serve Kirkland large load., 16th Street auto transformer replacement/addition.; 1803 distinct values (read 2026-11-20). An empty cell: ERCOT gives no title. The source's name: Project Title. |
| `x_description` | The project's description, ERCOT's text | none | Type: text. for example (5705) FOWLERTON to (5723) LOS ANGELES 138 kV Ckt 1 Rebuild [245 MVA Minimum] or double circuit existing, (5727) PAWNEE SWITCHING STATION to (5902) SAN MIGUEL GEN 138 kV Ckt 1 Rebuild [276 MVA Minimum], (In terms of completed Waterfowl substation) Loop new CEHE 138kV substation Odin (ODI) into Ckt.36 to create new Ckt.36 COPPER to Odin to Booster tap to Jones Creek.; 1794 distinct values (read 2026-11-20). An empty cell: ERCOT gives no description. The source's name: Project Description. |
| `x_comment` | ERCOT's comments or reasons for the project | none | Type: text. for example 1/10/2023: Added information to clarify circuit rating., 1/10/2023: Added information to clarify timing for final circuit rating upgrade., 1/10/2023: Changes to description based on final design.; 83 distinct values (read 2026-11-20). An empty cell: ERCOT gives no comment. The source's name: Comments/Reasons. |
| `x_from` | The terminal the line or facility runs from, as ERCOT gives it | none | Type: text. for example 0, 199, 240; 1275 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: Terminal "From". |
| `x_to` | The terminal the line or facility runs to, as ERCOT gives it | none | Type: text. for example -, 0, 170722; 1086 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: Terminal "To". |
| `x_ercot_status` | ERCOT's own status text (Conceptual, Planned, Under Construction, In-Service) | none | Type: text. values: Conceptual, In-Service, Planned, Under Construction (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: Transmission Status. |
| `x_owner` | The transmission owner (same as parties) | none | Type: text. for example AEN, AEP, AEP TCC; 55 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Transmission Owner (Text). |
| `x_projected_in_service` | The projected in-service date, as given | none | Type: date. earliest 2022-11-30, latest 2033-12-15; 448 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Projected In-Service. |
| `x_actual_in_service` | The actual in-service date, as given (9999-01-01 is ERCOT's no date) | none | Type: date. earliest 2023-05-25, latest 9999-01-01; 175 distinct values (read 2026-11-20). An empty cell: Not in service or no date given. The source's name: Actual In-Service. |
| `x_kv` | The service level (voltage) | kV | Unit: kV. Type: integer. values: 115, 138, 345, 69, 765 (read 2026-11-20). An empty cell: ERCOT gives none (one row). The source's name: Service Level kV. |
| `x_new_circuit_miles` | New transmission circuit miles | miles | Unit: miles. Type: number. lowest 0.0, highest 257.45; 183 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: Trans Circuit Miles New. |
| `x_upgraded_circuit_miles` | Rebuilt or upgraded transmission circuit miles | miles | Unit: miles. Type: number. lowest 0.0, highest 292.8; 436 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: Trans Circuit Miles Rebuilt. |
| `x_autotransformer_mva` | Autotransformer capacity | MVA | Unit: MVA. Type: integer. lowest -536, highest 8316; 35 distinct values (read 2026-11-20). An empty cell: ERCOT gives none (one row). The source's name: Autotransformer Capacity. |
| `x_reactive_mvar` | Reactive capability, ERCOT's cell kept as text (some cells hold two figures, such as 0,28.8) | Mvar | Unit: Mvar. Type: text. for example -100,0, -1200,0, -140,0; 90 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: Reactive Capability. |
| `x_county_start` | The county of the substation or the start of the line | none | Type: text. for example Anderson, Andrews, Angelina; 185 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: County Location for Substation. |
| `x_county_end` | The county of the end of the line | none | Type: text. for example Anderson, Andrews, Angelina; 175 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: County Location for Ending. |
| `x_tier` | ERCOT's planning charter tier (Tier 1 to Tier 4) | none | Type: text. values: Tier 1, Tier 2, Tier 3, Tier 4 (read 2026-11-20). An empty cell: never empty. The source's name: Planning Charter Tier. |
| `x_rpg_number` | ERCOT's RPG project number | none | Type: text. for example 18RPG012, 19RPG013, 19RPG018; 166 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: RPG Number. |
| `x_rtp_number` | ERCOT's RTP project number | none | Type: text. for example 2013-R102, 2013-R104, 2013-R25; 65 distinct values (read 2026-11-20). An empty cell: ERCOT gives none. The source's name: RTP Project Number. |
| `x_date_kind` | Which date event_date is: actual or projected | none | Type: text. values: actual, projected (read 2026-11-20). An empty cell: never empty. |
| `x_sheet` | The workbook sheet the row is on (Future, Planned, Completed, Cancelled) | none | Type: text. values: Cancelled, Completed, Future, Planned (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_transmission_projects.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
