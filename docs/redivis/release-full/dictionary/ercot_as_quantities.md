# `ercot_as_quantities`

The MW of one ancillary service ERCOT planned to procure in its day-ahead market for one delivery hour, from the plan published the day before delivery.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the delivery hour in UTC (ERCOT gives the hour ending in Central time; DSTFlag Y marks the repeated autumn hour). |
| Span | 2026-09-03T05:00:00Z to 2026-10-13T04:00:00Z (PT1H) |
| Rows | 4,800 in the staged file; 4,800 in coverage.csv; 4,800 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-03T10:23:53Z to 2026-10-11T20:04:22Z (each row's retrieved_at); header: Retrieved: 20261011T200229Z (UTC) by warehouse/connectors/ercot_as_quantities.py |
| Revisions | Merged by (entity, variable, ts_utc); a run keeps of each daily file only the delivery day after its publish day, a day read again replaces the one held, and days ERCOT's list has dropped are kept. vintage is the file's PublishDate. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), DAM Ancillary Service Plan (NP4-33-CD), https://www.ercot.com/mp/data-products/data-product-details?id=NP4-33-CD |
| License | public (ERCOT's terms, https://www.ercot.com/help/terms, item 5). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_as_quantities.md |

## Cite

Electric Reliability Council of Texas (ERCOT). DAM Ancillary Service Plan (NP4-33-CD). Via the Energy Research Warehouse (ERW), table `ercot_as_quantities`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<service>, the ancillary service. Type: text. values: ercot:ECRS, ercot:NSPIN, ercot:REGDN, ercot:REGUP, ercot:RRS (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-03T05:00:00Z, latest 2026-10-13T04:00:00Z; 960 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 246, highest 3936; 189 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam in every row: ERCOT's day-ahead market. Type: text. values: ercot_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The ancillary service, not a place: REGUP Regulation Up, REGDN Regulation Down, RRS Responsive Reserve, NSPIN Non-Spin, ECRS ERCOT Contingency Reserve Service. Type: text. values: ECRS, NSPIN, REGDN, REGUP, RRS (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:np4-33-cd (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1269584411, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1269981073, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1270379366; 40 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-03T10:23:53Z, latest 2026-10-11T20:04:22Z; 34 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The PublishDate of ERCOT's daily file (10:00 UTC the day before delivery). Type: utc time. earliest 2026-09-02T10:00:00Z, latest 2026-10-11T10:00:00Z; 40 distinct values (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `quantity_mw_plan` | The MW of the service ERCOT plans to procure in the day-ahead market for the hour (DAM Ancillary Service Plan, NP4-33-CD) | MW | 4,800 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_as_quantities.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
