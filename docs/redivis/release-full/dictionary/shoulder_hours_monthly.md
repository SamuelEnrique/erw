# `shoulder_hours_monthly`

One grid's (ERCOT's or CAISO's) value of one shoulder-hours measure: for a local month's average day (P1M), one of a year's ten days with the most energy above the day's mean (P1D), or a year (P1Y).

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | P1M rows at the first day of the local month at 00:00:00Z; P1D rows at the local day; P1Y rows at the year's first day. |
| Span | 2019-01-01T00:00:00Z to 2026-11-29T00:00:00Z (P1D;P1M;P1Y) |
| Rows | 27,795 in the staged file; 27,795 in coverage.csv; 27,795 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-04T18:32:18Z to 2026-12-04T18:32:40Z (each row's retrieved_at); header: Retrieved: 20261204T183206Z (UTC) by warehouse/derived/shoulder_hours.py |
| Revisions | Rewritten whole by each run (the old file removed first); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count; hour; ratio |
| Publishers | CAISO; EIA |
| Source | Energy Research Warehouse (ERW), derived, The shoulder hours by grid and month (docs/methods/shoulder_hours.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/shoulder_hours.md |
| License | public ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/shoulder_hours.md |

## Cite

Energy Research Warehouse (ERW), derived. The shoulder hours by grid and month (docs/methods/shoulder_hours.md). Via the Energy Research Warehouse (ERW), table `shoulder_hours_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: iso:ercot, iso:caiso (EIA-930, to 2025-11) or iso:caiso_own (CAISO's own supply by fuel, from 2025-06), never mixed. Type: text. values: iso:caiso, iso:caiso_own, iso:ercot (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-10-17T00:00:00Z; 254 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -9165.1917, highest 122254.2917; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count, hour, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D, P1M, P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:shoulder_hours (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/shoulder_hours.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-03T17:32:48Z, 2026-11-03T17:33:05Z, 2026-11-03T17:33:08Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `avg_battery_mw_h00` | The month's average day: mean battery output (positive discharging) in local hour 00 over the complete days | MW | 45 |
| `avg_battery_mw_h01` | The month's average day: mean battery output (positive discharging) in local hour 01 over the complete days | MW | 45 |
| `avg_battery_mw_h02` | The month's average day: mean battery output (positive discharging) in local hour 02 over the complete days | MW | 45 |
| `avg_battery_mw_h03` | The month's average day: mean battery output (positive discharging) in local hour 03 over the complete days | MW | 45 |
| `avg_battery_mw_h04` | The month's average day: mean battery output (positive discharging) in local hour 04 over the complete days | MW | 45 |
| `avg_battery_mw_h05` | The month's average day: mean battery output (positive discharging) in local hour 05 over the complete days | MW | 45 |
| `avg_battery_mw_h06` | The month's average day: mean battery output (positive discharging) in local hour 06 over the complete days | MW | 45 |
| `avg_battery_mw_h07` | The month's average day: mean battery output (positive discharging) in local hour 07 over the complete days | MW | 45 |
| `avg_battery_mw_h08` | The month's average day: mean battery output (positive discharging) in local hour 08 over the complete days | MW | 45 |
| `avg_battery_mw_h09` | The month's average day: mean battery output (positive discharging) in local hour 09 over the complete days | MW | 45 |
| `avg_battery_mw_h10` | The month's average day: mean battery output (positive discharging) in local hour 10 over the complete days | MW | 45 |
| `avg_battery_mw_h11` | The month's average day: mean battery output (positive discharging) in local hour 11 over the complete days | MW | 45 |
| `avg_battery_mw_h12` | The month's average day: mean battery output (positive discharging) in local hour 12 over the complete days | MW | 45 |
| `avg_battery_mw_h13` | The month's average day: mean battery output (positive discharging) in local hour 13 over the complete days | MW | 45 |
| `avg_battery_mw_h14` | The month's average day: mean battery output (positive discharging) in local hour 14 over the complete days | MW | 45 |
| `avg_battery_mw_h15` | The month's average day: mean battery output (positive discharging) in local hour 15 over the complete days | MW | 45 |
| `avg_battery_mw_h16` | The month's average day: mean battery output (positive discharging) in local hour 16 over the complete days | MW | 45 |
| `avg_battery_mw_h17` | The month's average day: mean battery output (positive discharging) in local hour 17 over the complete days | MW | 45 |
| `avg_battery_mw_h18` | The month's average day: mean battery output (positive discharging) in local hour 18 over the complete days | MW | 45 |
| `avg_battery_mw_h19` | The month's average day: mean battery output (positive discharging) in local hour 19 over the complete days | MW | 45 |
| `avg_battery_mw_h20` | The month's average day: mean battery output (positive discharging) in local hour 20 over the complete days | MW | 45 |
| `avg_battery_mw_h21` | The month's average day: mean battery output (positive discharging) in local hour 21 over the complete days | MW | 45 |
| `avg_battery_mw_h22` | The month's average day: mean battery output (positive discharging) in local hour 22 over the complete days | MW | 45 |
| `avg_battery_mw_h23` | The month's average day: mean battery output (positive discharging) in local hour 23 over the complete days | MW | 45 |
| `avg_demand_mw_h00` | The month's average day: mean demand in local hour 00 over the complete days | MW | 194 |
| `avg_demand_mw_h01` | The month's average day: mean demand in local hour 01 over the complete days | MW | 194 |
| `avg_demand_mw_h02` | The month's average day: mean demand in local hour 02 over the complete days | MW | 194 |
| `avg_demand_mw_h03` | The month's average day: mean demand in local hour 03 over the complete days | MW | 194 |
| `avg_demand_mw_h04` | The month's average day: mean demand in local hour 04 over the complete days | MW | 194 |
| `avg_demand_mw_h05` | The month's average day: mean demand in local hour 05 over the complete days | MW | 194 |
| `avg_demand_mw_h06` | The month's average day: mean demand in local hour 06 over the complete days | MW | 194 |
| `avg_demand_mw_h07` | The month's average day: mean demand in local hour 07 over the complete days | MW | 194 |
| `avg_demand_mw_h08` | The month's average day: mean demand in local hour 08 over the complete days | MW | 194 |
| `avg_demand_mw_h09` | The month's average day: mean demand in local hour 09 over the complete days | MW | 194 |
| `avg_demand_mw_h10` | The month's average day: mean demand in local hour 10 over the complete days | MW | 194 |
| `avg_demand_mw_h11` | The month's average day: mean demand in local hour 11 over the complete days | MW | 194 |
| `avg_demand_mw_h12` | The month's average day: mean demand in local hour 12 over the complete days | MW | 194 |
| `avg_demand_mw_h13` | The month's average day: mean demand in local hour 13 over the complete days | MW | 194 |
| `avg_demand_mw_h14` | The month's average day: mean demand in local hour 14 over the complete days | MW | 194 |
| `avg_demand_mw_h15` | The month's average day: mean demand in local hour 15 over the complete days | MW | 194 |
| `avg_demand_mw_h16` | The month's average day: mean demand in local hour 16 over the complete days | MW | 194 |
| `avg_demand_mw_h17` | The month's average day: mean demand in local hour 17 over the complete days | MW | 194 |
| `avg_demand_mw_h18` | The month's average day: mean demand in local hour 18 over the complete days | MW | 194 |
| `avg_demand_mw_h19` | The month's average day: mean demand in local hour 19 over the complete days | MW | 194 |
| `avg_demand_mw_h20` | The month's average day: mean demand in local hour 20 over the complete days | MW | 194 |
| `avg_demand_mw_h21` | The month's average day: mean demand in local hour 21 over the complete days | MW | 194 |
| `avg_demand_mw_h22` | The month's average day: mean demand in local hour 22 over the complete days | MW | 194 |
| `avg_demand_mw_h23` | The month's average day: mean demand in local hour 23 over the complete days | MW | 194 |
| `avg_net_load_mw_h00` | The month's average day: mean net load (demand less solar and wind) in local hour 00 over the complete days | MW | 194 |
| `avg_net_load_mw_h01` | The month's average day: mean net load (demand less solar and wind) in local hour 01 over the complete days | MW | 194 |
| `avg_net_load_mw_h02` | The month's average day: mean net load (demand less solar and wind) in local hour 02 over the complete days | MW | 194 |
| `avg_net_load_mw_h03` | The month's average day: mean net load (demand less solar and wind) in local hour 03 over the complete days | MW | 194 |
| `avg_net_load_mw_h04` | The month's average day: mean net load (demand less solar and wind) in local hour 04 over the complete days | MW | 194 |
| `avg_net_load_mw_h05` | The month's average day: mean net load (demand less solar and wind) in local hour 05 over the complete days | MW | 194 |
| `avg_net_load_mw_h06` | The month's average day: mean net load (demand less solar and wind) in local hour 06 over the complete days | MW | 194 |
| `avg_net_load_mw_h07` | The month's average day: mean net load (demand less solar and wind) in local hour 07 over the complete days | MW | 194 |
| `avg_net_load_mw_h08` | The month's average day: mean net load (demand less solar and wind) in local hour 08 over the complete days | MW | 194 |
| `avg_net_load_mw_h09` | The month's average day: mean net load (demand less solar and wind) in local hour 09 over the complete days | MW | 194 |
| `avg_net_load_mw_h10` | The month's average day: mean net load (demand less solar and wind) in local hour 10 over the complete days | MW | 194 |
| `avg_net_load_mw_h11` | The month's average day: mean net load (demand less solar and wind) in local hour 11 over the complete days | MW | 194 |
| `avg_net_load_mw_h12` | The month's average day: mean net load (demand less solar and wind) in local hour 12 over the complete days | MW | 194 |
| `avg_net_load_mw_h13` | The month's average day: mean net load (demand less solar and wind) in local hour 13 over the complete days | MW | 194 |
| `avg_net_load_mw_h14` | The month's average day: mean net load (demand less solar and wind) in local hour 14 over the complete days | MW | 194 |
| `avg_net_load_mw_h15` | The month's average day: mean net load (demand less solar and wind) in local hour 15 over the complete days | MW | 194 |
| `avg_net_load_mw_h16` | The month's average day: mean net load (demand less solar and wind) in local hour 16 over the complete days | MW | 194 |
| `avg_net_load_mw_h17` | The month's average day: mean net load (demand less solar and wind) in local hour 17 over the complete days | MW | 194 |
| `avg_net_load_mw_h18` | The month's average day: mean net load (demand less solar and wind) in local hour 18 over the complete days | MW | 194 |
| `avg_net_load_mw_h19` | The month's average day: mean net load (demand less solar and wind) in local hour 19 over the complete days | MW | 194 |
| `avg_net_load_mw_h20` | The month's average day: mean net load (demand less solar and wind) in local hour 20 over the complete days | MW | 194 |
| `avg_net_load_mw_h21` | The month's average day: mean net load (demand less solar and wind) in local hour 21 over the complete days | MW | 194 |
| `avg_net_load_mw_h22` | The month's average day: mean net load (demand less solar and wind) in local hour 22 over the complete days | MW | 194 |
| `avg_net_load_mw_h23` | The month's average day: mean net load (demand less solar and wind) in local hour 23 over the complete days | MW | 194 |
| `avg_solar_mw_h00` | The month's average day: mean solar output in local hour 00 over the complete days | MW | 194 |
| `avg_solar_mw_h01` | The month's average day: mean solar output in local hour 01 over the complete days | MW | 194 |
| `avg_solar_mw_h02` | The month's average day: mean solar output in local hour 02 over the complete days | MW | 194 |
| `avg_solar_mw_h03` | The month's average day: mean solar output in local hour 03 over the complete days | MW | 194 |
| `avg_solar_mw_h04` | The month's average day: mean solar output in local hour 04 over the complete days | MW | 194 |
| `avg_solar_mw_h05` | The month's average day: mean solar output in local hour 05 over the complete days | MW | 194 |
| `avg_solar_mw_h06` | The month's average day: mean solar output in local hour 06 over the complete days | MW | 194 |
| `avg_solar_mw_h07` | The month's average day: mean solar output in local hour 07 over the complete days | MW | 194 |
| `avg_solar_mw_h08` | The month's average day: mean solar output in local hour 08 over the complete days | MW | 194 |
| `avg_solar_mw_h09` | The month's average day: mean solar output in local hour 09 over the complete days | MW | 194 |
| `avg_solar_mw_h10` | The month's average day: mean solar output in local hour 10 over the complete days | MW | 194 |
| `avg_solar_mw_h11` | The month's average day: mean solar output in local hour 11 over the complete days | MW | 194 |
| `avg_solar_mw_h12` | The month's average day: mean solar output in local hour 12 over the complete days | MW | 194 |
| `avg_solar_mw_h13` | The month's average day: mean solar output in local hour 13 over the complete days | MW | 194 |
| `avg_solar_mw_h14` | The month's average day: mean solar output in local hour 14 over the complete days | MW | 194 |
| `avg_solar_mw_h15` | The month's average day: mean solar output in local hour 15 over the complete days | MW | 194 |
| `avg_solar_mw_h16` | The month's average day: mean solar output in local hour 16 over the complete days | MW | 194 |
| `avg_solar_mw_h17` | The month's average day: mean solar output in local hour 17 over the complete days | MW | 194 |
| `avg_solar_mw_h18` | The month's average day: mean solar output in local hour 18 over the complete days | MW | 194 |
| `avg_solar_mw_h19` | The month's average day: mean solar output in local hour 19 over the complete days | MW | 194 |
| `avg_solar_mw_h20` | The month's average day: mean solar output in local hour 20 over the complete days | MW | 194 |
| `avg_solar_mw_h21` | The month's average day: mean solar output in local hour 21 over the complete days | MW | 194 |
| `avg_solar_mw_h22` | The month's average day: mean solar output in local hour 22 over the complete days | MW | 194 |
| `avg_solar_mw_h23` | The month's average day: mean solar output in local hour 23 over the complete days | MW | 194 |
| `avg_wind_mw_h00` | The month's average day: mean wind output in local hour 00 over the complete days | MW | 194 |
| `avg_wind_mw_h01` | The month's average day: mean wind output in local hour 01 over the complete days | MW | 194 |
| `avg_wind_mw_h02` | The month's average day: mean wind output in local hour 02 over the complete days | MW | 194 |
| `avg_wind_mw_h03` | The month's average day: mean wind output in local hour 03 over the complete days | MW | 194 |
| `avg_wind_mw_h04` | The month's average day: mean wind output in local hour 04 over the complete days | MW | 194 |
| `avg_wind_mw_h05` | The month's average day: mean wind output in local hour 05 over the complete days | MW | 194 |
| `avg_wind_mw_h06` | The month's average day: mean wind output in local hour 06 over the complete days | MW | 194 |
| `avg_wind_mw_h07` | The month's average day: mean wind output in local hour 07 over the complete days | MW | 194 |
| `avg_wind_mw_h08` | The month's average day: mean wind output in local hour 08 over the complete days | MW | 194 |
| `avg_wind_mw_h09` | The month's average day: mean wind output in local hour 09 over the complete days | MW | 194 |
| `avg_wind_mw_h10` | The month's average day: mean wind output in local hour 10 over the complete days | MW | 194 |
| `avg_wind_mw_h11` | The month's average day: mean wind output in local hour 11 over the complete days | MW | 194 |
| `avg_wind_mw_h12` | The month's average day: mean wind output in local hour 12 over the complete days | MW | 194 |
| `avg_wind_mw_h13` | The month's average day: mean wind output in local hour 13 over the complete days | MW | 194 |
| `avg_wind_mw_h14` | The month's average day: mean wind output in local hour 14 over the complete days | MW | 194 |
| `avg_wind_mw_h15` | The month's average day: mean wind output in local hour 15 over the complete days | MW | 194 |
| `avg_wind_mw_h16` | The month's average day: mean wind output in local hour 16 over the complete days | MW | 194 |
| `avg_wind_mw_h17` | The month's average day: mean wind output in local hour 17 over the complete days | MW | 194 |
| `avg_wind_mw_h18` | The month's average day: mean wind output in local hour 18 over the complete days | MW | 194 |
| `avg_wind_mw_h19` | The month's average day: mean wind output in local hour 19 over the complete days | MW | 194 |
| `avg_wind_mw_h20` | The month's average day: mean wind output in local hour 20 over the complete days | MW | 194 |
| `avg_wind_mw_h21` | The month's average day: mean wind output in local hour 21 over the complete days | MW | 194 |
| `avg_wind_mw_h22` | The month's average day: mean wind output in local hour 22 over the complete days | MW | 194 |
| `avg_wind_mw_h23` | The month's average day: mean wind output in local hour 23 over the complete days | MW | 194 |
| `curtailed_mwh_per_day` | CAISO: the month's curtailed solar plus curtailed wind over the days of the month held | MWh | 99 |
| `day_battery_discharge_mwh` | Ranked day: the batteries' output in the shoulder's hours, discharging only | MWh | 49 |
| `day_battery_hours` | Ranked day: that discharge over the fleet's MW (hours at rated power) | hour | 46 |
| `day_battery_peak_mw` | Ranked day: the batteries' highest output in the shoulder's hours | MW | 49 |
| `day_evening_peak_mw` | Ranked day: net load's highest hour from the shoulder's start to midnight | MW | 170 |
| `day_fleet_mw` | Ranked day: the month's battery fleet, MW | MW | 167 |
| `day_net_load_mean_mw` | Ranked day: net load's mean over the day | MW | 170 |
| `day_shoulder2_end_hour` | Ranked day: the second measure's last hour | hour | 170 |
| `day_shoulder2_hours` | Ranked day: the second measure's length | hour | 170 |
| `day_shoulder2_hours_needed` | Ranked day: the second measure's energy over the month's fleet MW | hour | 167 |
| `day_shoulder2_mwh_above_midpoint` | Ranked day: the second measure's energy above the midpoint | MWh | 170 |
| `day_shoulder2_start_hour` | Ranked day: the second measure's first hour | hour | 170 |
| `day_shoulder_hours` | Ranked day: the shoulder's length | hour | 170 |
| `day_shoulder_hours_needed` | Ranked day: its shoulder energy above the mean over the month's fleet MW | hour | 167 |
| `day_shoulder_mwh_above_mean` | Ranked day: the shoulder's energy above the day's own mean | MWh | 170 |
| `day_shoulder_runs_to_midnight` | Ranked day: 1 when the shoulder runs to midnight, else 0 | count | 170 |
| `day_shoulder_start_hour` | Ranked day: the shoulder's first hour | hour | 170 |
| `days_held` | The month's complete days (every hour of demand, solar and wind held) | count | 194 |
| `days_in_month` | The days of the month | count | 194 |
| `evening_peak_hour` | The average day's evening peak: net load's highest hour from the shoulder's start to midnight, local hour | hour | 194 |
| `evening_peak_mw` | Net load at the average day's evening peak | MW | 194 |
| `fleet_hours` | The battery fleet's average duration: its MWh over its MW | hour | 192 |
| `fleet_mw` | The grid's operating battery fleet, power (EIA-860M, storage_buildout_monthly) | MW | 192 |
| `fleet_mwh` | The grid's operating battery fleet, energy (EIA-860M, storage_buildout_monthly) | MWh | 192 |
| `midday_low_hour` | The average day's hour of lowest net load, local | hour | 194 |
| `midday_surplus_hours` | Length of the midday surplus: the run of hours around net load's lowest hour in which net load is below its daily mean | hour | 194 |
| `midday_surplus_mwh` | Energy of the midday surplus: the sum of the daily mean less net load over those hours | MWh | 194 |
| `net_load_mean_mw` | Net load's daily mean on the average day | MW | 194 |
| `shoulder2_end_hour` | Second measure: last hour of that run | hour | 194 |
| `shoulder2_hours` | Second measure: length of the run around the evening peak above the midpoint | hour | 194 |
| `shoulder2_hours_covered` | Second measure: the smaller of the run's length and the fleet's average duration | hour | 192 |
| `shoulder2_hours_needed` | Second measure: its energy above the midpoint over the fleet's MW | hour | 192 |
| `shoulder2_level_mw` | Second measure: the midpoint between net load's daily mean and the evening peak | MW | 194 |
| `shoulder2_mwh_above_midpoint` | Second measure: net load less the midpoint, summed over the run | MWh | 194 |
| `shoulder2_runs_to_midnight` | Second measure: 1 when the run reaches midnight, else 0 | count | 194 |
| `shoulder2_start_hour` | Second measure: first hour of the run around the evening peak in which net load is above the midpoint between its daily mean and the peak | hour | 194 |
| `shoulder_end_hour` | The evening shoulder's end: the first hour, after net load has risen above its daily mean, in which it is back at or below it (midnight if never) | hour | 194 |
| `shoulder_hours` | Length of the evening shoulder | hour | 194 |
| `shoulder_hours_covered` | The smaller of the shoulder's length and the fleet's average duration: hours the fleet can run at rated power through it | hour | 192 |
| `shoulder_hours_needed` | The shoulder's energy above the mean over the fleet's MW: hours a fleet of that power would run at rated power to deliver it | hour | 192 |
| `shoulder_mwh_above_mean` | The shoulder's energy: net load less its daily mean, summed over the shoulder's hours in which net load is above the mean | MWh | 194 |
| `shoulder_runs_to_midnight` | 1 when net load stays above its mean to midnight and the shoulder ends there, else 0 | count | 194 |
| `shoulder_start_hour` | The evening shoulder's start: the first hour after solar's highest hour in which solar is below half of that value | hour | 194 |
| `worst_rank` | The day's rank among the year's ten complete days with the most shoulder energy above the day's own mean (1 the most) | count | 170 |
| `year_days_ranked` | Year: complete days of 24 local hours with a shoulder of at least one hour, the days that could be ranked | count | 17 |
| `year_end_fleet_hours` | Year, at its last month held that has a fleet: the battery fleet's average duration: its MWh over its MW | hour | 17 |
| `year_end_fleet_mw` | Year, at its last month held that has a fleet: the grid's operating battery fleet, power (EIA-860M, storage_buildout_monthly) | MW | 17 |
| `year_end_fleet_mwh` | Year, at its last month held that has a fleet: the grid's operating battery fleet, energy (EIA-860M, storage_buildout_monthly) | MWh | 17 |
| `year_mean_curtailed_mwh_per_day` | Year, mean over its months held: cAISO: the month's curtailed solar plus curtailed wind over the days of the month held | MWh | 9 |
| `year_mean_midday_surplus_hours` | Year, mean over its months held: length of the midday surplus: the run of hours around net load's lowest hour in which net load is below its daily mean | hour | 17 |
| `year_mean_midday_surplus_mwh` | Year, mean over its months held: energy of the midday surplus: the sum of the daily mean less net load over those hours | MWh | 17 |
| `year_mean_shoulder2_hours` | Year, mean over its months held: second measure: length of the run around the evening peak above the midpoint | hour | 17 |
| `year_mean_shoulder2_hours_covered` | Year, mean over its months held: second measure: the smaller of the run's length and the fleet's average duration | hour | 17 |
| `year_mean_shoulder2_hours_needed` | Year, mean over its months held: second measure: its energy above the midpoint over the fleet's MW | hour | 17 |
| `year_mean_shoulder2_mwh_above_midpoint` | Year, mean over its months held: second measure: net load less the midpoint, summed over the run | MWh | 17 |
| `year_mean_shoulder2_runs_to_midnight` | Year, mean over its months held: second measure: 1 when the run reaches midnight, else 0 | ratio | 17 |
| `year_mean_shoulder_hours` | Year, mean over its months held: length of the evening shoulder | hour | 17 |
| `year_mean_shoulder_hours_covered` | Year, mean over its months held: the smaller of the shoulder's length and the fleet's average duration: hours the fleet can run at rated power through it | hour | 17 |
| `year_mean_shoulder_hours_needed` | Year, mean over its months held: the shoulder's energy above the mean over the fleet's MW: hours a fleet of that power would run at rated power to deliver it | hour | 17 |
| `year_mean_shoulder_mwh_above_mean` | Year, mean over its months held: the shoulder's energy: net load less its daily mean, summed over the shoulder's hours in which net load is above the mean | MWh | 17 |
| `year_mean_shoulder_runs_to_midnight` | Year, mean over its months held: 1 when net load stays above its mean to midnight and the shoulder ends there, else 0 | ratio | 17 |
| `year_mean_shoulder_start_hour` | Year, mean over its months held: the evening shoulder's start: the first hour after solar's highest hour in which solar is below half of that value | hour | 17 |
| `year_months_held` | Year: months held | count | 17 |
| `year_worst10_days` | Year: days ranked by energy above the day's mean (up to ten) | count | 17 |
| `year_worst10_days_with_battery` | Year: of the ten days with the most energy above the day's mean, those whose every hour holds a battery output | count | 17 |
| `year_worst10_max_shoulder_hours_needed` | Year: the largest shoulder hours needed among the ten days with the most energy above the day's mean | hour | 15 |
| `year_worst10_mean_battery_hours` | Year: mean over the ten days with the most energy above the day's mean of the hours the batteries ran at rated power in the shoulder | hour | 2 |
| `year_worst10_mean_shoulder2_hours` | Year: mean length of the second measure over the ten days with the most energy above the day's mean | hour | 17 |
| `year_worst10_mean_shoulder2_hours_needed` | Year: mean hours needed by the second measure over the ten days with the most energy above the day's mean | hour | 15 |
| `year_worst10_mean_shoulder_hours` | Year: mean shoulder length over the ten days with the most energy above the day's mean | hour | 17 |
| `year_worst10_mean_shoulder_hours_needed` | Year: mean shoulder hours needed over the ten days with the most energy above the day's mean | hour | 15 |
| `year_worst10_mean_shoulder_mwh_above_mean` | Year: mean shoulder energy above the day's mean over the ten days with the most energy above the day's mean | MWh | 17 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/shoulder_hours_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
