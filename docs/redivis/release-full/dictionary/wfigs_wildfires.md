# `wfigs_wildfires`

One wildfire of 1,000 acres or more discovered from 2015, from NIFC's WFIGS Incident Locations.

| | |
|---|---|
| Shape | events (other_sources family; tier source) |
| Keys | event_id |
| Time | event_date is the discovery's UTC day; x_discovered_utc, x_contained_utc and x_out_utc are UTC times. |
| Span | 2015-01-18T00:00:00Z to 2026-10-21T00:00:00Z (event) |
| Rows | 6,222 in the staged file; 6,222 in coverage.csv; 6,222 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:10:00Z to 2026-10-23T23:10:08Z (each row's retrieved_at); header: Retrieved: 20261023T231301Z (UTC) by warehouse/connectors/wfigs_wildfires.py; the latest page retrieved 2026-10-23T23:10:08Z |
| Revisions | Rewritten whole as one snapshot by each run from the WFIGS feature service; vintage is the answer's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; acre; degree; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | National Interagency Fire Center (NIFC) |
| Source | National Interagency Fire Center (NIFC), Wildland Fire Interagency Geospatial Services (WFIGS): Incident Locations, https://data-nifc.opendata.arcgis.com/ |
| License | public (a federal interagency record; cite "National Interagency Fire Center, WFIGS"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/wfigs_wildfires.md |

## Cite

National Interagency Fire Center (NIFC). Wildland Fire Interagency Geospatial Services (WFIGS): Incident Locations. Via the Energy Research Warehouse (ERW), table `wfigs_wildfires`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: wfigs:<IRWIN id, lower case, braces dropped>. Type: text. for example wfigs:000df40c-307f-4973-9171-bb269168b9f3, wfigs:0022a54b-5d87-4818-9bd2-78848568d249, wfigs:00295066-e99f-4f61-8fdc-dc06a97f7b52; more than 5000 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 2015-01-18, latest 2026-10-21; 2135 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: wildfire on every row. Type: text. values: wildfire (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: out or contained where those times are given, else empty. Type: text. values: contained, out (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nifc:wfigs_incident_locations (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/WFIGS_Incident_Locations/FeatureServer/0 (read 2026-11-20). |
| `x_name` | The incident's name, as published | none | Type: text. for example Black Mountain, Bridger Foothills, CASTLE; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: IncidentName. |
| `x_state` | The state of the point of origin (US-<state>) | none | Type: text. for example US-AK, US-AL, US-AR; 42 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: POOState. |
| `x_county` | The county of the point of origin | none | Type: text. for example Ada, Adair, Adams; 730 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: POOCounty. |
| `x_latitude` | The initial latitude of the point of origin, as published | degree | Unit: degree. Type: number. lowest 0.0, highest 81.2877; 4996 distinct values (read 2026-11-20). An empty cell: WFIGS gives none. The source's name: InitialLatitude. |
| `x_longitude` | The initial longitude of the point of origin, as published | degree | Unit: degree. Type: number. lowest -231.667, highest 102.53; 4739 distinct values (read 2026-11-20). An empty cell: WFIGS gives none. The source's name: InitialLongitude. |
| `x_final_acres` | The fire's final acres, as published | acre | Unit: acre. Type: number. lowest 1000.0, highest 318156.0; 446 distinct values (read 2026-11-20). An empty cell: WFIGS gives no final acres. The source's name: FinalAcres. |
| `x_incident_size_acres` | The incident size, as published | acre | Unit: acre. Type: number. lowest 918.0, highest 1054150.0; 4492 distinct values (read 2026-11-20). An empty cell: WFIGS gives no incident size. The source's name: IncidentSize. |
| `x_cause_general` | The general fire cause (Lightning, Equipment, Arson and others) | none | Type: text. values: Arson, Camping, Cause and Origin Not Identified, Coal Seam, Debris and open burning, Debris/Open Burning, Equipment, Equipment and vehicle use, Firearms/Weapons, Incendiary, Investigated but Undetermined, Lightning, Misc/Other, Natural, Other Human Cause, Other Natural Cause, Other causes, Power generation/transmission/distribution, Railroad, Railroad operations and maintenance, Recreation and ceremony, Smoking, Undetermined, Undetermined (remarks required), Utilities (read 2026-11-20). An empty cell: WFIGS gives no general cause. The source's name: FireCauseGeneral. |
| `x_cause` | The fire cause: Human, Natural, Undetermined or Unknown | none | Type: text. values: Human, Natural, Undetermined, Unknown (read 2026-11-20). An empty cell: WFIGS gives no cause. The source's name: FireCause. |
| `x_discovered_utc` | The discovery time, UTC | none | Type: utc time. earliest 2015-01-18T19:03:00Z, latest 2026-10-21T19:40:00Z; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: FireDiscoveryDateTime. |
| `x_contained_utc` | The containment time, UTC | none | Type: utc time. earliest 2015-01-19T18:00:00Z, latest 2026-10-22T19:58:00Z; 4133 distinct values (read 2026-11-20). An empty cell: WFIGS gives no containment time. The source's name: ContainmentDateTime. |
| `x_out_utc` | The fire-out time, UTC | none | Type: utc time. earliest 2015-01-23T02:00:00Z, latest 2026-10-23T22:17:00Z; 3808 distinct values (read 2026-11-20). An empty cell: WFIGS gives no fire-out time. The source's name: FireOutDateTime. |
| `x_unique_fire_id` | The unique fire identifier, as published | none | Type: text. for example 2015-AKDAS-512313, 2015-AKDAS-512321, 2015-AKDAS-512396; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: UniqueFireIdentifier. |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T23:10:00Z, 2026-10-23T23:10:03Z, 2026-10-23T23:10:05Z, 2026-10-23T23:10:08Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The answer's Last-Modified (UTC). Type: utc time. values: 2026-10-23T23:06:52Z (read 2026-11-20). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/wfigs_wildfires.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
