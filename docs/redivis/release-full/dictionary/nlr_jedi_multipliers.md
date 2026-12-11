# `nlr_jedi_multipliers`

One JEDI figure per MW for one technology, location, phase and effect: jobs, earnings or output, or the default project's MW, or the phase's local spending share.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the model's dollar year; freq P1Y. |
| Span | 2009-01-01T00:00:00Z to 2017-01-01T00:00:00Z (P1Y) |
| Rows | 9,774 in the staged file; 9,774 in coverage.csv; 9,774 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-26T14:11:20Z to 2026-11-26T17:22:29Z (each row's retrieved_at); header: Retrieved: 20261126T215740Z (UTC) by warehouse/connectors/jedi_multipliers.py |
| Revisions | Rewritten whole as one snapshot by each run of the connector; vintage is not filled (x_version names the model release). |
| Staged from | this machine's warehouse/output |
| Units | FTE-year/MW; FTE/MW; MW; USD/MW; USD/MW-year; ratio |
| Publishers | National Laboratory of the Rockies (NLR, formerly NREL) |
| Source | National Laboratory of the Rockies (NLR, formerly NREL), Jobs and Economic Development Impact (JEDI) models: land-based wind W9.14.18, photovoltaics PV05.20.21, natural gas NG4.17.17, geothermal GT12.23.16, coal C12.23.16, concentrating solar power trough CSP12.23.16, biopower B12.23.16, https://www.nlr.gov/analysis/jedi/models |
| License | public. NLR's data terms (https://www.nlr.gov/disclaimer): the user is granted the right, without any fee or cost, to use or copy the Data, provided that this entire notice appears in all copies of the Data; credit DOE/NLR/ALLIANCE; the Data are provided as is (read 2026-10-20, the same page and SHA-256 as license read 65) ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/economic_impact.md |

## Cite

National Laboratory of the Rockies (NLR, formerly NREL). Jobs and Economic Development Impact (JEDI) models: land-based wind W9.14.18, photovoltaics PV05.20.21, natural gas NG4.17.17, geothermal GT12.23.16. Via the Energy Research Warehouse (ERW), table `nlr_jedi_multipliers`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: nlr_jedi:<technology>:<state or us>:<phase>:<effect>. Type: text. for example nlr_jedi:geothermal:ak:all:project, nlr_jedi:geothermal:ak:construction:induced, nlr_jedi:geothermal:ak:construction:onsite; 2266 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2010-01-01T00:00:00Z, 2017-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.008795, highest 10251979.272115; 4347 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: FTE-year/MW, FTE/MW, MW, USD/MW, USD/MW-year, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: nlr:jedi (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.nlr.gov/docs/libraries/analysis/01d-jedi-geothermal-model-rel-gt12-23-16.xlsm, https://www.nlr.gov/docs/libraries/analysis/01d-jedi-land-based-wind-model-rel-w6-28-19.xlsm?sfvrsn=e1d95728_2, https://www.nlr.gov/docs/libraries/analysis/01d-jedi-ngas-model_rel-ng4-17-17.xlsm?sfvrsn=d9ff898_2, https://www.nlr.gov/docs/libraries/analysis/jedi-pv-model.xlsm?sfvrsn=837efebd_2 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-20T07:53:08Z, 2026-10-20T07:53:10Z, 2026-10-20T07:53:12Z, 2026-10-20T07:53:15Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_technology` | The technology of the JEDI model: geothermal, land_based_wind, natural_gas or utility_pv | none | Type: text. values: geothermal, land_based_wind, natural_gas, utility_pv (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The location's state, two-letter code | none | Type: text. for example AK, AL, AR; 51 distinct values (read 2026-11-20). An empty cell: The location is the United States as a whole. |
| `x_location` | The location as the JEDI model's own list spells it | none | Type: text. for example ALABAMA, ALASKA, ARIZONA; 54 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_phase` | The phase: construction, operations, or all (the project row) | none | Type: text. values: all, construction, operations (read 2026-11-20). An empty cell: never empty. |
| `x_effect` | The part of the effect: onsite, supply_chain, induced or total; project (the default project's MW) or spending (the local share) | none | Type: text. values: induced, onsite, project, spending, supply_chain, total (read 2026-11-20). An empty cell: never empty. |
| `x_model` | The JEDI model's name | none | Type: text. values: JEDI Geothermal Model, JEDI Land-based Wind Model, JEDI Natural Gas Model, JEDI Photovoltaics Model (read 2026-11-20). An empty cell: never empty. |
| `x_version` | The model's release (its About sheet) | none | Type: text. values: GT12.23.16, NG4.17.17, PV05.20.21, W9.14.18 (read 2026-11-20). An empty cell: never empty. |
| `x_file` | The model's workbook file name | none | Type: text. values: 01d-jedi-geothermal-model-rel-gt12-23-16.xlsm, 01d-jedi-land-based-wind-model-rel-w6-28-19.xlsm, 01d-jedi-ngas-model_rel-ng4-17-17.xlsm, jedi-pv-model.xlsm (read 2026-11-20). An empty cell: never empty. |
| `x_sheet` | The model's summary sheet the figure is read from | none | Type: text. values: Summary Results, SummaryResults (read 2026-11-20). An empty cell: never empty. |
| `x_cells` | The workbook cells the figure is computed from (the figure's cell over the project's MW cell) | none | Type: text. for example Summary Results!B23 / Summary Results!B7, Summary Results!B26 / Summary Results!B7, Summary Results!B27 / Summary Results!B7; 91 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_project_mw` | The MW of JEDI's default project the figures are per | MW | Unit: MW. Type: number. values: 100.0, 12.226196, 300.0, 500.0 (read 2026-11-20). An empty cell: never empty. |
| `x_mw_basis` | What the project's MW measures (nameplate, DC nameplate, or the model's net output) | none | Type: text. values: DC nameplate MW, nameplate MW, nameplate MW (the model's 10 MW net output) (read 2026-11-20). An empty cell: never empty. |
| `x_dollar_year` | The model's dollar year; the table converts nothing | none | Type: integer. values: 2010, 2017 (read 2026-11-20). An empty cell: never empty. |
| `x_multiplier_data` | The year and source of the model's IMPLAN multipliers, as its Multipliers sheet states them | none | Type: text. values: Multipliers!D2 (Year of Data) 2014; the sheet's note: Source: IMPLAN™, using 2012 state data., Multipliers!D2 (Year of Data) 2014; the sheet's note: Source: IMPLAN™, using 2014 state data., Multipliers!D2 (Year of Data) 2016; the sheet's note: Source: IMPLAN™, using 2016 state data., Multipliers!D2 (Year of Data) 2019; the sheet's note: Source: IMPLAN™, using 2019 state data. (read 2026-11-20). An empty cell: never empty. |
| `x_local_share` | JEDI's local spending over the phase's cost | ratio | Unit: ratio. Type: number. lowest 0.027304, highest 1.037868; 195 distinct values (read 2026-11-20). An empty cell: Empty on the project_mw rows. |
| `x_local_share_cells` | The workbook cells the local share is computed from | none | Type: text. values: Summary Results!D11 / Summary Results!D10, Summary Results!D8 / Summary Results!D7, SummaryResults!C12 / SummaryResults!C11, SummaryResults!C14 / SummaryResults!C13, SummaryResults!C15 / SummaryResults!C14, SummaryResults!C17 / SummaryResults!C16, SummaryResults!C18 / SummaryResults!C17 (read 2026-11-20). An empty cell: Empty on the project_mw rows. |
| `x_settings` | Settings changed from the workbook's saved project (the PV model's System Application set to Utility) | none | Type: text. values: ProjectData!B15 = Utility (read 2026-11-20). An empty cell: No setting changed (every model but the PV model). |
| `x_method` | How the figure was computed: JEDI's own formulas from the workbook's constants with Project Location set to the location | none | Type: text. values: JEDI's formulas computed from the workbook's constants with Project Location set to this location and ProjectData!B15 = Utility; nothing else changed (warehouse/connectors/jedi_recalc.py), JEDI's formulas computed from the workbook's constants with Project Location set to this location; nothing else changed (warehouse/connectors/jedi_recalc.py), the workbook's saved project, computed from its constants (every saved figure reproduced) (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `earnings` | JEDI's earnings per MW: construction over the build (USD/MW), operations each year (USD/MW-year) | USD/MW | 1,448 |
| `earnings` | JEDI's earnings per MW: construction over the build (USD/MW), operations each year (USD/MW-year) | USD/MW-year | 1,448 |
| `jobs` | JEDI's jobs per MW: construction job-years over the build (1 FTE = 2,080 hours), operations jobs each year | FTE-year/MW | 1,448 |
| `jobs` | JEDI's jobs per MW: construction job-years over the build (1 FTE = 2,080 hours), operations jobs each year | FTE/MW | 1,448 |
| `local_share` | JEDI's local spending over the phase's cost | ratio | 724 |
| `output` | JEDI's economic output per MW: construction over the build (USD/MW), operations each year (USD/MW-year) | USD/MW | 1,448 |
| `output` | JEDI's economic output per MW: construction over the build (USD/MW), operations each year (USD/MW-year) | USD/MW-year | 1,448 |
| `project_mw` | The MW of JEDI's default project | MW | 362 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/nlr_jedi_multipliers.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
