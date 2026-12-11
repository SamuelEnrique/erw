# `eia_gas_trade_monthly`

One month's natural gas imports or exports through one route (pipeline with Canada or Mexico, LNG in all, or one point of exit), in million cubic feet.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2015-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 2,021 in the staged file; 2,021 in coverage.csv; 2,021 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T10:44:24Z to 2026-12-05T15:28:33Z (each row's retrieved_at); header: Retrieved: 20261205T152804Z (UTC) by warehouse/connectors/eia_supply.py |
| Revisions | Rewritten whole by each run (the file is deleted and the history from January 2015 written again), so EIA's revisions are taken. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | MMcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), U.S. Natural Gas Exports and Re-Exports by Point of Exit, https://www.eia.gov/dnav/ng/ng_move_poe2_a_EPG0_ENP_Mmcf_m.htm; U.S. Energy Information Administration (EIA), U.S. Natural Gas Imports by Point of Entry, https://www.eia.gov/dnav/ng/ng_move_poe1_a_EPG0_IRP_Mmcf_m.htm |
| License | public. U.S. government publications are in the public domain (EIA, Copyrights and Reuse). Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_trade_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). U.S. Natural Gas Exports and Re-Exports by Point of Exit; U.S. Natural Gas Imports by Point of Entry. Via the Energy Research Warehouse (ERW), table `eia_gas_trade_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. for example eia:N9102CN2, eia:N9102MX2, eia:N9103US2; 36 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 140 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 573089.0; 1485 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the series without its unit. Type: text. for example Altamira, Tamaulipas Liquefied Natural Gas Exports to All Countries, Calais, ME Liquefied Natural Gas Exports, Calexico, CA Liquefied Natural Gas Exports to All Countries; 36 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/move/poe1:supply, eia:natural-gas/move/poe2:supply (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/move/poe1/data/?frequency=monthly&data%5B0%5D=value&facets%5Bseries%5D%5B%5D=N9102CN2&facets%5Bseries%5D%5B%5D=N9102MX2&facets%5Bseries%5D%5B%5D=N9103US2&start=2015-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/natural-gas/move/poe2/data/?frequency=monthly&data%5B0%5D=value&start=2015-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/natural-gas/move/poe2/data/?frequency=monthly&data%5B0%5D=value&start=2015-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=10000&length=5000, https://api.eia.gov/v2/natural-gas/move/poe2/data/?frequency=monthly&data%5B0%5D=value&start=2015-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=15000&length=5000, https://api.eia.gov/v2/natural-gas/move/poe2/data/?frequency=monthly&data%5B0%5D=value&start=2015-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=20000&length=5000, https://api.eia.gov/v2/natural-gas/move/poe2/data/?frequency=monthly&data%5B0%5D=value&start=2015-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=25000&length=5000, https://api.eia.gov/v2/natural-gas/move/poe2/data/?frequency=monthly&data%5B0%5D=value&start=2015-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=30000&length=5000, https://api.eia.gov/v2/natural-gas/move/poe2/data/?frequency=monthly&data%5B0%5D=value&start=2015-01&sort%5B0%5D%5Bcolumn%5 [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T11:47:50Z, 2026-11-16T11:47:51Z, 2026-11-16T11:47:52Z, 2026-11-16T11:47:53Z, 2026-11-16T11:47:55Z, 2026-11-16T11:47:56Z, 2026-11-16T11:47:57Z, 2026-11-16T11:47:58Z, 2026-11-16T11:47:59Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `export_volume` | Natural gas exported in the month (by pipeline to Canada or Mexico, LNG in all, or through one point of exit), million cubic feet | MMcf | 1,598 |
| `import_volume` | Natural gas imported in the month (by pipeline from Canada or Mexico, or as LNG), million cubic feet | MMcf | 423 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_trade_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
