# `eia_net_imports_monthly`

One month's U.S. net imports (imports less exports) of crude oil, petroleum products or both with one partner country, group or the world.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2010-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 65,501 in the staged file; 65,501 in coverage.csv; 65,501 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T10:42:54Z to 2026-10-24T10:43:50Z (each row's retrieved_at); header: Retrieved: 20261024T112231Z (UTC) by warehouse/connectors/eia_net_imports.py; 0 requests of 20 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl/d |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Petroleum Supply Monthly, U.S. net imports by country (API v2), https://www.eia.gov/dnav/pet/pet_move_neti_a_ep00_imn_mbblpd_m.htm |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Petroleum Supply Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_net_imports_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Petroleum Supply Monthly, U.S. net imports by country (API v2). Via the Energy Research Warehouse (ERW), table `eia_net_imports_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_net_imports:<EIA series id>. Type: text. for example eia_net_imports:ESM_EP00_IMN_NUS-NSS_MBBLD, eia_net_imports:ESM_EPC0_IMN_NUS-NSS_MBBLD, eia_net_imports:ESM_EPP0_IMN_NUS-NSS_MBBLD; 530 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 199 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -6844.0, highest 10159.0; 3640 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row (the importer). Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series description. Type: text. for example U.S. Net Imports from Afghanistan of Crude Oil and Petroleum Products (Thousand Barrels per Day), U.S. Net Imports from Afghanistan of Total Petroleum Products (Thousand Barrels per Day), U.S. Net Imports from Albania of Crude Oil (Thousand Barrels per Day); 530 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/move/neti (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/move/neti/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bproduct%5D%5B%5D=EP00&facets%5Bproduct%5D%5B%5D=EPC0&facets%5Bproduct%5D%5B%5D=EPP0&start=2010-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T10:42:54Z, 2026-10-24T10:42:58Z, 2026-10-24T10:43:02Z, 2026-10-24T10:43:06Z, 2026-10-24T10:43:11Z, 2026-10-24T10:43:15Z, 2026-10-24T10:43:20Z, 2026-10-24T10:43:24Z, 2026-10-24T10:43:28Z, 2026-10-24T10:43:33Z, 2026-10-24T10:43:37Z, 2026-10-24T10:43:41Z, 2026-10-24T10:43:46Z, 2026-10-24T10:43:50Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_partner` | The trading partner: its ISO 3166 three-letter code as EIA gives it, or EIA's area code for the world (NUS-Z00), a group (OPEC, non-OPEC, Persian Gulf) or a country EIA gives no three-letter code | none | Type: text. for example ABW, AFG, AGO; 208 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: duoarea. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_imports_crude` | Net imports of crude oil from the partner, thousand barrels a day (negative a net export) | kbbl/d | 8,061 |
| `net_imports_crude_and_products` | Net imports of crude oil and petroleum products from the partner, thousand barrels a day (negative a net export) | kbbl/d | 28,828 |
| `net_imports_products` | Net imports of petroleum products from the partner, thousand barrels a day (negative a net export) | kbbl/d | 28,612 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_net_imports_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
