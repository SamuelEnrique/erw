# `caiso_area_load_hourly`

CAISO's actual load in one of its TAC areas (transmission access charge areas), or the ISO's own total, for one hour.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC; the interval's start and end are CAISO's, in GMT. |
| Span | 2021-09-17T00:00:00Z to 2026-12-05T14:00:00Z (PT1H) |
| Rows | 274,404 in the staged file; 274,404 in coverage.csv; 274,404 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-07T01:43:01Z to 2026-12-05T15:31:35Z (each row's retrieved_at); header: Retrieved: 20261205T153134Z (UTC) by warehouse/connectors/caiso_area_load.py |
| Revisions | Merged by (entity, variable, ts_utc); a 30-day window ending in the last 35 days is asked of CAISO again each run and replaces the hours held, an earlier window is read from the raw file kept, and hours no longer asked are kept. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | MW |
| Publishers | CAISO |
| Source | California ISO (CAISO), OASIS SLD_FCST, CAISO Demand Forecast, the actual run (Total Actual Hourly Integrated Load), by TAC area [terms: materials "may be used by you provided that you keep intact all copyright, trademark and other proprietary notices and that you credit the California ISO when using such materials and/or information." (https://www.caiso.com/privacy-terms-of-use, read 6 October 2026)], https://oasis.caiso.com/mrioasis/logon.do |
| License | public, with credit to the California ISO. Its terms: materials "may be used by you provided that you keep intact all copyright, trademark and other proprietary notices and that you credit the California ISO" (https://www.caiso.com/privacy-terms-of-use, read 6 October 2026). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_area_load_hourly.md |

## Cite

California ISO (CAISO). OASIS SLD_FCST, CAISO Demand Forecast, the actual run (Total Actual Hourly Integrated Load), by TAC area [terms: materials "may be used by you provided that you keep intact all copyright, trademark and other proprietary notices and that you credit the California ISO when using such materials and/or information." (https://www.caiso.com/privacy-terms-of-use, read 6 October 2026)]. Via the Energy Research Warehouse (ERW), table `caiso_area_load_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:<TAC area> under CAISO's own names (PGE-TAC, SCE-TAC, SDGE-TAC, VEA-TAC, MWD-TAC), or caiso:system for the area CAISO names CA ISO-TAC, its own total. Type: text. values: caiso:MWD-TAC, caiso:PGE-TAC, caiso:SCE-TAC, caiso:SDGE-TAC, caiso:VEA-TAC, caiso:system (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2021-09-17T00:00:00Z, latest 2026-11-16T10:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -80.0, highest 51292.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: caiso_load in every row. Type: text. values: caiso_load (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The TAC area as CAISO names it (CA ISO-TAC for the total); a TAC area is not a trading hub (NP15, SP15, ZP26). Type: text. values: CA ISO-TAC, MWD-TAC, PGE-TAC, SCE-TAC, SDGE-TAC, VEA-TAC (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:SLD_FCST (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oasis.caiso.com/oasisapi/SingleZip?queryname=SLD_FCST&market_run_id=ACTUAL&tac_area_name=CA%20ISO-TAC,PGE-TAC,SCE-TAC,SDGE-TAC,VEA-TAC,MWD-TAC&startdatetime=20210917T00:00-0000&enddatetime=20211017T00:00-0000&version=1&resultformat=6, https://oasis.caiso.com/oasisapi/SingleZip?queryname=SLD_FCST&market_run_id=ACTUAL&tac_area_name=CA%20ISO-TAC,PGE-TAC,SCE-TAC,SDGE-TAC,VEA-TAC,MWD-TAC&startdatetime=20211017T00:00-0000&enddatetime=20211116T00:00-0000&version=1&resultformat=6, https://oasis.caiso.com/oasisapi/SingleZip?queryname=SLD_FCST&market_run_id=ACTUAL&tac_area_name=CA%20ISO-TAC,PGE-TAC,SCE-TAC,SDGE-TAC,VEA-TAC,MWD-TAC&startdatetime=20211116T00:00-0000&enddatetime=20211216T00:00-0000&version=1&resultformat=6; 63 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-07T01:43:01Z, latest 2026-11-16T11:51:28Z; 63 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `load` | CAISO's SYS_FCST_ACT_MW, Total Actual Hourly Integrated Load, for the area and hour, MW over the hour (OASIS SLD_FCST, the actual run) | MW | 274,404 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_area_load_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
