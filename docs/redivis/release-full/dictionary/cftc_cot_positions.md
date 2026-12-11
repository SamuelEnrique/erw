# `cftc_cot_positions`

One NYMEX futures contract's value of one Commitments of Traders measure for one report week.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the report's as-of date (a Tuesday, or the Monday the CFTC gives in a holiday week) at 00:00:00Z; the CFTC publishes it the Friday after; freq P1W. |
| Span | 2015-01-06T00:00:00Z to 2026-12-01T00:00:00Z (P1W) |
| Rows | 9,952 in the staged file; 9,952 in coverage.csv; 9,952 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T10:44:35Z to 2026-12-05T15:28:45Z (each row's retrieved_at); header: Retrieved: 20261205T152838Z (UTC) by warehouse/connectors/cftc_cot.py |
| Revisions | Rewritten whole by each run (the old file removed first); vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | count |
| Publishers | CFTC |
| Source | Commodity Futures Trading Commission (CFTC), Commitments of Traders, Disaggregated report, futures only, https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm |
| License | public. Government information at the CFTC website is in the public domain (https://www.cftc.gov/WebPolicy/index.htm); the CFTC asks to be acknowledged. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cftc_cot_positions.md |

## Cite

Commodity Futures Trading Commission (CFTC). Commitments of Traders, Disaggregated report, futures only. Via the Energy Research Warehouse (ERW), table `cftc_cot_positions`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cftc:<CFTC contract market code>: 067651 WTI crude oil, 06765T Brent Last Day, 023651 Henry Hub natural gas, 111659 RBOB gasoline. Type: text. values: cftc:023651, cftc:067651, cftc:06765T, cftc:111659 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-06T00:00:00Z, latest 2026-11-03T00:00:00Z; 618 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -331548.0, highest 2706454.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: nymex on every row. Type: text. values: nymex (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The CFTC's market name as printed (its wording changes over the years). Type: text. values: BRENT CRUDE OIL LAST DAY - NEW YORK MERCANTILE EXCHANGE, BRENT LAST DAY - NEW YORK MERCANTILE EXCHANGE, CRUDE OIL, LIGHT SWEET - NEW YORK MERCANTILE EXCHANGE, GASOLINE BLENDSTOCK (RBOB) - NEW YORK MERCANTILE EXCHANGE, GASOLINE BLENDSTOCK (RBOB) - NEW YORK MERCANTILE EXCHANGE, GASOLINE RBOB - NEW YORK MERCANTILE EXCHANGE, NAT GAS NYME - NEW YORK MERCANTILE EXCHANGE, NATURAL GAS - NEW YORK MERCANTILE EXCHANGE, WTI-PHYSICAL - NEW YORK MERCANTILE EXCHANGE (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: cftc:disaggregated_cot_futures (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://publicreporting.cftc.gov/resource/72hh-3qpy.json?cftc_contract_market_code=023651&%24where=report_date_as_yyyy_mm_dd+%3E%3D+%272015-01-01T00%3A00%3A00%27&%24order=report_date_as_yyyy_mm_dd+ASC&%24limit=5000, https://publicreporting.cftc.gov/resource/72hh-3qpy.json?cftc_contract_market_code=067651&%24where=report_date_as_yyyy_mm_dd+%3E%3D+%272015-01-01T00%3A00%3A00%27&%24order=report_date_as_yyyy_mm_dd+ASC&%24limit=5000, https://publicreporting.cftc.gov/resource/72hh-3qpy.json?cftc_contract_market_code=06765T&%24where=report_date_as_yyyy_mm_dd+%3E%3D+%272015-01-01T00%3A00%3A00%27&%24order=report_date_as_yyyy_mm_dd+ASC&%24limit=5000, https://publicreporting.cftc.gov/resource/72hh-3qpy.json?cftc_contract_market_code=111659&%24where=report_date_as_yyyy_mm_dd+%3E%3D+%272015-01-01T00%3A00%3A00%27&%24order=report_date_as_yyyy_mm_dd+ASC&%24limit=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T11:48:10Z, 2026-11-16T11:48:20Z, 2026-11-16T11:48:25Z, 2026-11-16T11:48:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `managed_money_long` | Managed money long positions, futures only (the CFTC's m_money_positions_long_all), contracts | count | 2,488 |
| `managed_money_net` | Managed money long less short, computed by the ERW, contracts | count | 2,488 |
| `managed_money_short` | Managed money short positions, futures only (the CFTC's m_money_positions_short_all), contracts | count | 2,488 |
| `open_interest` | Open interest, futures only (the CFTC's open_interest_all), contracts | count | 2,488 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/cftc_cot_positions.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
