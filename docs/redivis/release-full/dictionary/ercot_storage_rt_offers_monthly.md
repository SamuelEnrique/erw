# `ercot_storage_rt_offers_monthly`

What ERCOT's storage fleet offered to sell in real-time dispatch (SCED), by price limit, summed over one local month.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the local (Central) month at 00:00:00Z; months from February 2026. |
| Span | 2026-02-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 175 in the staged file; 175 in coverage.csv; 175 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-16T21:12:53Z to 2026-11-16T21:12:53Z (each row's retrieved_at); header: Retrieved: 20261116T204938Z (UTC) by warehouse/derived/ercot_storage_rt_offers.py |
| Revisions | Merged by (entity, variable, ts_utc); each run recomputes every month from the 60-day SCED zips held on the data machine. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; MWh/MW-day; count; pct |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT storage fleet's real-time energy offers to sell by price band, by month, from ERCOT's 60-Day SCED Disclosure Reports (60d_ESR_Data_in_SCED, NP3-965-ER), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md |
| License | public (ERCOT's terms allow raw data to be used, reproduced and redistributed in compilations, charts and analyses, https://www.ercot.com/help/terms). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT storage fleet's real-time energy offers to sell by price band, by month, from ERCOT's 60-Day SCED Disclosure Reports (60d_ESR_Data_in_SCED, NP3-965-ER). Via the Energy Research Warehouse (ERW), table `ercot_storage_rt_offers_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:esr_fleet in every row: every storage resource. Type: text. values: ercot:esr_fleet (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-02-01T00:00:00Z, 2026-03-01T00:00:00Z, 2026-04-01T00:00:00Z, 2026-05-01T00:00:00Z, 2026-06-01T00:00:00Z, 2026-07-01T00:00:00Z, 2026-08-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0249, highest 14114469.608; 164 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, MWh/MW-day, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_rtm in every row: ERCOT's real-time market. Type: text. values: ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_storage_rt_offers (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_realtime.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T21:12:53Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `days_held` | Operating days of the month held | count | 7 |
| `days_in_month` | The days of the month | count | 7 |
| `mw` | The fleet's MW: each resource's highest High Sustained Limit (HSL) of the month, added up | MW | 7 |
| `offered_sell_any_mwh` | Energy offered to sell at any price (each curve's highest MW), summed over the month, MWh | MWh | 7 |
| `offered_sell_any_mwh_per_mw_day` | offered_sell_any_mwh over the fleet's mw and the days held, MWh per MW per day | MWh/MW-day | 7 |
| `offered_sell_le_0_mwh` | Energy offered to sell at a price of 0 USD/MWh or less: each SCED run's curve MW at that price (clipped at zero) held until the next run, summed over the month, MWh | MWh | 7 |
| `offered_sell_le_0_mwh_per_mw_day` | offered_sell_le_0_mwh over the fleet's mw and the days held, MWh per MW per day | MWh/MW-day | 7 |
| `offered_sell_le_0_share_pct` | offered_sell_le_0_mwh as a percent of offered_sell_any_mwh | pct | 7 |
| `offered_sell_le_1000_mwh` | Energy offered to sell at 1,000 USD/MWh or less, summed over the month, MWh | MWh | 7 |
| `offered_sell_le_1000_mwh_per_mw_day` | offered_sell_le_1000_mwh over the fleet's mw and the days held, MWh per MW per day | MWh/MW-day | 7 |
| `offered_sell_le_1000_share_pct` | offered_sell_le_1000_mwh as a percent of offered_sell_any_mwh | pct | 7 |
| `offered_sell_le_100_mwh` | Energy offered to sell at 100 USD/MWh or less, summed over the month, MWh | MWh | 7 |
| `offered_sell_le_100_mwh_per_mw_day` | offered_sell_le_100_mwh over the fleet's mw and the days held, MWh per MW per day | MWh/MW-day | 7 |
| `offered_sell_le_100_share_pct` | offered_sell_le_100_mwh as a percent of offered_sell_any_mwh | pct | 7 |
| `offered_sell_le_250_mwh` | Energy offered to sell at 250 USD/MWh or less, summed over the month, MWh | MWh | 7 |
| `offered_sell_le_250_mwh_per_mw_day` | offered_sell_le_250_mwh over the fleet's mw and the days held, MWh per MW per day | MWh/MW-day | 7 |
| `offered_sell_le_250_share_pct` | offered_sell_le_250_mwh as a percent of offered_sell_any_mwh | pct | 7 |
| `offered_sell_le_25_mwh` | Energy offered to sell at 25 USD/MWh or less, summed over the month, MWh | MWh | 7 |
| `offered_sell_le_25_mwh_per_mw_day` | offered_sell_le_25_mwh over the fleet's mw and the days held, MWh per MW per day | MWh/MW-day | 7 |
| `offered_sell_le_25_share_pct` | offered_sell_le_25_mwh as a percent of offered_sell_any_mwh | pct | 7 |
| `offered_sell_le_50_mwh` | Energy offered to sell at 50 USD/MWh or less, summed over the month, MWh | MWh | 7 |
| `offered_sell_le_50_mwh_per_mw_day` | offered_sell_le_50_mwh over the fleet's mw and the days held, MWh per MW per day | MWh/MW-day | 7 |
| `offered_sell_le_50_share_pct` | offered_sell_le_50_mwh as a percent of offered_sell_any_mwh | pct | 7 |
| `resources` | Storage resources in the month | count | 7 |
| `runs` | Resource-runs of the month: each SCED run counted once for each resource it holds | count | 7 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_storage_rt_offers_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
