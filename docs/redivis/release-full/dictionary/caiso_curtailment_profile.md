# `caiso_curtailment_profile`

One figure of CAISO's wind and solar curtailment for one Pacific month (in all, by reason, by category, by local hour) or, where battery output is held, of curtailment against battery charging.

| | |
|---|---|
| Shape | series (caiso family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the Pacific month at 00:00:00Z; a month is written when at least 90 percent of its days are held, its figures summed over the days held, never scaled up. |
| Span | 2019-01-01T00:00:00Z to 2026-11-01T00:00:00Z (P1M) |
| Rows | 6,356 in the staged file; 6,240 in coverage.csv; 6,356 in the Redivis draft |
| Checked | draft = file; file 6,356 rows against coverage 6,240 (coverage's run 2026-11-16T18:25:58Z, to 2026-10-01T00:00:00Z; the file's run 2026-12-07T18:49:22Z, to 2026-11-01T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-07T18:49:22Z to 2026-12-07T18:49:22Z (each row's retrieved_at); header: Retrieved: 20261207T184922Z (UTC) by warehouse/derived/curtailment_profile.py |
| Revisions | Rebuilt whole from caiso_curtailment_intervals and caiso_battery_storage by each run of the builder; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count; pct |
| Publishers | CAISO |
| Source | Energy Research Warehouse (ERW), derived, CAISO curtailment by hour, month and reason, against battery charging (docs/methods/caiso_curtailment_intervals.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_curtailment_intervals.md |
| License | public, with credit to the California ISO (its terms: materials "may be used by you provided that you keep intact all copyright, trademark and other proprietary notices and that you credit the California ISO") ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_curtailment_intervals.md |

## Cite

Energy Research Warehouse (ERW), derived. CAISO curtailment by hour, month and reason, against battery charging (docs/methods/caiso_curtailment_intervals.md). Via the Energy Research Warehouse (ERW), table `caiso_curtailment_profile`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:ISO in every row: one figure for CAISO's whole system. Type: text. values: caiso:ISO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-10-01T00:00:00Z; 94 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1729843.0; 3528 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:caiso_curtailment_profile (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_curtailment_intervals.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T18:25:58Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `avg_battery_charging_mw_h00` | Battery charging (as a positive number) on the average battery day, local hour 00, MW | MW | 15 |
| `avg_battery_charging_mw_h01` | Battery charging (as a positive number) on the average battery day, local hour 01, MW | MW | 15 |
| `avg_battery_charging_mw_h02` | Battery charging (as a positive number) on the average battery day, local hour 02, MW | MW | 15 |
| `avg_battery_charging_mw_h03` | Battery charging (as a positive number) on the average battery day, local hour 03, MW | MW | 15 |
| `avg_battery_charging_mw_h04` | Battery charging (as a positive number) on the average battery day, local hour 04, MW | MW | 15 |
| `avg_battery_charging_mw_h05` | Battery charging (as a positive number) on the average battery day, local hour 05, MW | MW | 15 |
| `avg_battery_charging_mw_h06` | Battery charging (as a positive number) on the average battery day, local hour 06, MW | MW | 15 |
| `avg_battery_charging_mw_h07` | Battery charging (as a positive number) on the average battery day, local hour 07, MW | MW | 15 |
| `avg_battery_charging_mw_h08` | Battery charging (as a positive number) on the average battery day, local hour 08, MW | MW | 15 |
| `avg_battery_charging_mw_h09` | Battery charging (as a positive number) on the average battery day, local hour 09, MW | MW | 15 |
| `avg_battery_charging_mw_h10` | Battery charging (as a positive number) on the average battery day, local hour 10, MW | MW | 15 |
| `avg_battery_charging_mw_h11` | Battery charging (as a positive number) on the average battery day, local hour 11, MW | MW | 15 |
| `avg_battery_charging_mw_h12` | Battery charging (as a positive number) on the average battery day, local hour 12, MW | MW | 15 |
| `avg_battery_charging_mw_h13` | Battery charging (as a positive number) on the average battery day, local hour 13, MW | MW | 15 |
| `avg_battery_charging_mw_h14` | Battery charging (as a positive number) on the average battery day, local hour 14, MW | MW | 15 |
| `avg_battery_charging_mw_h15` | Battery charging (as a positive number) on the average battery day, local hour 15, MW | MW | 15 |
| `avg_battery_charging_mw_h16` | Battery charging (as a positive number) on the average battery day, local hour 16, MW | MW | 15 |
| `avg_battery_charging_mw_h17` | Battery charging (as a positive number) on the average battery day, local hour 17, MW | MW | 15 |
| `avg_battery_charging_mw_h18` | Battery charging (as a positive number) on the average battery day, local hour 18, MW | MW | 15 |
| `avg_battery_charging_mw_h19` | Battery charging (as a positive number) on the average battery day, local hour 19, MW | MW | 15 |
| `avg_battery_charging_mw_h20` | Battery charging (as a positive number) on the average battery day, local hour 20, MW | MW | 15 |
| `avg_battery_charging_mw_h21` | Battery charging (as a positive number) on the average battery day, local hour 21, MW | MW | 15 |
| `avg_battery_charging_mw_h22` | Battery charging (as a positive number) on the average battery day, local hour 22, MW | MW | 15 |
| `avg_battery_charging_mw_h23` | Battery charging (as a positive number) on the average battery day, local hour 23, MW | MW | 15 |
| `avg_curtailed_mw_h00` | Wind and solar curtailed on the average battery day, local hour 00, MW | MW | 15 |
| `avg_curtailed_mw_h01` | Wind and solar curtailed on the average battery day, local hour 01, MW | MW | 15 |
| `avg_curtailed_mw_h02` | Wind and solar curtailed on the average battery day, local hour 02, MW | MW | 15 |
| `avg_curtailed_mw_h03` | Wind and solar curtailed on the average battery day, local hour 03, MW | MW | 15 |
| `avg_curtailed_mw_h04` | Wind and solar curtailed on the average battery day, local hour 04, MW | MW | 15 |
| `avg_curtailed_mw_h05` | Wind and solar curtailed on the average battery day, local hour 05, MW | MW | 15 |
| `avg_curtailed_mw_h06` | Wind and solar curtailed on the average battery day, local hour 06, MW | MW | 15 |
| `avg_curtailed_mw_h07` | Wind and solar curtailed on the average battery day, local hour 07, MW | MW | 15 |
| `avg_curtailed_mw_h08` | Wind and solar curtailed on the average battery day, local hour 08, MW | MW | 15 |
| `avg_curtailed_mw_h09` | Wind and solar curtailed on the average battery day, local hour 09, MW | MW | 15 |
| `avg_curtailed_mw_h10` | Wind and solar curtailed on the average battery day, local hour 10, MW | MW | 15 |
| `avg_curtailed_mw_h11` | Wind and solar curtailed on the average battery day, local hour 11, MW | MW | 15 |
| `avg_curtailed_mw_h12` | Wind and solar curtailed on the average battery day, local hour 12, MW | MW | 15 |
| `avg_curtailed_mw_h13` | Wind and solar curtailed on the average battery day, local hour 13, MW | MW | 15 |
| `avg_curtailed_mw_h14` | Wind and solar curtailed on the average battery day, local hour 14, MW | MW | 15 |
| `avg_curtailed_mw_h15` | Wind and solar curtailed on the average battery day, local hour 15, MW | MW | 15 |
| `avg_curtailed_mw_h16` | Wind and solar curtailed on the average battery day, local hour 16, MW | MW | 15 |
| `avg_curtailed_mw_h17` | Wind and solar curtailed on the average battery day, local hour 17, MW | MW | 15 |
| `avg_curtailed_mw_h18` | Wind and solar curtailed on the average battery day, local hour 18, MW | MW | 15 |
| `avg_curtailed_mw_h19` | Wind and solar curtailed on the average battery day, local hour 19, MW | MW | 15 |
| `avg_curtailed_mw_h20` | Wind and solar curtailed on the average battery day, local hour 20, MW | MW | 15 |
| `avg_curtailed_mw_h21` | Wind and solar curtailed on the average battery day, local hour 21, MW | MW | 15 |
| `avg_curtailed_mw_h22` | Wind and solar curtailed on the average battery day, local hour 22, MW | MW | 15 |
| `avg_curtailed_mw_h23` | Wind and solar curtailed on the average battery day, local hour 23, MW | MW | 15 |
| `battery_charging_mwh` | What the batteries took in (charging, as a positive number) over the battery days, MWh | MWh | 15 |
| `battery_days_held` | The days both the curtailment input and caiso_battery_storage hold | count | 15 |
| `curtailed_mwh_battery_days` | Wind and solar curtailed over the battery days, MWh | MWh | 15 |
| `curtailed_solar_econ_mwh` | Solar curtailed by market dispatch of economic bids (CAISO's category Economic, from 2026), MWh | MWh | 11 |
| `curtailed_solar_local_mwh` | Solar curtailed for local congestion (CAISO's reason Local), MWh | MWh | 95 |
| `curtailed_solar_mwh` | Solar energy curtailed over the days held, MWh | MWh | 95 |
| `curtailed_solar_mwh_h00` | Solar curtailed in the month in local hour 00 (00:00 to 01:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h01` | Solar curtailed in the month in local hour 01 (01:00 to 02:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h02` | Solar curtailed in the month in local hour 02 (02:00 to 03:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h03` | Solar curtailed in the month in local hour 03 (03:00 to 04:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h04` | Solar curtailed in the month in local hour 04 (04:00 to 05:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h05` | Solar curtailed in the month in local hour 05 (05:00 to 06:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h06` | Solar curtailed in the month in local hour 06 (06:00 to 07:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h07` | Solar curtailed in the month in local hour 07 (07:00 to 08:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h08` | Solar curtailed in the month in local hour 08 (08:00 to 09:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h09` | Solar curtailed in the month in local hour 09 (09:00 to 10:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h10` | Solar curtailed in the month in local hour 10 (10:00 to 11:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h11` | Solar curtailed in the month in local hour 11 (11:00 to 12:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h12` | Solar curtailed in the month in local hour 12 (12:00 to 13:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h13` | Solar curtailed in the month in local hour 13 (13:00 to 14:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h14` | Solar curtailed in the month in local hour 14 (14:00 to 15:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h15` | Solar curtailed in the month in local hour 15 (15:00 to 16:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h16` | Solar curtailed in the month in local hour 16 (16:00 to 17:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h17` | Solar curtailed in the month in local hour 17 (17:00 to 18:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h18` | Solar curtailed in the month in local hour 18 (18:00 to 19:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h19` | Solar curtailed in the month in local hour 19 (19:00 to 20:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h20` | Solar curtailed in the month in local hour 20 (20:00 to 21:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h21` | Solar curtailed in the month in local hour 21 (21:00 to 22:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h22` | Solar curtailed in the month in local hour 22 (22:00 to 23:00), MWh | MWh | 95 |
| `curtailed_solar_mwh_h23` | Solar curtailed in the month in local hour 23 (23:00 to 24:00), MWh | MWh | 95 |
| `curtailed_solar_oi_mwh` | Solar curtailed by operator instruction (CAISO's category Operator Instruction, from 2026), MWh | MWh | 11 |
| `curtailed_solar_ss_mwh` | Solar curtailed by market dispatch of self-schedules (CAISO's category SelfSchCut, from 2026), MWh | MWh | 11 |
| `curtailed_solar_system_mwh` | Solar curtailed for system-wide oversupply (CAISO's reason System), MWh | MWh | 95 |
| `curtailed_solar_unspecified_mwh` | Solar curtailed where CAISO published no reason, MWh | MWh | 95 |
| `curtailed_while_charging_share_pct` | The share of the curtailed MWh in hours in which the batteries were charging on balance, percent | pct | 15 |
| `curtailed_wind_econ_mwh` | Wind curtailed by market dispatch of economic bids (CAISO's category Economic, from 2026), MWh | MWh | 11 |
| `curtailed_wind_local_mwh` | Wind curtailed for local congestion (CAISO's reason Local), MWh | MWh | 95 |
| `curtailed_wind_mwh` | Wind energy curtailed over the days held, MWh | MWh | 95 |
| `curtailed_wind_mwh_h00` | Wind curtailed in the month in local hour 00 (00:00 to 01:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h01` | Wind curtailed in the month in local hour 01 (01:00 to 02:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h02` | Wind curtailed in the month in local hour 02 (02:00 to 03:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h03` | Wind curtailed in the month in local hour 03 (03:00 to 04:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h04` | Wind curtailed in the month in local hour 04 (04:00 to 05:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h05` | Wind curtailed in the month in local hour 05 (05:00 to 06:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h06` | Wind curtailed in the month in local hour 06 (06:00 to 07:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h07` | Wind curtailed in the month in local hour 07 (07:00 to 08:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h08` | Wind curtailed in the month in local hour 08 (08:00 to 09:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h09` | Wind curtailed in the month in local hour 09 (09:00 to 10:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h10` | Wind curtailed in the month in local hour 10 (10:00 to 11:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h11` | Wind curtailed in the month in local hour 11 (11:00 to 12:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h12` | Wind curtailed in the month in local hour 12 (12:00 to 13:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h13` | Wind curtailed in the month in local hour 13 (13:00 to 14:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h14` | Wind curtailed in the month in local hour 14 (14:00 to 15:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h15` | Wind curtailed in the month in local hour 15 (15:00 to 16:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h16` | Wind curtailed in the month in local hour 16 (16:00 to 17:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h17` | Wind curtailed in the month in local hour 17 (17:00 to 18:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h18` | Wind curtailed in the month in local hour 18 (18:00 to 19:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h19` | Wind curtailed in the month in local hour 19 (19:00 to 20:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h20` | Wind curtailed in the month in local hour 20 (20:00 to 21:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h21` | Wind curtailed in the month in local hour 21 (21:00 to 22:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h22` | Wind curtailed in the month in local hour 22 (22:00 to 23:00), MWh | MWh | 95 |
| `curtailed_wind_mwh_h23` | Wind curtailed in the month in local hour 23 (23:00 to 24:00), MWh | MWh | 95 |
| `curtailed_wind_oi_mwh` | Wind curtailed by operator instruction (CAISO's category Operator Instruction, from 2026), MWh | MWh | 11 |
| `curtailed_wind_ss_mwh` | Wind curtailed by market dispatch of self-schedules (CAISO's category SelfSchCut, from 2026), MWh | MWh | 11 |
| `curtailed_wind_system_mwh` | Wind curtailed for system-wide oversupply (CAISO's reason System), MWh | MWh | 95 |
| `curtailed_wind_unspecified_mwh` | Wind curtailed where CAISO published no reason, MWh | MWh | 95 |
| `days_held` | The days of the month the curtailment input holds | count | 95 |
| `days_in_month` | The days of the month | count | 95 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_curtailment_profile.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
