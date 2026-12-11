# `eia_shale_gas_reserves_annual`

One year's shale gas proved reserves, reserves-based production, or a change in reserves, for the U.S., a state or a reporting district (2007 to 2021).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y); reserves are as of 31 December. |
| Span | 2007-01-01T00:00:00Z to 2021-01-01T00:00:00Z (P1Y) |
| Rows | 4,455 in the staged file; 4,455 in coverage.csv; 4,455 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T03:51:02Z to 2026-10-24T03:51:06Z (each row's retrieved_at); header: Retrieved: 20261024T041041Z (UTC) by warehouse/connectors/eia_shale_gas_reserves.py; 0 requests of 10 |
| Revisions | Rewritten whole by each run (write_snapshot); EIA's route ends in 2021. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | bcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), U.S. Crude Oil and Natural Gas Proved Reserves, shale gas (API v2), https://api.eia.gov/v2/natural-gas/enr/shalegas/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, U.S. Crude Oil and Natural Gas Proved Reserves"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_shale_gas_reserves_annual.md |

## Cite

U.S. Energy Information Administration (EIA). U.S. Crude Oil and Natural Gas Proved Reserves, shale gas (API v2). Via the Energy Research Warehouse (ERW), table `eia_shale_gas_reserves_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_shale_gas_reserves:<EIA series id>. Type: text. for example eia_shale_gas_reserves:RES_EPG0_R5301_NUS_BCF, eia_shale_gas_reserves:RES_EPG0_R5301_R48_BCF, eia_shale_gas_reserves:RES_EPG0_R5301_RCAC_BCF; 469 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -6298.0, highest 393779.0; 1594 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: bcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. values: US, US-AK, US-AL, US-AR, US-CA, US-CO, US-KS, US-KY, US-LA, US-MI, US-MS, US-MT, US-ND, US-NM, US-OH, US-OK, US-PA, US-TX, US-VA, US-WV, US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's description. Type: text. for example Alabama (with State Offshore) Shale Production (Billion Cubic Feet), Alabama (with State Offshore) Shale Proved Reserves (Billion Cubic Feet), Alabama (with State Offshore) Shale Proved Reserves Acquisitions (Billion Cubic Feet); 469 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/enr/shalegas (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/enr/shalegas/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=R5301&facets%5Bprocess%5D%5B%5D=R5302&facets%5Bprocess%5D%5B%5D=R5303&facets%5Bprocess%5D%5B%5D=R5304&facets%5Bprocess%5D%5B%5D=R5305&facets%5Bprocess%5D%5B%5D=R5306&facets%5Bprocess%5D%5B%5D=R5307&facets%5Bprocess%5D%5B%5D=R5307A&facets%5Bprocess%5D%5B%5D=R5308&facets%5Bprocess%5D%5B%5D=R5309&facets%5Bprocess%5D%5B%5D=R53R02&start=2007 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T03:51:02Z, 2026-10-24T03:51:06Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `acquisitions` | Shale gas proved reserves acquired, billion cubic feet | bcf | 478 |
| `adjustments` | Adjustments to shale gas proved reserves, billion cubic feet | bcf | 478 |
| `extensions` | Extensions of shale gas proved reserves, billion cubic feet | bcf | 251 |
| `extensions_and_discoveries` | Extensions and discoveries of shale gas proved reserves, billion cubic feet | bcf | 226 |
| `new_field_discoveries` | New field discoveries of shale gas, billion cubic feet | bcf | 251 |
| `new_reservoir_discoveries_in_old_fields` | New reservoir discoveries of shale gas in old fields (R5309), billion cubic feet | bcf | 251 |
| `proved_reserves` | Shale gas proved reserves at the year's end, billion cubic feet | bcf | 543 |
| `reserves_based_production` | Shale gas production counted against reserves (R5302), billion cubic feet | bcf | 543 |
| `revision_decreases` | Revision decreases of shale gas proved reserves, billion cubic feet | bcf | 478 |
| `revision_increases` | Revision increases of shale gas proved reserves, billion cubic feet | bcf | 478 |
| `sales` | Shale gas proved reserves sold, billion cubic feet | bcf | 478 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_shale_gas_reserves_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
