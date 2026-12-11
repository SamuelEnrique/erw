# `eia_petroleum_supply_weekly`

One week's value of one U.S. petroleum supply series (a stock, crude production, refinery utilization, crude input or a trade flow), from EIA's Weekly Petroleum Status Report.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the Friday the report week ends, at 00:00:00Z (freq P1W). |
| Span | 2010-01-01T00:00:00Z to 2026-11-27T00:00:00Z (P1W) |
| Rows | 26,358 in the staged file; 26,358 in coverage.csv; 26,358 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T10:44:19Z to 2026-12-05T15:28:18Z (each row's retrieved_at); header: Retrieved: 20261205T152804Z (UTC) by warehouse/connectors/eia_supply.py |
| Revisions | Rewritten whole by each run (the file is deleted and the history from 2010 written again), so EIA's revisions are taken and a week EIA stops giving leaves. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261205T162727Z-github (2026-12-05T16:27:27Z) |
| Units | kbbl; kbbl/d; pct |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Weekly Petroleum Status Report: imports and exports, https://www.eia.gov/petroleum/supply/weekly/; U.S. Energy Information Administration (EIA), Weekly Petroleum Status Report: stocks, https://www.eia.gov/petroleum/supply/weekly/; U.S. Energy Information Administration (EIA), Weekly Petroleum Status Report: supply and disposition, https://www.eia.gov/petroleum/supply/weekly/ |
| License | public. U.S. government publications are in the public domain (EIA, Copyrights and Reuse). Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_petroleum_supply_weekly.md |

## Cite

U.S. Energy Information Administration (EIA). Weekly Petroleum Status Report: imports and exports; Weekly Petroleum Status Report: stocks; Weekly Petroleum Status Report: supply and disposition. Via the Energy Research Warehouse (ERW), table `eia_petroleum_supply_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. for example eia:WCESTUS1, eia:WCREXUS2, eia:WCRFPUS2; 30 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-01-01T00:00:00Z, latest 2026-11-06T00:00:00Z; 880 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -7471.0, highest 726617.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl, kbbl/d, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the PADD series included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's description of the series with its unit removed. Type: text. for example Alaska Field Production of Crude Oil, Cushing, OK Ending Stocks excluding SPR of Crude Oil, East Coast (PADD 1) Percent Utilization of Refinery Operable Capacity; 30 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/move/wkly:supply, eia:petroleum/stoc/wstk:supply, eia:petroleum/sum/sndw (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/move/wkly/data/?frequency=weekly&data%5B0%5D=value&facets%5Bseries%5D%5B%5D=WCRIMUS2&facets%5Bseries%5D%5B%5D=WCREXUS2&facets%5Bseries%5D%5B%5D=WCRNTUS2&facets%5Bseries%5D%5B%5D=WRPIMUS2&facets%5Bseries%5D%5B%5D=WRPEXUS2&facets%5Bseries%5D%5B%5D=WRPNTUS2&facets%5Bseries%5D%5B%5D=WTTNTUS2&facets%5Bseries%5D%5B%5D=WDIIMUS2&facets%5Bseries%5D%5B%5D=WDIEXUS2&facets%5Bseries%5D%5B%5D=W_EPM0F_IM0_NUS-Z00_MBBLD&start=2010-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/petroleum/move/wkly/data/?frequency=weekly&data%5B0%5D=value&facets%5Bseries%5D%5B%5D=WCRIMUS2&facets%5Bseries%5D%5B%5D=WCREXUS2&facets%5Bseries%5D%5B%5D=WCRNTUS2&facets%5Bseries%5D%5B%5D=WRPIMUS2&facets%5Bseries%5D%5B%5D=WRPEXUS2&facets%5Bseries%5D%5B%5D=WRPNTUS2&facets%5Bseries%5D%5B%5D=WTTNTUS2&facets%5Bseries%5D%5B%5D=WDIIMUS2&facets%5Bseries%5D%5B%5D=WDIEXUS2&facets%5Bseries%5D%5B%5D=W_EPM0F_IM0_NUS-Z00_MBBLD&start=2010-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=5000&length=5000, https://api.eia.gov/v2/petroleum/stoc/wstk/data/?frequency=weekly&data%5B0%5D=value&facets%5Bseries%5D%5B%5D=WCESTUS1&facets%5Bseries%5D%5B%5D=W_EPC0_SAX_YCUOK_MBBL&facets%5Bseries%5D%5B%5D=WCSSTUS1&facets%5Bseries%5D%5B%5D=WGTSTUS1&facets%5Bseries%5D%5B%5D=WDISTUS1&start=2010-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/petroleum/sum/sndw/data/?frequency=weekly&data%5B0%5D=value&facets%5Bseries%5D%5B%5D=WCRFPUS2&facets%5Bseries%5D%5B%5D=W_EPC0_FPF_R48_MBBLD&facets%5Bseries%5D%5B%5D=W_EPC0_FPF_SAK_MBBLD&facets%5Bseries%5D%5B%5D=WPULEUS3&facets%5Bseries%5D%5B%5D=W_NA_YUP_R10_PER&facets%5Bseries%5D%5B%5D=W_NA_YUP_R20_PER&facets [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T11:47:37Z, 2026-11-16T11:47:39Z, 2026-11-16T11:47:40Z, 2026-11-16T11:47:42Z, 2026-11-16T11:47:43Z, 2026-11-16T11:47:46Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `crude_input` | Refiner net input of crude oil (U.S. or a PADD), thousand barrels a day | kbbl/d | 5,298 |
| `flow` | Imports, exports or net imports of crude, petroleum products or distillate, thousand barrels a day (negative net imports are net exports) | kbbl/d | 8,808 |
| `production` | Field production of crude oil (U.S., Lower 48 or Alaska), thousand barrels a day | kbbl/d | 2,649 |
| `stocks` | Ending stocks of crude (excluding or in the Strategic Petroleum Reserve, or at Cushing), total gasoline or distillate fuel oil, thousand barrels | kbbl | 4,415 |
| `utilization` | Percent utilization of refinery operable capacity (U.S. or a PADD) | pct | 5,188 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_petroleum_supply_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
