# `eia_petroleum_stocks_monthly`

One month's end stocks of one petroleum product (gasoline, distillate and its grades, propane, residual fuel) in the U.S., a PADD or a PADD 1 sub-district.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); a month-end stock. |
| Span | 2001-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 18,247 in the staged file; 18,247 in coverage.csv; 18,247 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T23:17:29Z to 2026-10-21T23:17:29Z (each row's retrieved_at); header: Retrieved: 20261021T231729Z (UTC) by warehouse/connectors/eia_petroleum_stocks.py; 0 requests of 19 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, product stocks (API v2), https://www.eia.gov/petroleum/supply/monthly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_petroleum_stocks_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, product stocks (API v2). Via the Energy Research Warehouse (ERW), table `eia_petroleum_stocks_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_petroleum_stocks:<EIA series id>. Type: text. for example eia_petroleum_stocks:ESM_EPD00H_SAE_R1X_MBBL, eia_petroleum_stocks:ESM_EPD00H_SAE_R1Y_MBBL, eia_petroleum_stocks:ESM_EPD00H_SAE_R1Z_MBBL; 63 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2001-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 307 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 265711.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the PADDs included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example Central Atlantic (PADD 1B) Ending Stocks of Distillate Fuel Oil (Thousand Barrels), Central Atlantic (PADD 1B) Ending Stocks of Distillate Fuel Oil, 0 to 15 ppm Sulfur (Thousand Barrels), Central Atlantic (PADD 1B) Ending Stocks of Distillate Fuel Oil, Greater Than 500 ppm Sulfur (Thousand Barrels); 63 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/stoc/ts (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/stoc/ts/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=SAE&start=2001-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T23:17:29Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `ending_stocks` | Ending stocks of the product at the month's end, thousand barrels | kbbl | 18,247 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_petroleum_stocks_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
