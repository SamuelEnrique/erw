# `stat_tj_tajikistan_electricity_annual`

One year's value of Tajikistan's electricity output by plant type, trade, losses or consumption by sector, from the Agency on Statistics' analytical table 11.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 1991 to 2025. |
| Span | 1991-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 475 in the staged file; 475 in coverage.csv; 475 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T10:07:12Z to 2026-10-25T10:07:12Z (each row's retrieved_at); header: Retrieved: 20261025T101039Z (UTC) by warehouse/connectors/stat_tj_tajikistan_electricity.py; the workbook retrieved 2026-10-25T10:07:12Z; last modified 2026-09-26T05:32:16Z |
| Revisions | Rewritten whole as one snapshot by each run from the saved workbook; vintage is the workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Agency on Statistics under the President of the Republic of Tajikistan |
| Source | Agency on Statistics under the President of the Republic of Tajikistan, Analytical table: Electricity output, trade and consumption, 1991-2025, https://www.stat.tj/wp-content/uploads/2026/09/table_11-1.xlsx |
| License | CC BY 4.0, the site's footer; a link to www.stat.tj is required. Credit: Agency on Statistics under the President of the Republic of Tajikistan, www.stat.tj. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/stat_tj_tajikistan_electricity_annual.md |

## Cite

Agency on Statistics under the President of the Republic of Tajikistan. Analytical table: Electricity output, trade and consumption, 1991-2025. Via the Energy Research Warehouse (ERW), table `stat_tj_tajikistan_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: tajstat:tj:<item>. Type: text. values: tajstat:tj:agriculture, tajstat:tj:construction, tajstat:tj:consumption, tajstat:tj:discrepancy, tajstat:tj:exports, tajstat:tj:households, tajstat:tj:hydro, tajstat:tj:imports, tajstat:tj:industry, tajstat:tj:losses, tajstat:tj:other_sectors, tajstat:tj:output, tajstat:tj:thermal, tajstat:tj:transport (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1991-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 35 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1000000.0, highest 24000000.0; 149 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: TJ on every row. Type: text. values: TJ (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The row's label, not a pricing node. Type: text. values: Agriculture, Construction, Discrepancy, Exports, Households, Hydropower, Imports, Industry, Losses, Other sectors, Output, Thermal power, Total internal consumption (by sector), Transport (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: stat_tj:analytical_table_11 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.stat.tj/wp-content/uploads/2026/09/table_11-1.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T10:07:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified (UTC). Type: utc time. values: 2026-09-26T05:32:16Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Consumption, total or by sector | MWh | 245 |
| `distribution_losses` | Distribution losses | MWh | 35 |
| `exports` | Exports | MWh | 35 |
| `generation` | Electricity output, total or by plant type (hydropower, thermal power) | MWh | 104 |
| `imports` | Imports | MWh | 35 |
| `statistical_difference` | Discrepancy, as the table names it | MWh | 21 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/stat_tj_tajikistan_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
