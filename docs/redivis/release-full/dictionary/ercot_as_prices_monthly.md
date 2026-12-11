# `ercot_as_prices_monthly`

One monthly summary of ERCOT's hourly day-ahead clearing prices for capacity of one ancillary service, for one local month.

| | |
|---|---|
| Shape | series (ercot family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the local (America/Chicago) month at 00:00:00Z. |
| Span | 2018-01-01T00:00:00Z to 2026-10-01T00:00:00Z (P1M) |
| Rows | 2,325 in the staged file; 2,325 in coverage.csv; 2,325 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-07T22:00:13Z to 2026-10-19T20:48:32Z (each row's retrieved_at); header: Retrieved: 20261020T010330Z (UTC) by warehouse/derived/ercot_as_prices_rollup.py |
| Revisions | Rebuilt from ercot_as_prices by each run of the builder; vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261020T011604Z-github (2026-10-20T01:16:04Z) |
| Units | USD/MW-hour; count |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT reserve prices by day and by month (docs/methods/ercot_as_prices_rollup.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_as_prices_rollup.md |
| License | public. Derived from public ERCOT reports (ercot:NP4-181-ER, ercot:NP4-188-CD). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_as_prices_rollup.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT reserve prices by day and by month (docs/methods/ercot_as_prices_rollup.md). Via the Energy Research Warehouse (ERW), table `ercot_as_prices_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<service>, the ancillary service (ECRS, NSPIN, REGDN, REGUP, RRS). Type: text. values: ercot:ECRS, ercot:NSPIN, ercot:REGDN, ercot:REGUP, ercot:RRS (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-01-01T00:00:00Z, latest 2026-10-01T00:00:00Z; 106 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 25674.3; 997 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MW-hour, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam in every row: ERCOT's day-ahead market. Type: text. values: ercot_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The ancillary service, not a place. Type: text. values: ECRS, NSPIN, REGDN, REGUP, RRS (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_as_prices_rollup (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_as_prices_rollup.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-07T22:00:13Z, 2026-10-08T15:09:03Z, 2026-10-14T15:37:34Z, 2026-10-19T16:25:27Z, 2026-10-19T20:48:32Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `mcpc_dam_hours` | The hours of the month held | count | 465 |
| `mcpc_dam_hours_in_month` | The hours the local month has | count | 465 |
| `mcpc_dam_max` | Highest hourly clearing price of the month, as published, USD per MW held for one hour | USD/MW-hour | 465 |
| `mcpc_dam_mean` | Mean of the month's hourly clearing prices held, four decimals, USD per MW held for one hour | USD/MW-hour | 465 |
| `mcpc_dam_min` | Lowest hourly clearing price of the month, as published, USD per MW held for one hour | USD/MW-hour | 465 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_as_prices_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
