# `eia_padd_crude_pipeline_flows`

One month's crude oil received by pipeline in one PADD from another PADD, as EIA reports it.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 1986-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 4,574 in the staged file; 4,574 in coverage.csv; 4,574 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T00:59:52Z to 2026-12-01T15:13:52Z (each row's retrieved_at); header: Retrieved: 20261202T133045Z (UTC) by warehouse/connectors/eia_series.py via the EIA API v2 |
| Revisions | Each run asks for the full history and merges it on (entity, variable, ts_utc), keeping EIA's newest value; a row EIA stops giving is kept. The copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261202T151003Z-github (2026-12-02T15:10:03Z) |
| Units | kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Movements by Pipeline between PAD Districts (crude oil), https://www.eia.gov/dnav/pet/pet_move_pipe_dc_r10-r20_mbbl_m.htm |
| License | public (EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_padd_crude_pipeline_flows.md |

## Cite

U.S. Energy Information Administration (EIA). Movements by Pipeline between PAD Districts (crude oil). Via the Energy Research Warehouse (ERW), table `eia_padd_crude_pipeline_flows`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. values: eia:MCRMPP1P21, eia:MCRMPP2P11, eia:MCRMPP2P31, eia:MCRMPP2P41, eia:MCRMPP3P11, eia:MCRMPP3P21, eia:MCRMPP3P41, eia:MCRMPP3P51, eia:MCRMPP4P21, eia:MCRMP_R10-R30_1, eia:MCRMP_R40-R30_1 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1986-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 488 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 71416.0; 2493 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: EIA's series names are in the header's Series line. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/move/pipe (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/move/pipe/data/?api_key=REDACTED&frequency=monthly&data%5B0%5D=value&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000&facets%5Bproduct%5D%5B%5D=EPC0 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-09-29T00:59:52Z, 2026-09-30T19:21:35Z, 2026-11-05T23:10:46Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `pipeline_receipts` | Crude oil received by pipeline in the receiving PADD from the PADD the series names, thousand barrels in the month | kbbl | 4,574 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_padd_crude_pipeline_flows.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
