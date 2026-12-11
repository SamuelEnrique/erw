# `eia_gas_other_uses_state_annual`

One state's (or the nation's) yearly natural gas used as vehicle fuel, lease and plant fuel or pipeline fuel, or delivered to consumers, from EIA's Natural Gas Annual.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2001-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 3,838 in the staged file; 3,838 in coverage.csv; 3,838 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:00:33Z to 2026-10-24T01:00:33Z (each row's retrieved_at); header: Retrieved: 20261024T010033Z (UTC) by warehouse/connectors/eia_gas_other_uses_state.py; 0 requests of 15 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Annual, consumption by end use and state: vehicle, lease and plant, pipeline fuel, deliveries (API v2), https://www.eia.gov/naturalgas/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_other_uses_state_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Annual, consumption by end use and state: vehicle, lease and plant, pipeline fuel, deliveries (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_other_uses_state_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_other_uses:<process>:<area>. Type: text. for example eia_gas_other_uses:VDV:NUS, eia_gas_other_uses:VDV:SAK, eia_gas_other_uses:VDV:SAL; 157 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2001-01-01T00:00:00Z, 2002-01-01T00:00:00Z, 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 30181736.0; 3051 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example Alabama Natural Gas Pipeline and Distribution Use (MMcf), Alabama Natural Gas Vehicle Fuel Consumption (MMcf), Alaska Natural Gas Pipeline and Distribution Use (MMcf); 157 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/cons/sum:annual (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/cons/sum/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=VDV&facets%5Bprocess%5D%5B%5D=VGL&facets%5Bprocess%5D%5B%5D=VGP&facets%5Bprocess%5D%5B%5D=VGT&start=2001 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:00:33Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption_lease_and_plant_fuel` | Natural gas used as lease and plant fuel (VGL), million cubic feet; the nation's only | MMcf | 25 |
| `consumption_pipeline_fuel` | Natural gas used as pipeline and distribution fuel (VGP), million cubic feet | MMcf | 1,245 |
| `consumption_vehicle_fuel` | Natural gas used as vehicle fuel (VDV), million cubic feet | MMcf | 1,277 |
| `delivered_to_consumers` | Volume delivered to consumers (VGT), million cubic feet; holds residential, commercial, industrial, electric power and vehicle fuel, so leave it out of a sum | MMcf | 1,291 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_other_uses_state_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
