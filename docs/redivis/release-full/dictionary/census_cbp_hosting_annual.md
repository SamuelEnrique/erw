# `census_cbp_hosting_annual`

One state's establishments, employment or annual payroll in NAICS 518210 (data processing, hosting and related services) in one year, County Business Patterns.

| | |
|---|---|
| Shape | series (census family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the reference year at 00:00:00Z (freq P1Y). |
| Span | 2012-01-01T00:00:00Z to 2023-01-01T00:00:00Z (P1Y) |
| Rows | 1,836 in the staged file; 1,836 in coverage.csv; 1,836 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:23:53Z to 2026-10-24T00:25:35Z (each row's retrieved_at); header: Retrieved: 20261024T002622Z (UTC) by warehouse/connectors/census_cbp_hosting.py; the latest file retrieved 2026-10-24T00:25:35Z |
| Revisions | A snapshot, replaced whole by each run; vintage is each year's file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | USD; count |
| Publishers | Census Bureau |
| Source | Census Bureau, County Business Patterns: state files, NAICS 518210, https://www2.census.gov/programs-surveys/cbp/datasets/ |
| License | may be public (the Census Bureau, see license_verdicts.csv; its name is not to imply endorsement). Cite the U.S. Census Bureau, County Business Patterns. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/census_cbp_hosting_annual.md |

## Cite

Census Bureau. County Business Patterns: state files, NAICS 518210. Via the Energy Research Warehouse (ERW), table `census_cbp_hosting_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: census_cbp_518210:<state postal code, lowercase>. Type: text. for example census_cbp_518210:ak, census_cbp_518210:al, census_cbp_518210:ar; 51 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 27301760000.0; 1536 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The state's postal code, not a pricing node. Type: text. for example AK, AL, AR; 51 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: census:cbp_state_518210 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www2.census.gov/programs-surveys/cbp/datasets/2012/cbp12st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2013/cbp13st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2014/cbp14st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2015/cbp15st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2016/cbp16st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2017/cbp17st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2018/cbp18st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2019/cbp19st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2020/cbp20st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2021/cbp21st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2022/cbp22st.zip, https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:23:53Z, 2026-10-24T00:24:51Z, 2026-10-24T00:24:56Z, 2026-10-24T00:25:00Z, 2026-10-24T00:25:05Z, 2026-10-24T00:25:09Z, 2026-10-24T00:25:14Z, 2026-10-24T00:25:18Z, 2026-10-24T00:25:22Z, 2026-10-24T00:25:26Z, 2026-10-24T00:25:30Z, 2026-10-24T00:25:35Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2017-05-09T20:25:03Z, 2017-05-19T11:34:13Z, 2018-04-19T18:27:42Z, 2018-09-12T13:55:44Z, 2018-09-13T13:14:51Z, 2019-11-26T18:58:28Z, 2020-06-25T11:01:49Z, 2021-04-22T10:53:32Z, 2022-04-28T10:35:51Z, 2023-04-27T11:41:44Z, 2024-06-27T11:29:29Z, 2025-06-26T12:00:29Z (read 2026-11-20). |
| `x_emp_noise` | The Bureau's noise flag for employment: G low, H moderate, J high noise, N not available; D and S mark a figure the Bureau withholds, kept as a zero | none | Type: text. values: D, G, H, J, S (read 2026-11-20). An empty cell: never empty. The source's name: emp_nf. |
| `x_ap_noise` | The Bureau's noise flag for annual payroll: G low, H moderate, J high noise, N not available; D marks a figure the Bureau withholds, kept as a zero | none | Type: text. values: D, G, H, J (read 2026-11-20). An empty cell: never empty. The source's name: ap_nf. |
| `x_naics_vintage` | The NAICS edition the connector assigns the year: 2022 from 2022, else 2017 | none | Type: integer. values: 2017, 2022 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `annual_payroll` | Annual payroll, USD (the Bureau's thousands times 1,000; noise infused by the Bureau) | USD | 612 |
| `employment` | Employment in the pay period including 12 March (noise infused by the Bureau) | count | 612 |
| `establishments` | Establishments in the industry in the state | count | 612 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/census_cbp_hosting_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
