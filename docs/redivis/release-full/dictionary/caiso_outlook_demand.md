# `caiso_outlook_demand`

CAISO's demand, or one of its two demand forecasts, for one 5-minute interval of a Pacific day asked (the Flex Alert days of 2018 to 2024), from Today's Outlook.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the 5-minute interval in UTC; days are Pacific days. |
| Span | 2018-07-24T07:00:00Z to 2024-07-25T06:55:00Z (PT5M) |
| Rows | 33,927 in the staged file; 33,927 in coverage.csv; 33,927 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-17T09:23:17Z to 2026-11-17T09:24:39Z (each row's retrieved_at); header: Retrieved: 20261117T092317Z (UTC) by warehouse/connectors/caiso_outlook_demand.py |
| Revisions | Merged by (entity, variable, ts_utc) into earlier runs; a day is written only when the three MW columns hold every 5-minute interval of it. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count |
| Publishers | CAISO |
| Source | California ISO (CAISO), Today's Outlook: demand trend (demand.csv history), https://www.caiso.com/todays-outlook |
| License | public, with credit to the California ISO (CAISO's terms of use, https://www.caiso.com/privacy-terms-of-use; cite "California ISO, Today's Outlook"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_outlook_demand.md |

## Cite

California ISO (CAISO). Today's Outlook: demand trend (demand.csv history). Via the Energy Research Warehouse (ERW), table `caiso_outlook_demand`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:ISO in every row: CAISO's whole system. Type: text. values: caiso:ISO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-24T07:00:00Z, latest 2024-07-25T06:55:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0, highest 51929.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT5M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:todays_outlook_demand (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.caiso.com/outlook/history/20180724/demand.csv, https://www.caiso.com/outlook/history/20180725/demand.csv, https://www.caiso.com/outlook/history/20190611/demand.csv; 39 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-11-17T09:23:17Z, latest 2026-11-17T09:24:39Z; 39 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_forecast_day_ahead_mw` | CAISO's day-ahead forecast of demand for the interval, MW | MW | 11,232 |
| `demand_forecast_hour_ahead_mw` | CAISO's hour-ahead forecast of demand for the interval, MW | MW | 11,232 |
| `demand_mw` | CAISO's Current demand for the interval, MW | MW | 11,232 |
| `demand_response_marked` | 1 in an interval CAISO's Demand response column marks; no row where it is blank (count) | count | 231 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_outlook_demand.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
