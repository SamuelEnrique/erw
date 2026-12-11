# `predict_price_forecasts`

One place's ERW forecast of its grid hub's day-ahead price for one UTC hour of a target day, as the forecast was made on its day (a model's output, not a published figure).

| | |
|---|---|
| Shape | series ( family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the forecast hour's start (UTC); vintage is the hour the forecast was made; x_target_day is the place's local day. |
| Span | 2026-11-27T06:00:00Z to 2026-12-12T07:00:00Z (PT1H) |
| Rows | 816 in the staged file; 672 in coverage.csv; 816 in the Redivis draft |
| Checked | draft = file; file 816 rows against coverage 672 (coverage's run 2026-12-05T22:34:28Z, to 2026-12-07T07:00:00Z; the file's run 2026-12-10T23:46:28Z, to 2026-12-12T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-10T23:46:28Z to 2026-12-10T23:46:28Z (each row's retrieved_at); header: Retrieved: 20261210T234628Z (UTC) by warehouse/predict/predict_tables.py, from site/data/predict/ledger_price.csv (written by warehouse/predict/run.py) |
| Revisions | Every making kept, one row per vintage: the key is (entity, variable, ts_utc, vintage). The table is the whole ledger (site/data/predict/ledger_price.csv), rewritten from it each run; a forecast once made is never replaced. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | the ERW's own work |
| Source | Energy Research Warehouse (ERW), derived, The ERW forecast of hourly demand and of day-ahead hub prices (warehouse/predict/), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict.md |
| License | public (derived by the ERW from public data). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict_price.md |

## Cite

ERW. Via the Energy Research Warehouse (ERW), table `predict_price_forecasts`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. values: eia930:CAL, eia930:CENT, eia930:CISO, eia930:ERCO, eia930:SWPP, eia930:TEX (read 2026-11-27). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-27). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-11-27T06:00:00Z, latest 2026-11-28T07:00:00Z; 26 distinct values (read 2026-11-27). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 14.69, highest 70.21; 108 distinct values (read 2026-11-27). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-27). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-27). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: text. values: caiso, ercot, spp (read 2026-11-27). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: text. values: HB_NORTH, SPPNORTH_HUB, TH_SP15_GEN-APND (read 2026-11-27). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:predict (read 2026-11-27). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict_price.md (read 2026-11-27). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-26T23:35:24Z (read 2026-11-27). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2026-11-26T11:00:00Z (read 2026-11-27). |
| `x_place` | The forecast's place on the page (region-<code> an EIA-930 region, ba-<code> a balancing authority); market and node name its grid's hub | none | Type: text. values: ba-ciso, ba-erco, ba-swpp, region-cal, region-cent, region-tex (read 2026-11-27). An empty cell: never blank. |
| `x_method` | The method that made the forecast (warehouse/predict/predict_price.py; chosen by the backtest's rule) | none | Type: text. values: regression, yesterday (read 2026-11-27). An empty cell: never blank. |
| `x_horizon_days` | Days from the last hour of prices the forecast read to the target day | days | Unit: days. Type: integer. values: 2 (read 2026-11-27). An empty cell: never blank. |
| `x_inputs_through_utc` | The last hour of the hub's day-ahead price the forecast read (UTC) | none (an ISO 8601 UTC time) | Unit: none (an ISO 8601 UTC time). Type: utc time. values: 2026-11-26T05:00:00Z, 2026-11-26T07:00:00Z (read 2026-11-27). An empty cell: blank when the ledger did not record it. |
| `x_target_day` | The place's local day the forecast is for | none (a date) | Unit: none (a date). Type: date. values: 2026-11-27 (read 2026-11-27). An empty cell: never blank. |
| `x_local_hour` | The hour of the place's local day, 0 to 23 | hour | Unit: hour. Type: integer. values: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 (read 2026-11-27). An empty cell: never blank. |
| `x_lo` | The low end of the forecast's range (docs/methods/predict_price.md) | USD/MWh | Unit: USD/MWh. Type: number. lowest -2.01, highest 48.12; 108 distinct values (read 2026-11-27). An empty cell: blank when the method gives no range. |
| `x_hi` | The high end of the forecast's range | USD/MWh | Unit: USD/MWh. Type: number. lowest 27.57, highest 99.47; 115 distinct values (read 2026-11-27). An empty cell: blank when the method gives no range. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `lmp_dam_forecast` | The ERW's forecast of the hub's hourly day-ahead price, USD/MWh | USD/MWh | 816 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/predict_price_forecasts.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
