# `ercot_storage_dam_awards_monthly`

What ERCOT's Energy Storage Resources (batteries) were awarded in the day-ahead market in one local month, for the whole fleet or one duration class.

| | |
|---|---|
| Shape | series (ercot family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the local (Central) month at 00:00:00Z. |
| Span | 2025-12-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 1,384 in the staged file; 1,244 in coverage.csv; 1,384 in the Redivis draft |
| Checked | draft = file; file 1,384 rows against coverage 1,244 (coverage's run 2026-11-16T16:48:22Z, to 2026-08-01T00:00:00Z; the file's run 2026-12-11T17:56:42Z, to 2026-09-01T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-05T03:29:22Z to 2026-11-21T17:28:53Z (each row's retrieved_at); header: Retrieved: 20261211T175642Z (UTC) by warehouse/derived/ercot_storage_dam_awards.py, from 2,058,357 rows of ercot_dam_esr_awards |
| Revisions | Rewritten whole by each run of the builder from ercot_dam_esr_awards; a row whose value has not moved keeps its earlier retrieved_at. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD; USD/MW; count |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT storage resources' day-ahead awards by month (docs/methods/ercot_storage_dam_awards.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_dam_awards.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23); its one input is public (ERCOT's terms allow raw data to be "used, reproduced, and redistributed in compilations, charts, and analyses", https://www.ercot.com/help/terms). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_dam_awards.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT storage resources' day-ahead awards by month (docs/methods/ercot_storage_dam_awards.md). Via the Energy Research Warehouse (ERW), table `ercot_storage_dam_awards_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:esr_fleet (every storage resource), or a duration class ercot:esr_class_under_2h, _2_to_4h, _4h_and_over, _not_seen_rt (a resource's class is its highest state of charge seen in real time over its highest HSL there, a floor on its hours). Type: text. values: ercot:esr_class_2_to_4h, ercot:esr_class_4h_and_over, ercot:esr_class_not_seen_rt, ercot:esr_class_under_2h, ercot:esr_fleet (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-12-01T00:00:00Z, 2026-01-01T00:00:00Z, 2026-02-01T00:00:00Z, 2026-03-01T00:00:00Z, 2026-04-01T00:00:00Z, 2026-05-01T00:00:00Z, 2026-06-01T00:00:00Z, 2026-07-01T00:00:00Z, 2026-08-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 40491721.2; 725 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD, USD/MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam in every row: ERCOT's day-ahead market. Type: text. values: ercot_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_storage_dam_awards (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_dam_awards.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-05T03:29:22Z, 2026-10-27T17:23:55Z, 2026-11-15T17:37:22Z, 2026-11-16T16:48:22Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `days_held` | Operating days of the month held | count | 50 |
| `days_in_month` | The days of the month | count | 50 |
| `days_missing` | Operating days of the month missing between the first and last held | count | 50 |
| `energy_bought_mwh` | Energy the resources were awarded to buy (charging) day-ahead, MWh | MWh | 50 |
| `energy_bought_usd` | Energy bought, each award at the resource's own day-ahead settlement point price, USD | USD | 50 |
| `energy_sold_mwh` | Energy the resources were awarded to sell day-ahead, MWh | MWh | 50 |
| `energy_sold_usd` | Energy sold, each award at the resource's own day-ahead settlement point price, USD | USD | 50 |
| `mw` | The sum of each resource's highest High Sustained Limit (HSL) in the month, MW; a resource with no award is in it | MW | 50 |
| `resource_hours` | Resource-hours of the month | count | 50 |
| `resource_hours_energy_award` | Resource-hours with a day-ahead energy award | count | 50 |
| `resources` | Storage resources with a row in the month | count | 50 |
| `resources_with_award` | Of those, resources with any award (not blank and not zero) in the month | count | 50 |
| `revenue_ancillary_usd` | The five ancillary service awards valued at their clearing prices, together, USD | USD | 50 |
| `revenue_ancillary_usd_per_mw` | revenue_ancillary_usd over the month's mw, USD/MW | USD/MW | 48 |
| `revenue_ecrs_usd` | ERCOT Contingency Reserve Service awards times their clearing price (MCPC), USD | USD | 50 |
| `revenue_ecrs_usd_per_mw` | revenue_ecrs_usd over the month's mw, USD/MW | USD/MW | 48 |
| `revenue_energy_usd` | Energy sold less energy bought (net of charging), valued day-ahead, USD | USD | 50 |
| `revenue_energy_usd_per_mw` | revenue_energy_usd over the month's mw, USD/MW | USD/MW | 48 |
| `revenue_nspin_usd` | Non-Spin awards times their clearing price (MCPC), USD | USD | 50 |
| `revenue_nspin_usd_per_mw` | revenue_nspin_usd over the month's mw, USD/MW | USD/MW | 48 |
| `revenue_regdn_usd` | Regulation Down awards times their clearing price (MCPC), USD | USD | 50 |
| `revenue_regdn_usd_per_mw` | revenue_regdn_usd over the month's mw, USD/MW | USD/MW | 48 |
| `revenue_regup_usd` | Regulation Up awards times their clearing price (MCPC), USD | USD | 50 |
| `revenue_regup_usd_per_mw` | revenue_regup_usd over the month's mw, USD/MW | USD/MW | 48 |
| `revenue_rrs_usd` | Responsive Reserve awards times their clearing price (MCPC), USD | USD | 50 |
| `revenue_rrs_usd_per_mw` | revenue_rrs_usd over the month's mw, USD/MW | USD/MW | 48 |
| `revenue_total_usd` | Energy and ancillary service awards valued day-ahead, together, USD (a floor on market revenue, not what any battery earned) | USD | 50 |
| `revenue_total_usd_per_mw` | revenue_total_usd over the month's mw, USD/MW | USD/MW | 48 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_storage_dam_awards_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
