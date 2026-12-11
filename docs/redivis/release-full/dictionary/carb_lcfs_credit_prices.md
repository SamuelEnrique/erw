# `carb_lcfs_credit_prices`

One week's value of one Low Carbon Fuel Standard credit measure, as the California Air Resources Board publishes it.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the Monday of the week (Monday to Sunday) at 00:00:00Z; freq P1W. |
| Span | 2019-01-07T00:00:00Z to 2026-11-09T00:00:00Z (P1W) |
| Rows | 1,148 in the staged file; 1,148 in coverage.csv; 1,148 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-15T17:49:36Z to 2026-12-04T15:25:52Z (each row's retrieved_at); header: Retrieved: 20261204T152521Z (UTC) by warehouse/connectors/carb_lcfs.py |
| Revisions | Rewritten whole by each run (the whole history from 2019 is read each run, so revisions are picked up); vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261204T161524Z-github (2026-12-04T16:15:24Z) |
| Units | USD/tCO2; tCO2 |
| Publishers | CARB |
| Source | California Air Resources Board (CARB), Weekly LCFS Credit Transfer Activity Report, weekly average credit price, https://ww2.arb.ca.gov/resources/documents/weekly-lcfs-credit-transfer-activity-reports |
| License | public. California's Conditions of Use (https://www.ca.gov/use/): information on the State's websites is, unless otherwise indicated, in the public domain. Credit: California Air Resources Board. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/carb_lcfs_credit_prices.md |

## Cite

California Air Resources Board (CARB). Weekly LCFS Credit Transfer Activity Report, weekly average credit price. Via the Energy Research Warehouse (ERW), table `carb_lcfs_credit_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: carb:lcfs_credit on every row. Type: text. values: carb:lcfs_credit (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-07T00:00:00Z, latest 2026-11-02T00:00:00Z; 409 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 41.29, highest 6039846.0; 1105 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/tCO2, tCO2 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: LCFS credit on every row, not a pricing node. Type: text. values: LCFS credit (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: carb:lcfs_weekly_credit_price (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ww2.arb.ca.gov/sites/default/files/2026-11/Weekly%20LCFS%20Credit%20Activity%20%28upto%208%20Nov%2C%202026%29.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-15T17:49:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `credit_price_type1_weekly_avg` | Volume-weighted average price of the week's non-zero Type 1 credit transfers (executed within 10 days of the agreement), USD per credit (one metric ton of CO2 equivalent) | USD/tCO2 | 369 |
| `credit_price_weekly_avg` | Volume-weighted average price of all the week's non-zero credit transfers, USD per credit (one metric ton of CO2 equivalent) | USD/tCO2 | 410 |
| `credit_volume` | Credits transferred in the week | tCO2 | 369 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/carb_lcfs_credit_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
