# `eia861_utility_reliability`

One distribution utility's reliability index (SAIDI, SAIFI or CAIDI) or customers covered, under the IEEE 1366 standard or its own other method, in one state, for one year, from Form EIA-861's reliability file.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 90,705 in the staged file; 90,705 in coverage.csv; 90,705 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T004410Z (UTC) by warehouse/connectors/eia861_reliability.py (the zips as saved by earlier runs) |
| Revisions | A run merges the years it reads into the table on (entity, variable, ts_utc): a year read again replaces its own rows, every other row is kept. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count; interruption/customer; minute/customer; minute/interruption |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, reliability, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_utility_reliability.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, reliability. Via the Energy Research Warehouse (ERW), table `eia861_utility_reliability`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_reliability:<utility number>:<state>. Type: text. for example eia861_reliability:10000:KS, eia861_reliability:10000:MO, eia861_reliability:10005:KS; 1288 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 6071776.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, interruption/customer, minute/customer, minute/interruption (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, territories included. Type: text. for example US-AK, US-AL, US-AR; 55 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example 4-County Electric Power Assn, A & N Electric Coop, AEP Texas Central Company; 1316 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:reliability (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 84, highest 66101; 1215 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state or territory, two-letter postal code | none | Type: text. for example AK, AL, AR; 55 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ownership` | EIA's ownership class (Cooperative, Investor Owned, Municipal and others) | none | Type: text. values: Cooperative, Federal, Investor Owned, Municipal, Political Subdivision, Retail Power Marketer, State (read 2026-11-20). An empty cell: never empty. The source's name: Ownership. |
| `x_ieee_auto_recorded` | Whether outages are recorded automatically for the IEEE figures, Y or N as EIA gives it (a few lower-case y) | none | Type: text. values: N, Y, y (read 2026-11-20). An empty cell: EIA's cell is empty (no IEEE figures, mostly). The source's name: Outages Recorded Automatically. |
| `x_ieee_highest_voltage_kv` | The highest distribution voltage the IEEE figures cover | kV | Unit: kV. Type: number. lowest 0.0, highest 138.0; 67 distinct values (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Highest Dist. Voltage. |
| `x_other_auto_recorded` | Whether outages are recorded automatically for the other-method figures, Y or N as EIA gives it (a few lower-case y) | none | Type: text. values: N, Y, y (read 2026-11-20). An empty cell: EIA's cell is empty (no other-method figures, mostly). The source's name: Outages Recorded Automatically. |
| `x_other_highest_voltage_kv` | The highest distribution voltage the other-method figures cover | kV | Unit: kV. Type: number. lowest 0.1, highest 69.0; 51 distinct values (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Highest Dist. Voltage. |
| `x_other_inactive_included` | Whether inactive accounts are included under the other method, Y or N as EIA gives it | none | Type: text. values: N, Y, y (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Inactive Accounts Included. |
| `x_other_momentary` | EIA's code for whether momentary interruptions are counted under the other method (values 5, F, L, O, not explained in the repository) | none | Type: text. values: 5, F, L, O (read 2026-11-20). An empty cell: EIA's cell is empty. The source's name: Momentary Interruptions. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `ieee_caidi_minus_los` | CAIDI under IEEE 1366, major event days included, loss of supply removed, minutes per interruption (EIA's CAIDI Minus MED of 2015 to 2020) | minute/interruption | 6,187 |
| `ieee_caidi_with_med` | CAIDI under IEEE 1366: minutes per interruption, all events (major event days included) | minute/interruption | 7,517 |
| `ieee_caidi_without_med` | CAIDI under IEEE 1366, major event days left out, minutes per interruption | minute/interruption | 7,131 |
| `ieee_customers` | The customers the IEEE figures cover, count | count | 8,062 |
| `ieee_saidi_minus_los` | SAIDI under IEEE 1366, major event days included, interruptions from a loss of supply (upstream generation or transmission) removed, minutes per customer | minute/customer | 6,703 |
| `ieee_saidi_with_med` | SAIDI under IEEE 1366: minutes of sustained interruption per customer in the year, all events (major event days included) | minute/customer | 7,997 |
| `ieee_saidi_without_med` | SAIDI under IEEE 1366, major event days left out, minutes per customer | minute/customer | 7,659 |
| `ieee_saifi_minus_los` | SAIFI under IEEE 1366, major event days included, loss of supply removed, interruptions per customer | interruption/customer | 6,257 |
| `ieee_saifi_with_med` | SAIFI under IEEE 1366: sustained interruptions per customer in the year, all events (major event days included) | interruption/customer | 7,522 |
| `ieee_saifi_without_med` | SAIFI under IEEE 1366, major event days left out, interruptions per customer | interruption/customer | 7,153 |
| `other_caidi_with_med` | CAIDI by the utility's other method, all events, minutes per interruption | minute/interruption | 2,760 |
| `other_caidi_without_med` | CAIDI by the utility's other method, major event days left out, minutes per interruption | minute/interruption | 2,080 |
| `other_customers` | The customers the other-method figures cover, count | count | 3,196 |
| `other_saidi_with_med` | SAIDI by the utility's other method, all events, minutes per customer | minute/customer | 3,119 |
| `other_saidi_without_med` | SAIDI by the utility's other method, major event days left out, minutes per customer | minute/customer | 2,442 |
| `other_saifi_with_med` | SAIFI by the utility's other method, all events, interruptions per customer | interruption/customer | 2,795 |
| `other_saifi_without_med` | SAIFI by the utility's other method, major event days left out, interruptions per customer | interruption/customer | 2,125 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_utility_reliability.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
