# `ercot_storage_rt_monthly`

What ERCOT's storage resources did in real time beside what they were awarded day-ahead, over the operating days both disclosures hold in one local month, for the fleet or one duration class.

| | |
|---|---|
| Shape | series (ercot family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the local (Central) month at 00:00:00Z. |
| Span | 2026-02-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 1,620 in the staged file; 1,620 in coverage.csv; 1,620 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-07T18:26:24Z to 2026-12-07T18:26:24Z (each row's retrieved_at); header: Retrieved: 20261207T182526Z (UTC) by warehouse/derived/ercot_storage_realtime.py |
| Revisions | Rewritten whole by each run of the builder from ercot_sced_esr_hourly, ercot_dam_esr_awards and the hub price tables; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD; USD/MW; USD/MWh; count |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT storage in real time beside its day-ahead awards, by month, and the storage nodes' prices against the hub (docs/methods/ercot_storage_realtime.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23): ERCOT's public disclosures and prices. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT storage in real time beside its day-ahead awards, by month, and the storage nodes' prices against the hub (docs/methods/ercot_storage_realtime.md). Via the Energy Research Warehouse (ERW), table `ercot_storage_rt_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:esr_fleet, or a duration class ercot:esr_class_under_2h, _2_to_4h, _4h_and_over, _not_seen_rt. Type: text. values: ercot:esr_class_2_to_4h, ercot:esr_class_4h_and_over, ercot:esr_class_not_seen_rt, ercot:esr_class_under_2h, ercot:esr_fleet (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-02-01T00:00:00Z, 2026-03-01T00:00:00Z, 2026-04-01T00:00:00Z, 2026-05-01T00:00:00Z, 2026-06-01T00:00:00Z, 2026-07-01T00:00:00Z, 2026-08-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -283942.331, highest 42395561.48; 1040 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD, USD/MW, USD/MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_storage_realtime (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T19:55:40Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `as_da_ecrs_mwh` | ERCOT Contingency Reserve Service awarded day-ahead, a MW for an hour | MWh | 35 |
| `as_da_nspin_mwh` | Non-Spin awarded day-ahead, a MW for an hour | MWh | 35 |
| `as_da_regdn_mwh` | Regulation Down awarded day-ahead, a MW for an hour | MWh | 35 |
| `as_da_regup_mwh` | Regulation Up awarded day-ahead, a MW for an hour | MWh | 35 |
| `as_da_rrs_mwh` | Responsive Reserve awarded day-ahead, a MW for an hour | MWh | 35 |
| `as_imbalance_ecrs_mwh` | ERCOT Contingency Reserve Service, real time less day-ahead (not valued here) | MWh | 35 |
| `as_imbalance_nspin_mwh` | Non-Spin, real time less day-ahead (not valued here) | MWh | 35 |
| `as_imbalance_regdn_mwh` | Regulation Down, real time less day-ahead (not valued here) | MWh | 35 |
| `as_imbalance_regup_mwh` | Regulation Up, real time less day-ahead: the quantity ERCOT settles at the real-time price (not valued here) | MWh | 35 |
| `as_imbalance_rrs_mwh` | Responsive Reserve, real time less day-ahead (not valued here) | MWh | 35 |
| `as_rt_ecrs_mwh` | ERCOT Contingency Reserve Service awarded in real time, a MW for an hour | MWh | 35 |
| `as_rt_nspin_mwh` | Non-Spin awarded in real time, a MW for an hour | MWh | 35 |
| `as_rt_regdn_mwh` | Regulation Down awarded in real time, a MW for an hour | MWh | 35 |
| `as_rt_regup_mwh` | Regulation Up awarded in real time, a MW for an hour | MWh | 35 |
| `as_rt_rrs_mwh` | Responsive Reserve awarded in real time, a MW for an hour | MWh | 35 |
| `da_bought_mwh` | Day-ahead energy awarded to buy on the same days, MWh | MWh | 35 |
| `da_net_mwh` | Day-ahead net energy award, MWh | MWh | 35 |
| `da_node_minus_hub_bought` | Day-ahead price at the resources' own settlement points less the hub average's, weighted by the MWh bought, USD/MWh | USD/MWh | 22 |
| `da_node_minus_hub_sold` | Day-ahead price at the resources' own settlement points less the hub average's, weighted by the MWh sold, USD/MWh | USD/MWh | 23 |
| `da_sold_mwh` | Day-ahead energy awarded to sell on the same days, MWh | MWh | 35 |
| `days_held` | Operating days both disclosures hold in the month | count | 35 |
| `days_in_month` | The days of the month | count | 35 |
| `intervals` | Resource-intervals in the month | count | 35 |
| `intervals_priced` | Of those, intervals with a hub price (only those are valued) | count | 35 |
| `mw` | The sum of each resource's highest day-ahead High Sustained Limit of the month, MW | MW | 35 |
| `resource_hours` | Resource-hours in the month | count | 35 |
| `resource_hours_day_ahead_only` | Resource-hours in the day-ahead file only | count | 35 |
| `resource_hours_real_time_only` | Resource-hours in the real-time file only | count | 35 |
| `resources` | Storage resources in the month | count | 35 |
| `revenue_da_ancillary_usd` | Day-ahead ancillary service awards at their clearing prices, on the matched days, USD | USD | 35 |
| `revenue_da_ancillary_usd_per_mw` | revenue_da_ancillary_usd over the month's mw, USD/MW | USD/MW | 35 |
| `revenue_da_energy_usd` | Day-ahead energy awards at the node's day-ahead price, on the matched days, USD | USD | 35 |
| `revenue_da_energy_usd_per_mw` | revenue_da_energy_usd over the month's mw, USD/MW | USD/MW | 35 |
| `revenue_da_position_hub_usd` | A quarter of the hour's day-ahead award (sales less purchases) at the same hub price: the day-ahead position settled back in real time, USD | USD | 35 |
| `revenue_da_position_hub_usd_per_mw` | revenue_da_position_hub_usd over the month's mw, USD/MW | USD/MW | 35 |
| `revenue_da_usd` | revenue_da_energy_usd plus revenue_da_ancillary_usd, USD | USD | 35 |
| `revenue_da_usd_per_mw` | revenue_da_usd over the month's mw, USD/MW | USD/MW | 35 |
| `revenue_market_hub_usd` | revenue_da_usd plus revenue_rt_deviation_hub_usd, USD (not what any battery earned) | USD | 35 |
| `revenue_market_hub_usd_per_mw` | revenue_market_hub_usd over the month's mw, USD/MW | USD/MW | 35 |
| `revenue_rt_deviation_hub_usd` | revenue_rt_output_hub_usd less revenue_da_position_hub_usd, USD | USD | 35 |
| `revenue_rt_deviation_hub_usd_per_mw` | revenue_rt_deviation_hub_usd over the month's mw, USD/MW | USD/MW | 35 |
| `revenue_rt_output_hub_usd` | All real-time energy, each resource and 15-minute interval, at the real-time price of HB_HUBAVG (not the resource's node), USD | USD | 35 |
| `revenue_rt_output_hub_usd_per_mw` | revenue_rt_output_hub_usd over the month's mw, USD/MW | USD/MW | 35 |
| `rt_charge_mwh` | Real-time charging: the Telemetered Net Output below zero, integrated, MWh | MWh | 35 |
| `rt_deviation_mwh` | rt_net_mwh less da_net_mwh: what the fleet did beyond its day-ahead position, MWh | MWh | 35 |
| `rt_discharge_mwh` | Real-time discharge: the fleet's Telemetered Net Output above zero, integrated, MWh | MWh | 35 |
| `rt_net_mwh` | Real-time net output, integrated, MWh | MWh | 35 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_storage_rt_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
