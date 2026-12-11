# `caiso_curtailment_daily`

CAISO's wind or solar curtailment (all, or by reason) or wind or solar output for one Pacific day.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the local (Pacific) operating day at 00:00:00Z. |
| Span | 2014-05-01T00:00:00Z to 2026-12-09T00:00:00Z (P1D) |
| Rows | 25,502 in the staged file; 25,502 in coverage.csv; 25,502 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-27T09:23:46Z to 2026-12-11T15:00:35Z (each row's retrieved_at); header: Retrieved: 20261211T150035Z (UTC) by warehouse/connectors/curtailment.py |
| Revisions | Merged by (entity, variable, ts_utc); a daily run re-reads the reports of the last 14 days, so a day read again replaces its rows and the rest is kept. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MWh |
| Publishers | CAISO |
| Source | California ISO (CAISO), Daily Renewable Report (curtailment and output), https://www.caiso.com/library/daily-renewable-reports; California ISO (CAISO), Production and curtailments data (5-minute), https://www.caiso.com/library/production-curtailments-data |
| License | public (CAISO: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_curtailment_daily.md |

## Cite

California ISO (CAISO). Daily Renewable Report (curtailment and output); Production and curtailments data (5-minute). Via the Energy Research Warehouse (ERW), table `caiso_curtailment_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:ISO in every row: CAISO's whole system. Type: text. values: caiso:ISO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2014-05-01T00:00:00Z, latest 2026-11-14T00:00:00Z; 4581 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 234439.18; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Here: caiso:production_curtailments for days before 2026-01-01, caiso:daily_renewable_report from 2026-01-01. Type: text. values: caiso:daily_renewable_report, caiso:production_curtailments (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.caiso.com/documents/daily-renewable-report-apr-01-2026.html, https://www.caiso.com/documents/daily-renewable-report-apr-02-2026.html, https://www.caiso.com/documents/daily-renewable-report-apr-03-2026.html; 329 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-09-27T09:23:46Z, latest 2026-11-16T14:49:48Z; 33 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `curtailed_solar_local_mwh` | Solar energy curtailed to relieve local congestion (CAISO's reason Local, published from 2022), MWh | MWh | 1,804 |
| `curtailed_solar_mwh` | Solar energy CAISO curtailed in the day, all reasons, MWh | MWh | 4,605 |
| `curtailed_solar_system_mwh` | Solar energy curtailed for system-wide oversupply (CAISO's reason System, published from 2022), MWh | MWh | 1,804 |
| `curtailed_wind_local_mwh` | Wind energy curtailed to relieve local congestion (CAISO's reason Local, published from 2022), MWh | MWh | 1,804 |
| `curtailed_wind_mwh` | Wind energy CAISO curtailed in the day, all reasons, MWh | MWh | 4,605 |
| `curtailed_wind_system_mwh` | Wind energy curtailed for system-wide oversupply (CAISO's reason System, published from 2022), MWh | MWh | 1,804 |
| `solar_generation_mwh` | CAISO's solar output in the day, MWh; curtailed energy is not in it | MWh | 4,538 |
| `wind_generation_mwh` | CAISO's wind output in the day, MWh; curtailed energy is not in it | MWh | 4,538 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_curtailment_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
