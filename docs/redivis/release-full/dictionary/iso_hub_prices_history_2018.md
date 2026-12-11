# `iso_hub_prices_history_2018`

The day-ahead or real-time price at SPP's main hub (SPPNORTH_HUB) for one interval from 2018-07-01 to 2023-07-05, the years before iso_hub_prices_history begins.

| | |
|---|---|
| Shape | series (iso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the interval in UTC; day-ahead rows are hourly, real-time rows 15-minute means of 5-minute prices. |
| Span | 2018-07-01T05:00:00Z to 2023-07-06T04:45:00Z (PT15M;PT1H) |
| Rows | 439,440 in the staged file; 439,440 in coverage.csv; 439,440 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-18T01:26:04Z to 2026-11-28T19:21:40Z (each row's retrieved_at); header: Retrieved: 20261128T185849Z (UTC) by warehouse/connectors/hub_history.py (each ISO's pull in iso_prices.py, via gridstatus 0.36.0); earlier and later days by earlier runs and the daily append |
| Revisions | Written once from hub_history.py's backfill under the data lock; the span is closed and the table is not in the daily run. A day is written only when every interval of every hub is there. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | SPP |
| Source | Southwest Power Pool (SPP), Day-Ahead LMP by Settlement Location, https://portal.spp.org/pages/da-lmp-by-location; Southwest Power Pool (SPP), RTBM LMP by Settlement Location, 5-minute, https://portal.spp.org/pages/rtbm-lmp-by-location |
| License | public (SPP: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/hub_prices_history_2018.md |

## Cite

Southwest Power Pool (SPP). Day-Ahead LMP by Settlement Location; RTBM LMP by Settlement Location, 5-minute. Via the Energy Research Warehouse (ERW), table `iso_hub_prices_history_2018`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: spp:SPPNORTH_HUB in every row: only SPP's hub is held. Type: text. values: spp:SPPNORTH_HUB (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T05:00:00Z, latest 2023-07-06T04:45:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -215.3081, highest 4556.3291; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: PT1H for the day-ahead rows, PT15M for the real-time rows. Type: text. values: PT15M, PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The same list of fourteen states in every row (SPP's footprint). Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: spp_dam (day-ahead, hourly) or spp_rtm (real-time, 15-minute). Type: text. values: spp_dam, spp_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: SPPNORTH_HUB in every row. Type: text. values: SPPNORTH_HUB (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: spp:DA-LMP-SL, spp:RTBM-LMP-SL (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://portal.spp.org/file-browser-api/download/rtbm-lmp-by-location?path=/2020/02/By_Day/RTBM-LMP-DAILY-SL-20200220.csv, https://portal.spp.org/file-browser-api/download/rtbm-lmp-by-location?path=/2020/03/By_Day/RTBM-LMP-DAILY-SL-20200302.csv, https://portal.spp.org/pages/da-lmp-by-location, https://portal.spp.org/pages/rtbm-lmp-by-location (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-11-18T01:26:04Z, latest 2026-11-18T03:19:21Z; 2011 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `lmp_dam` | Day-ahead locational marginal price at the hub, hourly (SPP's Day-Ahead LMP by Settlement Location), USD/MWh | USD/MWh | 87,888 |
| `lmp_rtm_15m_mean` | Real-time locational marginal price at the hub, the mean of exactly three 5-minute prices of the quarter hour (SPP's RTBM LMP by Settlement Location), rounded to 4 decimals, USD/MWh | USD/MWh | 351,552 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/iso_hub_prices_history_2018.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
