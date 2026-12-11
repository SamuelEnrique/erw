# `ercot_wind_solar_forecast`

ERCOT's system-wide wind or solar output for one hour, actual or as forecast a day ahead.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC. |
| Span | 2026-09-27T05:00:00Z to 2026-12-18T16:00:00Z (PT1H) |
| Rows | 7,438 in the staged file; 6,862 in coverage.csv; 7,438 in the Redivis draft |
| Checked | draft = file; file 7,438 rows against coverage 6,862 (coverage's run 2026-12-05T18:39:45Z, to 2026-12-12T16:00:00Z; the file's run 2026-12-11T18:15:05Z, to 2026-12-18T16:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-06T09:30:26Z to 2026-12-11T18:15:57Z (each row's retrieved_at); header: Retrieved: 20261211T181505Z (UTC) by warehouse/connectors/ercot_wind_solar_forecast.py |
| Revisions | Merged by (entity, variable, ts_utc); a run replaces an hour's actual with a newer posting's and its forecast with one from a newer posting still at least 24 hours ahead, and the table keeps hours ERCOT's list has dropped. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), NP4-732-CD: hourly averaged actual and forecasted values, https://www.ercot.com/mp/data-products/data-product-details?id=NP4-732-CD; Electric Reliability Council of Texas (ERCOT), NP4-745-CD: hourly averaged actual and forecasted values, https://www.ercot.com/mp/data-products/data-product-details?id=NP4-745-CD |
| License | public (ERCOT public market information; cite "ERCOT"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_wind_solar_forecast.md |

## Cite

Electric Reliability Council of Texas (ERCOT). NP4-732-CD: hourly averaged actual and forecasted values; NP4-745-CD: hourly averaged actual and forecasted values. Via the Energy Research Warehouse (ERW), table `ercot_wind_solar_forecast`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:SYSTEM in every row: ERCOT's whole system. Type: text. values: ercot:SYSTEM (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-27T05:00:00Z, latest 2026-11-26T15:00:00Z; 1451 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 47852.8; 4175 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: SYSTEM in every row, not a price node. Type: text. values: SYSTEM (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:NP4-732-CD, ercot:NP4-745-CD (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=13028, https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=13483 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-06T09:30:26Z, latest 2026-11-19T17:41:55Z; 76 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `solar_actual_mw` | Actual solar output, ERCOT's SYSTEM_WIDE_GEN from the newest posting that holds the hour (NP4-745-CD), MW | MW | 1,812 |
| `solar_forecast_24h_mw` | ERCOT's short-term solar power forecast (STPPF) for the hour, from the newest posting published at least 24 hours before the hour began, MW | MW | 1,907 |
| `wind_actual_mw` | Actual wind output, ERCOT's SYSTEM_WIDE_GEN from the newest posting that holds the hour (NP4-732-CD), MW | MW | 1,812 |
| `wind_forecast_24h_mw` | ERCOT's short-term wind power forecast (STWPF) for the hour, from the newest posting published at least 24 hours before the hour began, MW | MW | 1,907 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_wind_solar_forecast.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
