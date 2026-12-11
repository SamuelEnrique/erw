# `eia_petroleum_exports_by_destination`

One month's U.S. exports of crude oil or one petroleum product to one destination country, in the month or per day.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2015-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 112,478 in the staged file; 112,478 in coverage.csv; 112,478 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T02:15:57Z to 2026-10-23T04:42:56Z (each row's retrieved_at); header: Retrieved: 20261023T053540Z (UTC) by warehouse/connectors/eia_petroleum_exports.py; 0 requests of 30 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl; kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, exports by destination (API v2), https://www.eia.gov/dnav/pet/pet_move_expc_a_EP00_EEX_mbblpd_m.htm |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_petroleum_exports_by_destination.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, exports by destination (API v2). Via the Energy Research Warehouse (ERW), table `eia_petroleum_exports_by_destination`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_petroleum_exports:<EIA destination code>:<product>; products are part of EPP0's total, so a sum leaves EPP0 out. Type: text. for example eia_petroleum_exports:NUS-NAA:EPC0, eia_petroleum_exports:NUS-NAA:EPD0, eia_petroleum_exports:NUS-NAA:EPJK; 1145 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 139 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 243478.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl, kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row (the exporter). Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The destination and product as EIA names them. Type: text. for example ABW, Crude Oil, ABW, Distillate Fuel Oil, ABW, Ethane; 1098 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/move/expc (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/move/expc/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&start=2015-01&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bproduct%5D%5B%5D=EPP0, https://api.eia.gov/v2/petroleum/move/expc/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&start=2015-01&facets%5Bproduct%5D%5B%5D=EPD0&facets%5Bproduct%5D%5B%5D=EPM0F&facets%5Bproduct%5D%5B%5D=EPJK&facets%5Bproduct%5D%5B%5D=EPLLPA&facets%5Bproduct%5D%5B%5D=EPPR&facets%5Bproduct%5D%5B%5D=EPLLEA&facets%5Bproduct%5D%5B%5D=EPPC (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T02:15:57Z, 2026-10-23T02:16:02Z, 2026-10-23T02:16:06Z, 2026-10-23T02:16:11Z, 2026-10-23T02:16:16Z, 2026-10-23T02:16:20Z, 2026-10-23T02:16:25Z, 2026-10-23T02:16:30Z, 2026-10-23T02:16:34Z, 2026-10-23T02:16:39Z, 2026-10-23T04:41:53Z, 2026-10-23T04:41:58Z, 2026-10-23T04:42:03Z, 2026-10-23T04:42:08Z, 2026-10-23T04:42:13Z, 2026-10-23T04:42:17Z, 2026-10-23T04:42:22Z, 2026-10-23T04:42:27Z, 2026-10-23T04:42:32Z, 2026-10-23T04:42:37Z, 2026-10-23T04:42:41Z, 2026-10-23T04:42:46Z, 2026-10-23T04:42:51Z, 2026-10-23T04:42:56Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exports` | Exports of the product to the destination in the month, thousand barrels | kbbl | 56,239 |
| `exports_per_day` | Exports of the product to the destination, thousand barrels a day | kbbl/d | 56,239 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_petroleum_exports_by_destination.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
