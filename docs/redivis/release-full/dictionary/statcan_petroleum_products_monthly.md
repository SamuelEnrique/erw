# `statcan_petroleum_products_monthly`

One area's value of one supply or disposition item for one petroleum product in one month, from Statistics Canada table 25-10-0081-01.

| | |
|---|---|
| Shape | series (statcan family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (a month, not an instant); freq P1M. |
| Span | 2019-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 112,385 in the staged file; 112,385 in coverage.csv; 112,385 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T09:05:20Z to 2026-10-24T09:05:20Z (each row's retrieved_at); header: Retrieved: 20261024T093019Z (UTC) by warehouse/connectors/statcan_petroleum_products.py; the file retrieved 2026-10-24T09:05:20Z |
| Revisions | A snapshot; each run asks the zip again and writes the whole table; vintage is the zip's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | m3 |
| Publishers | Statistics Canada |
| Source | Statistics Canada, Table 25-10-0081-01, Petroleum products by supply and disposition, monthly, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510008101 |
| License | public (the Statistics Canada Open Licence; see license_verdicts.csv). Source: Statistics Canada, Table 25-10-0081-01. This does not constitute an endorsement by Statistics Canada of this product. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statcan_petroleum_products_monthly.md |

## Cite

Statistics Canada. Table 25-10-0081-01, Petroleum products by supply and disposition, monthly. Via the Energy Research Warehouse (ERW), table `statcan_petroleum_products_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statcan_pp:<area>:<product>, the area ca or a province's or territory's postal code in lower case. Type: text. for example statcan_pp:ab:asphalt, statcan_pp:ab:aviation_gasoline_blending_components, statcan_pp:ab:butane; 406 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 91 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1222456.0, highest 10421525.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: m3 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA for Canada, CA-<province> for a province or territory. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NT, CA-NU, CA-ON, CA-PE, CA-QC, CA-SK, CA-YT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>: <item>: <product> as StatCan names them, not a pricing node. Type: text. for example Alberta: Ending stocks: Asphalt, Alberta: Ending stocks: Aviation gasoline blending components, Alberta: Ending stocks: Distillate fuel oil; 1331 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statcan:25-10-0081-01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www150.statcan.gc.ca/n1/tbl/csv/25100081-eng.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T09:05:20Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of StatCan's zip. Type: utc time. values: 2026-09-29T12:30:43Z (read 2026-11-20). |
| `x_product` | The petroleum product, StatCan's name (31 products) | none | Type: text. for example Asphalt, Aviation gasoline blending components, Butane; 31 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Products. |
| `x_parent` | The product this one is part of, StatCan's name | none | Type: text. values: Finished petroleum products, Hydrocarbon gas liquids, Natural gas liquids, Other liquids, Renewable fuels (read 2026-11-20). An empty cell: One of the three top products (hydrocarbon gas liquids, other liquids, finished petroleum products). |
| `x_total` | yes where the product has parts in the table, never to be summed with them | none | Type: text. values: yes (read 2026-11-20). An empty cell: The product has no parts in the table. |
| `x_vector` | StatCan's vector identifier of the series | none | Type: text. for example v1251227408, v1251227409, v1251227410; 1331 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VECTOR. |
| `x_revised` | r where StatCan marks the figure revised; no row holds one | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: StatCan gives no symbol (every row now). The source's name: SYMBOL. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `adjustments` | Adjustments, m3 (Canada only) | m3 | 668 |
| `ending_stocks` | Ending stocks, m3 | m3 | 16,200 |
| `exports` | Exports, m3 | m3 | 20,408 |
| `field_production` | Field production, m3 | m3 | 1,183 |
| `imports` | Imports, m3 | m3 | 24,206 |
| `products_supplied` | Products supplied, m3 (Canada only) | m3 | 1,238 |
| `refinery_inputs` | Refinery and blender net inputs, m3 (net, can be negative) | m3 | 6,381 |
| `refinery_production` | Refinery and blender net production, m3 (net, can be negative) | m3 | 15,430 |
| `renewable_production` | Renewable fuel plant net production, m3 | m3 | 463 |
| `stock_change` | Stock change, m3 (positive for a build) | m3 | 26,208 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statcan_petroleum_products_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
