# `predict_demand_backtest`

One place's ERW forecast of demand for one UTC hour, by one method, as the walk-forward backtest makes it: nothing known after the making time is read (a model's output, not a published figure).

| | |
|---|---|
| Shape | series (predict family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the forecast hour's start (UTC); vintage is the hour the forecast is taken as made. |
| Span | 2024-12-10T08:00:00Z to 2026-12-10T07:00:00Z (PT1H) |
| Rows | 2,223,350 in the staged file; 2,223,647 in coverage.csv; 2,223,350 in the Redivis draft |
| Checked | draft = file; file 2,223,350 rows against coverage 2,223,647 (coverage's run 2026-12-05T22:34:59Z, to 2026-12-05T07:00:00Z; the file's run 2026-12-10T23:47:02Z, to 2026-12-10T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-30T08:29:23Z to 2026-12-10T23:47:02Z (each row's retrieved_at); header: Retrieved: 20261210T234702Z (UTC) by warehouse/predict/predict_backtest_tables.py, from runs/predict_out/predict_demand_backtest.csv (written by warehouse/predict/run.py and price_hubs.py in the data machine's daily run) |
| Revisions | One row per place, variable and hour; vintage is the walk-forward's making time. Rewritten whole each run, the last 730 days before the newest hour. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | the ERW's own work |
| Source | Energy Research Warehouse (ERW), derived, The ERW forecast of hourly demand and of day-ahead hub prices (warehouse/predict/), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict.md |
| License | public (derived by the ERW from public data). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict.md |

## Cite

Energy Research Warehouse (ERW), derived. The ERW forecast of hourly demand and of day-ahead hub prices (warehouse/predict/). Via the Energy Research Warehouse (ERW), table `predict_demand_backtest`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. for example eia930:AECI, eia930:AVA, eia930:AZPS; 64 distinct values (read 2026-11-30). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-30). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2024-11-29T08:00:00Z, latest 2026-11-29T07:00:00Z; more than 5000 distinct values (read 2026-11-30). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 7.2, highest 270403.6; more than 5000 distinct values (read 2026-11-30). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-30). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-30). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:predict (read 2026-11-30). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict.md (read 2026-11-30). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-30T08:29:23Z (read 2026-11-30). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. earliest 2024-11-28T20:00:00Z, latest 2026-11-27T20:00:00Z; 730 distinct values (read 2026-11-30). |
| `x_place` | The forecast's place on the page (region-<code> an EIA-930 region, ba-<code> a balancing authority) | none | Type: text. for example ba-aeci, ba-ava, ba-azps; 64 distinct values (read 2026-11-30). An empty cell: never blank. |
| `x_hub` | The hub whose price is forecast, when the row is a hub's; the place's main hub's rows leave it blank | none | Type: empty. no cell holds a value (read 2026-11-30). An empty cell: blank for a place's main hub. |
| `x_method` | The method that made the forecast (docs/methods/predict.md); the walk-forward backtest runs each | none | Type: text. values: regression, regression_recent (read 2026-11-30). An empty cell: never blank. |
| `x_horizon_days` | Days from the last hour the forecast read to the target day | days | Unit: days. Type: integer. values: 2 (read 2026-11-30). An empty cell: never blank. |
| `x_lo` | The low end of the forecast's range (docs/methods/predict.md) | MW | Unit: MW. Type: number. lowest 6.5, highest 255562.6; more than 5000 distinct values (read 2026-11-30). An empty cell: blank when the method gives no range. |
| `x_hi` | The high end of the forecast's range | MW | Unit: MW. Type: number. lowest 8.2, highest 291351.2; more than 5000 distinct values (read 2026-11-30). An empty cell: blank when the method gives no range. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_forecast_regression_mw` | The ERW's walk-forward forecast of hourly demand, MW, by the method the variable names | MW | 1,112,829 |
| `demand_forecast_regression_recent_mw` | The ERW's walk-forward forecast of hourly demand, MW, by the method the variable names | MW | 1,110,521 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/predict_demand_backtest.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
