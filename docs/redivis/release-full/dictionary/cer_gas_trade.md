# `cer_gas_trade`

One measure of Canada's natural gas trade with the United States in one month (pipeline exports in total or by U.S. region of the border crossing, LNG exports, imports, or the export or import price), from the CER's Natural Gas Trade Summary.

| | |
|---|---|
| Shape | series (cer family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M. |
| Span | 2010-01-01T00:00:00Z to 2025-12-01T00:00:00Z (P1M) |
| Rows | 1,427 in the staged file; 1,427 in coverage.csv; 1,427 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:01:13Z to 2026-10-23T08:01:13Z (each row's retrieved_at); header: Retrieved: 20261023T080430Z (UTC) by warehouse/connectors/cer_gas_trade.py (the workbook retrieved 2026-10-23T08:01:13Z, last modified 2026-04-01T18:56:47Z) |
| Revisions | A snapshot; each run replaces the table whole. vintage is the workbook's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | Mcf; USD/MMBtu |
| Publishers | Canada Energy Regulator (CER) |
| Source | Canada Energy Regulator (CER), Natural Gas Trade Summary, https://www.cer-rec.gc.ca/en/data-analysis/energy-commodities/natural-gas/statistics/natural-gas-trade-summary/index.html |
| License | the CER's terms allow non-commercial reproduction with the title and author, stating that it is a copy not produced in affiliation with or with the endorsement of the CER; commercial redistribution needs the CER's written permission. This table is a copy of the version available at the CER website and has not been produced in affiliation with, or with the endorsement of, the CER. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cer_gas_trade.md |

## Cite

Canada Energy Regulator (CER). Natural Gas Trade Summary. Via the Energy Research Warehouse (ERW), table `cer_gas_trade`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cer_gas_trade:CA (pipeline trade with the U.S.), cer_gas_trade:CA:US_WEST, :US_MIDWEST, :US_EAST (exports by U.S. region of the crossing), cer_gas_trade:CA:LNG (LNG exports). Type: text. values: cer_gas_trade:CA, cer_gas_trade:CA:LNG, cer_gas_trade:CA:US_EAST, cer_gas_trade:CA:US_MIDWEST, cer_gas_trade:CA:US_WEST (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-01-01T00:00:00Z, latest 2025-12-01T00:00:00Z; 192 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 332410409.6888432; 1416 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: Mcf, USD/MMBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always CA. Type: text. values: CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The measure in words (Canada, natural gas export price), not a pricing node. Type: text. values: Canada, LNG exports (gaseous equivalent), Canada, natural gas export price, Canada, natural gas import price, Canada, natural gas imports from the U.S., Canada, natural gas pipeline exports to the U.S., Canada, natural gas pipeline exports to the U.S. East, Canada, natural gas pipeline exports to the U.S. Midwest, Canada, natural gas pipeline exports to the U.S. West (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: cer:natural_gas_trade_summary (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.cer-rec.gc.ca/en/data-analysis/energy-commodities/natural-gas/statistics/natural-gas-trade-summary/natural-gas-trades-summary-resume-echanges-commerciaux-gaz-naturel.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:01:13Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time, one value in every row. Type: utc time. values: 2026-04-01T18:56:47Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `export_price` | The CER's price of Canada's natural gas exports in the month, USD/MMBtu | USD/MMBtu | 192 |
| `exports` | Natural gas exported to the United States in the month (by pipeline, or as LNG in its gaseous equivalent), Mcf (thousand cubic feet) | Mcf | 923 |
| `import_price` | The CER's price of Canada's natural gas imports in the month, USD/MMBtu | USD/MMBtu | 156 |
| `imports` | Natural gas imported from the United States in the month, Mcf (thousand cubic feet), 2010 to 2022 | Mcf | 156 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/cer_gas_trade.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
