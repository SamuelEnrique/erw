# `eia_gas_wells_annual`

One state's (or the nation's or the federal Gulf's) yearly number of producing natural gas and gas condensate wells, from EIA's Natural Gas Annual.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1989-01-01T00:00:00Z to 2020-01-01T00:00:00Z (P1Y) |
| Rows | 1,062 in the staged file; 1,062 in coverage.csv; 1,062 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T00:37:07Z to 2026-10-22T00:37:07Z (each row's retrieved_at); header: Retrieved: 20261022T003707Z (UTC) by warehouse/connectors/eia_gas_wells.py; 0 requests of 9 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Annual, number of producing gas wells (API v2), https://www.eia.gov/naturalgas/annual/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_wells_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Annual, number of producing gas wells (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_wells_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_wells:XDG:<area>, EIA's process and area (S<state>, NUS, R3FM the federal Gulf). Type: text. for example eia_gas_wells:XDG:NUS, eia_gas_wells:XDG:R3FM, eia_gas_wells:XDG:SAK; 36 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1989-01-01T00:00:00Z, latest 2020-01-01T00:00:00Z; 32 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 586213.0; 860 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for a state, US otherwise. Type: text. for example US, US-AK, US-AL; 35 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example Alabama Natural Gas Number of Gas and Gas Condensate Wells (Count), Alaska Natural Gas Number of Gas and Gas Condensate Wells (Count), Arizona Natural Gas Number of Gas and Gas Condensate Wells (Count); 36 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/prod/wells (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/prod/wells/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=XDG&start=1989 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T00:37:07Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `gas_wells` | Number of producing gas and gas condensate wells (XDG) | count | 1,062 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_wells_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
