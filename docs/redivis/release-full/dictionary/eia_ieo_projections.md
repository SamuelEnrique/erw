# `eia_ieo_projections`

One series of EIA's International Energy Outlook 2023, reference case (a world region's energy consumption, CO2 emissions, or electricity generation or capacity by fuel), for one year.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2020-01-01T00:00:00Z to 2050-01-01T00:00:00Z (P1Y) |
| Rows | 17,856 in the staged file; 17,856 in coverage.csv; 17,856 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T13:45:18Z to 2026-10-23T13:45:26Z (each row's retrieved_at); header: Retrieved: 20261023T134653Z (UTC) by warehouse/connectors/eia_ieo.py via the EIA API v2; the pages retrieved 2026-10-23T13:45:18Z to 2026-10-23T13:45:26Z |
| Revisions | Rewritten whole by each run (write_snapshot); the release is in the entity id, vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; TBtu; tCO2 |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), International Energy Outlook 2023 (tables 1, 2, 10, 20, 21, reference case), https://www.eia.gov/ieo/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, International Energy Outlook 2023"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_ieo_projections.md |

## Cite

U.S. Energy Information Administration (EIA). International Energy Outlook 2023 (tables 1, 2, 10, 20, 21, reference case). Via the Energy Research Warehouse (ERW), table `eia_ieo_projections`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_ieo2023:<tableId>:<regionId>:<seriesId>. Type: text. for example eia_ieo2023:10:0-0:emi_co2_fossil_afm_mtonne, eia_ieo2023:10:0-0:emi_co2_fossil_afr_mtonne, eia_ieo2023:10:0-0:emi_co2_fossil_ame_mtonne; 576 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2020-01-01T00:00:00Z, latest 2050-01-01T00:00:00Z; 31 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 42297838000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, TBtu, tCO2 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: world regions have no ISO 3166-2 code. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name, <what> : <region> : <fuel>. Type: text. for example Carbon dioxide emissions : Africa and Middle East, Carbon dioxide emissions : Africa and Middle East : Africa, Carbon dioxide emissions : Africa and Middle East : Middle East; 574 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:ieo/2023 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/ieo/2023/data/?api_key=REDACTED&frequency=annual&data%5B0%5D=value&facets%5Bscenario%5D%5B%5D=Reference&facets%5BtableId%5D%5B%5D=1&facets%5BtableId%5D%5B%5D=2&facets%5BtableId%5D%5B%5D=10&facets%5BtableId%5D%5B%5D=20&facets%5BtableId%5D%5B%5D=21&sort%5B0%5D%5Bcolumn%5D=tableId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=regionId&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=seriesId&sort%5B2%5D%5Bdirection%5D=asc&sort%5B3%5D%5Bcolumn%5D=period&sort%5B3%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/ieo/2023/data/?api_key=REDACTED&frequency=annual&data%5B0%5D=value&facets%5Bscenario%5D%5B%5D=Reference&facets%5BtableId%5D%5B%5D=1&facets%5BtableId%5D%5B%5D=2&facets%5BtableId%5D%5B%5D=10&facets%5BtableId%5D%5B%5D=20&facets%5BtableId%5D%5B%5D=21&sort%5B0%5D%5Bcolumn%5D=tableId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=regionId&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=seriesId&sort%5B2%5D%5Bdirection%5D=asc&sort%5B3%5D%5Bcolumn%5D=period&sort%5B3%5D%5Bdirection%5D=asc&offset=10000&length=5000, https://api.eia.gov/v2/ieo/2023/data/?api_key=REDACTED&frequency=annual&data%5B0%5D=value&facets%5Bscenario%5D%5B%5D=Reference&facets%5BtableId%5D%5B%5D=1&facets%5BtableId%5D%5B%5D=2&facets%5BtableId%5D%5B%5D=10&facets%5BtableId%5D%5B%5D=20&facets%5BtableId%5D%5B%5D=21&sort%5B0%5D%5Bcolumn%5D=tableId&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=regionId&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=seriesId&sort%5B2%5D%5Bdirection%5D=asc&sort%5B3%5D%5Bcolumn%5D=period&sort%5B3%5D%5Bdirection%5D=asc&offset=15000&length=5000, https://api.eia.gov/v2/ieo/2023/data/?api_key=REDACTED&frequency=annual&data%5B0%5D=value&facets%5Bscenario%5D%5B%5D=Reference&facets%5BtableId%5D%5B%5D=1&facets%5BtableId%5D%5B%5D=2&facets%5BtableId%5D%5B%5D=10&facets%5BtableId%5D%5B%5D=20&facets%5BtableId%5D%5B%5D=21&sort%5B0%5D%5Bcolumn%5D=tableId&sort%5B0%5D%5Bdirection%5D=as [...] |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T13:45:18Z, 2026-10-23T13:45:21Z, 2026-10-23T13:45:24Z, 2026-10-23T13:45:26Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the release is in the entity id. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_history` | EIA's flag: HISTORIC for a year EIA marks as history, PROJECTION for its model result | none | Type: text. values: HISTORIC, PROJECTION (read 2026-11-20). An empty cell: never empty. The source's name: history. |
| `x_scenario` | EIA's case of the outlook (Reference on every row) | none | Type: text. values: Reference (read 2026-11-20). An empty cell: never empty. The source's name: scenario. |
| `x_table` | EIA's name of the IEO table the series is read from | none | Type: text. values: Installed generating capacity by region and fuel, Net electricity generation by region and fuel, World carbon dioxide emissions by region, World total primary energy consumption by region, World total primary energy consumption by region and fuel (read 2026-11-20). An empty cell: never empty. The source's name: tableName. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Installed generating capacity, MW (EIA's gigawatts times 1,000) | MW | 8,463 |
| `consumption` | Primary energy consumption, trillion Btu (EIA's quadrillion Btu times 1,000) | TBtu | 1,581 |
| `emissions` | Energy-related carbon dioxide emissions, tonnes of CO2 (EIA's million metric tons times 1,000,000) | tCO2 | 651 |
| `generation` | Net electricity generation, MWh (EIA's billion kWh times 1,000,000) | MWh | 7,161 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_ieo_projections.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
