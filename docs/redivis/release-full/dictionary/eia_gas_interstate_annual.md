# `eia_gas_interstate_annual`

One year's natural gas movement between a pair of areas (states, the federal Gulf, Canada, Mexico, other countries) for one process, from EIA's Natural Gas Annual.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1997-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 29,470 in the staged file; 29,470 in coverage.csv; 29,470 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T22:16:43Z to 2026-10-21T22:16:43Z (each row's retrieved_at); header: Retrieved: 20261021T221643Z (UTC) by warehouse/connectors/eia_gas_interstate.py; 0 requests of 19 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Annual, interstate movements (API v2), https://www.eia.gov/naturalgas/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_interstate_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Annual, interstate movements (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_interstate_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_interstate:<process>:<from-to pair>; Z00 is the first area's total, Z0R and Z0S its parts. Type: text. for example eia_gas_interstate:EEI:NUS-Z00, eia_gas_interstate:EEI:R3FM-Z00, eia_gas_interstate:EEI:SAK-NCA; 1903 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1997-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 28 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -6498093.0, highest 78835235.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the pair's first area, US otherwise. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name, naming both areas. Type: text. for example Alabama Natural Gas International Receipts (Million Cubic Feet), Alabama Natural Gas Net International Receipts (Million Cubic Feet), Alabama Natural Gas International & Interstate Deliveries (MMcf); 1888 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/move/ist (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/move/ist/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=MIN&facets%5Bprocess%5D%5B%5D=MID&facets%5Bprocess%5D%5B%5D=MIR&facets%5Bprocess%5D%5B%5D=IMB&facets%5Bprocess%5D%5B%5D=EEI&facets%5Bprocess%5D%5B%5D=IMI&facets%5Bprocess%5D%5B%5D=MIE&facets%5Bprocess%5D%5B%5D=MIT&facets%5Bprocess%5D%5B%5D=MIF&start=1997 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T22:16:43Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `deliveries` | Interstate deliveries (MID), million cubic feet | MMcf | 6,286 |
| `deliveries_exports` | Deliveries including exports (MIF), million cubic feet | MMcf | 1,416 |
| `exports_intransit` | International deliveries including gas in transit (EEI), million cubic feet | MMcf | 1,691 |
| `imports_intransit` | International receipts including gas in transit (IMI), million cubic feet | MMcf | 1,531 |
| `net_across_borders` | Net movement across borders (IMB), million cubic feet | MMcf | 2,152 |
| `net_receipts` | Net interstate receipts (MIN), million cubic feet | MMcf | 7,220 |
| `net_receipts_imports` | Net receipts including imports (MIE), million cubic feet | MMcf | 1,457 |
| `receipts` | Interstate receipts (MIR), million cubic feet | MMcf | 6,287 |
| `receipts_imports` | Receipts including imports (MIT), million cubic feet | MMcf | 1,430 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_interstate_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
