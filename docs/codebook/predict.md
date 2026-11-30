# Codebook: predict

Drawn from `warehouse/metadata/variables/` by `warehouse/codebook/build_docs.py`; never written by hand. The column names many tables share (`ts_utc`, `value`, `entity` and the others) are defined once in [`_shared.yaml`](../../warehouse/metadata/variables/_shared.yaml) and in the [index](README.md).

**What the family holds.** 2 public tables (2 series; tiers: 2 derived); 2 documented in full.

- [`predict_demand_backtest`](#predict_demand_backtest): One place's ERW forecast of demand for one UTC hour, by one method, as the walk-forward backtest makes it: nothing known after the making time is read (a model's output, not a published figure).
- [`predict_price_backtest`](#predict_price_backtest): One hub's ERW forecast of the hourly day-ahead price for one UTC hour, as the walk-forward backtest makes it: nothing known after the making time is read (a model's output, not a published figure).

### `predict_demand_backtest`

One place's ERW forecast of demand for one UTC hour, by one method, as the walk-forward backtest makes it: nothing known after the making time is read (a model's output, not a published figure).

Shape: series. Keys: `entity`, `variable`, `ts_utc`. License: public; tier: derived. Rows read on 2026-11-30: 2224009.

- **Time:** ts_utc is the forecast hour's start (UTC); vintage is the hour the forecast is taken as made.
- **Revisions:** One row per place, variable and hour; vintage is the walk-forward's making time. Rewritten whole each run, the last 730 days before the newest hour.
- **Source:** erw:predict the ERW's own forecast, from public EIA-930 demand and the operators' public hub prices (https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict.md)
- **Method note:** [`docs/methods/predict.md`](../methods/predict.md)
- **Cite as:** Energy Research Warehouse (ERW), derived. The ERW forecast of hourly demand and of day-ahead hub prices (warehouse/predict/). Via the Energy Research Warehouse (ERW), table `predict_demand_backtest`.

| Column | Label | Unit | Type | Values | Empty cells |
|---|---|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | text | for example eia930:AECI, eia930:AVA, eia930:AZPS; 64 distinct | 0 |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | text | see the variables below | 0 |
| `ts_utc` | The time of the observation, in UTC | none | utc time | 2024-11-29T08:00:00Z to 2026-11-29T07:00:00Z; more than 5000 distinct | 0 |
| `value` | The number observed, in the row's unit | the row's unit column | number | 7.2 to 270403.6; more than 5000 distinct | 0 |
| `unit` | The unit of the row's value | none | text | MW | 0 |
| `freq` | How long the interval of the row is | none | text | PT1H | 0 |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | text | erw:predict | 0 |
| `source_url` | The address of the exact document the row was read from | none | text | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict.md | 0 |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | utc time | 2026-11-30T08:29:23Z | 0 |
| `vintage` | When the publisher published the document the value came from, in UTC | none | utc time | 2024-11-28T20:00:00Z to 2026-11-27T20:00:00Z; 730 distinct | 0 |
| `x_place` | The forecast's place on the page (region-<code> an EIA-930 region, ba-<code> a balancing authority) | none | text | for example ba-aeci, ba-ava, ba-azps; 64 distinct | 0 |
| `x_hub` | The hub whose price is forecast, when the row is a hub's; the place's main hub's rows leave it blank | none | empty | no cell holds a value | 2224009: blank for a place's main hub |
| `x_method` | The method that made the forecast (docs/methods/predict.md); the walk-forward backtest runs each | none | text | regression, regression_recent | 0 |
| `x_horizon_days` | Days from the last hour the forecast read to the target day | days | integer | 2 | 0 |
| `x_lo` | The low end of the forecast's range (docs/methods/predict.md) | MW | number | 6.5 to 255562.6; more than 5000 distinct | 0 |
| `x_hi` | The high end of the forecast's range | MW | number | 8.2 to 291351.2; more than 5000 distinct | 0 |

Variables (2):

| Variable | Label | Unit | Rows | First | Last |
|---|---|---|---|---|---|
| `demand_forecast_regression_mw` | The ERW's walk-forward forecast of hourly demand, MW, by the method the variable names | MW | 1113120 | 2024-11-29T08:00:00Z | 2026-11-29T07:00:00Z |
| `demand_forecast_regression_recent_mw` | The ERW's walk-forward forecast of hourly demand, MW, by the method the variable names | MW | 1110889 | 2024-11-29T08:00:00Z | 2026-11-29T07:00:00Z |

### `predict_price_backtest`

One hub's ERW forecast of the hourly day-ahead price for one UTC hour, as the walk-forward backtest makes it: nothing known after the making time is read (a model's output, not a published figure).

