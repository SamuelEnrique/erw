# `flex_alert_model`

One figure of the Flex Alert scorecard's demand model for CAISO: a pooled estimate, an out-of-sample check, a specification compared, a model setting, an hourly coefficient, or one held-out hot day's error.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | The model's figures are dated 2018-07-01T00:00:00Z, the sample's first day (freq blank: not a time series); held-out day rows (freq P1D) at the Pacific day at 00:00:00Z. |
| Span | 2018-07-01T00:00:00Z to 2025-08-24T00:00:00Z (;P1D) |
| Rows | 881 in the staged file; 881 in coverage.csv; 881 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-30T05:52:45Z to 2026-11-30T05:52:45Z (each row's retrieved_at); header: Retrieved: 20261130T055245Z (UTC) by warehouse/derived/flex_alert_scorecard.py |
| Revisions | Rewritten whole by each run of the scorecard builder (the old file removed first); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD; USD/MWh; count; degF; pct; ratio |
| Publishers | CAISO; EIA; NOAA NCEI |
| Source | Energy Research Warehouse (ERW), derived, Flex Alert scorecard (warehouse/derived/flex_alert_scorecard.py), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/flex_alert_scorecard.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23): EIA, NOAA (public domain), CAISO (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/flex_alert_scorecard.md |

## Cite

Energy Research Warehouse (ERW), derived. Flex Alert scorecard (warehouse/derived/flex_alert_scorecard.py). Via the Energy Research Warehouse (ERW), table `flex_alert_model`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: erw:flex_alert_model on every row. Type: text. values: erw:flex_alert_model (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T00:00:00Z, latest 2025-08-24T00:00:00Z; 129 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -8043179.4743, highest 50464.9058; 841 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD, USD/MWh, count, degF, pct, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Empty on the model's figures (a parameter, not a time series); P1D on the held-out days' rows. Type: text. values: P1D (read 2026-11-20). |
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
| `alert_days_hotter_than_threshold` | Alert days at least as hot as the held-out threshold temperature | count | 1 |
| `bootstrap_replicates` | Replicates behind the 90 percent intervals | count | 1 |
| `coef_h00_cdh` | Demand model for local hour 00: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_cdh2` | Demand model for local hour 00: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_cdh_prev24` | Demand model for local hour 00: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_cdh_prev24_2` | Demand model for local hour 00: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_cdh_x_dew` | Demand model for local hour 00: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_dew_point` | Demand model for local hour 00: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_holiday` | Demand model for local hour 00: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_intercept` | Demand model for local hour 00: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_month10` | Demand model for local hour 00: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_month6` | Demand model for local hour 00: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_month7` | Demand model for local hour 00: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_month8` | Demand model for local hour 00: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_month9` | Demand model for local hour 00: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_saturday` | Demand model for local hour 00: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_sunday` | Demand model for local hour 00: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_year2019` | Demand model for local hour 00: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_year2020` | Demand model for local hour 00: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_year2021` | Demand model for local hour 00: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_year2022` | Demand model for local hour 00: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_year2023` | Demand model for local hour 00: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_year2024` | Demand model for local hour 00: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h00_year2025` | Demand model for local hour 00: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_cdh` | Demand model for local hour 01: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_cdh2` | Demand model for local hour 01: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_cdh_prev24` | Demand model for local hour 01: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_cdh_prev24_2` | Demand model for local hour 01: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_cdh_x_dew` | Demand model for local hour 01: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_dew_point` | Demand model for local hour 01: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_holiday` | Demand model for local hour 01: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_intercept` | Demand model for local hour 01: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_month10` | Demand model for local hour 01: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_month6` | Demand model for local hour 01: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_month7` | Demand model for local hour 01: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_month8` | Demand model for local hour 01: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_month9` | Demand model for local hour 01: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_saturday` | Demand model for local hour 01: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_sunday` | Demand model for local hour 01: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_year2019` | Demand model for local hour 01: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_year2020` | Demand model for local hour 01: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_year2021` | Demand model for local hour 01: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_year2022` | Demand model for local hour 01: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_year2023` | Demand model for local hour 01: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_year2024` | Demand model for local hour 01: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h01_year2025` | Demand model for local hour 01: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_cdh` | Demand model for local hour 02: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_cdh2` | Demand model for local hour 02: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_cdh_prev24` | Demand model for local hour 02: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_cdh_prev24_2` | Demand model for local hour 02: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_cdh_x_dew` | Demand model for local hour 02: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_dew_point` | Demand model for local hour 02: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_holiday` | Demand model for local hour 02: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_intercept` | Demand model for local hour 02: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_month10` | Demand model for local hour 02: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_month6` | Demand model for local hour 02: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_month7` | Demand model for local hour 02: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_month8` | Demand model for local hour 02: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_month9` | Demand model for local hour 02: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_saturday` | Demand model for local hour 02: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_sunday` | Demand model for local hour 02: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_year2019` | Demand model for local hour 02: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_year2020` | Demand model for local hour 02: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_year2021` | Demand model for local hour 02: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_year2022` | Demand model for local hour 02: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_year2023` | Demand model for local hour 02: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_year2024` | Demand model for local hour 02: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h02_year2025` | Demand model for local hour 02: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_cdh` | Demand model for local hour 03: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_cdh2` | Demand model for local hour 03: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_cdh_prev24` | Demand model for local hour 03: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_cdh_prev24_2` | Demand model for local hour 03: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_cdh_x_dew` | Demand model for local hour 03: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_dew_point` | Demand model for local hour 03: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_holiday` | Demand model for local hour 03: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_intercept` | Demand model for local hour 03: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_month10` | Demand model for local hour 03: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_month6` | Demand model for local hour 03: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_month7` | Demand model for local hour 03: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_month8` | Demand model for local hour 03: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_month9` | Demand model for local hour 03: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_saturday` | Demand model for local hour 03: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_sunday` | Demand model for local hour 03: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_year2019` | Demand model for local hour 03: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_year2020` | Demand model for local hour 03: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_year2021` | Demand model for local hour 03: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_year2022` | Demand model for local hour 03: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_year2023` | Demand model for local hour 03: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_year2024` | Demand model for local hour 03: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h03_year2025` | Demand model for local hour 03: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_cdh` | Demand model for local hour 04: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_cdh2` | Demand model for local hour 04: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_cdh_prev24` | Demand model for local hour 04: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_cdh_prev24_2` | Demand model for local hour 04: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_cdh_x_dew` | Demand model for local hour 04: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_dew_point` | Demand model for local hour 04: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_holiday` | Demand model for local hour 04: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_intercept` | Demand model for local hour 04: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_month10` | Demand model for local hour 04: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_month6` | Demand model for local hour 04: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_month7` | Demand model for local hour 04: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_month8` | Demand model for local hour 04: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_month9` | Demand model for local hour 04: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_saturday` | Demand model for local hour 04: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_sunday` | Demand model for local hour 04: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_year2019` | Demand model for local hour 04: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_year2020` | Demand model for local hour 04: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_year2021` | Demand model for local hour 04: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_year2022` | Demand model for local hour 04: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_year2023` | Demand model for local hour 04: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_year2024` | Demand model for local hour 04: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h04_year2025` | Demand model for local hour 04: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_cdh` | Demand model for local hour 05: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_cdh2` | Demand model for local hour 05: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_cdh_prev24` | Demand model for local hour 05: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_cdh_prev24_2` | Demand model for local hour 05: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_cdh_x_dew` | Demand model for local hour 05: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_dew_point` | Demand model for local hour 05: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_holiday` | Demand model for local hour 05: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_intercept` | Demand model for local hour 05: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_month10` | Demand model for local hour 05: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_month6` | Demand model for local hour 05: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_month7` | Demand model for local hour 05: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_month8` | Demand model for local hour 05: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_month9` | Demand model for local hour 05: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_saturday` | Demand model for local hour 05: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_sunday` | Demand model for local hour 05: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_year2019` | Demand model for local hour 05: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_year2020` | Demand model for local hour 05: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_year2021` | Demand model for local hour 05: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_year2022` | Demand model for local hour 05: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_year2023` | Demand model for local hour 05: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_year2024` | Demand model for local hour 05: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h05_year2025` | Demand model for local hour 05: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_cdh` | Demand model for local hour 06: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_cdh2` | Demand model for local hour 06: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_cdh_prev24` | Demand model for local hour 06: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_cdh_prev24_2` | Demand model for local hour 06: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_cdh_x_dew` | Demand model for local hour 06: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_dew_point` | Demand model for local hour 06: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_holiday` | Demand model for local hour 06: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_intercept` | Demand model for local hour 06: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_month10` | Demand model for local hour 06: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_month6` | Demand model for local hour 06: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_month7` | Demand model for local hour 06: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_month8` | Demand model for local hour 06: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_month9` | Demand model for local hour 06: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_saturday` | Demand model for local hour 06: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_sunday` | Demand model for local hour 06: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_year2019` | Demand model for local hour 06: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_year2020` | Demand model for local hour 06: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_year2021` | Demand model for local hour 06: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_year2022` | Demand model for local hour 06: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_year2023` | Demand model for local hour 06: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_year2024` | Demand model for local hour 06: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h06_year2025` | Demand model for local hour 06: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_cdh` | Demand model for local hour 07: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_cdh2` | Demand model for local hour 07: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_cdh_prev24` | Demand model for local hour 07: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_cdh_prev24_2` | Demand model for local hour 07: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_cdh_x_dew` | Demand model for local hour 07: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_dew_point` | Demand model for local hour 07: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_holiday` | Demand model for local hour 07: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_intercept` | Demand model for local hour 07: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_month10` | Demand model for local hour 07: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_month6` | Demand model for local hour 07: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_month7` | Demand model for local hour 07: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_month8` | Demand model for local hour 07: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_month9` | Demand model for local hour 07: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_saturday` | Demand model for local hour 07: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_sunday` | Demand model for local hour 07: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_year2019` | Demand model for local hour 07: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_year2020` | Demand model for local hour 07: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_year2021` | Demand model for local hour 07: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_year2022` | Demand model for local hour 07: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_year2023` | Demand model for local hour 07: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_year2024` | Demand model for local hour 07: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h07_year2025` | Demand model for local hour 07: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_cdh` | Demand model for local hour 08: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_cdh2` | Demand model for local hour 08: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_cdh_prev24` | Demand model for local hour 08: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_cdh_prev24_2` | Demand model for local hour 08: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_cdh_x_dew` | Demand model for local hour 08: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_dew_point` | Demand model for local hour 08: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_holiday` | Demand model for local hour 08: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_intercept` | Demand model for local hour 08: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_month10` | Demand model for local hour 08: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_month6` | Demand model for local hour 08: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_month7` | Demand model for local hour 08: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_month8` | Demand model for local hour 08: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_month9` | Demand model for local hour 08: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_saturday` | Demand model for local hour 08: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_sunday` | Demand model for local hour 08: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_year2019` | Demand model for local hour 08: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_year2020` | Demand model for local hour 08: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_year2021` | Demand model for local hour 08: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_year2022` | Demand model for local hour 08: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_year2023` | Demand model for local hour 08: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_year2024` | Demand model for local hour 08: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h08_year2025` | Demand model for local hour 08: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_cdh` | Demand model for local hour 09: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_cdh2` | Demand model for local hour 09: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_cdh_prev24` | Demand model for local hour 09: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_cdh_prev24_2` | Demand model for local hour 09: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_cdh_x_dew` | Demand model for local hour 09: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_dew_point` | Demand model for local hour 09: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_holiday` | Demand model for local hour 09: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_intercept` | Demand model for local hour 09: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_month10` | Demand model for local hour 09: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_month6` | Demand model for local hour 09: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_month7` | Demand model for local hour 09: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_month8` | Demand model for local hour 09: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_month9` | Demand model for local hour 09: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_saturday` | Demand model for local hour 09: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_sunday` | Demand model for local hour 09: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_year2019` | Demand model for local hour 09: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_year2020` | Demand model for local hour 09: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_year2021` | Demand model for local hour 09: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_year2022` | Demand model for local hour 09: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_year2023` | Demand model for local hour 09: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_year2024` | Demand model for local hour 09: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h09_year2025` | Demand model for local hour 09: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_cdh` | Demand model for local hour 10: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_cdh2` | Demand model for local hour 10: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_cdh_prev24` | Demand model for local hour 10: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_cdh_prev24_2` | Demand model for local hour 10: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_cdh_x_dew` | Demand model for local hour 10: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_dew_point` | Demand model for local hour 10: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_holiday` | Demand model for local hour 10: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_intercept` | Demand model for local hour 10: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_month10` | Demand model for local hour 10: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_month6` | Demand model for local hour 10: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_month7` | Demand model for local hour 10: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_month8` | Demand model for local hour 10: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_month9` | Demand model for local hour 10: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_saturday` | Demand model for local hour 10: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_sunday` | Demand model for local hour 10: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_year2019` | Demand model for local hour 10: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_year2020` | Demand model for local hour 10: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_year2021` | Demand model for local hour 10: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_year2022` | Demand model for local hour 10: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_year2023` | Demand model for local hour 10: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_year2024` | Demand model for local hour 10: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h10_year2025` | Demand model for local hour 10: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_cdh` | Demand model for local hour 11: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_cdh2` | Demand model for local hour 11: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_cdh_prev24` | Demand model for local hour 11: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_cdh_prev24_2` | Demand model for local hour 11: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_cdh_x_dew` | Demand model for local hour 11: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_dew_point` | Demand model for local hour 11: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_holiday` | Demand model for local hour 11: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_intercept` | Demand model for local hour 11: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_month10` | Demand model for local hour 11: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_month6` | Demand model for local hour 11: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_month7` | Demand model for local hour 11: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_month8` | Demand model for local hour 11: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_month9` | Demand model for local hour 11: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_saturday` | Demand model for local hour 11: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_sunday` | Demand model for local hour 11: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_year2019` | Demand model for local hour 11: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_year2020` | Demand model for local hour 11: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_year2021` | Demand model for local hour 11: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_year2022` | Demand model for local hour 11: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_year2023` | Demand model for local hour 11: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_year2024` | Demand model for local hour 11: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h11_year2025` | Demand model for local hour 11: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_cdh` | Demand model for local hour 12: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_cdh2` | Demand model for local hour 12: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_cdh_prev24` | Demand model for local hour 12: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_cdh_prev24_2` | Demand model for local hour 12: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_cdh_x_dew` | Demand model for local hour 12: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_dew_point` | Demand model for local hour 12: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_holiday` | Demand model for local hour 12: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_intercept` | Demand model for local hour 12: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_month10` | Demand model for local hour 12: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_month6` | Demand model for local hour 12: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_month7` | Demand model for local hour 12: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_month8` | Demand model for local hour 12: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_month9` | Demand model for local hour 12: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_saturday` | Demand model for local hour 12: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_sunday` | Demand model for local hour 12: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_year2019` | Demand model for local hour 12: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_year2020` | Demand model for local hour 12: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_year2021` | Demand model for local hour 12: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_year2022` | Demand model for local hour 12: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_year2023` | Demand model for local hour 12: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_year2024` | Demand model for local hour 12: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h12_year2025` | Demand model for local hour 12: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_cdh` | Demand model for local hour 13: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_cdh2` | Demand model for local hour 13: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_cdh_prev24` | Demand model for local hour 13: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_cdh_prev24_2` | Demand model for local hour 13: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_cdh_x_dew` | Demand model for local hour 13: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_dew_point` | Demand model for local hour 13: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_holiday` | Demand model for local hour 13: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_intercept` | Demand model for local hour 13: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_month10` | Demand model for local hour 13: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_month6` | Demand model for local hour 13: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_month7` | Demand model for local hour 13: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_month8` | Demand model for local hour 13: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_month9` | Demand model for local hour 13: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_saturday` | Demand model for local hour 13: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_sunday` | Demand model for local hour 13: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_year2019` | Demand model for local hour 13: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_year2020` | Demand model for local hour 13: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_year2021` | Demand model for local hour 13: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_year2022` | Demand model for local hour 13: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_year2023` | Demand model for local hour 13: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_year2024` | Demand model for local hour 13: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h13_year2025` | Demand model for local hour 13: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_cdh` | Demand model for local hour 14: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_cdh2` | Demand model for local hour 14: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_cdh_prev24` | Demand model for local hour 14: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_cdh_prev24_2` | Demand model for local hour 14: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_cdh_x_dew` | Demand model for local hour 14: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_dew_point` | Demand model for local hour 14: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_holiday` | Demand model for local hour 14: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_intercept` | Demand model for local hour 14: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_month10` | Demand model for local hour 14: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_month6` | Demand model for local hour 14: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_month7` | Demand model for local hour 14: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_month8` | Demand model for local hour 14: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_month9` | Demand model for local hour 14: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_saturday` | Demand model for local hour 14: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_sunday` | Demand model for local hour 14: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_year2019` | Demand model for local hour 14: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_year2020` | Demand model for local hour 14: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_year2021` | Demand model for local hour 14: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_year2022` | Demand model for local hour 14: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_year2023` | Demand model for local hour 14: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_year2024` | Demand model for local hour 14: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h14_year2025` | Demand model for local hour 14: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_cdh` | Demand model for local hour 15: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_cdh2` | Demand model for local hour 15: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_cdh_prev24` | Demand model for local hour 15: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_cdh_prev24_2` | Demand model for local hour 15: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_cdh_x_dew` | Demand model for local hour 15: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_dew_point` | Demand model for local hour 15: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_holiday` | Demand model for local hour 15: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_intercept` | Demand model for local hour 15: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_month10` | Demand model for local hour 15: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_month6` | Demand model for local hour 15: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_month7` | Demand model for local hour 15: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_month8` | Demand model for local hour 15: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_month9` | Demand model for local hour 15: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_saturday` | Demand model for local hour 15: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_sunday` | Demand model for local hour 15: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_year2019` | Demand model for local hour 15: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_year2020` | Demand model for local hour 15: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_year2021` | Demand model for local hour 15: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_year2022` | Demand model for local hour 15: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_year2023` | Demand model for local hour 15: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_year2024` | Demand model for local hour 15: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h15_year2025` | Demand model for local hour 15: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_cdh` | Demand model for local hour 16: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_cdh2` | Demand model for local hour 16: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_cdh_prev24` | Demand model for local hour 16: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_cdh_prev24_2` | Demand model for local hour 16: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_cdh_x_dew` | Demand model for local hour 16: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_dew_point` | Demand model for local hour 16: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_holiday` | Demand model for local hour 16: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_intercept` | Demand model for local hour 16: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_month10` | Demand model for local hour 16: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_month6` | Demand model for local hour 16: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_month7` | Demand model for local hour 16: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_month8` | Demand model for local hour 16: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_month9` | Demand model for local hour 16: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_saturday` | Demand model for local hour 16: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_sunday` | Demand model for local hour 16: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_year2019` | Demand model for local hour 16: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_year2020` | Demand model for local hour 16: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_year2021` | Demand model for local hour 16: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_year2022` | Demand model for local hour 16: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_year2023` | Demand model for local hour 16: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_year2024` | Demand model for local hour 16: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h16_year2025` | Demand model for local hour 16: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_cdh` | Demand model for local hour 17: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_cdh2` | Demand model for local hour 17: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_cdh_prev24` | Demand model for local hour 17: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_cdh_prev24_2` | Demand model for local hour 17: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_cdh_x_dew` | Demand model for local hour 17: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_dew_point` | Demand model for local hour 17: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_holiday` | Demand model for local hour 17: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_intercept` | Demand model for local hour 17: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_month10` | Demand model for local hour 17: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_month6` | Demand model for local hour 17: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_month7` | Demand model for local hour 17: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_month8` | Demand model for local hour 17: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_month9` | Demand model for local hour 17: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_saturday` | Demand model for local hour 17: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_sunday` | Demand model for local hour 17: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_year2019` | Demand model for local hour 17: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_year2020` | Demand model for local hour 17: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_year2021` | Demand model for local hour 17: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_year2022` | Demand model for local hour 17: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_year2023` | Demand model for local hour 17: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_year2024` | Demand model for local hour 17: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h17_year2025` | Demand model for local hour 17: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_cdh` | Demand model for local hour 18: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_cdh2` | Demand model for local hour 18: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_cdh_prev24` | Demand model for local hour 18: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_cdh_prev24_2` | Demand model for local hour 18: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_cdh_x_dew` | Demand model for local hour 18: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_dew_point` | Demand model for local hour 18: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_holiday` | Demand model for local hour 18: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_intercept` | Demand model for local hour 18: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_month10` | Demand model for local hour 18: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_month6` | Demand model for local hour 18: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_month7` | Demand model for local hour 18: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_month8` | Demand model for local hour 18: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_month9` | Demand model for local hour 18: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_saturday` | Demand model for local hour 18: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_sunday` | Demand model for local hour 18: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_year2019` | Demand model for local hour 18: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_year2020` | Demand model for local hour 18: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_year2021` | Demand model for local hour 18: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_year2022` | Demand model for local hour 18: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_year2023` | Demand model for local hour 18: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_year2024` | Demand model for local hour 18: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h18_year2025` | Demand model for local hour 18: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_cdh` | Demand model for local hour 19: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_cdh2` | Demand model for local hour 19: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_cdh_prev24` | Demand model for local hour 19: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_cdh_prev24_2` | Demand model for local hour 19: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_cdh_x_dew` | Demand model for local hour 19: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_dew_point` | Demand model for local hour 19: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_holiday` | Demand model for local hour 19: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_intercept` | Demand model for local hour 19: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_month10` | Demand model for local hour 19: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_month6` | Demand model for local hour 19: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_month7` | Demand model for local hour 19: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_month8` | Demand model for local hour 19: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_month9` | Demand model for local hour 19: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_saturday` | Demand model for local hour 19: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_sunday` | Demand model for local hour 19: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_year2019` | Demand model for local hour 19: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_year2020` | Demand model for local hour 19: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_year2021` | Demand model for local hour 19: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_year2022` | Demand model for local hour 19: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_year2023` | Demand model for local hour 19: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_year2024` | Demand model for local hour 19: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h19_year2025` | Demand model for local hour 19: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_cdh` | Demand model for local hour 20: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_cdh2` | Demand model for local hour 20: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_cdh_prev24` | Demand model for local hour 20: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_cdh_prev24_2` | Demand model for local hour 20: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_cdh_x_dew` | Demand model for local hour 20: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_dew_point` | Demand model for local hour 20: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_holiday` | Demand model for local hour 20: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_intercept` | Demand model for local hour 20: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_month10` | Demand model for local hour 20: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_month6` | Demand model for local hour 20: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_month7` | Demand model for local hour 20: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_month8` | Demand model for local hour 20: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_month9` | Demand model for local hour 20: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_saturday` | Demand model for local hour 20: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_sunday` | Demand model for local hour 20: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_year2019` | Demand model for local hour 20: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_year2020` | Demand model for local hour 20: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_year2021` | Demand model for local hour 20: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_year2022` | Demand model for local hour 20: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_year2023` | Demand model for local hour 20: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_year2024` | Demand model for local hour 20: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h20_year2025` | Demand model for local hour 20: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_cdh` | Demand model for local hour 21: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_cdh2` | Demand model for local hour 21: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_cdh_prev24` | Demand model for local hour 21: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_cdh_prev24_2` | Demand model for local hour 21: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_cdh_x_dew` | Demand model for local hour 21: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_dew_point` | Demand model for local hour 21: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_holiday` | Demand model for local hour 21: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_intercept` | Demand model for local hour 21: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_month10` | Demand model for local hour 21: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_month6` | Demand model for local hour 21: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_month7` | Demand model for local hour 21: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_month8` | Demand model for local hour 21: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_month9` | Demand model for local hour 21: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_saturday` | Demand model for local hour 21: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_sunday` | Demand model for local hour 21: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_year2019` | Demand model for local hour 21: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_year2020` | Demand model for local hour 21: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_year2021` | Demand model for local hour 21: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_year2022` | Demand model for local hour 21: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_year2023` | Demand model for local hour 21: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_year2024` | Demand model for local hour 21: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h21_year2025` | Demand model for local hour 21: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_cdh` | Demand model for local hour 22: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_cdh2` | Demand model for local hour 22: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_cdh_prev24` | Demand model for local hour 22: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_cdh_prev24_2` | Demand model for local hour 22: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_cdh_x_dew` | Demand model for local hour 22: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_dew_point` | Demand model for local hour 22: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_holiday` | Demand model for local hour 22: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_intercept` | Demand model for local hour 22: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_month10` | Demand model for local hour 22: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_month6` | Demand model for local hour 22: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_month7` | Demand model for local hour 22: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_month8` | Demand model for local hour 22: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_month9` | Demand model for local hour 22: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_saturday` | Demand model for local hour 22: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_sunday` | Demand model for local hour 22: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_year2019` | Demand model for local hour 22: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_year2020` | Demand model for local hour 22: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_year2021` | Demand model for local hour 22: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_year2022` | Demand model for local hour 22: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_year2023` | Demand model for local hour 22: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_year2024` | Demand model for local hour 22: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h22_year2025` | Demand model for local hour 22: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_cdh` | Demand model for local hour 23: coefficient of the cooling degree hour, max(T - 65 F, 0) of the weighted temperature in the hour (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_cdh2` | Demand model for local hour 23: coefficient of the cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_cdh_prev24` | Demand model for local hour 23: coefficient of the mean cooling degree hour over the 24 hours before (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_cdh_prev24_2` | Demand model for local hour 23: coefficient of the 24-hour mean cooling degree hour squared (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_cdh_x_dew` | Demand model for local hour 23: coefficient of the cooling degree hour times the dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_dew_point` | Demand model for local hour 23: coefficient of the weighted dew point (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_holiday` | Demand model for local hour 23: coefficient of a US federal holiday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_intercept` | Demand model for local hour 23: coefficient of the constant term (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_month10` | Demand model for local hour 23: coefficient of the month October, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_month6` | Demand model for local hour 23: coefficient of the month June, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_month7` | Demand model for local hour 23: coefficient of the month July, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_month8` | Demand model for local hour 23: coefficient of the month August, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_month9` | Demand model for local hour 23: coefficient of the month September, against May (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_saturday` | Demand model for local hour 23: coefficient of a Saturday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_sunday` | Demand model for local hour 23: coefficient of a Sunday (1, else 0) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_year2019` | Demand model for local hour 23: coefficient of the year 2019, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_year2020` | Demand model for local hour 23: coefficient of the year 2020, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_year2021` | Demand model for local hour 23: coefficient of the year 2021, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_year2022` | Demand model for local hour 23: coefficient of the year 2022, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_year2023` | Demand model for local hour 23: coefficient of the year 2023, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_year2024` | Demand model for local hour 23: coefficient of the year 2024, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `coef_h23_year2025` | Demand model for local hour 23: coefficient of the year 2025, against 2018 (the base) (MW per unit of the term; fitted on every non-alert day) | MW | 1 |
| `heldout_error_mw` | A held-out hot day's mean error in hours 16 to 20, actual less predicted | MW | 128 |
| `heldout_price_mean_usd_mwh` | Mean evening day-ahead price of the hottest non-alert days with a price | USD/MWh | 1 |
| `heldout_price_usd_mwh` | A held-out day's mean day-ahead price over local hours 16 to 20 (mean of SP15 and NP15) | USD/MWh | 41 |
| `heldout_temp_max_f` | A held-out day's highest population-weighted temperature | degF | 128 |
| `heldout_threshold_temp_f` | The population-weighted daily high from which a non-alert day is in the hottest tenth held out | degF | 1 |
| `insample_mape_pct` | The chosen model's mean absolute percentage error in sample, over the same evening hours of every training day | pct | 1 |
| `insample_rmse_mw` | The chosen model's root mean square error in sample, over the same evening hours of every training day | MW | 1 |
| `oos_bias_mw` | Mean error on the held-out hottest tenth of non-alert days, hours 16:00 to 21:00, actual less predicted (negative: the model over-predicts) | MW | 1 |
| `oos_days` | Held-out hot days in the out-of-sample check | count | 1 |
| `oos_folds` | Folds of the out-of-sample check | count | 1 |
| `oos_hours` | Held-out hours in the out-of-sample check | count | 1 |
| `oos_mae_mw` | Mean absolute error on the held-out hot days, evening hours | MW | 1 |
| `oos_mape_pct` | Mean absolute percentage error on the held-out hot days, evening hours | pct | 1 |
| `oos_rmse_mw` | Root mean square error on the held-out hot days, evening hours | MW | 1 |
| `pooled_days` | Alert days pooled | count | 1 |
| `pooled_hours` | Alert hours pooled | count | 1 |
| `pooled_reduction_mw` | Pooled cut: mean over every alert hour of every alert day of predicted less actual demand (positive: a cut) | MW | 1 |
| `pooled_reduction_mw_hi` | Upper end of the 90 percent interval of the pooled cut | MW | 1 |
| `pooled_reduction_mw_lo` | Lower end of the 90 percent interval of the pooled cut | MW | 1 |
| `pooled_reduction_mw_net_of_bias` | The pooled cut plus the model's out-of-sample bias on hot days | MW | 1 |
| `pooled_reduction_mwh` | The pooled cut summed over every alert hour | MWh | 1 |
| `pooled_reduction_mwh_hi` | Upper end of the 90 percent interval of the pooled MWh | MWh | 1 |
| `pooled_reduction_mwh_lo` | Lower end of the 90 percent interval of the pooled MWh | MWh | 1 |
| `pooled_reduction_pct` | The pooled cut as a percent of predicted demand in the alert hours | pct | 1 |
| `pooled_value_hours` | Alert hours with a day-ahead price | count | 1 |
| `pooled_value_usd` | Value of the cut at the day-ahead price over the alert hours with a price (a wholesale lower bound) | USD | 1 |
| `pooled_value_usd_hi` | Upper end of the 90 percent interval of the pooled value | USD | 1 |
| `pooled_value_usd_lo` | Lower end of the 90 percent interval of the pooled value | USD | 1 |
| `station_weight_FAT` | Weight of Fresno airport (FAT) in the population-weighted weather | ratio | 1 |
| `station_weight_LAX` | Weight of Los Angeles airport (LAX) in the population-weighted weather | ratio | 1 |
| `station_weight_SAC` | Weight of Sacramento airport (SAC) in the population-weighted weather | ratio | 1 |
| `train_days` | Training days: the complete non-alert days the model is fitted on | count | 1 |
| `variant_base_cdh_dew_oos_bias_mw` | Out-of-sample bias on hot days of the specification base_cdh_dew (base plus CDH times dew point) | MW | 1 |
| `variant_base_cdh_dew_oos_rmse_mw` | Out-of-sample root mean square error on hot days of the specification base_cdh_dew | MW | 1 |
| `variant_base_cdh_dew_pooled_reduction_mw` | Pooled cut under the specification base_cdh_dew | MW | 1 |
| `variant_base_cdh_dew_pooled_reduction_mw_hi` | Upper end of the 90 percent interval of the pooled cut under base_cdh_dew | MW | 1 |
| `variant_base_cdh_dew_pooled_reduction_mw_lo` | Lower end of the 90 percent interval of the pooled cut under base_cdh_dew | MW | 1 |
| `variant_base_oos_bias_mw` | Out-of-sample bias on hot days of the specification base (minimal plus the 24-hour cooling degree mean and the dew point) | MW | 1 |
| `variant_base_oos_rmse_mw` | Out-of-sample root mean square error on hot days of the specification base | MW | 1 |
| `variant_base_pooled_reduction_mw` | Pooled cut under the specification base | MW | 1 |
| `variant_base_pooled_reduction_mw_hi` | Upper end of the 90 percent interval of the pooled cut under base | MW | 1 |
| `variant_base_pooled_reduction_mw_lo` | Lower end of the 90 percent interval of the pooled cut under base | MW | 1 |
| `variant_base_prev24sq_oos_bias_mw` | Out-of-sample bias on hot days of the specification base_prev24sq (base plus the 24-hour cooling degree mean squared) | MW | 1 |
| `variant_base_prev24sq_oos_rmse_mw` | Out-of-sample root mean square error on hot days of the specification base_prev24sq | MW | 1 |
| `variant_base_prev24sq_pooled_reduction_mw` | Pooled cut under the specification base_prev24sq | MW | 1 |
| `variant_base_prev24sq_pooled_reduction_mw_hi` | Upper end of the 90 percent interval of the pooled cut under base_prev24sq | MW | 1 |
| `variant_base_prev24sq_pooled_reduction_mw_lo` | Lower end of the 90 percent interval of the pooled cut under base_prev24sq | MW | 1 |
| `variant_chosen_oos_bias_mw` | Out-of-sample bias on hot days of the chosen specification (every term) | MW | 1 |
| `variant_chosen_oos_rmse_mw` | Out-of-sample root mean square error on hot days of the chosen specification | MW | 1 |
| `variant_chosen_pooled_reduction_mw` | Pooled cut under the chosen specification | MW | 1 |
| `variant_chosen_pooled_reduction_mw_hi` | Upper end of the 90 percent interval of the pooled cut under the chosen specification | MW | 1 |
| `variant_chosen_pooled_reduction_mw_lo` | Lower end of the 90 percent interval of the pooled cut under the chosen specification | MW | 1 |
| `variant_minimal_oos_bias_mw` | Out-of-sample bias on hot days of the specification minimal (cooling degree hours, their square and the calendar) | MW | 1 |
| `variant_minimal_oos_rmse_mw` | Out-of-sample root mean square error on hot days of the specification minimal | MW | 1 |
| `variant_minimal_pooled_reduction_mw` | Pooled cut under the specification minimal | MW | 1 |
| `variant_minimal_pooled_reduction_mw_hi` | Upper end of the 90 percent interval of the pooled cut under minimal | MW | 1 |
| `variant_minimal_pooled_reduction_mw_lo` | Lower end of the 90 percent interval of the pooled cut under minimal | MW | 1 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/flex_alert_model.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
