# `ercot_grid_notices`

One ERCOT notice (an Energy Emergency Alert, rotating outages, a conservation appeal, a watch, a control-room message and others) for one Central day it covers.

| | |
|---|---|
| Shape | events (ercot family; tier source) |
| Keys | event_id |
| Time | event_date is the Central day the notice covers (the days it names, else the day it was issued); x_issued_at is when it was issued. |
| Span | 2011-02-02T00:00:00Z to 2026-10-15T00:00:00Z (event) |
| Rows | 178 in the staged file; 178 in coverage.csv; 178 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-19T21:02:01Z to 2026-10-19T21:02:01Z (each row's retrieved_at); header: Retrieved: 2026-10-19T21:02:01Z (UTC) by warehouse/connectors/ercot_grid_notices.py |
| Revisions | Merged by event_id; each run keeps the rows it read before, so the table only grows. No vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), News Releases (grid conditions: EEAs, conservation appeals, watches), https://www.ercot.com/news/releases; Electric Reliability Council of Texas (ERCOT), Operations Messages (the control room's notices), https://www.ercot.com/services/comm/mkt_notices/opsmessages |
| License | public. ERCOT's terms (https://www.ercot.com/help/terms): its public contents may be used, reproduced and redistributed, not modified, with its notices kept. Credit: Electric Reliability Council of Texas (ERCOT). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_grid_notices.md |

## Cite

Electric Reliability Council of Texas (ERCOT). News Releases (grid conditions: EEAs, conservation appeals, watches); Operations Messages (the control room's notices). Via the Energy Research Warehouse (ERW), table `ercot_grid_notices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: ercot_notice:<day>:<event_type>:<a 10-character hash of the source, address, issue time and text>. Type: text. for example ercot_notice:2011-02-02:rotating_outages:940f126d07, ercot_notice:2011-02-03:update:0ab5ac164a, ercot_notice:2011-02-08:power_watch:129e58267d; 178 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Here: The Central day the notice covers, YYYY-MM-DD. Type: date. earliest 2011-02-02, latest 2026-10-15; 142 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: Read from the notice's words: eea1 to eea3, rotating_outages, conservation_appeal, voluntary_conservation, weather_watch, power_watch, ocn_weather, ocn, advisory, watch, emergency_notice, emergency_test, update, statement. Type: text. values: advisory, conservation_appeal, eea1, eea2, emergency_test, ocn_weather, power_watch, rotating_outages, statement, update, voluntary_conservation, watch, weather_watch (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: ERCOT in every row. Type: text. values: ERCOT (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Here: Not filled: no cell holds a value. Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Here: Not filled: no cell holds a value. Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: ended for a news release that ends or cancels a notice, issued for other releases; for a control-room message the status ERCOT's page prints (active, cancelled), else issued. Type: text. values: active, cancelled, ended, issued (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:news_releases, ercot:operations_messages (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/news/release/01052025-ercot-issues-weather, https://www.ercot.com/news/release/01172025-ercot-issues-weather, https://www.ercot.com/news/release/01212026-ercot-issues-weather; 105 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-19T21:02:01Z (read 2026-11-20). |
| `x_label` | The news release's title, or the control-room message's notice type as ERCOT's page gives it (Advisory, Watch, OCN and others) | none | Type: text. for example Advisory, Cold weather, risk of rotating outages return to the Valley tonight, Conservation Alert extended through Tuesday morning; 83 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_region` | The area the notice is for: ERCOT (system-wide) or Rio Grande Valley, read from the release's words | none | Type: text. values: ERCOT, Rio Grande Valley (read 2026-11-20). An empty cell: never empty. |
| `x_issued_at` | When the notice was issued: the day of a news release (YYYY-MM-DD), the UTC time of a control-room message | none | Type: text. for example 2011-02-02, 2011-02-03, 2011-02-08; 108 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_counts` | yes when the notice is a system-wide call on supply or demand, the kinds grid_stress_days counts; no otherwise | none | Type: text. values: no, yes (read 2026-11-20). An empty cell: never empty. |
| `x_text` | The notice's own words: the release's title and first two paragraphs, or the message, as ERCOT wrote them | none | Type: text. for example Advisory issued for a geomagnetic disturbance of K-7 until October 10, 2026 1900., Advisory issued for a geomagnetic disturbance of K7 until 0100 on 07/05/26., At 10:22 ERCOT has issued an Advisory due to TSAT not solving in the last 30 minutes.; 125 distinct values (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_grid_notices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
