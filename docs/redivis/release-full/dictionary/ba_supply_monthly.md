# `ba_supply_monthly`

One balancing authority's (or one of its ties to a neighbour's) value of one supply measure for one month, from 2019.

| | |
|---|---|
| Shape | series (ba family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z; a month's days are EIA's Eastern days. |
| Span | 2019-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 158,503 in the staged file; 158,503 in coverage.csv; 158,503 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T23:03:48Z to 2026-10-02T23:03:48Z (each row's retrieved_at); header: Retrieved: 20261002T230348Z (UTC) by warehouse/derived/ba_supply.py |
| Revisions | Rewritten whole by each run of the builder (run by hand); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count; pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Who supplies a grid: net imports by neighbour and month (docs/methods/grid_network.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_network.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23); every input is public domain (EIA). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ba_supply_monthly.md |

## Cite

Energy Research Warehouse (ERW), derived. Who supplies a grid: net imports by neighbour and month (docs/methods/grid_network.md). Via the Energy Research Warehouse (ERW), table `ba_supply_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<BA> for a balancing authority's rows, eia930:<BA>-<NEIGHBOUR> for a tie's rows. Type: text. for example eia930:AEC, eia930:AEC-MISO, eia930:AEC-SOCO; 473 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 93 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -10805407.0, highest 4165722983.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ba_supply (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_network.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-02T23:03:48Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The balancing authority whose supply the row measures. Type: text. for example aec, aeci, ava; 83 distinct values (read 2026-11-20). |
| `x_to_ba` | The neighbour on the other side of the tie, EIA-930 code in lowercase | none | Type: text. for example aec, aeci, aeso; 93 distinct values (read 2026-11-20). An empty cell: Empty on a balancing authority's own rows (not a tie). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `balance_all_days_mwh` | Demand less net generation over every day both are held | MWh | 651 |
| `balance_days` | The days demand and net generation are both held | count | 651 |
| `days_held` | Days counted: every regular neighbour reported and no pair-day was screened out | count | 7,455 |
| `days_in_month` | The days of the month | count | 7,455 |
| `days_left_out` | Days not counted (a neighbour missing or a pair-day screened out, or nothing reported) | count | 7,455 |
| `demand_all_days_mwh` | Demand over every day it is held | MWh | 651 |
| `demand_mwh` | Demand over the share days | MWh | 648 |
| `neighbor_report_days` | The days the neighbour reported the tie | count | 29,544 |
| `neighbor_report_mwh` | The same tie's flow by the neighbour's own report | MWh | 29,544 |
| `net_import_balance_mwh` | Net imports as demand less net generation, over the share days (the seven ISOs only) | MWh | 648 |
| `net_import_balance_share_pct` | net_import_balance_mwh as a percent of demand over the share days | pct | 648 |
| `net_import_mwh` | Net imports over the tie in the month: positive when the neighbour supplied the authority (EIA's sign flipped) | MWh | 31,620 |
| `net_import_pairs_mwh` | Net imports as the sum of the authority's reported ties (the headline measure) | MWh | 7,067 |
| `net_import_pairs_share_pct` | net_import_pairs_mwh as a percent of demand over the share days | pct | 648 |
| `net_import_share_pct` | The tie's net imports as a percent of the authority's demand over the share days | pct | 4,293 |
| `net_import_total_interchange_mwh` | Net imports as EIA's total interchange of the authority, sign turned | MWh | 6,602 |
| `net_import_total_interchange_share_pct` | net_import_total_interchange_mwh as a percent of demand over the share days | pct | 608 |
| `share_days` | Held days whose demand is held: the days every share is taken over | count | 648 |
| `thin_month` | 1 when fewer than two thirds of the month's days are held, else 0 | count | 7,455 |
| `total_interchange_all_days_mwh` | EIA's total interchange, sign turned, over every day it covers | MWh | 7,106 |
| `total_interchange_days` | The days EIA's total interchange covers | count | 7,106 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ba_supply_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
