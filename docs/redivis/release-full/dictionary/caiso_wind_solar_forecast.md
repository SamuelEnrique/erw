# `caiso_wind_solar_forecast`

CAISO's wind or solar output at one trading hub for one hour, the day-ahead forecast or the actual.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC. |
| Span | 2023-06-01T07:00:00Z to 2026-12-11T06:00:00Z (PT1H) |
| Rows | 358,717 in the staged file; 356,989 in coverage.csv; 358,717 in the Redivis draft |
| Checked | draft = file; file 358,717 rows against coverage 356,989 (coverage's run 2026-12-05T18:38:09Z, to 2026-12-05T06:00:00Z; the file's run 2026-12-11T18:13:22Z, to 2026-12-11T06:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-06T09:35:39Z to 2026-12-11T18:13:30Z (each row's retrieved_at); header: Retrieved: 20261211T181322Z (UTC) by warehouse/connectors/caiso_wind_solar_forecast.py |
| Revisions | Merged by (entity, variable, ts_utc); every span asked is asked of CAISO again, so a revised hour replaces the one held, and hours no longer asked are kept. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | CAISO |
| Source | California ISO (CAISO), OASIS: Wind and Solar Forecast (SLD_REN_FCST), day-ahead forecast and actual generation, https://oasis.caiso.com/mrioasis/logon.do |
| License | public (CAISO OASIS public data; cite "California ISO, OASIS"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_wind_solar_forecast.md |

## Cite

California ISO (CAISO). OASIS: Wind and Solar Forecast (SLD_REN_FCST), day-ahead forecast and actual generation. Via the Energy Research Warehouse (ERW), table `caiso_wind_solar_forecast`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:<trading hub>: NP15, SP15 or ZP26. Type: text. values: caiso:NP15, caiso:SP15, caiso:ZP26 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-06-01T07:00:00Z, latest 2026-11-19T06:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -307.9097, highest 14948.67; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: CAISO's trading hub: NP15, SP15 or ZP26. Type: text. values: NP15, SP15, ZP26 (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:SLD_REN_FCST (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=SLD_REN_FCST&version=1&market_run_id=ACTUAL&startdatetime=20230531T07:00-0000&enddatetime=20230630T07:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=SLD_REN_FCST&version=1&market_run_id=ACTUAL&startdatetime=20230630T07:00-0000&enddatetime=20230730T07:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=SLD_REN_FCST&version=1&market_run_id=ACTUAL&startdatetime=20230730T07:00-0000&enddatetime=20230829T07:00-0000; 156 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-06T09:35:39Z, latest 2026-11-19T17:40:04Z; 156 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `solar_actual_mw` | Actual solar generation (market run ACTUAL) for the hub and hour, MW | MW | 92,599 |
| `solar_forecast_dam_mw` | CAISO's day-ahead forecast of solar output (market run DAM) for the hub and hour, MW | MW | 92,808 |
| `wind_actual_mw` | Actual wind generation (market run ACTUAL) for the hub and hour, MW | MW | 86,551 |
| `wind_forecast_dam_mw` | CAISO's day-ahead forecast of wind output (market run DAM) for the hub and hour, MW (OASIS SLD_REN_FCST) | MW | 86,759 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_wind_solar_forecast.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
