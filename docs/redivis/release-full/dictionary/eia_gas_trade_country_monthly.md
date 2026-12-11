# `eia_gas_trade_country_monthly`

One month's U.S. natural gas exports or imports with one country by one mode (pipeline, LNG by vessel, truck, compressed, re-exports), as a volume or a price.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1973-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 30,337 in the staged file; 30,337 in coverage.csv; 30,337 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T03:54:26Z to 2026-10-22T03:54:26Z (each row's retrieved_at); header: Retrieved: 20261022T035426Z (UTC) by warehouse/connectors/eia_gas_trade.py; 0 requests of 20 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf; USD/Mcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Monthly, exports by country (API v2), https://www.eia.gov/naturalgas/monthly/; U.S. Energy Information Administration (EIA), Natural Gas Monthly, imports by country (API v2), https://www.eia.gov/naturalgas/monthly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_trade_country_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Monthly, exports by country (API v2); Natural Gas Monthly, imports by country (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_trade_country_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_trade:<EIA series id>; countries are parts of the U.S. total of the same mode. Type: text. for example eia_gas_trade:N9100US2, eia_gas_trade:N9100US3, eia_gas_trade:N9102CN2; 207 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1973-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 643 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 890326.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf, USD/Mcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name (the mode and the country). Type: text. for example Compressed U.S. Natural Gas Exports (Million Cubic Feet), Compressed U.S. Natural Gas Imports (Million Cubic Feet), Compressed U.S. Natural Gas Imports from Canada (Million Cubic Feet); 207 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/move/expc, eia:natural-gas/move/impc (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/move/expc/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&start=1973-01, https://api.eia.gov/v2/natural-gas/move/impc/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&start=1973-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T03:54:26Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `price` | Price of the gas exported or imported, USD per thousand cubic feet | USD/Mcf | 9,458 |
| `volume` | Natural gas exported or imported in the month, million cubic feet | MMcf | 20,879 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_trade_country_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
