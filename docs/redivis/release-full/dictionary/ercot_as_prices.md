# `ercot_as_prices`

ERCOT's day-ahead market clearing price for capacity (MCPC) of one ancillary service for one delivery hour.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the delivery hour in UTC (ERCOT publishes the hour ending, Central time). |
| Span | 2018-01-01T06:00:00Z to 2026-10-31T04:00:00Z (PT1H) |
| Rows | 339,332 in the staged file; 339,332 in coverage.csv; 339,332 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T15:15:21Z to 2026-10-30T15:04:41Z (each row's retrieved_at); header: Retrieved: 20261030T150344Z (UTC) by warehouse/connectors/ercot_as_prices.py |
| Revisions | Every run reads the whole series again (every yearly file from 2018, then the daily files) and merges it by (entity, variable, ts_utc), so an hour read again replaces the one held; a day first held from the daily report is replaced by the yearly file's row. vintage is the document's publish time. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261030T153444Z-github (2026-10-30T15:34:44Z) |
| Units | USD/MW-hour |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), DAM Clearing Prices for Capacity, https://www.ercot.com/mp/data-products/data-product-details?id=NP4-188-CD; Electric Reliability Council of Texas (ERCOT), Historical DAM Clearing Prices for Capacity, https://www.ercot.com/mp/data-products/data-product-details?id=NP4-181-ER |
| License | public. ERCOT terms of use, item 5: raw data in public portions of the website may be used, reproduced, and redistributed in compilations, charts, and analyses. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_as_prices.md |

## Cite

Electric Reliability Council of Texas (ERCOT). DAM Clearing Prices for Capacity; Historical DAM Clearing Prices for Capacity. Via the Energy Research Warehouse (ERW), table `ercot_as_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<service>, the ancillary service. Type: text. values: ercot:ECRS, ercot:NSPIN, ercot:REGDN, ercot:REGUP, ercot:RRS (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-01-01T06:00:00Z, latest 2026-10-31T04:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 25674.3; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MW-hour (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam in every row: ERCOT's day-ahead market. Type: text. values: ercot_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The ancillary service, not a place: REGUP Regulation Up, REGDN Regulation Down, RRS Responsive Reserve, NSPIN Non-Spin, ECRS ERCOT Contingency Reserve Service (from June 2023). Type: text. values: ECRS, NSPIN, REGDN, REGUP, RRS (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP4-181-ER, ercot:NP4-188-CD (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1065466940, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1177658395, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1290346030, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1290652168, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1290729005, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1291119920, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1291545998, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1291928786, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1292323467, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=642564840, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=694281905, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=751350601, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=814917148, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=886625668, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=969797266 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T15:15:21Z, 2026-10-02T15:15:25Z, 2026-10-02T15:15:29Z, 2026-10-02T15:15:33Z, 2026-10-02T15:15:37Z, 2026-10-02T15:15:41Z, 2026-10-02T15:15:45Z, 2026-10-02T15:15:49Z, 2026-10-25T14:54:34Z, 2026-10-25T14:54:44Z, 2026-10-26T15:05:41Z, 2026-10-27T14:57:31Z, 2026-10-28T15:05:55Z, 2026-10-29T14:53:35Z, 2026-10-30T15:04:41Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The publish time of ERCOT's yearly or daily document the row came from. Type: utc time. values: 2019-01-01T13:00:48Z, 2020-01-01T13:01:16Z, 2021-01-01T13:04:29Z, 2022-01-01T13:04:42Z, 2023-01-01T13:03:38Z, 2024-01-01T13:00:55Z, 2025-01-01T13:01:05Z, 2026-01-01T13:18:09Z, 2026-10-24T17:32:44Z, 2026-10-25T13:01:00Z, 2026-10-25T17:33:05Z, 2026-10-26T17:33:14Z, 2026-10-27T18:15:55Z, 2026-10-28T17:32:48Z, 2026-10-29T17:33:24Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `mcpc_dam` | Day-ahead market clearing price for capacity of the service (MCPC), USD per MW held for one hour | USD/MW-hour | 339,332 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_as_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
