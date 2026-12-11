# `noaa_grid_weather_hourly`

One grid's weighted temperature, dew point, heating degrees or cooling degrees for one hour, from five NOAA airport stations a grid weighted by their metropolitan populations, 2019 to now.

| | |
|---|---|
| Shape | series (noaa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour in UTC; the reading is the one taken in the ten minutes up to it (Local Climatological Data's local standard times moved to UTC). freq PT1H. |
| Span | 2019-01-01T00:00:00Z to 2026-11-14T16:00:00Z (PT1H) |
| Rows | 1,923,977 in the staged file; 1,921,373 in coverage.csv; 1,923,977 in the Redivis draft |
| Checked | draft = file; file 1,923,977 rows against coverage 1,921,373 (coverage's run 2026-11-16T18:04:48Z, to 2026-11-07T14:00:00Z; the file's run 2026-11-30T19:07:40Z, to 2026-11-14T16:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-30T19:08:42Z to 2026-11-30T19:08:42Z (each row's retrieved_at); header: Retrieved: 20261130T190740Z (UTC) by warehouse/connectors/noaa_grid_weather.py |
| Revisions | Each run deletes the table and writes it whole; with --refresh the later answer's hours replace the held ones from its first hour on. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | degF |
| Publishers | NOAA NCEI |
| Source | NOAA National Centers for Environmental Information, ISD-Lite (Integrated Surface Database, hourly), https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database; NOAA National Centers for Environmental Information, Local Climatological Data v2, https://www.ncei.noaa.gov/products/land-based-station/local-climatological-data |
| License | public. U.S. stations only. NOAA NCEI's record for the database gives a citation and two statements of liability and names no license; its readme restricts only non-U.S. data (WMO Resolution 40). Cite as: NOAA National Centers for Environmental Information (2001): Global Surface Hourly [ISD-Lite]. NOAA National Centers for Environmental Information; and Kantor, Diana; Casey, Nancy W.; Menne, Matthew J.; Buddenberg, Andrew. 2023. Local Climatological Data (LCD), Version 2. NOAA National Centers for Environmental Information. https://doi.org/10.25921/96dw-mb77. NOAA's terms are quoted in docs/methods/demand_weather.md. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/noaa_grid_weather_hourly.md |

## Cite

NOAA National Centers for Environmental Information. ISD-Lite (Integrated Surface Database, hourly); Local Climatological Data v2. Via the Energy Research Warehouse (ERW), table `noaa_grid_weather_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: iso:<grid>. Type: text. values: iso:caiso, iso:ercot, iso:isone, iso:miso, iso:nyiso, iso:pjm, iso:spp (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-11-07T14:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -29.38, highest 106.35; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degF (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The states of the grid, comma-separated. Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-AR,US-IL,US-IN,US-IA,US-KY,US-LA,US-MI,US-MN,US-MS,US-MO,US-MT,US-ND,US-SD,US-TX,US-WI, US-CA, US-CT,US-MA,US-ME,US-NH,US-RI,US-VT, US-DE,US-DC,US-IL,US-IN,US-KY,US-MD,US-MI,US-NJ,US-NC,US-OH,US-PA,US-TN,US-VA,US-WV, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The grid's name (CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP), not a pricing node. Type: text. values: CAISO, ERCOT, ISO-NE, MISO, NYISO, PJM, SPP (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: noaa:isd_lite, noaa:lcd_v2 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/2019/, https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/2020/, https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/2021/, https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/2022/, https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/2023/, https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/2024/, https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/2025/, https://www.ncei.noaa.gov/access/services/data/v1?dataset=local-climatological-data-v2 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T18:05:35Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The grid's EIA-930 code, to join eia930 tables. Type: text. values: ciso, erco, isne, miso, nyis, pjm, swpp (read 2026-11-20). |
| `x_interpolated` | How many of the five stations' temperatures in the hour are interpolated (across at most 3 hours) | count | Unit: count. Type: integer. values: 0, 1, 2, 3, 4, 5 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cooling_degrees_f` | The weighted mean over the stations of max(T - 65, 0), degrees F | degF | 481,012 |
| `dew_point_f` | The weighted mean of the stations' dew points, degrees F | degF | 480,941 |
| `heating_degrees_f` | The weighted mean over the stations of max(65 - T, 0), degrees F | degF | 481,012 |
| `temperature_f` | The weighted mean of the stations' temperatures, degrees F (NOAA's tenths of a degree C times 9/5 plus 32) | degF | 481,012 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_grid_weather_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
