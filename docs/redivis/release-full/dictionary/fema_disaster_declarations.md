# `fema_disaster_declarations`

One FEMA disaster declaration for one designated area (a county, a tribal area or a statewide area), declared on or after 2015-01-01, from OpenFEMA.

| | |
|---|---|
| Shape | events (other_sources family; tier source) |
| Keys | event_id |
| Time | event_date is the declaration date; x_incident_begin and x_incident_end are the incident's UTC days. |
| Span | 2015-01-07T00:00:00Z to 2026-10-17T00:00:00Z (event) |
| Rows | 26,199 in the staged file; 26,199 in coverage.csv; 26,199 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T19:55:36Z to 2026-10-23T19:55:36Z (each row's retrieved_at); header: Retrieved: 20261023T205346Z (UTC) by warehouse/connectors/fema_disasters.py; the file retrieved 2026-10-23T19:55:36Z |
| Revisions | Rewritten whole as one snapshot by each run from OpenFEMA's CSV; vintage is the file's Last-Modified (empty here: none was given). |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | Federal Emergency Management Agency (FEMA) |
| Source | Federal Emergency Management Agency (FEMA), OpenFEMA Dataset: Disaster Declarations Summaries - v2, https://www.fema.gov/openfema-data-page/disaster-declarations-summaries-v2 |
| License | public (OpenFEMA's terms). This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/fema_disaster_declarations.md |

## Cite

Federal Emergency Management Agency (FEMA). OpenFEMA Dataset: Disaster Declarations Summaries - v2. Via the Energy Research Warehouse (ERW), table `fema_disaster_declarations`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: fema:<declaration>:<state and county FIPS>:<place code>. Type: text. for example fema:DR-4205-MS:28091:99091, fema:DR-4206-CA:06000:72468, fema:DR-4207-VT:50001:99001; more than 5000 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 2015-01-07, latest 2026-10-17; 1004 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: major_disaster, emergency or fire_management. Type: text. values: emergency, fire_management, major_disaster (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: FEMA on every row. Type: text. values: FEMA (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: US-<state>, and fips:<state><county> where FEMA names a county. Type: text. for example US-AK, US-AK;fips:02013, US-AK;fips:02016; 3277 distinct values (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: open, or closed where FEMA gives a closeout date. Type: text. values: closed, open (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: fema:openfema_disaster_declarations_v2 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries.csv (read 2026-11-20). |
| `x_incident_type` | FEMA's incident type (Hurricane, Severe Storm, Flood, Fire, Biological and others) | none | Type: text. values: Biological, Chemical, Coastal Storm, Dam/Levee Break, Earthquake, Fire, Flood, Hurricane, Mud/Landslide, Other, Severe Ice Storm, Severe Storm, Snowstorm, Straight-Line Winds, Tornado, Toxic Substances, Tropical Depression, Tropical Storm, Typhoon, Volcanic Eruption, Winter Storm (read 2026-11-20). An empty cell: never empty. The source's name: incidentType. |
| `x_title` | The declaration's title as FEMA writes it | none | Type: text. for example 0419 FIRE, 1170 ROAD FIRE, 141ST FIRE; 797 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: declarationTitle. |
| `x_state` | The state or territory, two-letter code | none | Type: text. for example AK, AL, AR; 56 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: state. |
| `x_designated_area` | The designated area as FEMA writes it (a county, parish, tribal area or statewide) | none | Type: text. for example Abbeville (County), Absentee Shawnee-Citizens Band of Potawatomi (TJSA), Acadia (Parish); 2902 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: designatedArea. |
| `x_incident_begin` | The incident's first day, UTC | none | Type: date. earliest 2014-04-25, latest 2026-10-16; 914 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: incidentBeginDate. |
| `x_incident_end` | The incident's last day, UTC | none | Type: date. earliest 2014-12-06, latest 2026-10-15; 898 distinct values (read 2026-11-20). An empty cell: FEMA gives no end date. The source's name: incidentEndDate. |
| `x_programs` | The assistance programs declared, joined by ; (IH individuals and households, IA individual assistance, PA public assistance, HM hazard mitigation) | none | Type: text. values: HM, IH, IH;HM, IH;PA, IH;PA;HM, PA, PA;HM (read 2026-11-20). An empty cell: never empty. |
| `x_disaster_number` | FEMA's disaster number | none | Type: integer. lowest 3372, highest 5679; 1634 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: disasterNumber. |
| `x_region` | The FEMA region, 1 to 10 | none | Type: integer. values: 1, 10, 2, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: never empty. The source's name: region. |
| `x_tribal` | 1 for a tribal request, else 0 | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. The source's name: tribalRequest. |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T19:55:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/fema_disaster_declarations.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
