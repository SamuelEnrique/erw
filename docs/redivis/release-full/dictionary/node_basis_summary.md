# `node_basis_summary`

One month's statistic of the distribution of ERCOT's settlement points against the hub average, for one market and one class of points.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the Central month at 00:00:00Z; freq P1M. |
| Span | 2025-10-01T00:00:00Z to 2026-12-01T00:00:00Z (P1M) |
| Rows | 1,428 in the staged file; 1,428 in coverage.csv; 1,428 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-11T18:07:14Z to 2026-12-11T18:07:14Z (each row's retrieved_at); header: Retrieved: 20261211T180414Z (UTC) by warehouse/derived/node_basis.py |
| Revisions | Rewritten whole by each run from ERCOT's saved files; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh; count; pct |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT's settlement points against the hub, by day and by month (warehouse/derived/node_basis.py), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/node_basis.md |
| License | public. ERCOT's terms of use (https://www.ercot.com/help/terms): raw data in public portions of the website may be used, reproduced and redistributed in compilations, charts and analyses. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/node_basis.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT's settlement points against the hub, by day and by month (warehouse/derived/node_basis.py). Via the Energy Research Warehouse (ERW), table `node_basis_summary`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:HB_HUBAVG on every row: the hub the points are compared with. Type: text. values: ercot:HB_HUBAVG (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-10-01T00:00:00Z, 2025-11-01T00:00:00Z, 2025-12-01T00:00:00Z, 2026-01-01T00:00:00Z, 2026-02-01T00:00:00Z, 2026-03-01T00:00:00Z, 2026-04-01T00:00:00Z, 2026-05-01T00:00:00Z, 2026-06-01T00:00:00Z, 2026-07-01T00:00:00Z, 2026-08-01T00:00:00Z, 2026-09-01T00:00:00Z, 2026-10-01T00:00:00Z, 2026-11-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -32.0188, highest 871.0; 1106 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam or ercot_rtm. Type: text. values: ercot_dam, ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: HB_HUBAVG on every row. Type: text. values: HB_HUBAVG (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:node_basis (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/node_basis.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T17:34:43Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_market` | The market: dam (day-ahead) or rtm (real time) | none | Type: text. values: dam, rtm (read 2026-11-20). An empty cell: never empty. |
| `x_class` | The class of points: all (every resource node), storage, solar, wind, gas, or zone (the load zones) | none | Type: text. values: all, gas, solar, storage, wind, zone (read 2026-11-20). An empty cell: never empty. |
| `x_stat` | The statistic: basis_p10 to basis_p90 and spread_4h_p10 to spread_4h_p90 (percentiles across the points), hub_spread_4h, share_wider_pct, points, days | none | Type: text. values: basis_p10, basis_p25, basis_p50, basis_p75, basis_p90, days, hub_spread_4h, points, share_wider_pct, spread_4h_p10, spread_4h_p25, spread_4h_p50, spread_4h_p75, spread_4h_p90 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dam_all_basis_p10` | Day-ahead, every resource node: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_all_basis_p25` | Day-ahead, every resource node: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_all_basis_p50` | Day-ahead, every resource node: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_all_basis_p75` | Day-ahead, every resource node: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_all_basis_p90` | Day-ahead, every resource node: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_all_days` | Day-ahead, every resource node: the hub's days in the month | count | 13 |
| `dam_all_hub_spread_4h` | Day-ahead, every resource node: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 13 |
| `dam_all_points` | Day-ahead, every resource node: points with at least 90 percent of the hub's days in the month | count | 13 |
| `dam_all_share_wider_pct` | Day-ahead, every resource node: share of the points whose mean spread is wider than the hub's over the same days | pct | 13 |
| `dam_all_spread_4h_p10` | Day-ahead, every resource node: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_all_spread_4h_p25` | Day-ahead, every resource node: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_all_spread_4h_p50` | Day-ahead, every resource node: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_all_spread_4h_p75` | Day-ahead, every resource node: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_all_spread_4h_p90` | Day-ahead, every resource node: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_gas_basis_p10` | Day-ahead, the gas resource nodes: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_gas_basis_p25` | Day-ahead, the gas resource nodes: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_gas_basis_p50` | Day-ahead, the gas resource nodes: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_gas_basis_p75` | Day-ahead, the gas resource nodes: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_gas_basis_p90` | Day-ahead, the gas resource nodes: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_gas_days` | Day-ahead, the gas resource nodes: the hub's days in the month | count | 13 |
| `dam_gas_hub_spread_4h` | Day-ahead, the gas resource nodes: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 13 |
| `dam_gas_points` | Day-ahead, the gas resource nodes: points with at least 90 percent of the hub's days in the month | count | 13 |
| `dam_gas_share_wider_pct` | Day-ahead, the gas resource nodes: share of the points whose mean spread is wider than the hub's over the same days | pct | 13 |
| `dam_gas_spread_4h_p10` | Day-ahead, the gas resource nodes: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_gas_spread_4h_p25` | Day-ahead, the gas resource nodes: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_gas_spread_4h_p50` | Day-ahead, the gas resource nodes: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_gas_spread_4h_p75` | Day-ahead, the gas resource nodes: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_gas_spread_4h_p90` | Day-ahead, the gas resource nodes: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_solar_basis_p10` | Day-ahead, the solar resource nodes: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_solar_basis_p25` | Day-ahead, the solar resource nodes: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_solar_basis_p50` | Day-ahead, the solar resource nodes: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_solar_basis_p75` | Day-ahead, the solar resource nodes: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_solar_basis_p90` | Day-ahead, the solar resource nodes: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_solar_days` | Day-ahead, the solar resource nodes: the hub's days in the month | count | 13 |
| `dam_solar_hub_spread_4h` | Day-ahead, the solar resource nodes: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 13 |
| `dam_solar_points` | Day-ahead, the solar resource nodes: points with at least 90 percent of the hub's days in the month | count | 13 |
| `dam_solar_share_wider_pct` | Day-ahead, the solar resource nodes: share of the points whose mean spread is wider than the hub's over the same days | pct | 13 |
| `dam_solar_spread_4h_p10` | Day-ahead, the solar resource nodes: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_solar_spread_4h_p25` | Day-ahead, the solar resource nodes: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_solar_spread_4h_p50` | Day-ahead, the solar resource nodes: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_solar_spread_4h_p75` | Day-ahead, the solar resource nodes: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_solar_spread_4h_p90` | Day-ahead, the solar resource nodes: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_storage_basis_p10` | Day-ahead, the storage resource nodes: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_storage_basis_p25` | Day-ahead, the storage resource nodes: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_storage_basis_p50` | Day-ahead, the storage resource nodes: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_storage_basis_p75` | Day-ahead, the storage resource nodes: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_storage_basis_p90` | Day-ahead, the storage resource nodes: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_storage_days` | Day-ahead, the storage resource nodes: the hub's days in the month | count | 13 |
| `dam_storage_hub_spread_4h` | Day-ahead, the storage resource nodes: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 13 |
| `dam_storage_points` | Day-ahead, the storage resource nodes: points with at least 90 percent of the hub's days in the month | count | 13 |
| `dam_storage_share_wider_pct` | Day-ahead, the storage resource nodes: share of the points whose mean spread is wider than the hub's over the same days | pct | 13 |
| `dam_storage_spread_4h_p10` | Day-ahead, the storage resource nodes: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_storage_spread_4h_p25` | Day-ahead, the storage resource nodes: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_storage_spread_4h_p50` | Day-ahead, the storage resource nodes: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_storage_spread_4h_p75` | Day-ahead, the storage resource nodes: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_storage_spread_4h_p90` | Day-ahead, the storage resource nodes: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_wind_basis_p10` | Day-ahead, the wind resource nodes: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_wind_basis_p25` | Day-ahead, the wind resource nodes: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_wind_basis_p50` | Day-ahead, the wind resource nodes: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_wind_basis_p75` | Day-ahead, the wind resource nodes: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_wind_basis_p90` | Day-ahead, the wind resource nodes: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_wind_days` | Day-ahead, the wind resource nodes: the hub's days in the month | count | 13 |
| `dam_wind_hub_spread_4h` | Day-ahead, the wind resource nodes: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 13 |
| `dam_wind_points` | Day-ahead, the wind resource nodes: points with at least 90 percent of the hub's days in the month | count | 13 |
| `dam_wind_share_wider_pct` | Day-ahead, the wind resource nodes: share of the points whose mean spread is wider than the hub's over the same days | pct | 13 |
| `dam_wind_spread_4h_p10` | Day-ahead, the wind resource nodes: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_wind_spread_4h_p25` | Day-ahead, the wind resource nodes: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_wind_spread_4h_p50` | Day-ahead, the wind resource nodes: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_wind_spread_4h_p75` | Day-ahead, the wind resource nodes: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_wind_spread_4h_p90` | Day-ahead, the wind resource nodes: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_zone_basis_p10` | Day-ahead, the load zones: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_zone_basis_p25` | Day-ahead, the load zones: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_zone_basis_p50` | Day-ahead, the load zones: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_zone_basis_p75` | Day-ahead, the load zones: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_zone_basis_p90` | Day-ahead, the load zones: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 13 |
| `dam_zone_days` | Day-ahead, the load zones: the hub's days in the month | count | 13 |
| `dam_zone_hub_spread_4h` | Day-ahead, the load zones: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 13 |
| `dam_zone_points` | Day-ahead, the load zones: points with at least 90 percent of the hub's days in the month | count | 13 |
| `dam_zone_share_wider_pct` | Day-ahead, the load zones: share of the points whose mean spread is wider than the hub's over the same days | pct | 13 |
| `dam_zone_spread_4h_p10` | Day-ahead, the load zones: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_zone_spread_4h_p25` | Day-ahead, the load zones: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_zone_spread_4h_p50` | Day-ahead, the load zones: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_zone_spread_4h_p75` | Day-ahead, the load zones: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `dam_zone_spread_4h_p90` | Day-ahead, the load zones: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 13 |
| `rtm_all_basis_p10` | Real time, every resource node: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_all_basis_p25` | Real time, every resource node: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_all_basis_p50` | Real time, every resource node: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_all_basis_p75` | Real time, every resource node: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_all_basis_p90` | Real time, every resource node: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_all_days` | Real time, every resource node: the hub's days in the month | count | 4 |
| `rtm_all_hub_spread_4h` | Real time, every resource node: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 4 |
| `rtm_all_points` | Real time, every resource node: points with at least 90 percent of the hub's days in the month | count | 4 |
| `rtm_all_share_wider_pct` | Real time, every resource node: share of the points whose mean spread is wider than the hub's over the same days | pct | 4 |
| `rtm_all_spread_4h_p10` | Real time, every resource node: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_all_spread_4h_p25` | Real time, every resource node: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_all_spread_4h_p50` | Real time, every resource node: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_all_spread_4h_p75` | Real time, every resource node: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_all_spread_4h_p90` | Real time, every resource node: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_gas_basis_p10` | Real time, the gas resource nodes: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_gas_basis_p25` | Real time, the gas resource nodes: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_gas_basis_p50` | Real time, the gas resource nodes: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_gas_basis_p75` | Real time, the gas resource nodes: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_gas_basis_p90` | Real time, the gas resource nodes: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_gas_days` | Real time, the gas resource nodes: the hub's days in the month | count | 4 |
| `rtm_gas_hub_spread_4h` | Real time, the gas resource nodes: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 4 |
| `rtm_gas_points` | Real time, the gas resource nodes: points with at least 90 percent of the hub's days in the month | count | 4 |
| `rtm_gas_share_wider_pct` | Real time, the gas resource nodes: share of the points whose mean spread is wider than the hub's over the same days | pct | 4 |
| `rtm_gas_spread_4h_p10` | Real time, the gas resource nodes: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_gas_spread_4h_p25` | Real time, the gas resource nodes: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_gas_spread_4h_p50` | Real time, the gas resource nodes: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_gas_spread_4h_p75` | Real time, the gas resource nodes: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_gas_spread_4h_p90` | Real time, the gas resource nodes: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_solar_basis_p10` | Real time, the solar resource nodes: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_solar_basis_p25` | Real time, the solar resource nodes: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_solar_basis_p50` | Real time, the solar resource nodes: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_solar_basis_p75` | Real time, the solar resource nodes: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_solar_basis_p90` | Real time, the solar resource nodes: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_solar_days` | Real time, the solar resource nodes: the hub's days in the month | count | 4 |
| `rtm_solar_hub_spread_4h` | Real time, the solar resource nodes: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 4 |
| `rtm_solar_points` | Real time, the solar resource nodes: points with at least 90 percent of the hub's days in the month | count | 4 |
| `rtm_solar_share_wider_pct` | Real time, the solar resource nodes: share of the points whose mean spread is wider than the hub's over the same days | pct | 4 |
| `rtm_solar_spread_4h_p10` | Real time, the solar resource nodes: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_solar_spread_4h_p25` | Real time, the solar resource nodes: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_solar_spread_4h_p50` | Real time, the solar resource nodes: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_solar_spread_4h_p75` | Real time, the solar resource nodes: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_solar_spread_4h_p90` | Real time, the solar resource nodes: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_storage_basis_p10` | Real time, the storage resource nodes: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_storage_basis_p25` | Real time, the storage resource nodes: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_storage_basis_p50` | Real time, the storage resource nodes: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_storage_basis_p75` | Real time, the storage resource nodes: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_storage_basis_p90` | Real time, the storage resource nodes: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_storage_days` | Real time, the storage resource nodes: the hub's days in the month | count | 4 |
| `rtm_storage_hub_spread_4h` | Real time, the storage resource nodes: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 4 |
| `rtm_storage_points` | Real time, the storage resource nodes: points with at least 90 percent of the hub's days in the month | count | 4 |
| `rtm_storage_share_wider_pct` | Real time, the storage resource nodes: share of the points whose mean spread is wider than the hub's over the same days | pct | 4 |
| `rtm_storage_spread_4h_p10` | Real time, the storage resource nodes: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_storage_spread_4h_p25` | Real time, the storage resource nodes: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_storage_spread_4h_p50` | Real time, the storage resource nodes: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_storage_spread_4h_p75` | Real time, the storage resource nodes: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_storage_spread_4h_p90` | Real time, the storage resource nodes: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_wind_basis_p10` | Real time, the wind resource nodes: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_wind_basis_p25` | Real time, the wind resource nodes: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_wind_basis_p50` | Real time, the wind resource nodes: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_wind_basis_p75` | Real time, the wind resource nodes: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_wind_basis_p90` | Real time, the wind resource nodes: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_wind_days` | Real time, the wind resource nodes: the hub's days in the month | count | 4 |
| `rtm_wind_hub_spread_4h` | Real time, the wind resource nodes: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 4 |
| `rtm_wind_points` | Real time, the wind resource nodes: points with at least 90 percent of the hub's days in the month | count | 4 |
| `rtm_wind_share_wider_pct` | Real time, the wind resource nodes: share of the points whose mean spread is wider than the hub's over the same days | pct | 4 |
| `rtm_wind_spread_4h_p10` | Real time, the wind resource nodes: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_wind_spread_4h_p25` | Real time, the wind resource nodes: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_wind_spread_4h_p50` | Real time, the wind resource nodes: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_wind_spread_4h_p75` | Real time, the wind resource nodes: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_wind_spread_4h_p90` | Real time, the wind resource nodes: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_zone_basis_p10` | Real time, the load zones: percentile 10 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_zone_basis_p25` | Real time, the load zones: percentile 25 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_zone_basis_p50` | Real time, the load zones: percentile 50 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_zone_basis_p75` | Real time, the load zones: percentile 75 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_zone_basis_p90` | Real time, the load zones: percentile 90 across the points of each point's mean daily basis in the month (its mean less HB_HUBAVG's) | USD/MWh | 4 |
| `rtm_zone_days` | Real time, the load zones: the hub's days in the month | count | 4 |
| `rtm_zone_hub_spread_4h` | Real time, the load zones: the hub's (HB_HUBAVG) own mean daily four-hour spread over the same days | USD/MWh | 4 |
| `rtm_zone_points` | Real time, the load zones: points with at least 90 percent of the hub's days in the month | count | 4 |
| `rtm_zone_share_wider_pct` | Real time, the load zones: share of the points whose mean spread is wider than the hub's over the same days | pct | 4 |
| `rtm_zone_spread_4h_p10` | Real time, the load zones: percentile 10 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_zone_spread_4h_p25` | Real time, the load zones: percentile 25 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_zone_spread_4h_p50` | Real time, the load zones: percentile 50 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_zone_spread_4h_p75` | Real time, the load zones: percentile 75 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |
| `rtm_zone_spread_4h_p90` | Real time, the load zones: percentile 90 across the points of each point's mean daily four-hour spread in the month (four dearest hours less four cheapest) | USD/MWh | 4 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/node_basis_summary.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
