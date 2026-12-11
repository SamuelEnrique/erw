# `eia_lng_storage_annual`

One year's LNG additions to or withdrawals from storage (peak-shaving tanks, not export terminals) in the U.S. or one state.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1969-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 3,074 in the staged file; 3,074 in coverage.csv; 3,074 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T05:32:01Z to 2026-10-24T05:32:01Z (each row's retrieved_at); header: Retrieved: 20261024T055429Z (UTC) by warehouse/connectors/eia_lng_storage.py; 0 requests of 10 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MMcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Annual, LNG additions to and withdrawals from storage (API v2), https://api.eia.gov/v2/natural-gas/stor/lng/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Annual"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_lng_storage_annual.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Annual, LNG additions to and withdrawals from storage (API v2). Via the Energy Research Warehouse (ERW), table `eia_lng_storage_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_lng_storage:<EIA series id>. Type: text. for example eia_lng_storage:NA1330_NUS_2, eia_lng_storage:NA1330_SAK_2, eia_lng_storage:NA1330_SAL_2; 81 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1969-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 46 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 127627.0; 1722 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 42 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's description. Type: text. for example Alabama Natural Gas LNG Storage Additions (MMcf), Alabama Natural Gas LNG Storage Withdrawals (MMcf), Alaska Natural Gas LNG Storage Withdrawals (MMcf); 81 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/stor/lng (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/stor/lng/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=SLI&facets%5Bprocess%5D%5B%5D=SLW&start=1969 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T05:32:01Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `additions` | LNG added to storage (SLI), million cubic feet | MMcf | 1,502 |
| `withdrawals` | LNG withdrawn from storage (SLW), million cubic feet | MMcf | 1,572 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_lng_storage_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
