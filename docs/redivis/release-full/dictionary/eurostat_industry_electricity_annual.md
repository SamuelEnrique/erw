# `eurostat_industry_electricity_annual`

One European country's (or the EU's) electricity consumption of one industrial activity (NACE Rev. 2) in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2017-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 8,307 in the staged file; 8,307 in coverage.csv; 8,307 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T05:28:27Z to 2026-10-26T05:28:27Z (each row's retrieved_at); header: Retrieved: 20261026T053156Z (UTC) by warehouse/connectors/eurostat_industry_electricity.py; the file retrieved 2026-10-26T05:28:27Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Energy consumption in industry by NACE Rev. 2 activity, quantities (nrg_d_indq_n), https://ec.europa.eu/eurostat/databrowser/view/nrg_d_indq_n/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_d_indq_n. Eurostat bears no responsibility for this reshaping (GWh written as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_industry_electricity_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Energy consumption in industry by NACE Rev. 2 activity, quantities (nrg_d_indq_n). Via the Energy Research Warehouse (ERW), table `eurostat_industry_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_industry_electricity:<geo>:<NACE code>; the activities overlap, do not sum them. Type: text. for example eurostat_industry_electricity:AL:B07-B09_X_EPRD, eurostat_industry_electricity:AL:B07_X_B0721, eurostat_industry_electricity:AL:B08_X_B0892; 1507 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 219328000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BE; 33 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> industry electricity, <the activity's name>, not a pricing node. Type: text. for example AL industry electricity, Aluminium production, AL industry electricity, Construction, AL industry electricity, Manufacture of basic metals; 1507 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_d_indq_n (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_d_indq_n/A.GWH.E7000..?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T05:28:27Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BE; 34 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_nace_r2` | Eurostat's NACE Rev. 2 code of the activity (divisions, their groups and aggregates) | none | Type: text. for example B07-B09_X_EPRD, B07_X_B0721, B08_X_B0892; 55 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: e estimated, b break in series, d definition differs | none | Type: text. values: b, d, e (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `electricity_consumption` | Electricity consumed by the activity, MWh (Eurostat's GWh times 1,000) | MWh | 8,307 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_industry_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
