# `eia_seds_residential_annual`

One state's (or the nation's) yearly figure for the residential sector from EIA's State Energy Data System (expenditures by source, total consumption, average price) or the state's population.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 20,020 in the staged file; 20,020 in coverage.csv; 20,020 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T21:38:44Z to 2026-10-23T21:39:01Z (each row's retrieved_at); header: Retrieved: 20261023T230000Z (UTC) by warehouse/connectors/eia_seds_residential.py; 0 requests of 10 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | TBtu; USD; USD/MMBtu; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), State Energy Data System (API v2): the residential sector's expenditures, consumption and price, and population, https://www.eia.gov/state/seds/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, State Energy Data System"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_seds_residential_annual.md |

## Cite

U.S. Energy Information Administration (EIA). State Energy Data System (API v2): the residential sector's expenditures, consumption and price, and population. Via the Energy Research Warehouse (ERW), table `eia_seds_residential_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_seds_res:<seriesId>:<state>. Type: text. for example eia_seds_res:DFRCV:AK, eia_seds_res:DFRCV:AL, eia_seds_res:DFRCV:AR; 572 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 35 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 333267900000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: TBtu, USD, USD/MMBtu, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's name of the series. Type: text. values: All petroleum products total expenditures in the residential sector, Distillate fuel oil expenditures in the residential sector, Electricity expenditures in the residential sector, Hydrocarbon gas liquids expenditures in the residential sector, Kerosene expenditures in the residential sector, Natural gas expenditures in the residential sector (including supplemental gaseous fuels), Resident population including Armed Forces, Total energy average price in the residential sector, Total energy consumption in the residential sector, Total energy expenditures in the residential sector, Wood expenditures in the residential sector (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:seds_residential (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/seds/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5BseriesId%5D%5B%5D=TERCV&facets%5BseriesId%5D%5B%5D=ESRCV&facets%5BseriesId%5D%5B%5D=NGRCV&facets%5BseriesId%5D%5B%5D=PARCV&facets%5BseriesId%5D%5B%5D=DFRCV&facets%5BseriesId%5D%5B%5D=HLRCV&facets%5BseriesId%5D%5B%5D=KSRCV&facets%5BseriesId%5D%5B%5D=WDRCV&facets%5BseriesId%5D%5B%5D=TERCB&facets%5BseriesId%5D%5B%5D=TERCD&facets%5BseriesId%5D%5B%5D=TPOPP&start=1990&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=seriesId&sort%5B1%5D%5Bdirection%5D=asc&sort%5B2%5D%5Bcolumn%5D=stateId&sort%5B2%5D%5Bdirection%5D=asc&length=5000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T21:38:44Z, 2026-10-23T21:38:48Z, 2026-10-23T21:38:53Z, 2026-10-23T21:38:57Z, 2026-10-23T21:39:01Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_series` | EIA's SEDS series identifier (for example ESRCV electricity expenditures in the residential sector) | none | Type: text. values: DFRCV, ESRCV, HLRCV, KSRCV, NGRCV, PARCV, TERCB, TERCD, TERCV, TPOPP, WDRCV (read 2026-11-20). An empty cell: never empty. The source's name: seriesId. |
| `x_source` | The energy source of the series in the ERW's words (electricity, natural_gas, petroleum, wood, total and the others) | none | Type: text. values: distillate_fuel_oil, electricity, hgl, kerosene, natural_gas, petroleum, total, wood (read 2026-11-20). An empty cell: The population rows (TPOPP), which have no energy source. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Residential total energy consumption (TERCB), trillion Btu (EIA's billion Btu times 0.001) | TBtu | 1,820 |
| `expenditures` | Residential expenditures on the energy source, nominal USD (EIA's million dollars times 1,000,000) | USD | 14,560 |
| `population` | The state's resident population (TPOPP), a count (EIA's thousands times 1,000) | count | 1,820 |
| `price` | Residential total energy average price (TERCD), USD per million Btu | USD/MMBtu | 1,820 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_seds_residential_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
