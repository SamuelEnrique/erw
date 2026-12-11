# `wb_commodity_prices_monthly`

One World Bank Pink Sheet commodity's average price in one month, nominal US dollars.

| | |
|---|---|
| Shape | series (wb family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 1960-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 11,139 in the staged file; 11,139 in coverage.csv; 11,139 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T09:58:30Z to 2026-10-23T09:58:30Z (each row's retrieved_at); header: Retrieved: 20261023T100026Z (UTC) by warehouse/connectors/wb_pink_sheet.py (the workbook retrieved 2026-10-23T09:58:30Z, last modified 2026-10-02T18:57:55Z) |
| Revisions | A snapshot, replaced whole by each run; vintage is the workbook's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | USD/MMBtu; USD/bbl; USD/t |
| Publishers | World Bank |
| Source | World Bank, World Bank Commodity Price Data (The Pink Sheet), https://www.worldbank.org/en/research/commodity-markets |
| License | CC BY 4.0, unless indicated otherwise in the data (the World Bank's Summary Terms of Use); cite "World Bank Commodity Price Data (The Pink Sheet)". ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/wb_commodity_prices_monthly.md |

## Cite

World Bank. World Bank Commodity Price Data (The Pink Sheet). Via the Energy Research Warehouse (ERW), table `wb_commodity_prices_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: wb_pink:<series name as a slug>. Type: text. values: wb_pink:aluminum, wb_pink:coal_australian, wb_pink:coal_south_african, wb_pink:copper, wb_pink:crude_oil_average, wb_pink:crude_oil_brent, wb_pink:crude_oil_dubai, wb_pink:crude_oil_wti, wb_pink:lead, wb_pink:liquefied_natural_gas_japan, wb_pink:natural_gas_europe, wb_pink:natural_gas_us, wb_pink:nickel, wb_pink:tin, wb_pink:zinc (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1960-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 801 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.14, highest 55385.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MMBtu, USD/bbl, USD/t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Empty on every row: world markets. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The series' name as the workbook writes it, not a pricing node. Type: text. values: Aluminum, Coal, Australian, Coal, South African, Copper, Crude oil, Brent, Crude oil, Dubai, Crude oil, WTI, Crude oil, average, Lead, Liquefied natural gas, Japan, Natural gas, Europe, Natural gas, US, Nickel, Tin, Zinc (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: worldbank:pink_sheet (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T09:58:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified time as the server sent it. Type: utc time. values: 2026-10-02T18:57:55Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `price` | The commodity's monthly price, nominal US dollars: USD/bbl for crude oil, USD/t for coal and the metals, USD/MMBtu for natural gas and LNG | USD/MMBtu | 2,199 |
| `price` | The commodity's monthly price, nominal US dollars: USD/bbl for crude oil, USD/t for coal and the metals, USD/MMBtu for natural gas and LNG | USD/bbl | 2,940 |
| `price` | The commodity's monthly price, nominal US dollars: USD/bbl for crude oil, USD/t for coal and the metals, USD/MMBtu for natural gas and LNG | USD/t | 6,000 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/wb_commodity_prices_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
