# `spp_mtlf_hourly`

One hour of one SPP area (the footprint, or its western area) as one daily publication of SPP's mid-term load forecast file printed it: the forecast for the hour, or the averaged actual load beside it.

| | |
|---|---|
| Shape | series (spp family; tier source) |
| Keys | entity, variable, ts_utc, vintage |
| Time | ts_utc is the hour's start, UTC (SPP's GMT hour ending less one hour; in the early files, which give only central time, placed by row order). vintage is the hour the file was published (09:00 central time), UTC. |
| Span | 2013-06-28T14:00:00Z to 2026-12-17T14:00:00Z (PT1H) |
| Rows | 1,079,294 in the staged file; 1,074,498 in coverage.csv; 1,079,294 in the Redivis draft |
| Checked | draft = file; file 1,079,294 rows against coverage 1,074,498 (coverage's run 2026-11-30T01:41:27Z, to 2026-12-06T14:00:00Z; the file's run 2026-12-11T04:29:50Z, to 2026-12-17T14:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-28T09:10:37Z to 2026-12-11T04:29:50Z (each row's retrieved_at); header: Retrieved: 20261211T042950Z (UTC) by warehouse/connectors/spp_mtlf.py; 2 requests of 120 |
| Revisions | Revisions kept: one row per publication (vintage), so a forecast once made is never replaced and each publication's actuals stand as printed. The key is entity, variable, ts_utc and vintage. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | SPP |
| Source | Southwest Power Pool (SPP), Mid-Term Load Forecast vs Actual (MTLF), https://portal.spp.org/pages/mtlf-vs-actual |
| License | public, with citation, not within a commercial publication (SPP's terms, https://www.spp.org/terms-conditions/). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/spp_mtlf.md |

## Cite

Southwest Power Pool (SPP). Mid-Term Load Forecast vs Actual (MTLF). Via the Energy Research Warehouse (ERW), table `spp_mtlf_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. values: spp:SPP, spp:SWPW (read 2026-11-28). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-28). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2013-06-28T14:00:00Z, latest 2026-12-04T14:00:00Z; more than 5000 distinct values (read 2026-11-28). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 113.0, highest 59416.0; more than 5000 distinct values (read 2026-11-28). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-28). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-28). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US (read 2026-11-28). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-28). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-28). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: spp:MTLF-VS-ACTUAL (read 2026-11-28). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://portal.spp.org/file-browser-api/download/mtlf-vs-actual?path=/2013/2013.zip, https://portal.spp.org/file-browser-api/download/mtlf-vs-actual?path=/2014/2014.zip, https://portal.spp.org/file-browser-api/download/mtlf-vs-actual?path=/2015/2015.zip; 707 distinct values (read 2026-11-28). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-28T09:10:37Z, 2026-11-28T10:09:44Z (read 2026-11-28). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. earliest 2013-06-29T14:00:00Z, latest 2026-11-27T15:00:00Z; 4887 distinct values (read 2026-11-28). |
| `x_horizon_hours` | Hours from the file's publication to the hour's start; negative for an hour already past (an actual) | h | Unit: h. Type: integer. lowest -25, highest 167; 193 distinct values (read 2026-11-28). |
| `x_interval_end_cpt` | SPP's own label of the hour: its hour ending in central prevailing time, as printed | none | Type: text. for example 01/01/2014 00:00:00, 01/01/2014 01:00:00, 01/01/2014 02:00:00; more than 5000 distinct values (read 2026-11-28). |
| `x_file` | The file read, OP-MTLF-<YYYYMMDDHH00>.csv (the publication's hour in central prevailing time) | none | Type: text. for example OP-MTLF-201306290900.csv, OP-MTLF-201306300900.csv, OP-MTLF-201307010900.csv; 4887 distinct values (read 2026-11-28). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `load_actual_mw` | SPP's averaged actual load for the hour, MW, as printed beside the forecast | MW | 133,544 |
| `load_forecast_mtlf_mw` | SPP's mid-term load forecast (MTLF) for the hour, MW, as published | MW | 945,750 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/spp_mtlf_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
