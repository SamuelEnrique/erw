# `caiso_dam_cleared_energy`

The ISO's total demand cleared in CAISO's day-ahead market for one hour.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC. |
| Span | 2025-09-01T00:00:00Z to 2026-12-06T07:00:00Z (PT1H) |
| Rows | 11,072 in the staged file; 11,072 in coverage.csv; 11,072 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T20:24:14Z to 2026-12-05T15:29:30Z (each row's retrieved_at); header: Retrieved: 20261205T152922Z (UTC) by warehouse/connectors/caiso_dam_cleared.py |
| Revisions | Merged by (entity, variable, ts_utc); a half month of this month or the last is asked of CAISO again and replaces the hours held, an earlier half is read from the raw file kept, and the table grows past the window CAISO keeps. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | MW |
| Publishers | CAISO |
| Source | California ISO (CAISO), OASIS ENE_SLRS, Market Schedules, day-ahead market, ISO totals, https://oasis.caiso.com/mrioasis/logon.do |
| License | public, with credit to the California ISO. Its terms: materials "may be used by you provided that you keep intact all copyright, trademark and other proprietary notices and that you credit the California ISO" (https://www.caiso.com/privacy-terms-of-use, read 6 October 2026). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_dam_cleared_energy.md |

## Cite

California ISO (CAISO). OASIS ENE_SLRS, Market Schedules, day-ahead market, ISO totals. Via the Energy Research Warehouse (ERW), table `caiso_dam_cleared_energy`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:system in every row: the ISO's total. Type: text. values: caiso:system (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-09-01T00:00:00Z, latest 2026-11-18T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 13048.03, highest 44253.94; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: caiso_dam in every row: CAISO's day-ahead market. Type: text. values: caiso_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ISO_TOT_LOAD_MW in every row: the data item read, not a place. Type: text. values: ISO_TOT_LOAD_MW (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:ENE_SLRS (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oasis.caiso.com/oasisapi/SingleZip?queryname=ENE_SLRS&market_run_id=DAM&tac_zone_name=Caiso_Totals&schedule=ALL&startdatetime=20250901T00:00-0000&enddatetime=20250916T00:00-0000&version=1&resultformat=6, https://oasis.caiso.com/oasisapi/SingleZip?queryname=ENE_SLRS&market_run_id=DAM&tac_zone_name=Caiso_Totals&schedule=ALL&startdatetime=20250916T00:00-0000&enddatetime=20251001T00:00-0000&version=1&resultformat=6, https://oasis.caiso.com/oasisapi/SingleZip?queryname=ENE_SLRS&market_run_id=DAM&tac_zone_name=Caiso_Totals&schedule=ALL&startdatetime=20251001T00:00-0000&enddatetime=20251016T00:00-0000&version=1&resultformat=6; 30 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-06T20:24:14Z, latest 2026-11-17T08:39:40Z; 30 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dam_cleared_energy` | CAISO's ISO_TOT_LOAD_MW, the ISO's total MW cleared as demand in the day-ahead market for the hour, MW over the hour (OASIS ENE_SLRS, Market Schedules) | MW | 11,072 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_dam_cleared_energy.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
