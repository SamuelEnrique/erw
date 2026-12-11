# `noaa_grid_weather_stations`

One of the 35 NOAA airport stations behind the grids' weighted weather (five a grid), with one figure about it (its weight, its metropolitan population, or its hours measured, interpolated and missing) over the span counted.

| | |
|---|---|
| Shape | series (noaa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2019-01-01T00:00:00Z, the start of the span counted; the span runs x_hours hours to x_through. freq is blank. |
| Span | 2019-01-01T00:00:00Z to 2019-01-01T00:00:00Z (n/a) |
| Rows | 245 in the staged file; 245 in coverage.csv; 245 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-30T19:08:42Z to 2026-11-30T19:08:42Z (each row's retrieved_at); header: Retrieved: 20261130T190740Z (UTC) by warehouse/connectors/noaa_grid_weather.py |
| Revisions | Each run deletes the table and writes it whole, recounting over the whole span and taking the weights again from census_metro_population. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count; ratio |
| Publishers | NOAA NCEI |
| Source | NOAA National Centers for Environmental Information, ISD-Lite (Integrated Surface Database, hourly), https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database |
| License | public. U.S. stations only. NOAA NCEI's record for the database gives a citation and two statements of liability and names no license; its readme restricts only non-U.S. data (WMO Resolution 40). Cite as: NOAA National Centers for Environmental Information (2001): Global Surface Hourly [ISD-Lite]. NOAA National Centers for Environmental Information; and Kantor, Diana; Casey, Nancy W.; Menne, Matthew J.; Buddenberg, Andrew. 2023. Local Climatological Data (LCD), Version 2. NOAA National Centers for Environmental Information. https://doi.org/10.25921/96dw-mb77. NOAA's terms are quoted in docs/methods/demand_weather.md. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/noaa_grid_weather_stations.md |

## Cite

NOAA National Centers for Environmental Information. ISD-Lite (Integrated Surface Database, hourly). Via the Energy Research Warehouse (ERW), table `noaa_grid_weather_stations`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: noaa:<GHCN identifier> (USW000 and the WBAN). Type: text. for example noaa:USW00003102, noaa:USW00003927, noaa:USW00003928; 35 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2019-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.039034, highest 13204693.0; 155 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Not filled: the counts run over the span from ts_utc to x_through. Type: empty. no cell holds a value (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the station. Type: text. values: US-CA, US-CT, US-IL, US-IN, US-KS, US-MA, US-MD, US-MI, US-MN, US-MO, US-NE, US-NY, US-OK, US-PA, US-RI, US-TX, US-VA, US-WI (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The grid the station stands for, not a pricing node. Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: noaa:isd_lite (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/ (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T18:05:35Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The grid's EIA-930 code. Type: text. values: ciso, erco, isne, miso, nyis, pjm, swpp (read 2026-11-20). |
| `x_airport` | The station's airport code (DFW, LAX and the others) | none | Type: text. for example ALB, AUS, BDL; 35 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_station` | NOAA's station identifier, USAF-WBAN | none | Type: text. for example 722430-12960, 722506-12959, 722530-12921; 35 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_name` | The station's name as NOAA gives it (isd-history.csv) | none | Type: text. for example ALBANY INTERNATIONAL AIRPORT, AUSTIN-BERGSTROM INTL AIRPORT, BALTIMORE-WASHINGTON INTL AIRPORT; 35 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_lat` | The station's latitude as NOAA gives it (isd-history.csv) | degree | Unit: degree. Type: number. lowest 26.179, highest 44.885; 35 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_lon` | The station's longitude as NOAA gives it (isd-history.csv) | degree | Unit: degree. Type: number. lowest -122.366, highest -71.01; 35 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_metro` | The metropolitan area the station stands for | none | Type: text. for example Albany-Schenectady-Troy, Austin-Round Rock-Georgetown, Baltimore-Columbia-Towson; 35 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_hours` | The hours of the span the counts run over | hour | Unit: hour. Type: integer. values: 68823 (read 2026-11-20). An empty cell: never empty. |
| `x_through` | The last hour of the span, UTC: the last hour every station reaches | none | Type: utc time. values: 2026-11-07T14:00:00Z (read 2026-11-20). An empty cell: never empty. |
| `x_cbsa` | The Census Bureau's code of the metropolitan area, with a state after a colon where only a part is counted | none | Type: text. for example 10580, 12420, 12580; 35 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dew_point_hours_missing` | Hours of the span with no dew point, count | count | 35 |
| `hours_interpolated` | Hours of the span with a temperature interpolated across at most 3 hours, count | count | 35 |
| `hours_measured` | Hours of the span with a measured temperature, count | count | 35 |
| `hours_missing` | Hours of the span with no temperature, count | count | 35 |
| `longest_gap_hours` | The longest run of missing hours, count | count | 35 |
| `population_base_2020` | The Census Bureau's estimates base of 1 April 2020 for the station's metropolitan area (x_cbsa), count | count | 35 |
| `weight` | The station's share of its grid: its metropolitan population over the sum of its grid's five (ratio) | ratio | 35 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_grid_weather_stations.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
