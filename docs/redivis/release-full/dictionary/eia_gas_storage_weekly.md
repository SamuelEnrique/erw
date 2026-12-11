# `eia_gas_storage_weekly`

One region's (or the Lower 48's) working gas in underground storage at the end of one report week, from EIA's Weekly Natural Gas Storage Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the Friday the report week ends, at 00:00:00Z (freq P1W). |
| Span | 2010-01-01T00:00:00Z to 2026-11-27T00:00:00Z (P1W) |
| Rows | 7,064 in the staged file; 7,064 in coverage.csv; 7,064 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T10:44:17Z to 2026-12-05T15:28:07Z (each row's retrieved_at); header: Retrieved: 20261205T152804Z (UTC) by warehouse/connectors/eia_supply.py |
| Revisions | Rewritten whole by each run (the file is deleted and the history from 2010 written again), so EIA's revisions are taken. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | bcf |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Weekly Natural Gas Storage Report, https://ir.eia.gov/ngs/ngs.html |
| License | public. U.S. government publications are in the public domain (EIA, Copyrights and Reuse). Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_storage_weekly.md |

## Cite

U.S. Energy Information Administration (EIA). Weekly Natural Gas Storage Report. Via the Energy Research Warehouse (ERW), table `eia_gas_storage_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. values: eia:NW2_EPG0_SNO_R33_BCF, eia:NW2_EPG0_SSO_R33_BCF, eia:NW2_EPG0_SWO_R31_BCF, eia:NW2_EPG0_SWO_R32_BCF, eia:NW2_EPG0_SWO_R33_BCF, eia:NW2_EPG0_SWO_R34_BCF, eia:NW2_EPG0_SWO_R35_BCF, eia:NW2_EPG0_SWO_R48_BCF (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-01-01T00:00:00Z, latest 2026-11-06T00:00:00Z; 880 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 54.0, highest 4047.0; 1925 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: bcf (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the regions included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the series (the region). Type: text. values: Weekly East Region Natural Gas Working Underground Storage, Weekly Lower 48 States Natural Gas Working Underground Storage, Weekly Midwest Region Natural Gas Working Underground Storage, Weekly Mountain Region Natural Gas Working Underground Storage, Weekly Nonsalt Region Natural Gas Working Underground Storage, Weekly Pacific Region Natural Gas Working Underground Storage, Weekly Salt Region Natural Gas Working Underground Storage, Weekly South Central Region Natural Gas Working Underground Storage (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/stor/wkly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/stor/wkly/data/?frequency=weekly&data%5B0%5D=value&start=2010-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/natural-gas/stor/wkly/data/?frequency=weekly&data%5B0%5D=value&start=2010-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=5000&length=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T11:47:33Z, 2026-11-16T11:47:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `working_gas` | Working gas in underground storage (gas available to withdraw), billion cubic feet, as EIA publishes it | bcf | 7,064 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_storage_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
