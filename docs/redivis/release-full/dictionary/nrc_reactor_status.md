# `nrc_reactor_status`

One US power reactor's power level on one day, as the NRC's Power Reactor Status Report gives it.

| | |
|---|---|
| Shape | series (nrc family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the report date at 00:00:00Z (a date, not an instant); the power is the reactor's on that report's morning. |
| Span | 2020-01-01T00:00:00Z to 2026-12-11T00:00:00Z (P1D) |
| Rows | 239,565 in the staged file; 238,900 in coverage.csv; 239,565 in the Redivis draft |
| Checked | draft = file; file 239,565 rows against coverage 238,900 (coverage's run 2026-12-05T18:41:17Z, to 2026-12-04T00:00:00Z; the file's run 2026-12-11T18:16:51Z, to 2026-12-11T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-06T09:30:37Z to 2026-12-11T18:16:52Z (each row's retrieved_at); header: Retrieved: 20261211T181651Z (UTC) by warehouse/connectors/nrc_reactor_status.py |
| Revisions | Merged on (entity, variable, ts_utc) by each run, so a day the NRC restates replaces the old row and earlier years stay; the 365-day file wins over a yearly file within a run. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | NRC |
| Source | U.S. Nuclear Regulatory Commission (NRC), Power Reactor Status Reports (daily), https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/index |
| License | public (a work of the U.S. government; cite "U.S. Nuclear Regulatory Commission, Power Reactor Status Reports"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/nrc_reactor_status.md |

## Cite

U.S. Nuclear Regulatory Commission (NRC). Power Reactor Status Reports (daily). Via the Energy Research Warehouse (ERW), table `nrc_reactor_status`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: nrc:<unit name lower-cased, other characters as one underscore>. Type: text. for example nrc:arkansas_nuclear_1, nrc:arkansas_nuclear_2, nrc:beaver_valley_1; 99 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T00:00:00Z, latest 2026-11-19T00:00:00Z; 2515 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 100.0; 101 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The NRC's unit name as written, not a pricing node. Type: text. for example Arkansas Nuclear 1, Arkansas Nuclear 2, Beaver Valley 1; 99 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nrc:power_reactor_status (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/2020/2020powerstatus.txt, https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/2021/2021powerstatus.txt, https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/2022/2022powerstatus.txt, https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/2023/2023powerstatus.txt, https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/2024/2024powerstatus.txt, https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/2025/2025powerstatus.txt, https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/powerreactorstatusforlast365days.txt (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-06T09:30:37Z, latest 2026-11-19T17:42:45Z; 45 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `power_pct` | The reactor's power as a percent of its licensed power on the morning of the report (whole numbers, 0 to 100) | pct | 239,565 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nrc_reactor_status.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
