# `generator_pipeline_by_grid`

One cell of EIA-860M's planned generators (balancing authority, state, energy source, status, planned year) in one snapshot month, or one balancing authority's (or the US's) move of planned generators between two months.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the snapshot month (for a move, the later month) at 00:00:00Z; freq P1M. |
| Span | 2026-08-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 5,147 in the staged file; 5,147 in coverage.csv; 5,147 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-06T08:20:13Z to 2026-11-06T08:20:13Z (each row's retrieved_at); header: Retrieved: 20261106T082013Z (UTC), computed from the tables and files held; no request was made. |
| Revisions | Rewritten whole as one snapshot by each run of the builder; it holds the snapshot months the machine keeps; vintage is the snapshot month (YYYY-MM). |
| Staged from | this machine's warehouse/output |
| Units | MW; count |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, EIA-860M's generator pipeline by grid and its monthly moves (docs/methods/generator_pipeline_by_grid.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generator_pipeline_by_grid.md |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-860M"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generator_pipeline_by_grid.md |

## Cite

Energy Research Warehouse (ERW), derived. EIA-860M's generator pipeline by grid and its monthly moves (docs/methods/generator_pipeline_by_grid.md). Via the Energy Research Warehouse (ERW), table `generator_pipeline_by_grid`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia860m_pipeline:<BA>:<state>:<energy source>:<status>:<planned year> for a cell; eia860m_pipeline:<BA> or eia860m_pipeline:US for a move. Type: text. for example eia860m_pipeline:AECI:MO:NG:U:2027, eia860m_pipeline:AECI:MO:WND:P:2029, eia860m_pipeline:AECI:OK:NG:V:2027; 924 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-08-01T00:00:00Z, 2026-09-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 8832.0; 598 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> on a cell, US on a move row or where the state is not a two-letter code. Type: text. for example US, US-AK, US-AL; 53 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:generator_pipeline_by_grid (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia860m/ (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-06T08:20:13Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The EIA-860M snapshot month (YYYY-MM). Type: text. values: 2026-08, 2026-09 (read 2026-11-20). |
| `x_ba` | The balancing authority of the generators' plants, EIA code (none where EIA gives none); US on the national move rows | none | Type: text. for example AECI, AVA, AVRN; 50 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Balancing Authority Code. |
| `x_state` | The plants' state, two-letter code | none | Type: text. for example AK, AL, AR; 52 distinct values (read 2026-11-20). An empty cell: Empty on the move rows. The source's name: Plant State. |
| `x_energy_source` | EIA's energy source code of the generators (NG natural gas, SUN solar, WND wind, MWH battery storage, NUC nuclear and others) | none | Type: text. values: AB, DFO, GEO, H2, LFG, MSW, MWH, NG, NUC, OBG, OBL, OBS, OTH, SUN, WAT, WH, WND (read 2026-11-20). An empty cell: Empty on the move rows. The source's name: Energy Source Code. |
| `x_status` | EIA's planned status code: P planned, regulatory approvals not started; L approvals pending; T approvals received, not under construction; U under construction, half or less complete; V under construction, more than half complete; TS constructi [...] | none | Type: text. values: L, P, T, TS, U, V (read 2026-11-20). An empty cell: Empty on the move rows. The source's name: Status. |
| `x_planned_year` | The generators' planned operation year | none | Type: integer. values: 2026, 2027, 2028, 2029, 2030, 2031, 2032, 2033, 2034, 2039 (read 2026-11-20). An empty cell: Empty on the move rows. The source's name: Planned Operation Year. |
| `x_from_vintage` | The earlier snapshot month a move is measured from (YYYY-MM) | none | Type: text. values: 2026-08 (read 2026-11-20). An empty cell: Empty on the cell rows. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `datacenter_mw` | The MW of the cell's generators whose plant or owner name names a datacenter or a lab | MW | 1,671 |
| `entered_count` | Generators planned now and in neither list the month before | count | 14 |
| `entered_mw` | MW of generators planned now and in neither list the month before | MW | 14 |
| `left_count` | Generators planned the month before and in neither list now | count | 5 |
| `left_mw` | MW (the earlier month's) of generators planned the month before and in neither list now (cancelled, postponed or withdrawn, not told apart) | MW | 5 |
| `online_count` | Generators planned the month before and operating now | count | 18 |
| `online_mw` | MW (the earlier month's) of generators planned the month before and operating now | MW | 18 |
| `planned_count` | The cell's generators | count | 1,671 |
| `planned_mw` | The cell's nameplate capacity as EIA gives it | MW | 1,671 |
| `slipped_count` | Generators planned in both months whose planned year is later now | count | 12 |
| `slipped_mw` | MW of generators planned in both months whose planned year is later now | MW | 12 |
| `status_moved_count` | Generators planned in both months whose EIA status code changed | count | 18 |
| `status_moved_mw` | MW of generators planned in both months whose EIA status code changed | MW | 18 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/generator_pipeline_by_grid.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
