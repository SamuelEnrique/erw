# `census_metro_population`

One metropolitan statistical area's population, whole or its part in one state, at the 2020 estimates base or the estimate of 1 July 2025.

| | |
|---|---|
| Shape | series (census family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2020-04-01 for population_base_2020 and 2025-07-01 for population_2025, at 00:00:00Z; freq empty. |
| Span | 2020-04-01T00:00:00Z to 2025-07-01T00:00:00Z (n/a) |
| Rows | 1,650 in the staged file; 1,650 in coverage.csv; 1,650 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T00:36:54Z to 2026-10-06T00:36:54Z (each row's retrieved_at); header: Retrieved: 20261006T004024Z (UTC) by warehouse/connectors/census_metro_population.py |
| Revisions | Merged by key (entity, variable, ts_utc); vintage is the Bureau's vintage, 2025. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | Census Bureau |
| Source | U.S. Census Bureau, Population Estimates Program, Metropolitan and Micropolitan Statistical Areas Totals (vintage 2025), https://www.census.gov/data/tables/time-series/demo/popest/2020s-total-metro-and-micro-statistical-areas.html |
| License | public. Cite: U.S. Census Bureau, Population Division, Annual Estimates of the Resident Population for Metropolitan Statistical Areas, vintage 2025. The Bureau's terms are quoted in docs/methods/demand_weather.md. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/census_metro_population.md |

## Cite

U.S. Census Bureau. Population Estimates Program, Metropolitan and Micropolitan Statistical Areas Totals (vintage 2025). Via the Energy Research Warehouse (ERW), table `census_metro_population`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: census:cbsa:<code> for a whole area; census:cbsa:<code>:<state FIPS> for its part in one state. Type: text. for example census:cbsa:10180, census:cbsa:10180:48, census:cbsa:10420; 825 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2020-04-01T00:00:00Z, 2025-07-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 4570, highest 20112448; 960 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Empty on every row (two single dates). Type: empty. no cell holds a value (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The Bureau's name for the area, not a pricing node. Type: text. for example Abilene, TX, Akron, OH, Albany, GA; 387 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: census:popest_cbsa (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/metro/totals/cbsa-est2025-alldata.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-06T00:36:54Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Population Estimates vintage, 2025 (a year, not a UTC time). Type: integer. values: 2025 (read 2026-11-20). |
| `x_state` | The state's FIPS code of a part by state | none | Type: integer. lowest 1, highest 56; 51 distinct values (read 2026-11-20). An empty cell: Empty on a whole area's rows. |
| `x_counties` | How many of the area's counties lie in that state, as the file lists them (summed for the part) | count | Unit: count. Type: integer. values: 1, 10, 11, 12, 13, 14, 15, 17, 2, 29, 3, 4, 5, 6, 7, 8, 9 (read 2026-11-20). An empty cell: Empty on a whole area's rows. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `population_2025` | The Bureau's population estimate, 1 July 2025 | count | 825 |
| `population_base_2020` | The Bureau's estimates base population, 1 April 2020 | count | 825 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/census_metro_population.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
