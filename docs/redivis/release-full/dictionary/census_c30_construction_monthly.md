# `census_c30_construction_monthly`

The value of construction put in place in one month for one owner (private, public, state and local, federal) and type of construction, US.

| | |
|---|---|
| Shape | series (census family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 1993-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 82,760 in the staged file; 82,760 in coverage.csv; 82,760 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T04:17:06Z to 2026-10-24T04:17:38Z (each row's retrieved_at); header: Retrieved: 20261024T045602Z (UTC) by warehouse/connectors/census_c30.py; the workbooks retrieved from 2026-10-24T04:17:06Z to 2026-10-24T04:17:38Z |
| Revisions | A snapshot, rewritten whole by each run (the Bureau revises recent months at each release); vintage is the workbook's Last-Modified time, and x_status marks the release's preliminary and revised months. |
| Staged from | this machine's warehouse/output |
| Units | USD |
| Publishers | Census Bureau |
| Source | U.S. Census Bureau, Construction Spending (C30), monthly time series by type, https://www.census.gov/construction/c30/historical_data.html |
| License | public (a work of the U.S. government; see license_verdicts.csv). Source: U.S. Census Bureau, Construction Spending. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/census_c30_construction_monthly.md |

## Cite

U.S. Census Bureau. Construction Spending (C30), monthly time series by type. Via the Energy Research Warehouse (ERW), table `census_c30_construction_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: census_c30:<owner>:<type>. Type: text. for example census_c30:federal:amusement_and_recreation, census_c30:federal:commercial, census_c30:federal:conservation_and_development; 110 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1993-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 404 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1745310000000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The column as the Census Bureau names it (the same as x_column), not a pricing node. Type: text. for example Air, Amusement and Recreation, Automotive; 110 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: census:c30_construction_spending (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.census.gov/construction/c30/xlsx/privsatime.xlsx, https://www.census.gov/construction/c30/xlsx/privtime.xlsx, https://www.census.gov/construction/c30/xlsx/pubsatime.xlsx, https://www.census.gov/construction/c30/xlsx/pubtime.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T04:17:06Z, 2026-10-24T04:17:09Z, 2026-10-24T04:17:14Z, 2026-10-24T04:17:38Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2026-10-01T14:00:31Z, 2026-10-01T14:01:56Z, 2026-10-01T14:02:13Z, 2026-10-01T15:28:41Z (read 2026-11-20). |
| `x_column` | The Census Bureau's column name of the construction type | none | Type: text. for example Air, Amusement and Recreation, Automotive; 110 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_status` | The release's mark: p preliminary, r revised | none | Type: text. values: p, r (read 2026-11-20). An empty cell: No mark in the release (the months before the newest three). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `value_put_in_place` | Value of construction put in place in the month, not seasonally adjusted, USD (millions times 1,000,000) | USD | 41,380 |
| `value_put_in_place_saar` | Value of construction put in place, seasonally adjusted annual rate, USD (millions times 1,000,000) | USD | 41,380 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/census_c30_construction_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
