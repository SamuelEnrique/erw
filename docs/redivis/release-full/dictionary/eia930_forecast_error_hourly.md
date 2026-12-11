# `eia930_forecast_error_hourly`

One balancing authority's or region's day-ahead demand forecast beside the demand that came, in one hour, July 2018 on.

| | |
|---|---|
| Shape | series (eia930 family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start, UTC. |
| Span | 2018-07-01T04:00:00Z to 2026-12-11T07:00:00Z (PT1H) |
| Rows | 4,831,878 in the staged file; 4,813,416 in coverage.csv; 4,831,878 in the Redivis draft |
| Checked | draft = file; file 4,831,878 rows against coverage 4,813,416 (coverage's run unrecorded, to 2026-11-29T07:00:00Z; the file's run 2026-12-11T19:16:00Z, to 2026-12-11T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | n/a to n/a (each row's retrieved_at); header: n/a |
| Revisions | One build, rebuilt whole by each run of the builder; no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, The day-ahead demand forecast beside the demand that came, every balancing authority and region (docs/methods/forecast_error.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast_error.md |
| License | public (derived by the ERW from U.S. Energy Information Administration data, Form EIA-930). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast_error.md |

## Cite

Energy Research Warehouse (ERW), derived. The day-ahead demand forecast beside the demand that came, every balancing authority and region (docs/methods/forecast_error.md). Via the Energy Research Warehouse (ERW), table `eia930_forecast_error_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<code>, a balancing authority or a region. Type: text. for example eia930:AEC, eia930:AECI, eia930:AVA; 71 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T04:00:00Z, latest 2026-11-19T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -146742, highest 464397; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:forecast_error (read 2026-11-20). |
| `x_level` | ba for a balancing authority, region for a sum over its demand-filing authorities | none | Type: text. values: ba, region (read 2026-11-20). An empty cell: never empty. |
| `x_forecast_mw` | The day-ahead demand forecast filed for the hour (EIA's Demand Forecast (MW)); a region's is the sum of its authorities' | MW | Unit: MW. Type: integer. lowest 1, highest 486241; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Demand Forecast (MW). |
| `x_demand_mw` | The demand of the same hour, from eia930_ba_demand_hourly; a region's is the sum of its authorities' | MW | Unit: MW. Type: integer. lowest 1, highest 224345; more than 5000 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_screened` | 1 when the forecast is above three times the demand or below a third of it, taken as a filing error and counted in no figure; else 0 | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_forecast_miss_mw` | The forecast less the demand of the hour: above zero the forecast was high | MW | 4,831,878 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_forecast_error_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
