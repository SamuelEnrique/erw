# `irs_soi_energy_credits_annual`

One state's (or the US's, or SOI's other areas') returns claiming, or amount of, one residential energy credit in one tax year, from IRS Statistics of Income Historic Table 2.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the tax year's first day at 00:00:00Z; freq P1Y; tax years 2015 to 2023. |
| Span | 2015-01-01T00:00:00Z to 2023-01-01T00:00:00Z (P1Y) |
| Rows | 1,074 in the staged file; 1,074 in coverage.csv; 1,074 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T21:13:17Z to 2026-10-23T21:14:24Z (each row's retrieved_at); header: Retrieved: 20261023T211606Z (UTC) by warehouse/connectors/irs_soi_energy.py |
| Revisions | Rewritten whole as one snapshot by each run from SOI's yearly files; vintage is each file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | USD; count |
| Publishers | Internal Revenue Service (IRS), Statistics of Income |
| Source | Internal Revenue Service (IRS), Statistics of Income, SOI Tax Stats: Historic Table 2, individual income and tax data by state, https://www.irs.gov/statistics/soi-tax-stats-historic-table-2 |
| License | public (a work of the U.S. government; cite "Internal Revenue Service, Statistics of Income"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/irs_soi_energy_credits_annual.md |

## Cite

Internal Revenue Service (IRS), Statistics of Income. SOI Tax Stats: Historic Table 2, individual income and tax data by state. Via the Energy Research Warehouse (ERW), table `irs_soi_energy_credits_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: irs_soi:<SOI's state code>; US is SOI's national row, OA its other areas. Type: text. for example irs_soi:AK, irs_soi:AL, irs_soi:AR; 54 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 110, highest 7983695000; 1047 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, US for the national row, empty for OA (other areas). Type: text. for example US, US-AK, US-AL; 53 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: SOI's state code, not a pricing node. Type: text. for example AK, AL, AR; 54 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: irs:soi_historic_table_2 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.irs.gov/pub/irs-soi/15in54cmcsv.csv, https://www.irs.gov/pub/irs-soi/16in54cmcsv.csv, https://www.irs.gov/pub/irs-soi/17in54cmcsv.csv, https://www.irs.gov/pub/irs-soi/18in55cmagi.csv, https://www.irs.gov/pub/irs-soi/19in55cmcsv.csv, https://www.irs.gov/pub/irs-soi/20in55cmcsv.csv, https://www.irs.gov/pub/irs-soi/21in55cmcsv.csv, https://www.irs.gov/pub/irs-soi/22in55cmcsv.csv, https://www.irs.gov/pub/irs-soi/23in55cmcsv.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T21:13:17Z, 2026-10-23T21:13:19Z, 2026-10-23T21:13:21Z, 2026-10-23T21:13:23Z, 2026-10-23T21:14:17Z, 2026-10-23T21:14:19Z, 2026-10-23T21:14:21Z, 2026-10-23T21:14:22Z, 2026-10-23T21:14:24Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The year's file's Last-Modified (UTC; one file gives 1970-01-01, an epoch time). Type: utc time. values: 1970-01-01T00:00:00Z, 2019-10-31T02:11:53Z, 2020-09-01T02:12:26Z, 2021-12-08T13:39:13Z, 2022-12-16T23:25:24Z, 2024-02-27T03:11:29Z, 2025-01-16T03:11:43Z, 2025-11-07T08:57:12Z, 2026-08-21T14:12:00Z (read 2026-11-20). |
| `x_soi_column` | SOI's column the value is read from (N07260, A07260, N07262, A07262, N07265, A07265: N a count of returns, A an amount) | none | Type: text. values: A07260, A07262, A07265, N07260, N07262, N07265 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `energy_efficient_home_improvement_credit_amount` | Amount of the energy efficient home improvement credit (A07265, 2023) | USD | 54 |
| `energy_efficient_home_improvement_credit_returns` | Returns claiming the energy efficient home improvement credit (N07265, 2023) | count | 54 |
| `residential_clean_energy_credit_amount` | Amount of the residential clean energy credit (A07262, 2023) | USD | 54 |
| `residential_clean_energy_credit_returns` | Returns claiming the residential clean energy credit (N07262, 2023) | count | 54 |
| `residential_energy_credit_amount` | Amount of the residential energy credit (A07260, 2015 to 2022; SOI's thousands of dollars times 1,000) | USD | 429 |
| `residential_energy_credit_returns` | Returns claiming the residential energy credit (N07260, 2015 to 2022) | count | 429 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/irs_soi_energy_credits_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
