# `eia_gas_storage_state_monthly`

One state's, region's or the nation's monthly natural gas in underground storage (a month-end stock) or injections and withdrawals (a flow over the month).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); a stock is at the month's end, a flow over the month. |
| Span | 2001-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 55,015 in the staged file; 55,015 in coverage.csv; 55,015 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T21:13:51Z to 2026-10-21T21:13:51Z (each row's retrieved_at); header: Retrieved: 20261021T211351Z (UTC) by warehouse/connectors/eia_gas_storage_state.py; 0 requests of 30 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Monthly, underground storage by state (API v2), https://www.eia.gov/naturalgas/monthly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_storage_state_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Monthly, underground storage by state (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_storage_state_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_storage:<process>:<area>. Type: text. for example eia_gas_storage:SAB:NUS, eia_gas_storage:SAB:R48, eia_gas_storage:SAB:R83; 205 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2001-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 307 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 8432410.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US, US-AK, US-AL; 32 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example AGA Eastern Consuming Region Natural Gas Underground Storage Withdrawals (MMcf), AGA Eastern Consuming Region Natural Gas Injections into Underground Storage (MMcf), AGA Eastern Consuming Region Natural Gas Underground Storage Volume (MMcf); 205 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/stor/sum (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/stor/sum/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=SAO&facets%5Bprocess%5D%5B%5D=SAB&facets%5Bprocess%5D%5B%5D=SAT&facets%5Bprocess%5D%5B%5D=SAI&facets%5Bprocess%5D%5B%5D=SAW&start=2001-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T21:13:51Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `base_gas` | Base gas (gas left in place to keep pressure) at the month's end (SAB), million cubic feet | MMcf | 11,186 |
| `injections` | Gas injected into storage in the month (SAI), million cubic feet | MMcf | 10,750 |
| `total_gas` | Total gas in storage, working and base (SAT), million cubic feet | MMcf | 11,186 |
| `withdrawals` | Gas withdrawn from storage in the month (SAW), million cubic feet | MMcf | 10,744 |
| `working_gas` | Working gas in storage at the month's end (SAO), million cubic feet | MMcf | 11,149 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_storage_state_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