Shape: series. Keys: `entity`, `variable`, `ts_utc`. License: public; tier: derived. Rows read on 2026-11-30: 173576.

- **Time:** ts_utc is the forecast hour's start (UTC); vintage is the hour the forecast is taken as made.
- **Revisions:** One row per place, variable and hour; vintage is the walk-forward's making time. Rewritten whole each run, the last 730 days before the newest hour.
- **Source:** erw:predict the ERW's own forecast, from public EIA-930 demand and the operators' public hub prices (https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict_price.md)
- **Method note:** [`docs/methods/predict_price.md`](../methods/predict_price.md)
- **Cite as:** Energy Research Warehouse (ERW), derived. The ERW forecast of hourly demand and of day-ahead hub prices (warehouse/predict/). Via the Energy Research Warehouse (ERW), table `predict_price_backtest`.

| Column | Label | Unit | Type | Values | Empty cells |
|---|---|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | text | caiso:TH_NP15_GEN-APND, eia930:CAL, eia930:CENT, eia930:CISO, eia930:ERCO, eia930:SWPP, eia930:TEX, ercot:HB_HOUSTON, ercot:HB_SOUTH, ercot:HB_WEST | 0 |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | text | see the variables below | 0 |
| `ts_utc` | The time of the observation, in UTC | none | utc time | 2024-11-30T08:00:00Z to 2026-11-30T07:00:00Z; more than 5000 distinct | 0 |
| `value` | The number observed, in the row's unit | the row's unit column | number | -203.91 to 5917.64; more than 5000 distinct | 0 |
| `unit` | The unit of the row's value | none | text | USD/MWh | 0 |
| `freq` | How long the interval of the row is | none | text | PT1H | 0 |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | text | erw:predict | 0 |
| `source_url` | The address of the exact document the row was read from | none | text | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/predict_price.md | 0 |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | utc time | 2026-11-30T08:29:23Z | 0 |
| `vintage` | When the publisher published the document the value came from, in UTC | none | utc time | 2024-11-29T14:00:00Z to 2026-11-28T14:00:00Z; 730 distinct | 0 |
| `x_place` | The forecast's place on the page (region-<code> an EIA-930 region, ba-<code> a balancing authority) | none | text | ba-ciso, ba-erco, ba-swpp, hub-caiso-np15, hub-ercot-houston, hub-ercot-south, hub-ercot-west, region-cal, region-cent, region-tex | 0 |
| `x_hub` | The hub whose price is forecast, when the row is a hub's; the place's main hub's rows leave it blank | none | text | caiso:TH_NP15_GEN-APND, caiso:TH_SP15_GEN-APND, ercot:HB_HOUSTON, ercot:HB_NORTH, ercot:HB_SOUTH, ercot:HB_WEST, spp:SPPNORTH_HUB | 0 |
| `x_method` | The method that made the forecast (docs/methods/predict.md); the walk-forward backtest runs each | none | text | regression | 0 |
| `x_horizon_days` | Days from the last hour the forecast read to the target day | days | empty | no cell holds a value | 173576: never blank |
| `x_lo` | The low end of the forecast's range (docs/methods/predict.md) | USD/MWh | number | -287.96 to 5899.16; more than 5000 distinct | 120: blank when the method gives no range |
| `x_hi` | The high end of the forecast's range | USD/MWh | number | -150.83 to 5935.76; more than 5000 distinct | 120: blank when the method gives no range |

Variables (1):

| Variable | Label | Unit | Rows | First | Last |
|---|---|---|---|---|---|
| `lmp_dam_forecast_regression` | The ERW's walk-forward forecast of the hub's hourly day-ahead price, USD/MWh | USD/MWh | 173576 | 2024-11-30T08:00:00Z | 2026-11-30T07:00:00Z |

