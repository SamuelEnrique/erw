# `usgs_comcat_earthquakes_south_central`

One earthquake of magnitude 2.5 or above from 2010 in the bounding box of Oklahoma, Kansas, Texas and New Mexico, as the USGS ANSS Comprehensive Earthquake Catalog (ComCat) lists it.

| | |
|---|---|
| Shape | events (usgs family; tier source) |
| Keys | event_id |
| Time | event_date is the origin time in UTC to the second (YYYY-MM-DDTHH:MM:SSZ); x_time_utc keeps the catalog's milliseconds. |
| Span | 2010-01-01T18:45:51Z to 2026-10-22T05:48:51Z (event) |
| Rows | 16,000 in the staged file; 16,000 in coverage.csv; 16,000 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T22:27:51Z to 2026-10-23T22:27:51Z (each row's retrieved_at); header: Retrieved: 20261023T233030Z (UTC) by warehouse/connectors/usgs_earthquakes.py; the answer retrieved 2026-10-23T22:27:51Z, last modified 2026-10-23T22:27:43Z |
| Revisions | A snapshot; each run replaces the table whole with what the catalog then holds. x_updated_utc keeps each event's last update in the catalog. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; degree; km; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | U.S. Geological Survey (USGS) |
| Source | U.S. Geological Survey (USGS), Earthquake Hazards Program, ANSS Comprehensive Earthquake Catalog (ComCat), FDSN event web service, https://earthquake.usgs.gov/fdsnws/event/1/ |
| License | USGS-authored data, in the U.S. public domain. Cite: U.S. Geological Survey, Earthquake Hazards Program, ANSS Comprehensive Catalog (ComCat), doi:10.5066/F7MS3QZH. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/usgs_comcat_earthquakes_south_central.md |

## Cite

U.S. Geological Survey (USGS), Earthquake Hazards Program. ANSS Comprehensive Earthquake Catalog (ComCat), FDSN event web service. Via the Energy Research Warehouse (ERW), table `usgs_comcat_earthquakes_south_central`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: usgs_comcat:<catalog id>. Type: text. for example usgs_comcat:ismpkansas70019608, usgs_comcat:ismpkansas70019833, usgs_comcat:ismpkansas70020388; more than 5000 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Here: The origin time in UTC to the second. Type: utc time. earliest 2010-01-01T18:45:51Z, latest 2026-10-22T05:48:51Z; more than 5000 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: Always earthquake. Type: text. values: earthquake (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: The catalog's review status (reviewed or automatic), not a deal's state. Type: text. values: automatic, reviewed (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usgs:comcat (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&eventtype=earthquake&orderby=time-asc&starttime=2010-01-01&endtime=2026-10-23&minmagnitude=2.5&minlatitude=25.8&maxlatitude=40.0&minlongitude=-109.06&maxlongitude=-93.5 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T22:27:51Z (read 2026-11-20). |
| `x_time_utc` | The origin time with the catalog's milliseconds, in UTC | none | Type: text. for example 2010-01-01T18:45:51.600Z, 2010-01-11T05:16:00.070Z, 2010-01-14T10:05:34.150Z; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: time. |
| `x_latitude` | The earthquake's latitude | degree | Unit: degree. Type: number. lowest 25.8001, highest 39.9889; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: latitude. |
| `x_longitude` | The earthquake's longitude (west negative) | degree | Unit: degree. Type: number. lowest -109.0587, highest -93.5339; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: longitude. |
| `x_depth_km` | The earthquake's depth | km | Unit: km. Type: number. lowest -1.25, highest 56.21; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: depth. |
| `x_magnitude` | The earthquake's magnitude, on the scale x_magnitude_type names | none | Type: number. lowest 2.5, highest 5.8; 153 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: mag. |
| `x_magnitude_type` | The catalog's magnitude type code (ml, mb_lg, mwr, md and the others) | none | Type: text. values: mb, mb_lg, mblg, md, ml, ml(texnet), mlg, mlv, mw, mwc, mwr, mww (read 2026-11-20). An empty cell: never empty. The source's name: magType. |
| `x_place` | The catalog's place text, usually 'N km DIR of Town, State' | none | Type: text. for example 0 km E of Azle, Texas, 0 km E of Choctaw, Oklahoma, 0 km E of Coyle, Oklahoma; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: place. |
| `x_place_state` | The state (or Mexico) the place text names after its last comma, in full; read by the connector | none | Type: text. values: Arizona, Arkansas, Colorado, Kansas, Louisiana, Mexico, Missouri, Nebraska, New Mexico, Oklahoma, Texas, Utah (read 2026-11-20). An empty cell: The place names no state (5 rows). |
| `x_net` | The contributing seismic network's code (us, tx, ok and the others) | none | Type: text. values: ismpkansas, nm, ok, tx, us, uu (read 2026-11-20). An empty cell: never empty. The source's name: net. |
| `x_location_source` | The catalog's source of the location (a network code) | none | Type: text. values: ceri, ismp, ismpkansas, nm, ok, spec, tul, tx, unm, us, us_tul, uu (read 2026-11-20). An empty cell: never empty. The source's name: locationSource. |
| `x_magnitude_source` | The catalog's source of the magnitude (a network code) | none | Type: text. values: gcmt, ismp, ismpkansas, nc, nm, ok, slm, tul, tx, unm, us, us_tul, us_unm, uu (read 2026-11-20). An empty cell: never empty. The source's name: magSource. |
| `x_stations` | The number of seismic stations used, as the catalog gives it | count | Unit: count. Type: integer. lowest 4, highest 474; 115 distinct values (read 2026-11-20). An empty cell: The catalog gives none. The source's name: nst. |
| `x_gap_degrees` | The azimuthal gap, as the catalog gives it | degree | Unit: degree. Type: number. lowest 13.0, highest 315.7684326; 716 distinct values (read 2026-11-20). An empty cell: The catalog gives none. The source's name: gap. |
| `x_horizontal_error_km` | The error of the location, horizontally, as published | km | Unit: km. Type: number. lowest 0.0, highest 11.6; 4053 distinct values (read 2026-11-20). An empty cell: The catalog gives none. The source's name: horizontalError. |
| `x_depth_error_km` | The error of the depth, as published | km | Unit: km. Type: number. lowest 0.0, highest 31.61; 4291 distinct values (read 2026-11-20). An empty cell: The catalog gives none. The source's name: depthError. |
| `x_magnitude_error` | The error of the magnitude, as published | none | Type: number. lowest 0.0, highest 1.0; 259 distinct values (read 2026-11-20). An empty cell: The catalog gives none. The source's name: magError. |
| `x_updated_utc` | The event's last update in the catalog, in UTC | none | Type: text. for example 2013-09-25T17:45:52.000Z, 2013-10-12T21:32:31.000Z, 2013-10-12T21:32:32.000Z; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: updated. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/usgs_comcat_earthquakes_south_central.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
