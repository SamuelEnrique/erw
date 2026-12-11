# `ferc714_planning_area_forecasts`

One planning area's forecast of one figure (summer peak, winter peak or net energy) for one forecast year in one FERC Form 714 filing (Part 3, Schedule 2), via PUDL.

| | |
|---|---|
| Shape | series (ferc714 family; tier source) |
| Keys | entity, variable, ts_utc, vintage |
| Time | ts_utc is the forecast year's first instant (freq P1Y); vintage is the filing's due date. |
| Span | 2007-01-01T00:00:00Z to 2050-01-01T00:00:00Z (P1Y) |
| Rows | 67,215 in the staged file; 67,215 in coverage.csv; 67,215 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-12T11:26:38Z to 2026-11-12T11:26:38Z (each row's retrieved_at); header: Retrieved: 20261112T112709Z (UTC) by warehouse/connectors/ferc714_forecasts.py; the file's Last-Modified Tue, 10 Nov 2026 20:43:30 GMT |
| Revisions | Every filing kept, one row per vintage: the key is (entity, variable, ts_utc, vintage). A snapshot, replaced whole by each run. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | Catalyst Cooperative (PUDL), from FERC Form 714 |
| Source | Catalyst Cooperative (PUDL), from FERC Form 714, FERC Form 714, Part 3, Schedule 2: planning area demand forecasts (PUDL core table, stable release), https://docs.catalyst.coop/pudl/en/stable/data_sources/ferc714.html |
| License | public (the owner's ruling 1 of 6 November 2026, docs/state/rulings_2026-11-06.md: a federal public-domain filing; PUDL's data are CC-BY-4.0, credited here). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ferc714_forecast_growth.md |

## Cite

Catalyst Cooperative (PUDL), from FERC Form 714. FERC Form 714, Part 3, Schedule 2: planning area demand forecasts (PUDL core table, stable release). Via the Energy Research Warehouse (ERW), table `ferc714_planning_area_forecasts`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ferc714:<PUDL's respondent id>, a planning area. Type: text. for example ferc714:1, ferc714:10, ferc714:100; 190 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2007-01-01T00:00:00Z, latest 2050-01-01T00:00:00Z; 44 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 5945307065.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: pudl:core_ferc714__yearly_planning_area_demand_forecast (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_ferc714__yearly_planning_area_demand_forecast.parquet (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-12T11:26:38Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: FERC-714's due date for the filing, 1 June of the year after its report year (PUDL gives no submission time); part of the key. Type: utc time. values: 2007-06-01T00:00:00Z, 2008-06-01T00:00:00Z, 2009-06-01T00:00:00Z, 2010-06-01T00:00:00Z, 2011-06-01T00:00:00Z, 2012-06-01T00:00:00Z, 2013-06-01T00:00:00Z, 2014-06-01T00:00:00Z, 2015-06-01T00:00:00Z, 2016-06-01T00:00:00Z, 2017-06-01T00:00:00Z, 2018-06-01T00:00:00Z, 2019-06-01T00:00:00Z, 2020-06-01T00:00:00Z, 2021-06-01T00:00:00Z, 2022-06-01T00:00:00Z, 2023-06-01T00:00:00Z, 2024-06-01T00:00:00Z, 2025-06-01T00:00:00Z, 2026-06-01T00:00:00Z (read 2026-11-20). |
| `x_report_year` | The filing's report year | none | Type: integer. values: 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_energy_forecast_mwh` | The filing's forecast of the planning area's net energy for the year | MWh | 22,405 |
| `summer_peak_forecast_mw` | The filing's forecast of the planning area's summer peak demand for the year | MW | 22,405 |
| `winter_peak_forecast_mw` | The filing's forecast of the planning area's winter peak demand for the year | MW | 22,405 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ferc714_planning_area_forecasts.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
