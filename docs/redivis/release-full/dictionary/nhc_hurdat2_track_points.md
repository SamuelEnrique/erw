# `nhc_hurdat2_track_points`

One best-track fix (six-hourly, or a landfall or peak between) of one tropical or subtropical cyclone in the Atlantic or the Northeast and North Central Pacific from 2000, from NOAA's HURDAT2.

| | |
|---|---|
| Shape | events (other_sources family; tier source) |
| Keys | event_id |
| Time | event_date is the fix's UTC day; x_time_utc its UTC time (HHMM). |
| Span | 2000-05-22T00:00:00Z to 2025-11-01T00:00:00Z (event) |
| Rows | 27,812 in the staged file; 27,812 in coverage.csv; 27,812 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T20:09:44Z to 2026-10-23T20:09:46Z (each row's retrieved_at); header: Retrieved: 20261023T205529Z (UTC) by warehouse/connectors/nhc_hurdat2.py; the latest file retrieved 2026-10-23T20:09:46Z |
| Revisions | Rewritten whole as one snapshot by each run from the two HURDAT2 files; vintage is each file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; degree; kt; mb; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | NWS |
| Source | NOAA National Weather Service, National Hurricane Center, HURDAT2: best track data, Atlantic and Northeast and North Central Pacific, https://www.nhc.noaa.gov/data/#hurdat |
| License | public (NOAA National Weather Service: in the public domain; cite NOAA National Hurricane Center, HURDAT2). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nhc_hurdat2_track_points.md |

## Cite

NOAA National Weather Service, National Hurricane Center. HURDAT2: best track data, Atlantic and Northeast and North Central Pacific. Via the Energy Research Warehouse (ERW), table `nhc_hurdat2_track_points`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: nhc:<storm id>:<YYYYMMDDHHMM>. Type: text. for example nhc:AL012000:200006071800, nhc:AL012000:200006080000, nhc:AL012000:200006080600; more than 5000 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 2000-05-22, latest 2025-11-01; 3686 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: The system's status at the fix (tropical storm, hurricane and others). Type: text. values: disturbance, extratropical, hurricane, low, subtropical_depression, subtropical_storm, tropical_depression, tropical_storm, wave (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: NHC on every row. Type: text. values: NHC (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nhc:hurdat2 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.nhc.noaa.gov/data/hurdat/hurdat2-1851-2025-092326.txt, https://www.nhc.noaa.gov/data/hurdat/hurdat2-nepac-1949-2025-092926.txt (read 2026-11-20). |
| `x_storm_id` | The storm's ATCF id (basin, number, season) | none | Type: text. for example AL012000, AL012001, AL012002; 973 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_storm_name` | The storm's name as the file writes it (UNNAMED for some) | none | Type: text. for example ADOLPH, ADRIAN, AGATHA; 341 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_basin` | The basin: atlantic or pacific | none | Type: text. values: atlantic, pacific (read 2026-11-20). An empty cell: never empty. |
| `x_time_utc` | The fix's UTC time, HHMM (0000, 0600, 1200, 1800, or another hour for a record the file marks) | none | Type: integer. lowest 0, highest 2330; 126 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_record` | The file's record identifier: C closest approach to a coast, not followed by a landfall; G genesis; I an intensity peak in both pressure and wind; L a landfall (the center crossing a coastline); P a minimum in central pressure; R more detail on [...] | none | Type: text. values: C, G, I, L, P, R, S, T, W (read 2026-11-20). An empty cell: The fix carries no record identifier. |
| `x_landfall` | 1 where x_record is L (a landfall), else 0 | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. |
| `x_lat` | The fix's latitude, decimal degrees, north positive | degree | Unit: degree. Type: number. lowest 0.4, highest 70.7; 585 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_lon` | The fix's longitude, decimal degrees, east positive | degree | Unit: degree. Type: number. lowest -180.0, highest 179.9; 1923 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_max_wind_kt` | The maximum sustained wind | kt | Unit: kt. Type: integer. lowest 10, highest 185; 34 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_min_pressure_mb` | The minimum central pressure | mb | Unit: mb. Type: integer. lowest 872, highest 1024; 129 distinct values (read 2026-11-20). An empty cell: The file writes -999 (no pressure given). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T20:09:44Z, 2026-10-23T20:09:46Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The basin file's Last-Modified (UTC). Type: utc time. values: 2026-09-30T18:37:36Z, 2026-09-30T18:37:37Z (read 2026-11-20). |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nhc_hurdat2_track_points.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
