# `eia_power_plant_fuel_costs`

One location's monthly average cost of coal or natural gas delivered to the electric power sector, in one unit (per MMBtu, per short ton, per Mcf), from Form EIA-923.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M); the header's words on a survey Monday do not concern this table. |
| Span | 2019-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 13,306 in the staged file; 13,306 in coverage.csv; 13,306 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T08:18:31Z to 2026-11-25T15:22:04Z (each row's retrieved_at); header: Retrieved: 20261125T151902Z (UTC) by warehouse/connectors/eia_board.py |
| Revisions | Rewritten whole by each run (the file is deleted and the history from January 2019 written again), so EIA's revisions are taken; the copy held was rebuilt from the ERW archive by restore_tables.py. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261125T160125Z-github (2026-11-25T16:01:25Z) |
| Units | USD/MMBtu; USD/Mcf; USD/short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Electric power operational data: receipts and cost of fossil fuels (Form EIA-923), https://www.eia.gov/electricity/data/browser/ |
| License | public. U.S. government publications are in the public domain (EIA, Copyrights and Reuse); these are EIA's own surveys. Credit: U.S. Energy Information Administration. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_power_plant_fuel_costs.md |

## Cite

U.S. Energy Information Administration (EIA). Electric power operational data: receipts and cost of fossil fuels (Form EIA-923). Via the Energy Research Warehouse (ERW), table `eia_power_plant_fuel_costs`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia:plant_fuel_cost:<location>:<COW/NG>, COW all coal products, NG natural gas. Type: text. for example eia:plant_fuel_cost:AK:COW, eia:plant_fuel_cost:AK:NG, eia:plant_fuel_cost:AL:COW; 98 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 92 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -3.26, highest 168.23; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MMBtu, USD/Mcf, USD/short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US, or US-<state>; empty for an EIA census division. Type: text. for example US, US-AK, US-AL; 48 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the location. Type: text. for example Alabama, Alaska, Arizona; 58 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:electricity/electric-power-operational-data:cost (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/electricity/electric-power-operational-data/data/?frequency=monthly&data%5B0%5D=cost-per-btu&data%5B1%5D=cost&facets%5Bsectorid%5D%5B%5D=98&facets%5Bfueltypeid%5D%5B%5D=COW&facets%5Bfueltypeid%5D%5B%5D=NG&start=2019-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=location&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=fueltypeid&sort%5B2%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/electricity/electric-power-operational-data/data/?frequency=monthly&data%5B0%5D=cost-per-btu&data%5B1%5D=cost&facets%5Bsectorid%5D%5B%5D=98&facets%5Bfueltypeid%5D%5B%5D=COW&facets%5Bfueltypeid%5D%5B%5D=NG&start=2019-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=location&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=fueltypeid&sort%5B2%5D%5Bdirection%5D=asc&offset=10000&length=5000, https://api.eia.gov/v2/electricity/electric-power-operational-data/data/?frequency=monthly&data%5B0%5D=cost-per-btu&data%5B1%5D=cost&facets%5Bsectorid%5D%5B%5D=98&facets%5Bfueltypeid%5D%5B%5D=COW&facets%5Bfueltypeid%5D%5B%5D=NG&start=2019-01&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=location&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=fueltypeid&sort%5B2%5D%5Bdirection%5D=asc&offset=5000&length=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-06T08:18:31Z, 2026-10-06T08:18:32Z, 2026-10-06T08:18:33Z, 2026-10-22T15:08:02Z, 2026-10-22T15:08:08Z, 2026-10-23T15:05:50Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cost_per_mcf` | Average cost of natural gas delivered to power plants, USD per thousand cubic feet | USD/Mcf | 3,642 |
| `cost_per_mmbtu` | Average cost of the fuel delivered to power plants, USD per million Btu (coal and gas) | USD/MMBtu | 6,653 |
| `cost_per_short_ton` | Average cost of coal delivered to power plants, USD per short ton | USD/short_ton | 3,011 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_power_plant_fuel_costs.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
