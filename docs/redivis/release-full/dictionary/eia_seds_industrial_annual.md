# `eia_seds_industrial_annual`

One state's (or the nation's) yearly figure for the industrial sector from EIA's State Energy Data System (consumption of one energy source, expenditures, or the average price).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 30,940 in the staged file; 30,940 in coverage.csv; 30,940 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-19T11:34:39Z to 2026-11-19T11:35:05Z (each row's retrieved_at); header: Retrieved: 20261119T115233Z (UTC) by warehouse/connectors/eia_seds_industrial.py; 0 requests of 12 |
| Revisions | Rewritten whole by each run (write_snapshot); a saved page is reused unless asked fresh. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | TBtu; USD; USD/MMBtu |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), State Energy Data System (API v2): the industrial sector's consumption, expenditures and price by source and state, https://www.eia.gov/state/seds/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, State Energy Data System"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/industry_page.md |

## Cite

U.S. Energy Information Administration (EIA). State Energy Data System (API v2): the industrial sector's consumption, expenditures and price by source and state. Via the Energy Research Warehouse (ERW), table `eia_seds_industrial_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_seds_ind:<seriesId>:<state>. Type: text. for example eia_seds_ind:CLICB:AK, eia_seds_ind:CLICB:AL, eia_seds_ind:CLICB:AR; 884 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 35 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 285478100000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: TBtu, USD, USD/MMBtu (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the series. Type: text. values: All petroleum products consumed by the industrial sector, All petroleum products total expenditures in the industrial sector, Coal consumed by the industrial sector, Coal expenditures in the industrial sector, Distillate fuel oil consumed by the industrial sector, Electricity expenditures in the industrial sector, End-use energy consumption in the industrial sector, Hydrocarbon gas liquids consumed by the industrial sector, Natural gas expenditures in the industrial sector (including supplemental gaseous fuels), Petroleum coke consumed in the industrial sector, Renewable energy sources consumed by the industrial sector, Residual fuel oil consumed by the industrial sector, The industrial sector's share of electrical system energy losses, Total energy average price in the industrial sector, Total energy consumption in the industrial sector, Total energy expenditures in the industrial sector, Wood and waste consumed in the industrial sector (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:seds_industrial (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/seds/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BseriesId%5D%5B%5D=TEICB&facets%5BseriesId%5D%5B%5D=TNICB&facets%5BseriesId%5D%5B%5D=CLICB&facets%5BseriesId%5D%5B%5D=PAICB&facets%5BseriesId%5D%5B%5D=HLICB&facets%5BseriesId%5D%5B%5D=DFICB&facets%5BseriesId%5D%5B%5D=RFICB&facets%5BseriesId%5D%5B%5D=PCICB&facets%5BseriesId%5D%5B%5D=REICB&facets%5BseriesId%5D%5B%5D=WWICB&facets%5BseriesId%5D%5B%5D=LOICB&facets%5BseriesId%5D%5B%5D=TEICV&facets%5BseriesId%5D%5B%5D=CLICV&facets%5BseriesId%5D%5B%5D=PAICV&facets%5BseriesId%5D%5B%5D=NGICV&facets%5BseriesId%5D%5B%5D=ESICV&facets%5BseriesId%5D%5B%5D=TEICD&start=1990&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=seriesId&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=stateId&sort%5B2%5D%5Bdirection%5D=asc&length=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-19T11:34:39Z, 2026-11-19T11:34:43Z, 2026-11-19T11:34:47Z, 2026-11-19T11:34:52Z, 2026-11-19T11:34:56Z, 2026-11-19T11:35:01Z, 2026-11-19T11:35:05Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_series` | EIA's SEDS series identifier (for example CLICB coal consumed by the industrial sector) | none | Type: text. values: CLICB, CLICV, DFICB, ESICV, HLICB, LOICB, NGICV, PAICB, PAICV, PCICB, REICB, RFICB, TEICB, TEICD, TEICV, TNICB, WWICB (read 2026-11-20). An empty cell: never empty. The source's name: seriesId. |
| `x_source` | The energy source of the series in the ERW's words (coal, petroleum, natural gas, electricity, total and the others) | none | Type: text. values: coal, distillate_fuel_oil, electrical_system_losses, electricity, end_use_total, hgl, natural_gas, petroleum, petroleum_coke, renewables, residual_fuel_oil, total, wood_and_waste (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | The industrial sector's consumption of the energy source, trillion Btu (EIA's billion Btu times 0.001) | TBtu | 20,020 |
| `expenditures` | The industrial sector's expenditures on the energy source, nominal USD (EIA's million dollars times 1,000,000) | USD | 9,100 |
| `price` | The industrial sector's total energy average price, USD per million Btu (TEICD) | USD/MMBtu | 1,820 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_seds_industrial_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
