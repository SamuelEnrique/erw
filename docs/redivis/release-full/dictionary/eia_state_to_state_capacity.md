# `eia_state_to_state_capacity`

One natural gas pipeline's capacity at one state (or national) border crossing for one year, from EIA's U.S. State-to-State Capacity workbook (2026-01 issue).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the year at 00:00:00Z (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 19,311 in the staged file; 19,311 in coverage.csv; 19,311 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T21:21:11Z to 2026-10-23T21:21:11Z (each row's retrieved_at); header: Retrieved: 20261023T212419Z (UTC) by warehouse/connectors/eia_state_to_state.py |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is the workbook's last-modified time. A row EIA lists twice is kept twice. |
| Staged from | this machine's warehouse/output |
| Units | bcf/d |
| Publishers | EIA |
| Source | EIA, U.S. State-to-State Capacity (natural gas pipelines), https://www.eia.gov/naturalgas/data.php |
| License | public (EIA: "U.S. government publications are in the public domain"; cite "U.S. Energy Information Administration"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_state_to_state_capacity.md |

## Cite

EIA. U.S. State-to-State Capacity (natural gas pipelines). Via the Energy Research Warehouse (ERW), table `eia_state_to_state_capacity`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_s2s:<pipeline>:<state from>:<county from>:<state to>:<county to>:<n>, n the crossing's place among the year's rows with the same five. Type: text. for example eia_s2s:algonquin_gas_trans_co:connecticut:fairfield:new_york:putnam:1, eia_s2s:algonquin_gas_trans_co:connecticut:windham:rhode_island:providence:1, eia_s2s:algonquin_gas_trans_co:massachusetts:worcester:rhode_island:providence:1; 686 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 33 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 5.118; 870 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: bcf/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state to>; empty for Canada and Mexico. Type: text. for example US-AL, US-AR, US-AZ; 49 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The pipeline. Type: text. for example ANR Pipeline Co, Algonquin Gas Trans Co, Alliance Pipeline Co; 173 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:state_to_state_capacity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/naturalgas/pipelines/EIA-StatetoStateCapacity_Jan2026.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T21:21:11Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time from EIA's server. Type: utc time. values: 2026-02-03T21:15:45Z (read 2026-11-20). |
| `x_region_from` | The region the gas leaves, as EIA prints it (Midwest, Gulf of America, Canada and the others) | none | Type: text. values: Canada, Gulf of America, Mexico, Midwest, Mountain, Northeast, Pacific, South Central, Southeast (read 2026-11-20). An empty cell: never empty. |
| `x_region_to` | The region the gas enters, as EIA prints it (Intra-regional where both sides are one region) | none | Type: text. values: Canada, Intra-regional, Mexico, Midwest, Mountain, Northeast, Pacific, South Central, Southeast (read 2026-11-20). An empty cell: never empty. |
| `x_state_from` | The state (or province, country, offshore area) the gas leaves, as EIA prints it | none | Type: text. for example Alabama, Alberta, Arizona; 56 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_county_from` | The county the gas leaves, as EIA prints it | none | Type: text. for example Alberta, Alcorn, Alimos Canyon; 348 distinct values (read 2026-11-20). An empty cell: EIA prints no county (North Baja Pipeline from California). |
| `x_state_to` | The state (or province, country) the gas enters, as EIA prints it | none | Type: text. for example Alabama, Arizona, Arkansas; 57 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_county_to` | The county the gas enters, as EIA prints it | none | Type: text. for example Adams, Aiken, Alcorn; 352 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_capacity_mmcfd` | The crossing's capacity as EIA publishes it | MMcf/d | Unit: MMcf/d. Type: number. lowest 0.0, highest 5118.0; 870 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_notes` | EIA's note on the row | none | Type: text. for example !First year separating McKean/Cattaraugus from Potter/Allegany, (Closed 1999), 10 MMcf/d from Leidy North Project (Docket CP20-480); 370 distinct values (read 2026-11-20). An empty cell: EIA gives no note. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | The pipeline's capacity at the crossing, billion cubic feet a day (EIA's MMcf a day over 1,000) | bcf/d | 19,311 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_state_to_state_capacity.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
