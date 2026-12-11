# `noaa_region_stations`

One county chosen for one EIA region's weather, with its weight in the region and the NOAA station that stands for it.

| | |
|---|---|
| Shape | series (noaa family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2025-07-01, the date of the population estimates the weights are built from; freq is not filled. |
| Span | 2025-07-01T00:00:00Z to 2025-07-01T00:00:00Z (n/a) |
| Rows | 271 in the staged file; 271 in coverage.csv; 271 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-18T02:52:15Z to 2026-11-18T02:52:15Z (each row's retrieved_at); header: Retrieved: 20261118T024559Z (UTC) by warehouse/connectors/noaa_region_weather.py |
| Revisions | A snapshot written whole by each run of the connector; not in the daily run. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | ratio |
| Publishers | the ERW's own work |
| Source | Energy Research Warehouse, Counties and stations of EIA's regions, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/region_weather.md |
| License | public (derived by the ERW from Census Bureau, EIA and NOAA data). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/region_weather.md |

## Cite

Energy Research Warehouse. Counties and stations of EIA's regions. Via the Energy Research Warehouse (ERW), table `noaa_region_stations`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: census:county:<FIPS>, the county, not a station. Type: text. for example census:county:01003, census:county:01073, census:county:01077; 271 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-07-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.00954195, highest 0.56292315; 271 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The county's station as NOAA's USAF-WBAN identifier, not a pricing node. Type: text. for example 720306-53879, 720307-63804, 720308-04992; 216 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:noaa_region_stations (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/region_weather.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-18T02:52:15Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_region` | The EIA region the county is chosen for (CAL, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN), its primary region in eia_county_region | none | Type: text. values: CAL, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN, TEX (read 2026-11-20). An empty cell: never empty. |
| `x_county` | The county's name | none | Type: text. for example Ada County, Adams County, Alamance County; 233 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_population_2025` | The county's population, the Census Bureau's estimate of 1 July 2025 (census_county_population) | count | Unit: count. Type: integer. lowest 80175, highest 9694934; 271 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_station_name` | The station's name as NOAA's isd-history.csv gives it | none | Type: text. for example ADAMS FIELD AIRPORT, ALBANY INTERNATIONAL AIRPORT, ALBERT J ELLIS AIRPORT; 215 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_km` | The distance from the county's 2020 center of population to the station | km | Unit: km. Type: number. lowest 0.3, highest 79.1; 172 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_lst_offset` | The station's local standard time offset from UTC in hours (-5 to -8), read from the data: the offset under which ISD-Lite and the Local Climatological Data agree in the most hours of July 2025 | hour | Unit: hour. Type: integer. values: -5, -6, -7, -8 (read 2026-11-20). An empty cell: never empty. |
| `x_lcd_agreement_jul2025` | The share of July 2025's hours held by both products in which they agree to a tenth of a degree C under that offset | ratio | Unit: ratio. Type: number. values: 0.977, 0.992, 0.993, 0.996, 0.997, 0.999, 1.0 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `station_weight` | The county's population over the population of its region's chosen counties (ratio); a station chosen by several counties carries their sum | ratio | 271 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_region_stations.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
