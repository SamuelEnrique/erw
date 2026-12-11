# `ercot_dam_cleared_energy`

The energy bought in ERCOT's day-ahead market in one delivery hour, summed over every settlement point.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour in UTC (ERCOT gives the hour ending in Central time; RepeatedHourFlag Y marks the repeated autumn hour). |
| Span | 2026-09-23T05:00:00Z to 2026-12-06T05:00:00Z (PT1H) |
| Rows | 1,272 in the staged file; 1,272 in coverage.csv; 1,272 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T20:27:09Z to 2026-12-05T15:29:13Z (each row's retrieved_at); header: Retrieved: 20261205T152849Z (UTC) by warehouse/connectors/ercot_dam_cleared.py |
| Revisions | Merged by (entity, variable, ts_utc); an hour read again replaces the one held, and the table grows past the 31 days ERCOT lists. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | MWh |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), NP4-192-CD, DAM Total Energy Purchased, https://www.ercot.com/mp/data-products/data-product-details?id=NP4-192-CD |
| License | public. ERCOT's terms of use, item 5: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices" (https://www.ercot.com/help/terms, read 6 October 2026). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_dam_cleared_energy.md |

## Cite

Electric Reliability Council of Texas (ERCOT). NP4-192-CD, DAM Total Energy Purchased. Via the Energy Research Warehouse (ERW), table `ercot_dam_cleared_energy`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:system in every row: ERCOT's whole system. Type: text. values: ercot:system (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-23T05:00:00Z, latest 2026-11-17T05:00:00Z; 816 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 27811.1, highest 52634.7; 812 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam in every row: ERCOT's day-ahead market. Type: text. values: ercot_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The text 'Total_DAM_Energy_Bought, summed over settlement points' in every row: the figure summed, not a place. Type: text. values: Total_DAM_Energy_Bought, summed over settlement points (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP4-192-CD (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1277674205, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1278079535, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1278479657; 34 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-06T20:27:09Z, latest 2026-11-16T11:49:05Z; 34 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dam_cleared_energy` | The sum of ERCOT's Total_DAM_Energy_Bought over every settlement point for the hour (NP4-192-CD); ERCOT names no unit, read as MWh | MWh | 1,272 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_dam_cleared_energy.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
