# `eia930_demand_weather`

One ISO balancing authority's value of one figure of demand growth with the weather taken out, for one local year.

| | |
|---|---|
| Shape | series (eia930 family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the local year at 00:00:00Z (freq P1Y); x_at is a peak hour's start, UTC. |
| Span | 2019-01-01T00:00:00Z to 2026-01-01T00:00:00Z (P1Y) |
| Rows | 1,057 in the staged file; 1,057 in coverage.csv; 1,057 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-07T19:41:09Z to 2026-12-07T19:41:09Z (each row's retrieved_at); header: Retrieved: 20261207T194106Z (UTC) by warehouse/derived/demand_weather.py |
| Revisions | Rebuilt whole by each run of the builder, so a figure a later run no longer holds leaves the table; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; count; pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, ERW derived table, demand growth with the weather taken out (docs/methods/demand_weather.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/demand_weather.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/demand_weather.md |

## Cite

Energy Research Warehouse (ERW), derived. ERW derived table, demand growth with the weather taken out (docs/methods/demand_weather.md). Via the Energy Research Warehouse (ERW), table `eia930_demand_weather`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<BA>, the seven ISO balancing authorities. Type: text. values: eia930:CISO, eia930:ERCO, eia930:ISNE, eia930:MISO, eia930:NYIS, eia930:PJM, eia930:SWPP (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z, 2026-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -37.843, highest 166462.8; 849 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US, US-CA, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:demand_weather (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/demand_weather.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-17T04:00:33Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Type: text. values: ciso, erco, isne, miso, nyis, pjm, swpp (read 2026-11-20). |
| `x_finding` | yes when the unexplained growth is larger than its uncertainty (and a peak's hour lay within the weather the fit saw), no when not, beyond when the peak's hour was hotter or colder than any hour the fit was made on | none | Type: text. values: beyond, no, yes (read 2026-11-20). An empty cell: Empty on every row but <figure>_unexplained_pct. |
| `x_window` | The window the figure is over: the year, the season (a peak), 1 January to MM-DD (the newest year), or left out of the fit (a holdout row) | none | Type: text. values: 1 January to 11-06, left out of the fit, the season, the year (read 2026-11-20). An empty cell: Empty on the fit_ rows. |
| `x_at` | The peak hour's start, UTC | none | Type: utc time. earliest 2021-12-15T02:00:00Z, latest 2026-09-10T00:00:00Z; 59 distinct values (read 2026-11-20). An empty cell: Not a peak figure, or a holdout or fit row. |
| `x_used` | The hours used for the figure (days for the overnight minimum) | count | Unit: count. Type: integer. lowest 305, highest 8760; 67 distinct values (read 2026-11-20). An empty cell: Empty on the holdout and fit rows. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `energy_base_mw` | Energy (the mean of the year's hours): the mean of 2019 to 2021 | MW | 35 |
| `energy_expected_mw` | Energy (the mean of the year's hours): the fit's expectation: the customers of 2019 to 2021 in that year's weather | MW | 35 |
| `energy_growth_pct` | Energy (the mean of the year's hours): growth on the 2019 to 2021 base, percent | pct | 35 |
| `energy_holdout_unexplained_pct` | Energy (the mean of the year's hours): on a row of 2019 to 2021, the unexplained growth of that year when it is left out of the fit, percent | pct | 21 |
| `energy_mw` | Energy (the mean of the year's hours): metered, MW | MW | 35 |
| `energy_uncertainty_pct` | Energy (the mean of the year's hours): uncertainty: the largest miss of the years left out of the fit in turn (for a peak, never under the fit's error on one hour left out) | pct | 35 |
| `energy_unexplained_pct` | Energy (the mean of the year's hours): growth less the part the weather explains, percent (x_finding says whether it is a finding) | pct | 35 |
| `energy_weather_pct` | Energy (the mean of the year's hours): the growth the weather explains, percent | pct | 35 |
| `fit_hours` | The hours the fit (2019 to 2021) was made on (on the 2019 row) | count | 7 |
| `fit_in_sample_error_pct` | The fit's mean absolute percent error on the hours it was made on | pct | 7 |
| `fit_left_out_daily_error_pct` | The fit's mean absolute percent error on the daily means of the hours left out | pct | 7 |
| `fit_left_out_error_pct` | The fit's mean absolute percent error on an hour of a year left out | pct | 7 |
| `overnight_min_base_mw` | Overnight minimum (the mean over the year's days of the lowest hour from midnight to 6 am, local): the mean of 2019 to 2021 | MW | 33 |
| `overnight_min_expected_mw` | Overnight minimum (the mean over the year's days of the lowest hour from midnight to 6 am, local): the fit's expectation: the customers of 2019 to 2021 in that year's weather | MW | 33 |
| `overnight_min_growth_pct` | Overnight minimum (the mean over the year's days of the lowest hour from midnight to 6 am, local): growth on the 2019 to 2021 base, percent | pct | 33 |
| `overnight_min_holdout_unexplained_pct` | Overnight minimum (the mean over the year's days of the lowest hour from midnight to 6 am, local): on a row of 2019 to 2021, the unexplained growth of that year when it is left out of the fit, percent | pct | 21 |
| `overnight_min_mw` | Overnight minimum (the mean over the year's days of the lowest hour from midnight to 6 am, local): metered, MW | MW | 33 |
| `overnight_min_uncertainty_pct` | Overnight minimum (the mean over the year's days of the lowest hour from midnight to 6 am, local): uncertainty: the largest miss of the years left out of the fit in turn (for a peak, never under the fit's error on one hour left out) | pct | 33 |
| `overnight_min_unexplained_pct` | Overnight minimum (the mean over the year's days of the lowest hour from midnight to 6 am, local): growth less the part the weather explains, percent (x_finding says whether it is a finding) | pct | 33 |
| `overnight_min_weather_pct` | Overnight minimum (the mean over the year's days of the lowest hour from midnight to 6 am, local): the growth the weather explains, percent | pct | 33 |
| `summer_peak_base_mw` | Summer peak (the highest hour of June to September): the mean of 2019 to 2021 | MW | 34 |
| `summer_peak_expected_mw` | Summer peak (the highest hour of June to September): the fit's expectation: the customers of 2019 to 2021 in that year's weather | MW | 34 |
| `summer_peak_growth_pct` | Summer peak (the highest hour of June to September): growth on the 2019 to 2021 base, percent | pct | 34 |
| `summer_peak_holdout_unexplained_pct` | Summer peak (the highest hour of June to September): on a row of 2019 to 2021, the unexplained growth of that year when it is left out of the fit, percent | pct | 21 |
| `summer_peak_mw` | Summer peak (the highest hour of June to September): metered, MW | MW | 34 |
| `summer_peak_uncertainty_pct` | Summer peak (the highest hour of June to September): uncertainty: the largest miss of the years left out of the fit in turn (for a peak, never under the fit's error on one hour left out) | pct | 34 |
| `summer_peak_unexplained_pct` | Summer peak (the highest hour of June to September): growth less the part the weather explains, percent (x_finding says whether it is a finding) | pct | 34 |
| `summer_peak_weather_pct` | Summer peak (the highest hour of June to September): the growth the weather explains, percent | pct | 34 |
| `winter_peak_base_mw` | Winter peak (the highest hour of December of the year before to February): the mean of 2019 to 2021 | MW | 34 |
| `winter_peak_expected_mw` | Winter peak (the highest hour of December of the year before to February): the fit's expectation: the customers of 2019 to 2021 in that year's weather | MW | 34 |
| `winter_peak_growth_pct` | Winter peak (the highest hour of December of the year before to February): growth on the 2019 to 2021 base, percent | pct | 34 |
| `winter_peak_holdout_unexplained_pct` | Winter peak (the highest hour of December of the year before to February): on a row of 2019 to 2021, the unexplained growth of that year when it is left out of the fit, percent | pct | 14 |
| `winter_peak_mw` | Winter peak (the highest hour of December of the year before to February): metered, MW | MW | 34 |
| `winter_peak_uncertainty_pct` | Winter peak (the highest hour of December of the year before to February): uncertainty: the largest miss of the years left out of the fit in turn (for a peak, never under the fit's error on one hour left out) | pct | 34 |
| `winter_peak_unexplained_pct` | Winter peak (the highest hour of December of the year before to February): growth less the part the weather explains, percent (x_finding says whether it is a finding) | pct | 34 |
| `winter_peak_weather_pct` | Winter peak (the highest hour of December of the year before to February): the growth the weather explains, percent | pct | 34 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_demand_weather.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
