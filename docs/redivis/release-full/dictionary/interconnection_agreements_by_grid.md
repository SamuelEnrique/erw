# `interconnection_agreements_by_grid`

One grid's (or one grid and fuel's) count, MW or share of interconnection requests still in the queue with a signed interconnection agreement, at the end of 2025 or in one year of agreement, from Berkeley Lab's Queued Up file.

| | |
|---|---|
| Shape | series (interconnection family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2025-01-01 for the queue at the end of 2025, or the first day of the year of agreement for the _in_year variables (a year, not an instant); freq P1Y. |
| Span | 2002-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 438 in the staged file; 438 in coverage.csv; 438 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T09:16:25Z to 2026-10-02T09:16:25Z (each row's retrieved_at); header: Retrieved: 20261023T015246Z (UTC), computed from the tables held; no request was made. |
| Revisions | Rewritten whole by each run of the builder (warehouse/derived/interconnection_agreements.py) from lbnl_interconnection_queue; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; pct |
| Publishers | Berkeley Lab |
| Source | Energy Research Warehouse (ERW), derived, Generation with a signed interconnection agreement, from Berkeley Lab's Queued Up file (docs/methods/interconnection_agreements.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_agreements.md |
| License | CC BY 4.0 (Berkeley Lab: "The Queued Up data file is licensed CC BY 4.0"; attribute it to Lawrence Berkeley National Laboratory and GridTracker). The selection and sums are the ERW's arithmetic on it. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/interconnection_agreements.md |

## Cite

Energy Research Warehouse (ERW), derived. Generation with a signed interconnection agreement, from Berkeley Lab's Queued Up file (docs/methods/interconnection_agreements.md). Via the Energy Research Warehouse (ERW), table `interconnection_agreements_by_grid`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: interconnection_agreements:<grid> (the seven ISOs, west, southeast, us) or interconnection_agreements:<grid>:<fuel>. Type: text. for example interconnection_agreements:caiso, interconnection_agreements:caiso:battery, interconnection_agreements:caiso:gas_battery; 118 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2002-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0, highest 2001973.87; 283 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The grid, or the grid and fuel, in words (CAISO, Battery), not a pricing node. Type: text. for example CAISO, CAISO, Battery, CAISO, Gas+Battery; 118 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:interconnection_agreements (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T09:16:25Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `active_mw` | The MW of every request still in the queue | MW | 10 |
| `active_projects` | Every request still in the queue (active or suspended), count | count | 10 |
| `mw_signed` | The MW of those requests | MW | 118 |
| `mw_signed_in_year` | The MW of requests whose agreement date falls in the year | MW | 86 |
| `projects_signed` | Requests still in the queue (active or suspended) with a signed interconnection agreement and no operation date, count | count | 118 |
| `projects_signed_in_year` | Requests whose agreement date falls in the year, count (requests that give an agreement date) | count | 86 |
| `signed_share_pct` | Signed MW over the MW still in the queue, percent | pct | 10 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/interconnection_agreements_by_grid.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
