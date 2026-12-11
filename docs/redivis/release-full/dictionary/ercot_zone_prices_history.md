# `ercot_zone_prices_history`

ERCOT's settlement point price at one load zone for one interval of one operating year from 2015, day-ahead (hourly, eight load zones) or real-time (15-minute, the four competitive load zones).

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the interval start in UTC; the year is ERCOT's operating year in Central time. The hour the clocks repeat in autumn is two distinct UTC hours. |
| Span | 2015-01-01T06:00:00Z to 2026-12-06T05:45:00Z (PT15M;PT1H) |
| Rows | 2,509,632 in the staged file; 2,505,600 in coverage.csv; 2,509,632 in the Redivis draft |
| Checked | draft = file; file 2,509,632 rows against coverage 2,505,600 (coverage's run 2026-11-30T01:29:57Z, to 2026-11-29T05:45:00Z; the file's run 2026-12-11T04:21:42Z, to 2026-12-06T05:45:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-07T09:15:51Z to 2026-12-08T02:56:49Z (each row's retrieved_at); header: Retrieved: 20261211T042142Z (UTC) by warehouse/connectors/ercot_zone_prices.py --write, from the workbooks its --pull saved; each row's retrieved_at is the time its own workbook was downloaded and vintage the time ERCOT published it |
| Revisions | Merged by (entity, variable, ts_utc); ERCOT posts the current year's workbook again each week, and a later copy replaces that year's rows. vintage is ERCOT's document publish time. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Historical DAM Load Zone and Hub Prices, https://www.ercot.com/mp/data-products/data-product-details?id=NP4-180-ER; Electric Reliability Council of Texas (ERCOT), Historical RTM Load Zone and Hub Prices, https://www.ercot.com/mp/data-products/data-product-details?id=NP6-785-ER |
| License | public. ERCOT's terms of use, item 5 (https://www.ercot.com/help/terms, read 6 October 2026): "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_zone_prices_history.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Historical DAM Load Zone and Hub Prices; Historical RTM Load Zone and Hub Prices. Via the Energy Research Warehouse (ERW), table `ercot_zone_prices_history`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<load zone>. Type: text. values: ercot:LZ_AEN, ercot:LZ_CPS, ercot:LZ_HOUSTON, ercot:LZ_LCRA, ercot:LZ_NORTH, ercot:LZ_RAYBN, ercot:LZ_SOUTH, ercot:LZ_WEST (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T06:00:00Z, latest 2026-11-15T05:45:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -147.45, highest 9349.19; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT15M, PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam (hourly) or ercot_rtm (15-minute). Type: text. values: ercot_dam, ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ERCOT's load zone: LZ_HOUSTON, LZ_NORTH, LZ_SOUTH, LZ_WEST (both markets) and LZ_AEN, LZ_CPS, LZ_LCRA, LZ_RAYBN (day-ahead only). Type: text. values: LZ_AEN, LZ_CPS, LZ_HOUSTON, LZ_LCRA, LZ_NORTH, LZ_RAYBN, LZ_SOUTH, LZ_WEST (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP4-180-ER, ercot:NP6-785-ER (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1065468714, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1065471230, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1177667469, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1177737535, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1298953847, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1298966804, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=505281022, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=505283161, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=547013266, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=547016749, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=592990685, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=592992943, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=642564845, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=642564849, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=694281912, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=694284436, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=751351545, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=751356439, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=814918746, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=814922832, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=886627599, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=886632075, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=969803138, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=969805139 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-07T09:15:51Z, 2026-10-07T09:16:03Z, 2026-10-07T09:17:32Z, 2026-10-07T09:17:38Z, 2026-10-07T09:17:44Z, 2026-10-07T09:17:50Z, 2026-10-07T09:17:56Z, 2026-10-07T09:18:02Z, 2026-10-07T09:18:08Z, 2026-10-07T09:18:15Z, 2026-10-07T09:18:21Z, 2026-10-07T09:18:27Z, 2026-10-07T09:18:44Z, 2026-10-07T09:18:51Z, 2026-10-07T09:18:58Z, 2026-10-07T09:19:06Z, 2026-10-07T09:19:12Z, 2026-10-07T09:19:19Z, 2026-10-07T09:19:26Z, 2026-10-07T09:19:32Z, 2026-10-07T09:19:39Z, 2026-10-07T09:19:45Z, 2026-11-15T18:09:45Z, 2026-11-15T18:09:58Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: ERCOT's publish time of the yearly workbook. Type: utc time. values: 2016-01-01T14:03:08Z, 2016-01-01T14:21:39Z, 2017-01-01T14:03:36Z, 2017-01-01T14:33:00Z, 2018-01-01T14:02:53Z, 2018-01-01T14:24:25Z, 2019-01-01T14:02:39Z, 2019-01-01T14:25:24Z, 2020-01-01T14:03:19Z, 2020-01-01T14:25:15Z, 2021-01-01T14:08:09Z, 2021-01-01T14:41:25Z, 2022-01-01T14:13:33Z, 2022-01-01T14:38:17Z, 2023-01-01T14:11:13Z, 2023-01-01T14:34:04Z, 2024-01-01T14:10:11Z, 2024-01-01T14:19:08Z, 2025-01-01T14:07:33Z, 2025-01-01T14:18:28Z, 2026-01-01T14:44:09Z, 2026-01-01T19:25:58Z, 2026-11-15T14:01:47Z, 2026-11-15T14:38:34Z (read 2026-11-20). |
| `year` | The operating year a history table was published by | none | Here: ERCOT's operating year in Central time. Type: integer. values: 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `spp_dam` | ERCOT's day-ahead settlement point price at the load zone, hourly (spp here is ERCOT's 'settlement point price', not the grid SPP) | USD/MWh | 836,544 |
| `spp_rtm` | ERCOT's real-time settlement point price at the load zone, 15-minute (spp here is ERCOT's 'settlement point price', not the grid SPP) | USD/MWh | 1,673,088 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_zone_prices_history.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
