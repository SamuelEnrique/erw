# `noaa_uscrn_solar_monthly`

The month's average daily total global solar radiation at one of eight U.S. Climate Reference Network (USCRN) stations near CAISO's and ERCOT's solar fleets.

| | |
|---|---|
| Shape | series (noaa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; NOAA's months are local standard time. |
| Span | 2003-04-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 2,025 in the staged file; 2,025 in coverage.csv; 2,025 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T21:31:00Z to 2026-10-23T21:31:03Z (each row's retrieved_at); header: Retrieved: 20261023T225951Z (UTC) by warehouse/connectors/noaa_uscrn.py; the latest file retrieved 2026-10-23T21:31:03Z |
| Revisions | A snapshot written whole by each run. A month NOAA writes -9999.0 has no row. vintage is the station file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MJ/m2-day |
| Publishers | NOAA NCEI |
| Source | NOAA NCEI, U.S. Climate Reference Network (USCRN), monthly01 product: SOLRAD_MONTHLY_AVG, https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/ |
| License | may be public (NOAA NCEI: a work of the U.S. government; its restriction concerns the non-U.S. data in ISD, not USCRN; see license_verdicts.csv). Cite NOAA NCEI, U.S. Climate Reference Network. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/noaa_uscrn_solar_monthly.md |

## Cite

NOAA NCEI. U.S. Climate Reference Network (USCRN), monthly01 product: SOLRAD_MONTHLY_AVG. Via the Energy Research Warehouse (ERW), table `noaa_uscrn_solar_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: uscrn:<WBAN number>. Type: text. values: uscrn:03047, uscrn:03072, uscrn:04222, uscrn:12987, uscrn:23907, uscrn:53139, uscrn:53151, uscrn:93243 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2003-04-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 282 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 3.5, highest 30.9; 263 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MJ/m2-day (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the station. Type: text. values: US-CA, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The station's name (CA Merced 23 WSW and the others), not a pricing node. Type: text. values: CA Fallbrook 5 NE, CA Merced 23 WSW, CA Redding 12 WNW, CA Stovepipe Wells 1 SW, TX Austin 33 NW, TX Bronte 11 NNE, TX Edinburg 17 NNE, TX Monahans 6 ENE (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: noaa:uscrn_monthly01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/CRNM0102-CA_Fallbrook_5_NE.txt, https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/CRNM0102-CA_Merced_23_WSW.txt, https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/CRNM0102-CA_Redding_12_WNW.txt, https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/CRNM0102-CA_Stovepipe_Wells_1_SW.txt, https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/CRNM0102-TX_Austin_33_NW.txt, https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/CRNM0102-TX_Bronte_11_NNE.txt, https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/CRNM0102-TX_Edinburg_17_NNE.txt, https://www.ncei.noaa.gov/pub/data/uscrn/products/monthly01/CRNM0102-TX_Monahans_6_ENE.txt (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T21:31:00Z, 2026-10-23T21:31:01Z, 2026-10-23T21:31:02Z, 2026-10-23T21:31:03Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified of NOAA's station file. Type: utc time. values: 2026-10-02T10:36:54Z, 2026-10-02T10:36:57Z (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: ciso or erco, the grid the station sits in. Type: text. values: ciso, erco (read 2026-11-20). |
| `x_station` | The station's name as NOAA's file writes it (CA_Merced_23_WSW and the others) | none | Type: text. values: CA_Fallbrook_5_NE, CA_Merced_23_WSW, CA_Redding_12_WNW, CA_Stovepipe_Wells_1_SW, TX_Austin_33_NW, TX_Bronte_11_NNE, TX_Edinburg_17_NNE, TX_Monahans_6_ENE (read 2026-11-20). An empty cell: never empty. |
| `x_lat` | The station's latitude (WGS-84), as NOAA's file gives it | degree | Unit: degree. Type: number. values: 26.5258, 30.6222, 31.6219, 32.0408, 33.4392, 36.6020, 37.2381, 40.6507 (read 2026-11-20). An empty cell: never empty. |
| `x_lon` | The station's longitude (WGS-84), as NOAA's file gives it | degree | Unit: degree. Type: number. values: -100.2495, -102.8071, -117.1449, -117.1904, -120.8825, -122.6068, -98.0633, -98.0846 (read 2026-11-20). An empty cell: never empty. |
| `x_logger` | The version of the station's datalogger program at the month's end | none | Type: number. values: 1.001, 1.100, 1.201, 1.301, 1.302, 2.302, 2.402, 2.403, 2.412, 2.413, 2.422, 2.423, 2.622, 2.623 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `solar_radiation` | The month's average daily total global solar radiation, NOAA's SOLRAD_MONTHLY_AVG, MJ per square meter a day | MJ/m2-day | 2,025 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_uscrn_solar_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
