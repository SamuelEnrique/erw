# `eia861_dynamic_pricing`

One utility's customers enrolled in dynamic pricing programs in one state, balancing authority and customer sector, for one year, with the kinds of program it marks, from Form EIA-861's dynamic pricing file.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 33,157 in the staged file; 33,157 in coverage.csv; 33,157 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T031259Z (UTC) by warehouse/connectors/eia861_programs.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. EIA's aggregates 88888 and 99999 left out; a '.' cell has no row. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, dynamic pricing, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_programs.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, dynamic pricing. Via the Energy Research Warehouse (ERW), table `eia861_dynamic_pricing`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_dp:<utility number>:<state>:<balancing authority>; ends in a colon before 2017 (no balancing authority column) and where EIA gives none. Type: text. for example eia861_dp:10000:KS:, eia861_dp:10000:KS:SWPP, eia861_dp:10000:MO:; 1751 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 3328070.0; 4335 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 54 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example 4-County Electric Power Assn, A & N Electric Coop, AEP Texas Central Company; 974 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:dynamic_pricing (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 55, highest 66867; 907 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state, two-letter postal code | none | Type: text. for example AK, AL, AR; 54 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority (the grid operator of the area) code EIA gives for the row | none | Type: text. for example AEC, AECI, AMPL; 48 distinct values (read 2026-11-20). An empty cell: Before 2017, when EIA added the column, and where EIA gives none. |
| `x_tou_residential` | Whether the utility offers time of use pricing to residential customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_tou_commercial` | Whether the utility offers time of use pricing to commercial customers, Y or N as EIA marks it (20 rows hold X) | none | Type: text. values: N, X, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_tou_industrial` | Whether the utility offers time of use pricing to industrial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_tou_transportation` | Whether the utility offers time of use pricing to transportation customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_rtp_residential` | Whether the utility offers real time pricing to residential customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_rtp_commercial` | Whether the utility offers real time pricing to commercial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_rtp_industrial` | Whether the utility offers real time pricing to industrial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_rtp_transportation` | Whether the utility offers real time pricing to transportation customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_vpp_residential` | Whether the utility offers variable peak pricing to residential customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_vpp_commercial` | Whether the utility offers variable peak pricing to commercial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_vpp_industrial` | Whether the utility offers variable peak pricing to industrial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_vpp_transportation` | Whether the utility offers variable peak pricing to transportation customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_cpp_residential` | Whether the utility offers critical peak pricing to residential customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_cpp_commercial` | Whether the utility offers critical peak pricing to commercial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_cpp_industrial` | Whether the utility offers critical peak pricing to industrial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_cpp_transportation` | Whether the utility offers critical peak pricing to transportation customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_cpr_residential` | Whether the utility offers a critical peak rebate to residential customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_cpr_commercial` | Whether the utility offers a critical peak rebate to commercial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_cpr_industrial` | Whether the utility offers a critical peak rebate to industrial customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |
| `x_cpr_transportation` | Whether the utility offers a critical peak rebate to transportation customers, Y or N as EIA marks it | none | Type: text. values: N, Y (read 2026-11-20). An empty cell: EIA's cell is empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `customers_enrolled_commercial` | Commercial customers on a dynamic pricing program, count | count | 7,213 |
| `customers_enrolled_industrial` | Industrial customers on a dynamic pricing program, count | count | 6,586 |
| `customers_enrolled_residential` | Residential customers on a dynamic pricing program, count | count | 6,713 |
| `customers_enrolled_total` | All customers on a dynamic pricing program, count | count | 8,387 |
| `customers_enrolled_transportation` | Transportation customers on a dynamic pricing program, count | count | 4,258 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_dynamic_pricing.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
