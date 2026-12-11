# `eia_gas_reserves_annual`

One state's, area's or the nation's dry natural gas proved reserves at a year's end, or one of the changes that take one year's reserves to the next.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y); reserves are as of the year's end. |
| Span | 1977-01-01T00:00:00Z to 2021-01-01T00:00:00Z (P1Y) |
| Rows | 19,232 in the staged file; 19,232 in coverage.csv; 19,232 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T22:16:59Z to 2026-10-21T22:16:59Z (each row's retrieved_at); header: Retrieved: 20261021T221659Z (UTC) by warehouse/connectors/eia_gas_reserves.py; 0 requests of 9 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | bcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), U.S. Crude Oil and Natural Gas Proved Reserves, dry natural gas (API v2), https://www.eia.gov/naturalgas/crudeoilreserves/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, U.S. Crude Oil and Natural Gas Proved Reserves"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_reserves_annual.md |

## Cite

U.S. Energy Information Administration (EIA). U.S. Crude Oil and Natural Gas Proved Reserves, dry natural gas (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_reserves_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_reserves:<process>:<area>; parts of states and the Lower 48 repeat states and the U.S.. Type: text. for example eia_gas_reserves:R11:NUS, eia_gas_reserves:R11:R1901F, eia_gas_reserves:R11:R44F; 561 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1977-01-01T00:00:00Z, latest 2021-01-01T00:00:00Z; 45 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -10055.0, highest 589236.0; 4519 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: bcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for a state, US otherwise. Type: text. values: US, US-AK, US-AL, US-AR, US-CA, US-CO, US-FL, US-KS, US-KY, US-LA, US-MI, US-MS, US-MT, US-ND, US-NM, US-NY, US-OH, US-OK, US-PA, US-TX, US-UT, US-VA, US-WV, US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name (for R11 EIA writes Expected Future Production). Type: text. for example Alabama Dry Natural Gas Expected Future Production (Billion Cubic Feet), Alabama Dry Natural Gas New Reservoir Discoveries in Old Fields (Billion Cubic Feet), Alabama Dry Natural Gas Reserves Acquisitions (Billion Cubic Feet); 561 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/enr/dry (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/enr/dry/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=R11&facets%5Bprocess%5D%5B%5D=R12&facets%5Bprocess%5D%5B%5D=R13&facets%5Bprocess%5D%5B%5D=R14&facets%5Bprocess%5D%5B%5D=R15&facets%5Bprocess%5D%5B%5D=R16&facets%5Bprocess%5D%5B%5D=R17&facets%5Bprocess%5D%5B%5D=R17A&facets%5Bprocess%5D%5B%5D=R18&facets%5Bprocess%5D%5B%5D=R19&facets%5Bprocess%5D%5B%5D=R20&start=1977 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T22:16:59Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `acquisitions` | Proved reserves acquired (R16), billion cubic feet | bcf | 1,117 |
| `adjustments` | Adjustments to proved reserves (R12), billion cubic feet | bcf | 2,200 |
| `extensions` | Extensions of proved reserves (R17, 1977 to 2015), billion cubic feet | bcf | 1,899 |
| `extensions_and_discoveries` | Extensions and discoveries of proved reserves (R17A, 2016 to 2021), billion cubic feet | bcf | 301 |
| `new_field_discoveries` | New field discoveries (R18, 1977 to 2015), billion cubic feet | bcf | 1,899 |
| `new_reservoir_discoveries` | New reservoir discoveries in old fields (R19, 1977 to 2015), billion cubic feet | bcf | 1,899 |
| `production` | Estimated production from reserves in the year (R20), billion cubic feet | bcf | 2,200 |
| `proved_reserves` | Dry natural gas proved reserves at the year's end (R11), billion cubic feet | bcf | 2,200 |
| `revision_decreases` | Revision decreases of proved reserves (R14), billion cubic feet | bcf | 2,200 |
| `revision_increases` | Revision increases of proved reserves (R13), billion cubic feet | bcf | 2,200 |
| `sales` | Proved reserves sold (R15), billion cubic feet | bcf | 1,117 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_reserves_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
