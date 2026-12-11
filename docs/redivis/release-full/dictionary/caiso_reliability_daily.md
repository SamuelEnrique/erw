# `caiso_reliability_daily`

One measure of how tight CAISO's grid was on one Pacific day (demand peak and evening ramp, battery output at the evening peak, notices issued).

| | |
|---|---|
| Shape | series (caiso family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the local (Pacific) day at 00:00:00Z; a day is written only when every hour of it is held. |
| Span | 1998-05-30T00:00:00Z to 2026-12-05T00:00:00Z (P1D) |
| Rows | 20,922 in the staged file; 20,866 in coverage.csv; 20,922 in the Redivis draft |
| Checked | draft = file; file 20,922 rows against coverage 20,866 (coverage's run 2026-12-05T18:43:35Z, to 2026-11-28T00:00:00Z; the file's run 2026-12-11T18:19:08Z, to 2026-12-05T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-11T18:19:08Z to 2026-12-11T18:19:08Z (each row's retrieved_at); header: Retrieved: 20261211T181908Z (UTC) by warehouse/derived/caiso_reliability.py |
| Revisions | Rebuilt whole from caiso_battery_storage, caiso_grid_emergencies and eia930_all_demand by each run of the builder; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; hour; pct |
| Publishers | CAISO; EIA |
| Source | Energy Research Warehouse (ERW), derived, California reliability, how tight was it (warehouse/derived/caiso_reliability.py), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/california_reliability.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23): EIA, CAISO (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/california_reliability.md |

## Cite

Energy Research Warehouse (ERW), derived. California reliability, how tight was it (warehouse/derived/caiso_reliability.py). Via the Energy Research Warehouse (ERW), table `caiso_reliability_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:CISO for the demand measures (EIA-930 demand of CAISO's balancing authority), caiso:ISO for the battery and notice measures. Type: text. values: caiso:ISO, eia930:CISO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1998-05-30T00:00:00Z, latest 2026-11-13T00:00:00Z; 3704 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -3416.0, highest 51104.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count, hour, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:caiso_reliability (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/california_reliability.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T17:44:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `afternoon_mean_mw` | The mean demand of the hours starting 12:00, 13:00 and 14:00, MW | MW | 3,033 |
| `battery_mw_evening_peak` | The batteries' mean output over the evening peak hour (its twelve 5-minute intervals), MW, positive discharge; from 2025-08-24 | MW | 459 |
| `battery_share_pct` | The batteries' output at the evening peak as a percent of the evening peak's demand | pct | 459 |
| `evening_peak_hour` | The local start of the evening peak hour, the earliest on a tie | hour | 3,033 |
| `evening_peak_mw` | The highest demand of the hours starting 17:00 to 20:00, MW | MW | 3,033 |
| `evening_ramp_mw` | The evening peak less the afternoon mean: the rise into the evening, MW | MW | 3,033 |
| `notices_alert` | The day's CAISO notices of type alert | count | 245 |
| `notices_eea1` | The day's Energy Emergency Alert 1 notices | count | 7 |
| `notices_eea2` | The day's Energy Emergency Alert 2 notices | count | 4 |
| `notices_eea3` | The day's Energy Emergency Alert 3 notices | count | 1 |
| `notices_eea_watch` | The day's Energy Emergency Alert watch notices | count | 12 |
| `notices_flex_alert` | The day's Flex Alert notices (Power Watch included) | count | 137 |
| `notices_load_interruption` | The day's 1-Hour Probable Load Interruption notices | count | 1 |
| `notices_rmo` | The day's Restricted Maintenance Operations notices (No Touch included) | count | 689 |
| `notices_stage1` | The day's stage 1 emergency notices | count | 146 |
| `notices_stage2` | The day's stage 2 emergency notices | count | 118 |
| `notices_stage3` | The day's stage 3 emergency notices | count | 41 |
| `notices_transmission_emergency` | The day's transmission emergency notices | count | 77 |
| `notices_vlrp` | The day's Voluntary Load Reduction Program notices | count | 8 |
| `notices_warning` | The day's CAISO notices of type warning | count | 320 |
| `peak_demand_mw` | The day's highest hour of demand, MW (each hour's mean) | MW | 3,033 |
| `peak_hour` | The local start (0 to 23) of the day's highest hour of demand, the earliest on a tie | hour | 3,033 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_reliability_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
