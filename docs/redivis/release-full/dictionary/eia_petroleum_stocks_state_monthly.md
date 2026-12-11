# `eia_petroleum_stocks_state_monthly`

One month's end stocks of one petroleum product at refineries, bulk terminals and natural gas plants in one state, PADD or the U.S.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); a month-end stock. |
| Span | 2015-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 73,997 in the staged file; 73,997 in coverage.csv; 73,997 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T07:48:20Z to 2026-10-24T07:48:20Z (each row's retrieved_at); header: Retrieved: 20261024T074820Z (UTC) by warehouse/connectors/eia_petroleum_stocks_state.py; 0 requests of 12 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum stocks at refineries, bulk terminals and natural gas plants by state (API v2, petroleum/stoc/st), https://www.eia.gov/petroleum/supply/monthly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_petroleum_stocks_state_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum stocks at refineries, bulk terminals and natural gas plants by state (API v2, petroleum/stoc/st). Via the Energy Research Warehouse (ERW), table `eia_petroleum_stocks_state_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_petroleum_stocks_state:<EIA series id>. Type: text. for example eia_petroleum_stocks_state:E_EPOBGC0_STR_NUS_MBBL, eia_petroleum_stocks_state:E_EPOBGC0_STR_R10_MBBL, eia_petroleum_stocks_state:E_EPOBGC0_STR_R20_MBBL; 593 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 139 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 201559.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for a PADD or the nation. Type: text. for example US, US-AK, US-AL; 51 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example Alabama Conventional Gasoline Blending Components Stocks at Refineries, Bulk Terminals, and Natural Gas Plants (Thousand Barrels), Alabama Conventional Motor Gasoline Stocks at Refineries, Bulk Terminals, and Natural Gas Plants (Thousand Barrels), Alabama Distillate Fuel Oil Stocks at Refineries, Bulk Terminals, and Natural Gas Plants (Thousand Barrels); 593 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/stoc/st (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/stoc/st/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=STR&start=2015-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T07:48:20Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_area` | EIA's area code (NUS, a PADD such as R10, or a state) | none | Type: text. for example NUS, R10, R20; 56 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: duoarea. |
| `x_product` | EIA's product code (for example EPD0 distillate fuel oil, EPLLPA propane) | none | Type: text. values: EPD0, EPD00H, EPDM10, EPDXL0, EPLLPA, EPM0C, EPM0F, EPM0R, EPOBG, EPOBGC0, EPOBGR0, EPPK, EPPR (read 2026-11-20). An empty cell: never empty. The source's name: product. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `stocks_refineries_terminals_gas_plants` | Stocks of the product at refineries, bulk terminals and natural gas plants at the month's end, thousand barrels | kbbl | 73,997 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_petroleum_stocks_state_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
