# `eia_coal_trade_price_annual`

One year's average price of U.S. coal exports or imports of one rank with one country through one customs district, from EIA's Quarterly Coal Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2000-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 24,623 in the staged file; 24,623 in coverage.csv; 24,623 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T23:48:44Z to 2026-10-21T23:48:44Z (each row's retrieved_at); header: Retrieved: 20261021T234844Z (UTC) by warehouse/connectors/eia_coal_trade_price.py; 0 requests of 18 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Quarterly Coal Report, exports and imports (API v2), https://www.eia.gov/coal/production/quarterly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Quarterly Coal Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_coal_prices.md |

## Cite

U.S. Energy Information Administration (EIA). Quarterly Coal Report, exports and imports (API v2). Via the Energy Research Warehouse (ERW), table `eia_coal_trade_price_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_coal_trade:<exportImportType>:<coalRankId>:<countryId>:<customsDistrictId>. Type: text. for example eia_coal_trade:Exports:COK:AE:BA_MD, eia_coal_trade:Exports:COK:AE:HG_TX, eia_coal_trade:Exports:COK:AE:LA_CA; 3460 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2000-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 26 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 7.92, highest 9546.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's names (exports or imports, country, rank, customs district). Type: text. for example Exports, Afghanistan, All, Seattle, WA, Exports, Afghanistan, All, Total, Exports, Afghanistan, Steam Coal, Seattle, WA; 3460 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:coal/exports-imports-quantity-price (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/coal/exports-imports-quantity-price/data/?api_key=REDACTED&frequency=annual&data%5B%5D=price&start=2000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T23:48:44Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `price` | Average price of the coal exported or imported, USD per short ton | USD/short_ton | 24,623 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_coal_trade_price_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
