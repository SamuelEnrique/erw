# `interconnection_queue_summary`

One grid and technology's count, MW, share or median of interconnection requests, by year entered, by year operation began, or for the whole file, from Berkeley Lab's Queued Up file (2026 edition).

| | |
|---|---|
| Shape | series (interconnection family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the year entered (requests_ and mw_ variables), of the year operation began (on_ variables), or 2025-01-01 for the whole file; a year, not an instant. freq P1Y. |
| Span | 1995-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 17,296 in the staged file; 17,296 in coverage.csv; 17,296 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-20T11:35:05Z to 2026-11-20T11:35:05Z (each row's retrieved_at); header: Retrieved: 20261120T113505Z (UTC) by warehouse/derived/queue_summary.py |
| Revisions | Rewritten whole by each run of the builder (warehouse/derived/queue_summary.py) from lbnl_interconnection_queue; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; pct; year |
| Publishers | Berkeley Lab |
| Source | Energy Research Warehouse (ERW), derived, The interconnection queue summarized by grid and technology, from Berkeley Lab and GridTracker's Queued Up data file (CC BY 4.0), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_queue_summary.md |
| License | CC BY 4.0 (Berkeley Lab: "The Queued Up data file is licensed CC BY 4.0... You may use, share, or adapt the dataset as long as you attribute it to Lawrence Berkeley National Laboratory and GridTracker.") A derived table inherits the license of its input: attribute Lawrence Berkeley National Laboratory and GridTracker. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_queue_summary.md |

## Cite

Energy Research Warehouse (ERW), derived. The interconnection queue summarized by grid and technology, from Berkeley Lab and GridTracker's Queued Up data file (CC BY 4.0). Via the Energy Research Warehouse (ERW), table `interconnection_queue_summary`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: queue:<grid>:<technology>; grid caiso, ercot, isone, miso, nyiso, pjm, spp, west, southeast or us; technology solar, solar_battery, battery, wind, offshore_wind, gas, other or all. Type: text. for example queue:caiso:all, queue:caiso:battery, queue:caiso:gas; 76 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1995-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 30 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 7098748.5; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count, pct, year (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US, or the state of a one-state grid (US-CA, US-NY, US-TX). Type: text. values: US, US-CA, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:interconnection_queue_summary (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_queue_summary.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-17T07:52:10Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `active_mw_parts_battery` | Over the active requests, the MW of every battery part (a hybrid's battery beside a battery alone) | MW | 10 |
| `active_mw_parts_gas` | Over the active requests, the MW of every gas part | MW | 10 |
| `active_mw_parts_other_storage` | Over the active requests, the MW of every other storage part | MW | 10 |
| `active_mw_parts_solar` | Over the active requests, the MW of every solar part | MW | 10 |
| `active_mw_parts_wind` | Over the active requests, the MW of every wind part (onshore and offshore) | MW | 10 |
| `median_years_to_operation` | The median over those of the days from request date to operation date, over 365.25 (written when at least five) | year | 56 |
| `mw_active` | The MW of requests entered in the year whose status is active | MW | 1,499 |
| `mw_entered` | The MW of requests that entered in the year (all parts of a hybrid) | MW | 1,499 |
| `mw_operating` | The MW of requests entered in the year that reached operation | MW | 1,499 |
| `mw_suspended` | The MW of requests entered in the year whose status is suspended | MW | 1,499 |
| `mw_withdrawn` | The MW of requests entered in the year that were withdrawn | MW | 1,499 |
| `on_median_years_to_operation` | The median years from request to operation of the requests that began operating in the year (at least five dated) | year | 463 |
| `on_requests_dated` | Requests that began operating in the year with both dates in order, count | count | 463 |
| `operating_requests` | Requests that reached operation, count | count | 76 |
| `past_mw` | The MW of those past requests | MW | 76 |
| `past_mw_open_share_pct` | Of past_mw, the share still open (active or suspended), percent | pct | 73 |
| `past_mw_operating_share_pct` | Of past_mw, the share that reached operation, percent | pct | 73 |
| `past_mw_withdrawn_share_pct` | Of past_mw, the share withdrawn, percent | pct | 73 |
| `past_open_share_pct` | Of past_requests, the share still open (active or suspended), percent | pct | 73 |
| `past_operating_share_pct` | Of past_requests, the share that reached operation, percent (written when at least 20) | pct | 73 |
| `past_requests` | Requests that entered from 2000 to 2020 with a known status, count | count | 76 |
| `past_withdrawn_share_pct` | Of past_requests, the share withdrawn, percent | pct | 73 |
| `requests_active` | Requests entered in the year whose status is active, count | count | 1,499 |
| `requests_entered` | Requests that entered the queue in the year, count | count | 1,499 |
| `requests_operating` | Requests entered in the year that reached operation, count | count | 1,499 |
| `requests_suspended` | Requests entered in the year whose status is suspended, count | count | 1,499 |
| `requests_withdrawn` | Requests entered in the year that were withdrawn, count | count | 1,499 |
| `requests_without_year` | Requests with no year entered, count | count | 76 |
| `total_active_mw` | The MW of requests whose status is active | MW | 76 |
| `total_active_requests` | Requests whose status is active, count | count | 76 |
| `total_mw` | The MW of every request of the view | MW | 76 |
| `total_requests` | Every request of the view, count | count | 76 |
| `total_suspended_mw` | The MW of requests whose status is suspended | MW | 76 |
| `total_suspended_requests` | Requests whose status is suspended (not in the active figures), count | count | 76 |
| `years_to_operation_n` | Of those, the requests with both a request and an operation date in order, count | count | 76 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/interconnection_queue_summary.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
