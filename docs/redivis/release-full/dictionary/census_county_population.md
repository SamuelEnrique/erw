# `census_county_population`

One county's population, the 2020 census count or the Census Bureau's estimate of 1 July of one year.

| | |
|---|---|
| Shape | series (census family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2020-04-01 for population_census_2020 (freq empty) and 1 July of each year, 2018 to 2025, for population_estimate (freq P1Y), at 00:00:00Z. |
| Span | 2018-07-01T00:00:00Z to 2025-07-01T00:00:00Z (;P1Y) |
| Rows | 28,293 in the staged file; 28,293 in coverage.csv; 28,293 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-18T01:26:49Z to 2026-11-18T01:26:49Z (each row's retrieved_at); header: Retrieved: 20261118T012649Z (UTC) by warehouse/connectors/census_county_population.py |
| Revisions | Merged by key (entity, variable, ts_utc), a run's rows replacing earlier rows with the same key; vintage is not filled, and x_product names the Bureau's product. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | Census Bureau |
| Source | U.S. Census Bureau, 2010-2020 Intercensal County Population Estimates (by age group and sex), https://www.census.gov/data/datasets/time-series/demo/popest/intercensal-2010-2020-counties.html; U.S. Census Bureau, County Population Totals, Vintage 2025, https://www.census.gov/data/datasets/time-series/demo/popest/2020s-counties-total.html |
| License | public (U.S. Census Bureau, U.S. Government work). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/county_population_and_regions.md |

## Cite

U.S. Census Bureau. 2010-2020 Intercensal County Population Estimates (by age group and sex); County Population Totals, Vintage 2025. Via the Energy Research Warehouse (ERW), table `census_county_population`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: census:county:<five-digit state and county FIPS>; Connecticut's planning regions and former counties each under their own code. Type: text. for example census:county:01001, census:county:01003, census:county:01005; 3152 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2018-07-01T00:00:00Z, 2019-07-01T00:00:00Z, 2020-04-01T00:00:00Z, 2020-07-01T00:00:00Z, 2021-07-01T00:00:00Z, 2022-07-01T00:00:00Z, 2023-07-01T00:00:00Z, 2024-07-01T00:00:00Z, 2025-07-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 46, highest 10098683; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Empty on the population_census_2020 rows (a single count, not an interval). Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The Bureau's county name (CTYNAME), not a pricing node. Type: text. for example Abbeville County, Acadia Parish, Accomack County; 1887 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: census:popest/co-est2025-alldata, census:popest/intercensal_county_2010_2020 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www2.census.gov/programs-surveys/popest/datasets/2010-2020/intercensal/county/asrh/cc-est2020int-agesex-01.csv, https://www2.census.gov/programs-surveys/popest/datasets/2010-2020/intercensal/county/asrh/cc-est2020int-agesex-02.csv, https://www2.census.gov/programs-surveys/popest/datasets/2010-2020/intercensal/county/asrh/cc-est2020int-agesex-04.csv; 52 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-18T01:26:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_state` | The state's name as the Bureau writes it | none | Type: text. for example Alabama, Alaska, Arizona; 51 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: STNAME. |
| `x_product` | The Bureau's file the row came from: intercensal 2010-2020 (2018, 2019 and the 2020 count) or vintage 2025 (2020 to 2025) | none | Type: text. values: intercensal 2010-2020, vintage 2025 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `population_census_2020` | The county's 2020 census count of 1 April 2020 (the Modified Age and Race Census file as the intercensal files print it) | count | 3,143 |
| `population_estimate` | The Census Bureau's estimate of the county's population on 1 July of the year | count | 25,150 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/census_county_population.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
