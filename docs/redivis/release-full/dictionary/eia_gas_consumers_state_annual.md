# `eia_gas_consumers_state_annual`

One state's (or the nation's) yearly number of natural gas consumers of one kind (residential, commercial, industrial; in all, buying from a utility, or with gas transported for them).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1986-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 12,864 in the staged file; 12,864 in coverage.csv; 12,864 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T02:20:47Z to 2026-10-23T02:20:47Z (each row's retrieved_at); header: Retrieved: 20261023T022047Z (UTC) by warehouse/connectors/eia_gas_consumers.py; 0 requests of 6 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Annual, number of consumers (API v2), https://www.eia.gov/dnav/ng/ng_cons_num_dcu_nus_a.htm |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_consumers_state_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Annual, number of consumers (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_consumers_state_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_consumers:<EIA area: NUS or S<state>>. Type: text. for example eia_gas_consumers:NUS, eia_gas_consumers:SAK, eia_gas_consumers:SAL; 52 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1986-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 39 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 73719064.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series description. Type: text. for example Alabama Natural Gas Number of Commercial Consumers (Count), Alabama Natural Gas Number of Commercial Consumers - Sales (Count), Alabama Natural Gas Number of Commercial Consumers - Transported (Count); 444 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/cons/num (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/cons/num/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T02:20:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `commercial_consumers` | Number of commercial natural gas consumers | count | 1,987 |
| `commercial_consumers_sales` | Commercial consumers buying gas from a utility | count | 1,248 |
| `commercial_consumers_transported` | Commercial consumers with gas transported for them | count | 1,198 |
| `industrial_consumers` | Number of industrial natural gas consumers | count | 1,934 |
| `industrial_consumers_sales` | Industrial consumers buying gas from a utility | count | 1,224 |
| `industrial_consumers_transported` | Industrial consumers with gas transported for them | count | 1,199 |
| `residential_consumers` | Number of residential natural gas consumers | count | 1,987 |
| `residential_consumers_sales` | Residential consumers buying gas from a utility | count | 1,299 |
| `residential_consumers_transported` | Residential consumers with gas transported for them | count | 788 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_consumers_state_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
