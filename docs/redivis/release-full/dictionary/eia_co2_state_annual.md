# `eia_co2_state_annual`

One state's (or the nation's) energy-related carbon dioxide emissions of one sector and one fuel for one year.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1970-01-01T00:00:00Z to 2022-01-01T00:00:00Z (P1Y) |
| Rows | 66,144 in the staged file; 66,144 in coverage.csv; 66,144 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T21:47:54Z to 2026-10-21T21:47:54Z (each row's retrieved_at); header: Retrieved: 20261021T214754Z (UTC) by warehouse/connectors/eia_co2_state.py; 0 requests of 17 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | tCO2 |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), State Energy-Related Carbon Dioxide Emissions (API v2), https://www.eia.gov/environment/emissions/state/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, State Energy-Related Carbon Dioxide Emissions"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_co2_state_annual.md |

## Cite

U.S. Energy Information Administration (EIA). State Energy-Related Carbon Dioxide Emissions (API v2). Via the Energy Research Warehouse (ERW), table `eia_co2_state_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_co2:<state>:<sectorId>:<fuelId>; sectors CC, EC, IC, RC, TC and TT (all); fuels CO, NG, PE and TO (all). Type: text. for example eia_co2:AK:CC:CO, eia_co2:AK:CC:NG, eia_co2:AK:CC:PE; 1248 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1970-01-01T00:00:00Z, latest 2022-01-01T00:00:00Z; 53 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 5990393938.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: tCO2 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's names (state, sector, fuel). Type: text. for example Alabama, Commercial carbon dioxide emissions, All Fuels, Alabama, Commercial carbon dioxide emissions, Coal, Alabama, Commercial carbon dioxide emissions, Natural Gas; 1248 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:co2-emissions/co2-emissions-aggregates (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/co2-emissions/co2-emissions-aggregates/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&start=1970 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T21:47:54Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `co2` | Energy-related carbon dioxide emissions of the sector and fuel, tonnes of CO2 (EIA's million metric tons times 1,000,000); a sum takes one level and leaves TT and TO out | tCO2 | 66,144 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_co2_state_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
