# `eia_aeo_industrial`

One series of EIA's Annual Energy Outlook 2026 industrial sub-sector tables (an industry's energy use of one fuel), in one case (scenario), for one projected year, in trillion Btu.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the projected year at 00:00:00Z (freq P1Y); a year, not an instant. |
| Span | 2025-01-01T00:00:00Z to 2050-01-01T00:00:00Z (P1Y) |
| Rows | 75,504 in the staged file; 75,504 in coverage.csv; 75,504 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-19T11:48:15Z to 2026-11-19T11:48:15Z (each row's retrieved_at); header: Retrieved: 20261119T114805Z (UTC) by warehouse/connectors/eia_aeo_industrial.py; 42 requests of 60 |
| Revisions | Rewritten whole by each run (write_snapshot) from the newest AEO release the API lists; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | TBtu |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Annual Energy Outlook (API v2): the industrial sub-sector tables, energy use by fuel, https://www.eia.gov/outlooks/aeo/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Annual Energy Outlook 2026"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/industry_page.md |

## Cite

U.S. Energy Information Administration (EIA). Annual Energy Outlook (API v2): the industrial sub-sector tables, energy use by fuel. Via the Energy Research Warehouse (ERW), table `eia_aeo_industrial`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_aeo_2026:<seriesId>.<h>:<case>, h six hex digits of the sha1 of the series' name, since EIA gives one seriesId to two series. Type: text. for example eia_aeo_2026:cnsm_NA_idal_aap_dfo_NA_NA_trlbtu.a0df3d:altelec, eia_aeo_2026:cnsm_NA_idal_aap_dfo_NA_NA_trlbtu.a0df3d:alttrnp, eia_aeo_2026:cnsm_NA_idal_aap_dfo_NA_NA_trlbtu.a0df3d:cb2026; 2904 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-01-01T00:00:00Z, latest 2050-01-01T00:00:00Z; 26 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -35.413647, highest 12210.396484; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: TBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the series (industry, measure and fuel). Type: text. for example Aluminum Industry : Energy Use : Distillate Fuel Oil, Aluminum Industry : Energy Use : Natural Gas, Aluminum Industry : Energy Use : Other Petroleum; 264 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:aeo_industrial (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=139&sort%5B0%5D%5Bcolumn%5D=seriesId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=scenario&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=period&sort%5B2%5D%5Bdirection%5D=asc&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=140&sort%5B0%5D%5Bcolumn%5D=seriesId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=scenario&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=period&sort%5B2%5D%5Bdirection%5D=asc&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=35&sort%5B0%5D%5Bcolumn%5D=seriesId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=scenario&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=period&sort%5B2%5D%5Bdirection%5D=asc&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=36&sort%5B0%5D%5Bcolumn%5D=seriesId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=scenario&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=period&sort%5B2%5D%5Bdirection%5D=asc&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=37&sort%5B0%5D%5Bcolumn%5D=seriesId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=scenario&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=period&sort%5B2%5D%5Bdirection%5D=asc&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BtableId%5D%5B%5D=38&sort%5B0%5D%5Bcolumn%5D=seriesId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=scenario&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=period&sort%5B2%5D%5Bdirection%5D=asc&length=5000, https://api.eia.gov/v2/aeo/2026/data/?api_key= [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T11:48:15Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_series_id` | EIA's series identifier in the AEO (one id can name two series) | none | Type: text. for example cnsm_NA_idal_aap_dfo_NA_NA_trlbtu, cnsm_NA_idal_aap_ng_NA_NA_trlbtu, cnsm_NA_idal_aap_onp_NA_NA_trlbtu; 259 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: seriesId. |
| `x_table_id` | The EIA API's identifier of the AEO table the series is read from | none | Type: integer. values: 139, 140, 35, 36, 37, 38, 39, 40, 41, 42, 43 (read 2026-11-20). An empty cell: never empty. The source's name: tableId. |
| `x_table` | The AEO's own table number (24 to 34), one table per industry | none | Type: integer. values: 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34 (read 2026-11-20). An empty cell: never empty. |
| `x_industry` | The industry of the table (refining, food, paper, bulk chemicals, glass, cement and lime, iron and steel, aluminum, metal-based durables, other manufacturing, nonmanufacturing) | none | Type: text. values: aluminum, bulk_chemicals, cement_and_lime, food, glass, iron_and_steel, metal_based_durables, nonmanufacturing, other_manufacturing, paper, refining (read 2026-11-20). An empty cell: never empty. |
| `x_scenario` | EIA's code of the AEO case (scenario) the projection belongs to | none | Type: text. values: altelec, alttrnp, cb2026, electrnp, highZTC, higheldmd, highogs, hm2026, lm2026, lowZTC, lowogs (read 2026-11-20). An empty cell: never empty. The source's name: scenario. |
| `x_scenario_name` | EIA's name of the case | none | Type: text. values: Alternative Electricity, Alternative Electricity and Transportation, Alternative Transportation, Counterfactual Baseline case, High Economic Growth, High Electricity Demand, High Oil and Gas Supply, High Zero-Carbon Technology Cost, Low Economic Growth, Low Oil and Gas Supply, Low Zero-Carbon Technology Cost (read 2026-11-20). An empty cell: never empty. The source's name: scenarioDescription. |
| `x_history` | EIA's flag saying whether the year is history or projection (every row here is PROJECTION) | none | Type: text. values: PROJECTION (read 2026-11-20). An empty cell: never empty. The source's name: history. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Projected energy use by the industry of the fuel the series names, in trillion Btu | TBtu | 75,504 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_aeo_industrial.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
