# `grid_network_links`

One pair of balancing authorities in one hour of the last week held, the flow between them.

| | |
|---|---|
| Shape | series (grid family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start, UTC, from eia930_all_interchange; the window is the 168 hours ending one hour after the newest hour that table holds. |
| Span | 2026-12-03T00:00:00Z to 2026-12-09T23:00:00Z (PT1H) |
| Rows | 26,568 in the staged file; 26,568 in coverage.csv; 26,568 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-05T15:06:01Z to 2026-12-11T14:51:25Z (each row's retrieved_at); header: Retrieved: 20261211T145125Z (UTC) by warehouse/derived/grid_network.py |
| Revisions | A rolling snapshot, deleted and written whole by each daily run of the builder; vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, The grid network (warehouse/derived/grid_network.py), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_network.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_network_links.md |

## Cite

Energy Research Warehouse (ERW), derived. The grid network (warehouse/derived/grid_network.py). Via the Energy Research Warehouse (ERW), table `grid_network_links`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<A>-<B>, A the code that sorts first. Type: text. for example eia930:AECI-MISO, eia930:AECI-SIKE, eia930:AECI-SPA; 158 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-10-22T00:00:00Z, latest 2026-10-28T23:00:00Z; 168 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -4133.0, highest 3134.0; 3598 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:grid_network (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_network.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T14:39:23Z, 2026-10-25T14:35:56Z, 2026-10-26T14:39:51Z, 2026-10-27T14:39:25Z, 2026-10-28T14:46:27Z, 2026-10-29T14:36:28Z, 2026-10-30T14:43:28Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: A, the authority of the pair whose code sorts first. Type: text. for example aeci, aeso, ava; 55 distinct values (read 2026-11-20). |
| `x_to_ba` | B, the other authority of the pair (the code that sorts second), EIA-930 code in lowercase | none | Type: text. for example bpat, chpd, ciso; 50 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `flow_mw` | Flow between the two authorities in the hour, MW: positive when A exported to B; read from A's report, or from B's with the sign flipped in an hour A did not report | MW | 26,568 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/grid_network_links.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
