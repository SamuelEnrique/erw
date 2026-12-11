# `iso_queue_snapshot_summary`

One summary figure of CAISO's, ERCOT's or SPP's interconnection queue, either at the queue's snapshot by status and fuel group, or for one request year by grid.

| | |
|---|---|
| Shape | series (iso family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | For snapshot rows ts_utc is the snapshot's retrieval day and freq is empty; for year rows ts_utc is the year's first day with freq P1Y. |
| Span | 1999-01-01T00:00:00Z to 2026-10-26T00:00:00Z (;P1Y) |
| Rows | 570 in the staged file; 570 in coverage.csv; 570 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-06T08:35:33Z to 2026-11-06T08:35:33Z (each row's retrieved_at); header: Retrieved: 20261106T083533Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rebuilt from the queue tables' current snapshots by each run; one snapshot a grid, so withdrawals between snapshots are not counted. vintage is the snapshot date. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; month |
| Publishers | CAISO; ERCOT; SPP |
| Source | Energy Research Warehouse (ERW), derived, The ISO interconnection queues summarized from their own snapshots (docs/methods/iso_queue_snapshot_summary.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/iso_queue_snapshot_summary.md |
| License | public, as its three inputs are (CAISO: free with credit; ERCOT: public; SPP: copy with citation). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/iso_queue_snapshot_summary.md |

## Cite

Energy Research Warehouse (ERW), derived. The ISO interconnection queues summarized from their own snapshots (docs/methods/iso_queue_snapshot_summary.md). Via the Energy Research Warehouse (ERW), table `iso_queue_snapshot_summary`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: iso_queue:<grid>:<fuel group> for a snapshot row, iso_queue:<grid> for a year row. Type: text. for example iso_queue:caiso, iso_queue:caiso:gas, iso_queue:caiso:hydro; 29 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1999-01-01T00:00:00Z, latest 2026-10-26T00:00:00Z; 30 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 184564.43; 383 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count, month (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Empty on the snapshot rows; P1Y on the year rows. Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US in every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:iso_queue_snapshot_summary (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/iso_queue_snapshot_summary.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-06T08:35:33Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The snapshot's date (YYYY-MM-DD), the queue table's retrieval day. Type: date. values: 2026-10-19, 2026-10-26 (read 2026-11-20). |
| `x_grid` | The grid whose queue the row summarizes (caiso, ercot, spp) | none | Type: text. values: caiso, ercot, spp (read 2026-11-20). An empty cell: never empty. |
| `x_fuel_group` | The fuel group the queue's fuel labels are mapped to by the first matching rule (solar, wind, storage, solar_storage, wind_storage, gas, nuclear, hydro, hybrid, other, unknown) | none | Type: text. values: gas, hybrid, hydro, nuclear, other, solar, solar_storage, storage, unknown, wind, wind_storage (read 2026-11-20). An empty cell: Empty on the year rows (by grid, not by fuel). |
| `x_snapshot` | The date of the queue snapshot summarized | none | Type: date. values: 2026-10-19, 2026-10-26 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `active_count` | Requests with status active at the snapshot | count | 22 |
| `active_mw` | MW of the requests with status active at the snapshot | MW | 22 |
| `completed_count` | Snapshot rows: requests with status completed; year rows: requests completed in the year | count | 73 |
| `completed_mw` | Snapshot rows: MW with status completed; year rows: MW completed in the year (in-service date of a completed request, on or before the snapshot) | MW | 73 |
| `entered_count` | Requests that entered the queue in the year (queue date) | count | 67 |
| `entered_mw` | MW of the requests that entered the queue in the year (queue date) | MW | 67 |
| `in_service_dated` | Requests of that request year with both a queue date and an in-service date | count | 58 |
| `median_months_to_in_service` | Median months from queue date to in-service date for that request year, written at 5 or more dated requests | month | 42 |
| `suspended_count` | Requests with status suspended at the snapshot | count | 4 |
| `suspended_mw` | MW of the requests with status suspended at the snapshot | MW | 4 |
| `unknown_count` | Requests with no status at the snapshot | count | 7 |
| `unknown_mw` | MW of the requests with no status at the snapshot | MW | 7 |
| `withdrawn_count` | Snapshot rows: requests with status withdrawn; year rows: requests withdrawn in the year | count | 62 |
| `withdrawn_mw` | Snapshot rows: MW with status withdrawn; year rows: MW withdrawn in the year (withdrawn date) | MW | 62 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/iso_queue_snapshot_summary.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
