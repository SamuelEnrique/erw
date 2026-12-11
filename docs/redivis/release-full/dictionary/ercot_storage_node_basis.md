# `ercot_storage_node_basis`

For one storage resource's settlement point (or all of them summed up), its real-time price against the hub average HB_HUBAVG over the days of node prices held.

| | |
|---|---|
| Shape | series (ercot family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day held at 00:00:00Z; freq P1W, though the span is every day of ercot_rtm_node_prices. |
| Span | 2026-09-28T00:00:00Z to 2026-09-28T00:00:00Z (P1W) |
| Rows | 2,064 in the staged file; 2,064 in coverage.csv; 2,064 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-07T18:26:24Z to 2026-12-07T18:26:24Z (each row's retrieved_at); header: Retrieved: 20261207T182526Z (UTC) by warehouse/derived/ercot_storage_realtime.py |
| Revisions | Rewritten whole by each run of the builder from ercot_rtm_node_prices and ercot_dam_esr_awards; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh; count |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT storage in real time beside its day-ahead awards, by month, and the storage nodes' prices against the hub (docs/methods/ercot_storage_realtime.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23): ERCOT's public prices and disclosures. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT storage in real time beside its day-ahead awards, by month, and the storage nodes' prices against the hub (docs/methods/ercot_storage_realtime.md). Via the Energy Research Warehouse (ERW), table `ercot_storage_node_basis`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<settlement point> of a storage resource, or ercot:esr_nodes for the rows that sum the points up. Type: text. for example ercot:ABINDUST_RN, ercot:ADL_RN, ercot:AE_RN; 294 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-09-28T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 4.9614, highest 4746.0; 767 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_rtm in every row: ERCOT's real-time market. Type: text. values: ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The settlement point's name; empty on the ercot:esr_nodes summary rows. Type: text. for example ABINDUST_RN, ADL_RN, AE_RN; 293 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_storage_realtime (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T19:55:40Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `intervals` | 15-minute intervals both the node's and the hub's prices hold | count | 293 |
| `intervals_median` | ercot:esr_nodes: median of the points' interval counts | count | 1 |
| `mean_abs_difference` | Mean of the absolute difference between node and hub price, USD/MWh | USD/MWh | 293 |
| `mean_abs_difference_median` | ercot:esr_nodes: median of the points' mean absolute differences from the hub, USD/MWh | USD/MWh | 1 |
| `mean_hub` | Mean real-time price at HB_HUBAVG over the same intervals, USD/MWh (on ercot:esr_nodes, the median over the points) | USD/MWh | 294 |
| `mean_node` | Mean real-time price at the node over those intervals, USD/MWh | USD/MWh | 293 |
| `mean_node_median` | ercot:esr_nodes: median of the points' mean prices, USD/MWh | USD/MWh | 1 |
| `nodes` | ercot:esr_nodes: the settlement points summed up, each counted once | count | 1 |
| `nodes_spread_above_hub` | ercot:esr_nodes: points whose spread is wider than the hub's | count | 1 |
| `nodes_with_spread` | ercot:esr_nodes: points with every whole day the hub has, which enter the spread figures | count | 1 |
| `spread_hub` | The same spread at HB_HUBAVG, USD/MWh | USD/MWh | 294 |
| `spread_node` | At the node, a day's 16 dearest intervals less its 16 cheapest, averaged over the whole days: what moving four hours a day could capture, before losses, USD/MWh | USD/MWh | 293 |
| `spread_node_mean` | ercot:esr_nodes: mean of the points' spreads, USD/MWh | USD/MWh | 1 |
| `spread_node_median` | ercot:esr_nodes: median of the points' spreads, USD/MWh | USD/MWh | 1 |
| `spread_node_p10` | ercot:esr_nodes: 10th percentile of the points' spreads, USD/MWh | USD/MWh | 1 |
| `spread_node_p90` | ercot:esr_nodes: 90th percentile of the points' spreads, USD/MWh | USD/MWh | 1 |
| `whole_days` | The whole days the spreads are averaged over | count | 294 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_storage_node_basis.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
