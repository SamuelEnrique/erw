# `caiso_battery_storage`

The output of the batteries on CAISO's grid (all, standalone or hybrid) over one 5-minute interval, from CAISO's Today's Outlook.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the 5-minute interval in UTC; days are Pacific days. |
| Span | 2025-08-24T07:00:00Z to 2026-12-11T07:55:00Z (PT5M) |
| Rows | 407,772 in the staged file; 407,772 in coverage.csv; 407,772 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-28T08:35:35Z to 2026-12-11T15:03:06Z (each row's retrieved_at); header: Retrieved: 20261211T150258Z (UTC) by warehouse/connectors/caiso_outlook.py |
| Revisions | Merged by (entity, variable, ts_utc); each run asks again for the last 30 complete Pacific days, so an interval read again replaces the held one and older intervals are kept. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW |
| Publishers | CAISO |
| Source | California ISO (CAISO), Today's Outlook: batteries trend (storage.csv history), https://www.caiso.com/todays-outlook/supply |
| License | public (CAISO public system data; cite "California ISO, Today's Outlook"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_battery_storage.md |

## Cite

California ISO (CAISO). Today's Outlook: batteries trend (storage.csv history). Via the Energy Research Warehouse (ERW), table `caiso_battery_storage`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:ISO in every row: CAISO's whole system. Type: text. values: caiso:ISO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-08-24T07:00:00Z, latest 2026-11-16T07:55:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -11838.0, highest 13441.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT5M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:todays_outlook_storage (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.caiso.com/outlook/history/20250824/storage.csv, https://www.caiso.com/outlook/history/20250825/storage.csv, https://www.caiso.com/outlook/history/20250826/storage.csv; 447 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-28T08:35:35Z, latest 2026-11-16T13:55:46Z; 120 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `batteries_mw` | Output of all batteries (CAISO's Total batteries), MW: positive is discharge to the grid, negative is charging | MW | 135,924 |
| `hybrid_batteries_mw` | Output of hybrid batteries, the other part of the total as CAISO publishes them, MW (positive discharge) | MW | 135,924 |
| `standalone_batteries_mw` | Output of standalone batteries, one of the two parts of the total as CAISO publishes them, MW (positive discharge) | MW | 135,924 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_battery_storage.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
