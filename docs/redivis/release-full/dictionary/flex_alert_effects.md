# `flex_alert_effects`

One value of the Flex Alert scorecard for CAISO's balancing authority: for one alert day (freq P1D), one hour of an alert day (PT1H) or one year (P1Y).

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | P1D rows at the Pacific day at 00:00:00Z; PT1H rows at the hour's start (local 12:00 to 23:00); P1Y rows at 1 January of the year. |
| Span | 2018-01-01T00:00:00Z to 2024-07-25T06:00:00Z (P1D;P1Y;PT1H) |
| Rows | 3,429 in the staged file; 3,429 in coverage.csv; 3,429 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-30T05:52:45Z to 2026-11-30T05:52:45Z (each row's retrieved_at); header: Retrieved: 20261130T055245Z (UTC) by warehouse/derived/flex_alert_scorecard.py |
| Revisions | Rewritten whole by each run of the scorecard builder (the old file removed first); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD; USD/MWh; count; degF; hour; pct |
| Publishers | CAISO; EIA; NOAA NCEI |
| Source | Energy Research Warehouse (ERW), derived, Flex Alert scorecard (warehouse/derived/flex_alert_scorecard.py), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/flex_alert_scorecard.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23): EIA, NOAA (public domain), CAISO (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/flex_alert_scorecard.md |

## Cite

Energy Research Warehouse (ERW), derived. Flex Alert scorecard (warehouse/derived/flex_alert_scorecard.py). Via the Energy Research Warehouse (ERW), table `flex_alert_effects`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:CISO on every row. Type: text. values: eia930:CISO (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-01-01T00:00:00Z, latest 2024-07-25T06:00:00Z; 479 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -5804512.4267, highest 380303.2757; 2755 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD, USD/MWh, count, degF, hour, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D, P1Y, PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:flex_alert_scorecard (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/flex_alert_scorecard.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-17T07:24:23Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `actual_mw` | Actual demand in the hour (EIA-930 hourly demand) | MW | 456 |
| `actual_mwh` | Actual demand summed over the day's alert hours | MWh | 38 |
| `alert_first_hour` | The day's first alert hour, local | hour | 38 |
| `alert_hour` | 1 when the hour is an alert hour, else 0 | count | 456 |
| `alert_hours` | The day's alert hours | count | 38 |
| `alert_last_hour` | The end of the day's alert window, local hour (the last alert hour plus one) | hour | 38 |
| `basis_flex_alert` | 1 where the day's hours are the Flex Alert's, else 0 (another notice gave them) | count | 38 |
| `hours_assumed` | 1 where no notice gave hours and 16:00 to 21:00 was assumed, else 0 | count | 38 |
| `predicted_mw` | The model's predicted demand in the hour, from the weather and the calendar | MW | 456 |
| `predicted_mw_hi` | Upper end of the 90 percent interval of the predicted demand in the hour | MW | 456 |
| `predicted_mw_lo` | Lower end of the 90 percent interval of the predicted demand in the hour | MW | 456 |
| `predicted_mwh` | Predicted demand summed over the day's alert hours | MWh | 38 |
| `price_usd_mwh` | Mean day-ahead hub price over the day's alert hours (the mean of SP15 and NP15) | USD/MWh | 4 |
| `reduction_mw` | Mean over the day's alert hours of predicted less actual demand (positive: demand below the model, a cut) | MW | 38 |
| `reduction_mw_hi` | Upper end of the 90 percent interval of reduction_mw | MW | 38 |
| `reduction_mw_lo` | Lower end of the 90 percent interval of reduction_mw | MW | 38 |
| `reduction_mwh` | Predicted less actual demand summed over the day's alert hours | MWh | 38 |
| `reduction_mwh_hi` | Upper end of the 90 percent interval of reduction_mwh | MWh | 38 |
| `reduction_mwh_lo` | Lower end of the 90 percent interval of reduction_mwh | MWh | 38 |
| `reduction_pct` | The day's cut as a percent of predicted demand over the alert hours | pct | 38 |
| `temp_max_f` | The day's highest population-weighted temperature (Los Angeles 0.5, Sacramento 0.3, Fresno 0.2) | degF | 38 |
| `train_days_as_hot` | Training days whose highest weighted temperature was at least the day's: the model's support | count | 38 |
| `value_usd` | The cut times the day-ahead price, summed over the alert hours with a price (a wholesale lower bound) | USD | 4 |
| `value_usd_hi` | Upper end of the 90 percent interval of value_usd | USD | 4 |
| `value_usd_lo` | Lower end of the 90 percent interval of value_usd | USD | 4 |
| `variant_base_cdh_dew_reduction_mw` | The day's cut in MW under the specification base_cdh_dew (base plus CDH times dew point) | MW | 38 |
| `variant_base_cdh_dew_reduction_mw_hi` | Upper end of the 90 percent interval of the day's cut under base_cdh_dew | MW | 38 |
| `variant_base_cdh_dew_reduction_mw_lo` | Lower end of the 90 percent interval of the day's cut under base_cdh_dew | MW | 38 |
| `variant_base_prev24sq_reduction_mw` | The day's cut in MW under the specification base_prev24sq (base plus the 24-hour cooling degree mean squared) | MW | 38 |
| `variant_base_prev24sq_reduction_mw_hi` | Upper end of the 90 percent interval of the day's cut under base_prev24sq | MW | 38 |
| `variant_base_prev24sq_reduction_mw_lo` | Lower end of the 90 percent interval of the day's cut under base_prev24sq | MW | 38 |
| `variant_base_reduction_mw` | The day's cut in MW under the specification base (minimal plus the 24-hour cooling degree mean and the dew point) | MW | 38 |
| `variant_base_reduction_mw_hi` | Upper end of the 90 percent interval of the day's cut under base | MW | 38 |
| `variant_base_reduction_mw_lo` | Lower end of the 90 percent interval of the day's cut under base | MW | 38 |
| `variant_minimal_reduction_mw` | The day's cut in MW under the specification minimal (cooling degree hours, their square and the calendar) | MW | 38 |
| `variant_minimal_reduction_mw_hi` | Upper end of the 90 percent interval of the day's cut under minimal | MW | 38 |
| `variant_minimal_reduction_mw_lo` | Lower end of the 90 percent interval of the day's cut under minimal | MW | 38 |
| `year_days` | Alert days in the year | count | 7 |
| `year_hours` | Alert hours in the year | count | 7 |
| `year_reduction_mw` | Mean cut over the year's alert hours, predicted less actual demand | MW | 7 |
| `year_reduction_mw_hi` | Upper end of the 90 percent interval of year_reduction_mw | MW | 7 |
| `year_reduction_mw_lo` | Lower end of the 90 percent interval of year_reduction_mw | MW | 7 |
| `year_reduction_mwh` | The cut summed over the year's alert hours | MWh | 7 |
| `year_reduction_mwh_hi` | Upper end of the 90 percent interval of year_reduction_mwh | MWh | 7 |
| `year_reduction_mwh_lo` | Lower end of the 90 percent interval of year_reduction_mwh | MWh | 7 |
| `year_reduction_pct` | The year's cut as a percent of predicted demand over its alert hours | pct | 7 |
| `year_value_usd` | The year's cut times the day-ahead price, summed over its alert hours with a price | USD | 2 |
| `year_value_usd_hi` | Upper end of the 90 percent interval of year_value_usd | USD | 2 |
| `year_value_usd_lo` | Lower end of the 90 percent interval of year_value_usd | USD | 2 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/flex_alert_effects.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
