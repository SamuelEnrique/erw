# `eia_gas_balance_annual`

One state's (or the nation's or the federal Gulf's) yearly natural gas supply or disposition figure for one process, from EIA's Natural Gas Annual.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1997-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 11,274 in the staged file; 11,274 in coverage.csv; 11,274 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T23:21:38Z to 2026-10-21T23:21:38Z (each row's retrieved_at); header: Retrieved: 20261021T232138Z (UTC) by warehouse/connectors/eia_gas_balance.py; 0 requests of 16 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Annual, supply and disposition (API v2), https://www.eia.gov/naturalgas/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_balance_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Annual, supply and disposition (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_balance_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_balance:<process>:<area>, EIA's process code and area (S<state>, NUS, R3FM, with EIA's -Z00 and -Z0S forms). Type: text. for example eia_gas_balance:EEI:NUS-Z00, eia_gas_balance:EEI:R3FM-Z00, eia_gas_balance:EEI:SAK-Z00; 460 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1997-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 29 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2019157.0, highest 74778078.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for a state area, US otherwise. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example Alabama Natural Gas International Receipts (Million Cubic Feet), Alabama Dry Natural Gas Production (Million Cubic Feet), Alabama Natural Gas Underground Storage Withdrawals (MMcf); 460 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/sum/snd (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/sum/snd/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=VC0&facets%5Bprocess%5D%5B%5D=FPD&facets%5Bprocess%5D%5B%5D=OVI&facets%5Bprocess%5D%5B%5D=IMI&facets%5Bprocess%5D%5B%5D=EEI&facets%5Bprocess%5D%5B%5D=MIR&facets%5Bprocess%5D%5B%5D=MID&facets%5Bprocess%5D%5B%5D=SAI&facets%5Bprocess%5D%5B%5D=SAW&facets%5Bprocess%5D%5B%5D=VG4&start=1997 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T23:21:38Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `balancing_item` | EIA's balancing item, the difference supply and disposition leave (VG4), million cubic feet | MMcf | 1,480 |
| `dry_production` | Dry natural gas production (FPD), million cubic feet | MMcf | 982 |
| `exports_intransit` | International deliveries, exports including gas in transit (EEI), million cubic feet | MMcf | 676 |
| `imports_intransit` | International receipts, imports including gas in transit (IMI), million cubic feet | MMcf | 799 |
| `interstate_deliveries` | Gas delivered to other states (MID), million cubic feet | MMcf | 1,438 |
| `interstate_receipts` | Gas received from other states (MIR), million cubic feet | MMcf | 1,426 |
| `storage_injections` | Injections into underground storage (SAI), million cubic feet | MMcf | 903 |
| `storage_withdrawals` | Withdrawals from underground storage (SAW), million cubic feet | MMcf | 904 |
| `supplemental_fuels` | Supplemental gaseous fuels supplied (OVI), million cubic feet | MMcf | 1,183 |
| `total_consumption` | Total natural gas consumption (VC0), million cubic feet | MMcf | 1,483 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_balance_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
