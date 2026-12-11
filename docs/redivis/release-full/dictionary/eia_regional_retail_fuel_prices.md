# `eia_regional_retail_fuel_prices`

One week's retail price of regular gasoline or No. 2 diesel in one region, state or city, from EIA's Gasoline and Diesel Fuel Update.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is EIA's survey Monday at 00:00:00Z (freq P1W). |
| Span | 2019-01-07T00:00:00Z to 2026-12-07T00:00:00Z (P1W) |
| Rows | 16,559 in the staged file; 16,559 in coverage.csv; 16,559 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T08:18:26Z to 2026-12-08T15:22:04Z (each row's retrieved_at); header: Retrieved: 20261208T152158Z (UTC) by warehouse/connectors/eia_board.py |
| Revisions | Rewritten whole by each run (the file is deleted and the history from 2019 written again), so EIA's revisions are taken; the copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261208T161423Z-github (2026-12-08T16:14:23Z) |
| Units | USD/gal |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Gasoline and Diesel Fuel Update (weekly retail prices), https://www.eia.gov/petroleum/gasdiesel/ |
| License | public. U.S. government publications are in the public domain (EIA, Copyrights and Reuse); these are EIA's own surveys. Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_regional_retail_fuel_prices.md |

## Cite

U.S. Energy Information Administration (EIA). Gasoline and Diesel Fuel Update (weekly retail prices). Via the Energy Research Warehouse (ERW), table `eia_regional_retail_fuel_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:<EIA series id>. Type: text. for example eia:EMD_EPD2D_PTE_NUS_DPG, eia:EMD_EPD2D_PTE_R10_DPG, eia:EMD_EPD2D_PTE_R1X_DPG; 40 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-07T00:00:00Z, latest 2026-11-09T00:00:00Z; 410 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.397, highest 8.246; 3995 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/gal (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US for the nation, US-<state> for a state; empty for a PADD, a sub-PADD, PADD 5 except California, and a city. Type: text. values: US, US-CA, US-CO, US-FL, US-MA, US-MN, US-NY, US-OH, US-TX, US-WA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's area name (region, state or city). Type: text. for example BOSTON, CALIFORNIA, CHICAGO; 29 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pri/gnd:regional (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pri/gnd/data/?frequency=weekly&data%5B0%5D=value&facets%5Bproduct%5D%5B%5D=EPMR&facets%5Bproduct%5D%5B%5D=EPD2D&start=2019-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/petroleum/pri/gnd/data/?frequency=weekly&data%5B0%5D=value&facets%5Bproduct%5D%5B%5D=EPMR&facets%5Bproduct%5D%5B%5D=EPD2D&start=2019-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=10000&length=5000, https://api.eia.gov/v2/petroleum/pri/gnd/data/?frequency=weekly&data%5B0%5D=value&facets%5Bproduct%5D%5B%5D=EPMR&facets%5Bproduct%5D%5B%5D=EPD2D&start=2019-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=15000&length=5000, https://api.eia.gov/v2/petroleum/pri/gnd/data/?frequency=weekly&data%5B0%5D=value&facets%5Bproduct%5D%5B%5D=EPMR&facets%5Bproduct%5D%5B%5D=EPD2D&start=2019-01-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=series&sort%5B1%5D%5Bdirection%5D=asc&offset=5000&length=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-06T08:18:26Z, 2026-10-06T08:18:27Z, 2026-10-06T08:18:28Z, 2026-10-07T14:44:53Z, 2026-10-14T15:39:21Z, 2026-10-22T15:06:39Z, 2026-10-27T14:59:29Z, 2026-11-05T23:50:12Z, 2026-11-12T22:15:15Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `retail_price` | Weekly retail price of regular gasoline or No. 2 diesel in the area, USD a gallon | USD/gal | 16,559 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_regional_retail_fuel_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
