# `ercot_rtm_node_prices`

ERCOT's real-time settlement point price at one settlement point (a storage resource's node, a hub, a load zone or a DC tie) for one 15-minute interval.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the interval's start in UTC, read from the file's DeliveryDate, DeliveryHour and DeliveryInterval in Central time. |
| Span | 2026-09-28T04:45:00Z to 2026-12-11T17:30:00Z (PT15M) |
| Rows | 2,230,176 in the staged file; 2,051,088 in coverage.csv; 2,230,176 in the Redivis draft |
| Checked | draft = file; file 2,230,176 rows against coverage 2,051,088 (coverage's run 2026-12-05T18:22:24Z, to 2026-12-05T18:00:00Z; the file's run 2026-12-11T17:57:21Z, to 2026-12-11T17:30:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-05T09:23:38Z to 2026-12-11T17:59:47Z (each row's retrieved_at); header: Retrieved: 20261211T175721Z (UTC) by warehouse/connectors/ercot_rt_spp.py |
| Revisions | Merged by (entity, variable, ts_utc); each run with a new file reads every saved zip again, and the table keeps intervals ERCOT's seven-day list has dropped. An interval posted twice with different prices is left out. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Settlement Point Prices at Resource Nodes, Hubs and Load Zones, https://www.ercot.com/mp/data-products/data-product-details?id=NP6-905-CD |
| License | public. ERCOT's terms of use (https://www.ercot.com/help/terms): raw data in public portions of the website may be used, reproduced and redistributed in compilations, charts and analyses. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_rtm_node_prices.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Settlement Point Prices at Resource Nodes, Hubs and Load Zones. Via the Energy Research Warehouse (ERW), table `ercot_rtm_node_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<settlement point>. Type: text. for example ercot:ABINDUST_RN, ercot:ADL_RN, ercot:AE_RN; 312 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-28T04:45:00Z, latest 2026-11-19T17:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -251.0, highest 3522.5; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT15M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_rtm in every row: ERCOT's real-time market. Type: text. values: ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The settlement point's name. Type: text. for example ABINDUST_RN, ADL_RN, AE_RN; 312 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP6-905-CD (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1279835460, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1279839306, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1279843107; more than 5000 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-05T09:23:38Z, latest 2026-11-19T17:28:49Z; more than 5000 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_point_type` | ERCOT's type of the settlement point: RN resource node, LZ load zone, HU hub, LZ_DC DC tie, SH HB_BUSAVG, AH HB_HUBAVG | none | Type: text. values: AH, HU, LZ, LZ_DC, RN, SH (read 2026-11-20). An empty cell: never empty. The source's name: SettlementPointType. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `spp_rtm` | ERCOT's real-time settlement point price at the point, 15-minute, as ERCOT prints it (spp here is ERCOT's 'settlement point price', not the grid SPP) | USD/MWh | 2,230,176 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_rtm_node_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
