# `ferc714_forecast_growth`

One planning area's revision of one forecast figure (summer peak, winter peak or net energy) for one forecast year, from one FERC-714 filing against the filing one or two years before.

| | |
|---|---|
| Shape | series (ferc714 family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc, vintage |
| Time | ts_utc is the forecast year's first instant (freq P1Y); vintage is the later filing's due date. |
| Span | 2008-01-01T00:00:00Z to 2047-01-01T00:00:00Z (P1Y) |
| Rows | 198,354 in the staged file; 198,354 in coverage.csv; 198,354 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-12T11:29:00Z to 2026-11-12T11:29:00Z (each row's retrieved_at); header: Retrieved: 20261112T112900Z (UTC) by warehouse/derived/ferc714_forecast_growth.py |
| Revisions | Every revision kept, one row per vintage: the key is (entity, variable, ts_utc, vintage). Rebuilt whole by each run from the whole input. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; pct |
| Publishers | Catalyst Cooperative (PUDL), from FERC Form 714 |
| Source | Energy Research Warehouse (ERW), derived, FERC-714 forecast revisions by planning area, filing and forecast year (docs/methods/ferc714_forecast_growth.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ferc714_forecast_growth.md |
| License | public (its one input is public: the owner's ruling 1 of 6 November 2026) ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ferc714_forecast_growth.md |

## Cite

Energy Research Warehouse (ERW), derived. FERC-714 forecast revisions by planning area, filing and forecast year (docs/methods/ferc714_forecast_growth.md). Via the Energy Research Warehouse (ERW), table `ferc714_forecast_growth`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ferc714:<PUDL's respondent id>, a planning area. Type: text. for example ferc714:1, ferc714:10, ferc714:100; 168 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2008-01-01T00:00:00Z, latest 2047-01-01T00:00:00Z; 40 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -5783711498.0, highest 5909938928.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ferc714_forecast_growth (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ferc714_forecast_growth.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-12T11:29:00Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The later filing's due date, 1 June of the year after its report year (PUDL gives no submission time); part of the key. Type: utc time. values: 2008-06-01T00:00:00Z, 2009-06-01T00:00:00Z, 2010-06-01T00:00:00Z, 2011-06-01T00:00:00Z, 2012-06-01T00:00:00Z, 2013-06-01T00:00:00Z, 2014-06-01T00:00:00Z, 2015-06-01T00:00:00Z, 2016-06-01T00:00:00Z, 2017-06-01T00:00:00Z, 2018-06-01T00:00:00Z, 2019-06-01T00:00:00Z, 2020-06-01T00:00:00Z, 2021-06-01T00:00:00Z, 2022-06-01T00:00:00Z, 2023-06-01T00:00:00Z, 2024-06-01T00:00:00Z, 2025-06-01T00:00:00Z, 2026-06-01T00:00:00Z (read 2026-11-20). |
| `x_report_year` | The report year of the later filing | none | Type: integer. values: 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_energy_revision_1y_mwh` | This filing's net energy forecast for the year less the figure for the same year in the filing one year before | MWh | 18,335 |
| `net_energy_revision_1y_pct` | net_energy_revision_1y_mwh as a percent of the earlier figure (written only where that figure is above zero) | pct | 18,091 |
| `net_energy_revision_2y_mwh` | This filing's net energy forecast for the year less the figure for the same year in the filing two years before | MWh | 14,980 |
| `net_energy_revision_2y_pct` | net_energy_revision_2y_mwh as a percent of the earlier figure (written only where that figure is above zero) | pct | 14,788 |
| `summer_peak_revision_1y_mw` | This filing's summer peak forecast for the year less the figure for the same year in the filing one year before | MW | 18,335 |
| `summer_peak_revision_1y_pct` | summer_peak_revision_1y_mw as a percent of the earlier figure (written only where that figure is above zero) | pct | 18,091 |
| `summer_peak_revision_2y_mw` | This filing's summer peak forecast for the year less the figure for the same year in the filing two years before | MW | 14,980 |
| `summer_peak_revision_2y_pct` | summer_peak_revision_2y_mw as a percent of the earlier figure (written only where that figure is above zero) | pct | 14,789 |
| `winter_peak_revision_1y_mw` | This filing's winter peak forecast for the year less the figure for the same year in the filing one year before | MW | 18,335 |
| `winter_peak_revision_1y_pct` | winter_peak_revision_1y_mw as a percent of the earlier figure (written only where that figure is above zero) | pct | 17,966 |
| `winter_peak_revision_2y_mw` | This filing's winter peak forecast for the year less the figure for the same year in the filing two years before | MW | 14,980 |
| `winter_peak_revision_2y_pct` | winter_peak_revision_2y_mw as a percent of the earlier figure (written only where that figure is above zero) | pct | 14,684 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ferc714_forecast_growth.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
