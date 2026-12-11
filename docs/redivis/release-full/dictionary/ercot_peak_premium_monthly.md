# `ercot_peak_premium_monthly`

One price statistic of ERCOT's 15-minute real-time prices at one trading hub over one local calendar month, for all intervals or one block of the day.

| | |
|---|---|
| Shape | series (ercot family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the local (America/Chicago) month at 00:00:00Z. The current month is partial (n_intervals says how many intervals it holds). |
| Span | 2015-01-01T00:00:00Z to 2026-12-01T00:00:00Z (P1M) |
| Rows | 31,080 in the staged file; 31,080 in coverage.csv; 31,080 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-11T18:30:57Z to 2026-12-11T18:30:57Z (each row's retrieved_at); header: Retrieved: 20261211T183038Z (UTC) by warehouse/derived/ercot_peak_premium.py |
| Revisions | Merged by (entity, variable, ts_utc) through the merge writer; a past month is written only when complete. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh; count; ratio |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT peak premium metrics (docs/methods/ercot_peak_premium.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_peak_premium.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_peak_premium.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT peak premium metrics (docs/methods/ercot_peak_premium.md). Via the Energy Research Warehouse (ERW), table `ercot_peak_premium_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<hub>. Type: text. values: ercot:HB_BUSAVG, ercot:HB_HOUSTON, ercot:HB_HUBAVG, ercot:HB_NORTH, ercot:HB_SOUTH, ercot:HB_WEST (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-11-01T00:00:00Z; 143 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -251.0, highest 9315.45; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh, count, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_rtm in every row: ERCOT's real-time market. Type: text. values: ercot_rtm (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ERCOT's trading hub: HB_HOUSTON, HB_NORTH, HB_SOUTH, HB_WEST, HB_HUBAVG (average of the four) and HB_BUSAVG (average over the hubs' buses). Type: text. values: HB_BUSAVG, HB_HOUSTON, HB_HUBAVG, HB_NORTH, HB_SOUTH, HB_WEST (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_peak_premium (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_peak_premium.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T17:54:52Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `all_iqr` | 75th less 25th percentile of all intervals' prices, USD/MWh | USD/MWh | 864 |
| `all_max` | Highest price of all intervals, USD/MWh | USD/MWh | 864 |
| `all_mean` | not labelled in the codebook yet | USD/MWh | 864 |
| `all_mean_load_weighted` | not labelled in the codebook yet | USD/MWh | 852 |
| `all_median` | Median of all intervals' prices, USD/MWh | USD/MWh | 864 |
| `all_min` | Lowest price of all the month's intervals, USD/MWh | USD/MWh | 864 |
| `all_p999` | 99.9th percentile of all intervals' prices, USD/MWh | USD/MWh | 864 |
| `all_q1` | 25th percentile of all intervals' prices, USD/MWh | USD/MWh | 864 |
| `all_q3` | 75th percentile of all intervals' prices, USD/MWh | USD/MWh | 864 |
| `midday_max` | Highest price of the midday block, USD/MWh | USD/MWh | 864 |
| `midday_mean` | not labelled in the codebook yet | USD/MWh | 864 |
| `midday_median` | Median of the midday block, USD/MWh | USD/MWh | 864 |
| `midday_min` | Lowest price of the midday block (intervals starting 12:00 to 16:00 local), USD/MWh | USD/MWh | 864 |
| `midday_q1` | 25th percentile of the midday block, USD/MWh | USD/MWh | 864 |
| `midday_q3` | 75th percentile of the midday block, USD/MWh | USD/MWh | 864 |
| `n_intervals` | The 15-minute intervals the period holds | count | 864 |
| `n_load_weighted` | not labelled in the codebook yet | count | 852 |
| `n_negative` | Intervals priced at or below 0 USD/MWh | count | 864 |
| `n_scarcity` | Intervals priced at or above 1,000 USD/MWh | count | 864 |
| `overnight_max` | Highest price of the overnight block, USD/MWh | USD/MWh | 864 |
| `overnight_mean` | not labelled in the codebook yet | USD/MWh | 864 |
| `overnight_median` | Median of the overnight block, USD/MWh | USD/MWh | 864 |
| `overnight_min` | Lowest price of the overnight block (intervals starting 21:00 to 12:00 local), USD/MWh | USD/MWh | 864 |
| `overnight_q1` | 25th percentile of the overnight block, USD/MWh | USD/MWh | 864 |
| `overnight_q3` | 75th percentile of the overnight block, USD/MWh | USD/MWh | 864 |
| `peak_iqr` | 75th less 25th percentile of the peak block, USD/MWh | USD/MWh | 864 |
| `peak_max` | Highest price of the peak block, USD/MWh | USD/MWh | 864 |
| `peak_mean` | not labelled in the codebook yet | USD/MWh | 864 |
| `peak_median` | Median of the peak block, USD/MWh | USD/MWh | 864 |
| `peak_min` | Lowest price of the peak block (intervals starting 16:00 to 21:00 local), USD/MWh | USD/MWh | 864 |
| `peak_minus_midday_median` | Peak block median less midday block median, USD/MWh | USD/MWh | 864 |
| `peak_q1` | 25th percentile of the peak block, USD/MWh | USD/MWh | 864 |
| `peak_q3` | 75th percentile of the peak block, USD/MWh | USD/MWh | 864 |
| `traded_mean` | not labelled in the codebook yet | USD/MWh | 864 |
| `traded_median` | not labelled in the codebook yet | USD/MWh | 864 |
| `worst_interval_multiple` | 99.9th percentile over median of all intervals (ratio) | ratio | 864 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_peak_premium_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
