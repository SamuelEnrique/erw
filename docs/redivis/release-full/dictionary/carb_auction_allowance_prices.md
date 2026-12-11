# `carb_auction_allowance_prices`

One cap-and-trade auction's (California, joint with Quebec) value of one result for its current-vintage or advance-vintage allowances.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the auction month at 00:00:00Z (the summary gives no day); freq P3M. |
| Span | 2012-11-01T00:00:00Z to 2026-11-01T00:00:00Z (P3M) |
| Rows | 342 in the staged file; 342 in coverage.csv; 342 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-12-11T18:10:43Z to 2026-12-11T18:10:43Z (each row's retrieved_at); header: Retrieved: 20261211T181042Z (UTC) by warehouse/connectors/carbon_auctions.py |
| Revisions | Merged by (entity, variable, ts_utc); each run reads the whole summary and replaces every row; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/tCO2; count |
| Publishers | CARB |
| Source | California Air Resources Board (CARB), Summary of California and Joint Auction Settlement Prices and Results, https://ww2.arb.ca.gov/our-work/programs/cap-and-trade-program/auction-information |
| License | public (session 324, the document's clause wins: docs/licenses.md, read 10, the State of California's conditions of use: "information presented on this website, unless otherwise indicated, is considered in the public domain"; CARB's own page was not read). Credit: California Air Resources Board. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/carb_auction_allowance_prices.md |

## Cite

California Air Resources Board (CARB). Summary of California and Joint Auction Settlement Prices and Results. Via the Energy Research Warehouse (ERW), table `carb_auction_allowance_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: carb:current_auction (the current-vintage allowances sold at the auction) or carb:advance_auction (the advance-vintage allowances). Type: text. values: carb:advance_auction, carb:current_auction (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2012-11-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 56 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 10.0, highest 98215920.0; 189 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/tCO2, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The auction as CARB numbers it (Auction #1 to #8, Joint Auction #1 to #48), not a pricing node. Type: text. for example Auction #1, Auction #2, Auction #3; 56 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: carb:auction-results-summary (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ww2.arb.ca.gov/sites/default/files/2020-08/results_summary.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T17:37:37Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `allowances_offered` | Allowances offered at the auction (one allowance is one metric ton of CO2 equivalent) | count | 114 |
| `allowances_sold` | Allowances sold at the auction | count | 114 |
| `settlement_price` | The auction's settlement price, USD per metric ton of CO2 equivalent | USD/tCO2 | 114 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/carb_auction_allowance_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
