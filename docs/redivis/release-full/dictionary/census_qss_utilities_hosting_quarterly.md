# `census_qss_utilities_hosting_quarterly`

One industry's (the utilities, NAICS 22, 2211, 2212, 2213, or data processing and hosting, 518) revenue or expenses figure in one quarter, the Quarterly Services Survey's 2024 benchmark.

| | |
|---|---|
| Shape | series (census family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the quarter's first day at 00:00:00Z (freq P3M). |
| Span | 2003-10-01T00:00:00Z to 2024-10-01T00:00:00Z (P3M) |
| Rows | 784 in the staged file; 784 in coverage.csv; 784 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T04:42:06Z to 2026-10-24T04:42:06Z (each row's retrieved_at); header: Retrieved: 20261024T045158Z (UTC) by warehouse/connectors/census_qss.py; the dataset retrieved 2026-10-24T04:42:06Z |
| Revisions | A snapshot, replaced whole by each run; vintage is the benchmark file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | USD |
| Publishers | Census Bureau |
| Source | U.S. Census Bureau, Quarterly Services Survey, Historical Annual Benchmark Dataset (2024), https://www.census.gov/services/qss/benchmark.html |
| License | public (a work of the U.S. government; see license_verdicts.csv). Source: U.S. Census Bureau, Quarterly Services Survey. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/census_qss_utilities_hosting_quarterly.md |

## Cite

U.S. Census Bureau. Quarterly Services Survey, Historical Annual Benchmark Dataset (2024). Via the Energy Research Warehouse (ERW), table `census_qss_utilities_hosting_quarterly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: census_qss:<NAICS code>. Type: text. values: census_qss:22, census_qss:2211, census_qss:2212, census_qss:2213, census_qss:518 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2003-10-01T00:00:00Z, latest 2024-10-01T00:00:00Z; 85 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 252000000.0, highest 205605000000.0; 778 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The category as the Census Bureau names it (code and title), not a pricing node. Type: text. values: 2211: Electric Power Generation, Transmission and Distribution, 2212: Natural Gas Distribution, 2213: Water, Sewage and Other Systems, 22: Utilities, 518: Data Processing, Hosting, and Related Services (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: census:qss_benchmark (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www2.census.gov/services/qss/2024/qss-mf-24.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T04:42:06Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2025-05-22T14:15:27Z (read 2026-11-20). |
| `x_cv` | The coefficient of variation QSS gives for the figure | pct | Unit: pct. Type: number. lowest 1.6, highest 29.8; 120 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `revenue_from_businesses` | Revenue from businesses, USD (millions times 1,000,000) | USD | 45 |
| `revenue_from_governments` | Revenue from governments, USD (millions times 1,000,000) | USD | 60 |
| `revenue_from_households` | Revenue from households, USD (millions times 1,000,000) | USD | 29 |
| `total_revenue` | Total revenue in the quarter, USD (millions times 1,000,000) | USD | 325 |
| `total_revenue_sa` | Total revenue in the quarter, seasonally adjusted, USD (millions times 1,000,000) | USD | 325 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/census_qss_utilities_hosting_quarterly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
