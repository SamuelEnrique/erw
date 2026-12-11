# `ercot_all_hub_prices_history`

ERCOT's settlement point price at one of its six trading hubs for one interval of one operating year from 2015, day-ahead (hourly) or real-time (15-minute).

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the interval in UTC; the year is ERCOT's operating year in Central time (America/Chicago). |
| Span | 2015-01-01T06:00:00Z to 2026-12-12T05:00:00Z (PT15M;PT1H) |
| Rows | 3,140,496 in the staged file; 3,136,176 in coverage.csv; 3,140,496 in the Redivis draft |
| Checked | draft = file; file 3,140,496 rows against coverage 3,136,176 (coverage's run 2026-09-26T00:09:58Z, to 2026-12-06T05:00:00Z; the file's run 2026-09-26T00:09:58Z, to 2026-12-12T05:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-09-26T00:09:58Z to 2026-12-11T14:31:49Z (each row's retrieved_at); header: Retrieved: 20260926T000958Z (UTC), the newest retrieval of its members (ercot_rtm_hub_prices_2026); each member's own header follows below, and per row, source, source_url and retrieved_at say where it came from. |
| Revisions | Merged by (entity, variable, ts_utc) into each year's member and consolidated by market and year; a year is written from ERCOT's yearly archive, the current year extended from the live window, and a workbook read later replaces the appended rows. vintage is ERCOT's document publish time. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | ERCOT |
| Source | ERCOT NP4-180-ER Historical DAM Load Zone and Hub Prices https://www.ercot.com/mp/data-products/data-product-details?id=NP4-180-ER ERCOT NP6-785-ER Historical RTM Load Zone and Hub Prices https://www.ercot.com/mp/data-products/data-product-details?id=NP6-785-ER |
| License | public (ERCOT: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/automated_analysis_findings.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Historical DAM Load Zone and Hub Prices; Historical RTM Load Zone and Hub Prices. Via the Energy Research Warehouse (ERW), table `ercot_all_hub_prices_history`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<hub>. Type: text. values: ercot:HB_BUSAVG, ercot:HB_HOUSTON, ercot:HB_HUBAVG, ercot:HB_NORTH, ercot:HB_SOUTH, ercot:HB_WEST (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T06:00:00Z, latest 2026-11-19T05:45:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -251.0, highest 9315.45; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT15M, PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam (day-ahead, hourly) or ercot_rtm (real-time, 15-minute). Type: text. values: ercot_dam, ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ERCOT's trading hub: HB_HOUSTON, HB_NORTH, HB_SOUTH, HB_WEST (the four regional hubs), HB_HUBAVG (ERCOT's average of the four) and HB_BUSAVG (ERCOT's average over the hubs' buses). Type: text. values: HB_BUSAVG, HB_HOUSTON, HB_HUBAVG, HB_NORTH, HB_SOUTH, HB_WEST (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP4-180-ER, ercot:NP4-190-CD, ercot:NP6-785-ER, ercot:NP6-905-CD (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1065468714, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1065471230, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1177667469; 4531 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-26T00:09:58Z, latest 2026-11-19T17:27:27Z; 2184 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: ERCOT's document publish time; empty on a few rows. Type: utc time. earliest 2016-01-01T14:03:08Z, latest 2026-11-16T06:02:02Z; 3763 distinct values (read 2026-11-20). |
| `year` | The operating year a history table was published by | none | Here: ERCOT's operating year in Central time, the member the row came from. Type: integer. values: 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `spp_dam` | ERCOT's day-ahead settlement point price at the hub, hourly (spp here is ERCOT's 'settlement point price', not the grid SPP) | USD/MWh | 627,984 |
| `spp_rtm` | ERCOT's real-time settlement point price at the hub, 15-minute (spp here is ERCOT's 'settlement point price', not the grid SPP) | USD/MWh | 2,512,512 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_all_hub_prices_history.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
