# `caiso_curtailment_intervals`

CAISO's wind or solar curtailment at the finest interval CAISO publishes (5 minutes to 2025, an hour from 2026), by reason where published, or the day's total.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the interval's start in UTC; a day row's ts_utc is the Pacific day at 00:00:00Z. Only intervals with a curtailment above zero are written; every day covered has a day row, zero included. |
| Span | 2019-01-01T00:00:00Z to 2026-12-04T07:00:00Z (P1D;PT1H;PT5M) |
| Rows | 487,933 in the staged file; 486,469 in coverage.csv; 487,933 in the Redivis draft |
| Checked | draft = file; file 487,933 rows against coverage 486,469 (coverage's run 2026-11-03T17:30:05Z, to 2026-11-02T07:00:00Z; the file's run 2026-12-04T18:28:55Z, to 2026-12-04T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-04T10:35:56Z to 2026-12-04T18:28:55Z (each row's retrieved_at); header: Retrieved: 20261204T182855Z (UTC) by warehouse/connectors/caiso_curtailment_intervals.py |
| Revisions | Merged by (entity, variable, ts_utc); a run that asks no workbook keeps the rows of 2019 to 2025 the table holds. vintage is the yearly workbook's last-modified time; empty on the rows from the daily reports. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | CAISO |
| Source | California ISO (CAISO), Daily Renewable Report (curtailment and output), https://www.caiso.com/library/daily-renewable-reports; California ISO (CAISO), Production and curtailments data (5-minute), https://www.caiso.com/library/production-curtailments-data |
| License | public, with credit to the California ISO. CAISO's Privacy and Terms of Use (https://www.caiso.com/privacy-terms-of-use, read 2026-10-04): the materials and information on its website "may be used by you provided that you keep intact all copyright, trademark and other proprietary notices and that you credit the California ISO when using such materials and/or information." ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_curtailment_intervals.md |

## Cite

California ISO (CAISO). Daily Renewable Report (curtailment and output); Production and curtailments data (5-minute). Via the Energy Research Warehouse (ERW), table `caiso_curtailment_intervals`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:ISO in every row: CAISO's whole system; the data does not locate a curtailment. Type: text. values: caiso:ISO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-11-02T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 98685.462; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: PT5M for the 5-minute rows (MW, to 2025-12-31), PT1H for the hourly rows (MWh, from 2026-01-01), P1D for the day totals. Type: text. values: P1D, PT1H, PT5M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Here: caiso:production_curtailments (yearly workbooks, to 2025) or caiso:daily_renewable_report (from 2026). Type: text. values: caiso:daily_renewable_report, caiso:production_curtailments (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.caiso.com/documents/daily-renewable-report-apr-01-2026.html, https://www.caiso.com/documents/daily-renewable-report-apr-02-2026.html, https://www.caiso.com/documents/daily-renewable-report-apr-03-2026.html; 313 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-04T10:35:56Z, latest 2026-11-03T17:30:05Z; 164 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time (UTC); empty on the rows from the Daily Renewable Report. Type: utc time. values: 2024-05-16T08:33:39Z, 2024-05-28T05:43:35Z, 2024-05-28T05:43:36Z, 2024-05-28T05:43:40Z, 2024-05-28T05:43:41Z, 2025-01-22T19:26:14Z, 2026-01-07T18:50:30Z, 2026-02-13T23:52:51Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `curtailed_solar_day_mwh` | Solar curtailed in the Pacific day, MWh; one row for every day covered, zero included | MWh | 2,894 |
| `curtailed_solar_econ_local_mwh` | Solar curtailed in the hour by market dispatch of economic bids to relieve local congestion (CAISO's Economic - Local), MWh | MWh | 4,286 |
| `curtailed_solar_econ_system_mwh` | Solar curtailed in the hour by market dispatch of economic bids for system-wide oversupply (CAISO's Economic - System), MWh | MWh | 4,455 |
| `curtailed_solar_local_mw` | Solar curtailed in the 5-minute interval for local congestion (CAISO's reason Local), MW | MW | 145,884 |
| `curtailed_solar_mw` | Solar curtailed in the 5-minute interval, no reason published, MW (the interval's average) | MW | 132,082 |
| `curtailed_solar_oi_local_mwh` | Solar curtailed in the hour by operator instruction to relieve local congestion (CAISO's Operator Instruction - Local), MWh | MWh | 418 |
| `curtailed_solar_oi_system_mwh` | Solar curtailed in the hour by operator instruction for system-wide oversupply (CAISO's Operator Instruction - System), MWh | MWh | 71 |
| `curtailed_solar_ss_local_mwh` | Solar curtailed in the hour by market dispatch of self-schedules to relieve local congestion (CAISO's SelfSchCut - Local), MWh | MWh | 1,623 |
| `curtailed_solar_ss_system_mwh` | Solar curtailed in the hour by market dispatch of self-schedules for system-wide oversupply (CAISO's SelfSchCut - System), MWh | MWh | 226 |
| `curtailed_solar_system_mw` | Solar curtailed in the 5-minute interval for system-wide oversupply (CAISO's reason System), MW | MW | 38,753 |
| `curtailed_wind_day_mwh` | Wind curtailed in the Pacific day, MWh; one row for every day covered, zero included | MWh | 2,894 |
| `curtailed_wind_econ_local_mwh` | Wind curtailed in the hour by market dispatch of economic bids to relieve local congestion (CAISO's Economic - Local), MWh | MWh | 4,340 |
| `curtailed_wind_econ_system_mwh` | Wind curtailed in the hour by market dispatch of economic bids for system-wide oversupply (CAISO's Economic - System), MWh | MWh | 3,359 |
| `curtailed_wind_local_mw` | Wind curtailed in the 5-minute interval for local congestion (CAISO's reason Local), MW | MW | 79,412 |
| `curtailed_wind_mw` | Wind curtailed in the 5-minute interval, no reason published, MW (the interval's average) | MW | 46,655 |
| `curtailed_wind_oi_local_mwh` | Wind curtailed in the hour by operator instruction to relieve local congestion (CAISO's Operator Instruction - Local), MWh | MWh | 97 |
| `curtailed_wind_oi_system_mwh` | Wind curtailed in the hour by operator instruction for system-wide oversupply (CAISO's Operator Instruction - System), MWh | MWh | 14 |
| `curtailed_wind_ss_local_mwh` | Wind curtailed in the hour by market dispatch of self-schedules to relieve local congestion (CAISO's SelfSchCut - Local), MWh | MWh | 71 |
| `curtailed_wind_ss_system_mwh` | Wind curtailed in the hour by market dispatch of self-schedules for system-wide oversupply (CAISO's SelfSchCut - System), MWh | MWh | 19 |
| `curtailed_wind_system_mw` | Wind curtailed in the 5-minute interval for system-wide oversupply (CAISO's reason System), MW | MW | 20,380 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_curtailment_intervals.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
