# `eia_gas_consumption_state_monthly`

One state's (or the nation's) monthly natural gas consumption by one sector, or in total, from EIA's Natural Gas Monthly.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2001-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 63,420 in the staged file; 63,420 in coverage.csv; 63,420 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T20:22:19Z to 2026-10-21T20:22:19Z (each row's retrieved_at); header: Retrieved: 20261021T202219Z (UTC) by warehouse/connectors/eia_gas_consumption_state.py; 0 requests of 30 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Monthly, consumption by state (API v2), https://www.eia.gov/naturalgas/monthly/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_consumption_state_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Monthly, consumption by state (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_consumption_state_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_consumption:<process>:<area>. Type: text. for example eia_gas_consumption:VC0:NUS, eia_gas_consumption:VCS:NUS, eia_gas_consumption:VCS:SAK; 208 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2001-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 307 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 3921586.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example Alabama Natural Gas Deliveries to Electric Power Consumers (MMcf), Alabama Natural Gas Industrial Consumption (MMcf), Alabama Natural Gas Residential Consumption (MMcf); 208 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/cons/sum (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/cons/sum/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=VRS&facets%5Bprocess%5D%5B%5D=VCS&facets%5Bprocess%5D%5B%5D=VIN&facets%5Bprocess%5D%5B%5D=VEU&facets%5Bprocess%5D%5B%5D=VC0&start=2001-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T20:22:19Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption_commercial` | Natural gas delivered to commercial consumers (VCS), million cubic feet | MMcf | 15,943 |
| `consumption_electric_power` | Natural gas delivered to electric power consumers (VEU), million cubic feet | MMcf | 15,395 |
| `consumption_industrial` | Natural gas delivered to industrial consumers (VIN), million cubic feet | MMcf | 15,827 |
| `consumption_residential` | Natural gas delivered to residential consumers (VRS), million cubic feet | MMcf | 15,948 |
| `consumption_total` | Total natural gas consumption (VC0), million cubic feet; holds the others and more, so leave it out of a sum | MMcf | 307 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_consumption_state_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
