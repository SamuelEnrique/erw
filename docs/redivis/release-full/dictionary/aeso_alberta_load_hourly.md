# `aeso_alberta_load_hourly`

Alberta's internal load in one hour, from the Alberta Electric System Operator's Historical Pool Price report.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC (AESO's hour ending in Alberta local time, read through America/Edmonton); freq PT1H. |
| Span | 2025-01-01T07:00:00Z to 2026-10-23T19:00:00Z (PT1H) |
| Rows | 15,853 in the staged file; 15,853 in coverage.csv; 15,853 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T20:08:46Z to 2026-10-23T20:09:04Z (each row's retrieved_at); header: Retrieved: 20261023T201137Z (UTC) by warehouse/connectors/aeso_load.py |
| Revisions | Merged by (entity, variable, ts_utc): each run's hours replace the same hours and older ones are kept; vintage is not filled (the report states no publication time). |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Alberta Electric System Operator (AESO), Canada |
| Source | Alberta Electric System Operator (AESO), Canada, Historical Pool Price report, Alberta internal load, http://ets.aeso.ca/ets_web/ip/Market/Reports/HistoricalPoolPriceReportServlet |
| License | the AESO's legal page: the material may be used and copied for non-commercial, personal or educational purposes, unmodified, with its copyright notices (Copyright Alberta Electric System Operator); any other use needs the AESO's written permission. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/aeso_alberta_load_hourly.md |

## Cite

Alberta Electric System Operator (AESO), Canada. Historical Pool Price report, Alberta internal load. Via the Energy Research Warehouse (ERW), table `aeso_alberta_load_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: aeso:alberta on every row. Type: text. values: aeso:alberta (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2025-01-01T07:00:00Z, latest 2026-10-23T19:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 8295.0, highest 12785.0; 3436 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA-AB on every row. Type: text. values: CA-AB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Alberta on every row, not a pricing node. Type: text. values: Alberta (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: aeso:historical_pool_price (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: http://ets.aeso.ca/ets_web/ip/Market/Reports/HistoricalPoolPriceReportServlet?beginDate=01012025&endDate=12312025&contentType=csv, http://ets.aeso.ca/ets_web/ip/Market/Reports/HistoricalPoolPriceReportServlet?beginDate=12312025&endDate=10242026&contentType=csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T20:08:46Z, 2026-10-23T20:09:04Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the report states no publication time. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `ail_demand` | Alberta internal load (AIL), the hour's demand | MW | 15,853 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/aeso_alberta_load_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
