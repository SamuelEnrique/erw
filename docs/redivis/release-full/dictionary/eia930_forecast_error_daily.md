# `eia930_forecast_error_daily`

One balancing authority's or region's day-ahead demand forecast against the demand that came, over one whole local day, July 2018 on.

| | |
|---|---|
| Shape | series (eia930 family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the local day at 00:00:00Z (x_tz its zone), a label; only whole days (23, 24 or 25 hours). |
| Span | 2018-07-01T00:00:00Z to 2026-12-10T00:00:00Z (P1D) |
| Rows | 197,269 in the staged file; 196,518 in coverage.csv; 197,269 in the Redivis draft |
| Checked | draft = file; file 197,269 rows against coverage 196,518 (coverage's run unrecorded, to 2026-11-28T00:00:00Z; the file's run 2026-12-11T19:16:01Z, to 2026-12-10T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | n/a to n/a (each row's retrieved_at); header: n/a |
| Revisions | One build, rebuilt whole by each run of the builder; no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, The day-ahead demand forecast beside the demand that came, every balancing authority and region (docs/methods/forecast_error.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast_error.md |
| License | public (derived by the ERW from U.S. Energy Information Administration data, Form EIA-930). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast_error.md |

## Cite

Energy Research Warehouse (ERW), derived. The day-ahead demand forecast beside the demand that came, every balancing authority and region (docs/methods/forecast_error.md). Via the Energy Research Warehouse (ERW), table `eia930_forecast_error_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<code>, a balancing authority or a region. Type: text. for example eia930:AEC, eia930:AECI, eia930:AVA; 71 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T00:00:00Z, latest 2026-11-18T00:00:00Z; 3063 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 177.002; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:forecast_error (read 2026-11-20). |
| `x_level` | ba for a balancing authority, region for a sum over its demand-filing authorities | none | Type: text. values: ba, region (read 2026-11-20). An empty cell: never empty. |
| `x_tz` | The time zone of the local day (IANA name) | none | Type: text. values: America/Chicago, America/Denver, America/Los_Angeles, America/New_York, America/Phoenix (read 2026-11-20). An empty cell: never empty. |
| `x_hours` | The hours of the day (23, 24 or 25: only whole days) | hour count | Unit: hour count. Type: integer. values: 23, 24, 25 (read 2026-11-20). An empty cell: never empty. |
| `x_bias_mw` | The mean over the day's hours of forecast less demand | MW | Unit: MW. Type: number. lowest -11739.7, highest 21605.6; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_mae_mw` | The mean absolute miss over the day's hours | MW | Unit: MW. Type: number. lowest 0.0, highest 21605.6; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_peak_forecast_mw` | The day's highest hourly forecast | MW | Unit: MW. Type: integer. lowest 23, highest 165557; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_peak_demand_mw` | The day's highest hourly demand | MW | Unit: MW. Type: integer. lowest 24, highest 224345; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_peak_miss_pct` | The peak forecast less the peak demand, as a percent of the peak demand | pct | Unit: pct. Type: number. lowest -65.02, highest 158.592; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_forecast_ape_pct` | The mean over the day's hours of the absolute miss (forecast less demand) over the demand, percent | pct | 197,269 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_forecast_error_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
