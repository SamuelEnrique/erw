# `forecast_tool_parameters`

One parameter the forecast tool reads, for one technology and place: EIA's capital cost and case figures, JEDI's construction cost and taxable share, or the gas plant's fuel defaults.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the value's dollar year where it has one, else 2026-01-01; no freq (a parameter, not a time series). |
| Span | 2009-01-01T00:00:00Z to 2026-01-01T00:00:00Z (n/a) |
| Rows | 1,289 in the staged file; 1,289 in coverage.csv; 1,289 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-13T10:45:00Z to 2026-11-27T11:28:10Z (each row's retrieved_at); header: Retrieved: 20261128T053804Z (UTC) by warehouse/derived/forecast_tool_parameters.py; retrieved_at is when each file was written |
| Revisions | Rewritten whole by each run from the forecast tool's files (the old file removed first); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | Btu/ft3; MMBtu/MWh; MW; USD/MMBtu; USD/MW; USD/kW; month; ratio; year |
| Publishers | EIA; National Laboratory of the Rockies (NLR, formerly NREL) |
| Source | Energy Research Warehouse (ERW), The forecast tool's gas fuel defaults (site/data/forecast/gas.json), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast.md; National Laboratory of the Rockies (NLR, formerly NREL), JEDI models (Jobs and Economic Development Impact), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast.md; U.S. Energy Information Administration (EIA), Capital Cost and Performance Characteristic Estimates for Utility Scale Electric Power Generating Technologies (AEO2025), Appendix A, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast.md |
| License | public. EIA's study is a work of the U.S. government; NLR's data terms grant use and copying with its notice kept (jedi_taxable.json's notice); the gas defaults are the ERW's arithmetic over them. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast.md |

## Cite

Energy Research Warehouse (ERW); National Laboratory of the Rockies (NLR, formerly NREL); U.S. Energy Information Administration (EIA). Capital Cost and Performance Characteristic Estimates for Utility Scale Electric Power Generating Technologies (AEO2025), Appendix A; JEDI models (Jobs and Economic Development Impact); The forecast tool's gas fuel defaults (site/data/forecast/gas.json). Via the Energy Research Warehouse (ERW), table `forecast_tool_parameters`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: forecast:<file>:<technology>:<place>, file eia_capex, jedi_costs, jedi_taxable or gas; place us, a state code, or <state>_<city>. Type: text. for example forecast:eia_capex:geothermal:ca, forecast:eia_capex:geothermal:ca_bakersfield, forecast:eia_capex:geothermal:ca_los_angeles; 559 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2010-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2025-01-01T00:00:00Z, 2026-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.605882, highest 3756566.12; 311 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: Btu/ft3, MMBtu/MWh, MW, USD/MMBtu, USD/MW, USD/kW, month, ratio, year (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Not filled: a parameter, not a time series. Type: empty. no cell holds a value (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, whatever the place (x_place names it). Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:capital_cost_aeo2025, erw:forecast_gas, nlr:jedi_models (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/forecast.md, https://www.eia.gov/analysis/studies/powerplants/capitalcost/pdf/capital_cost_AEO2025.pdf, https://www.nlr.gov/analysis/jedi/models (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-13T10:23:29Z, 2026-11-13T10:45:00Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_technology` | The generating technology: geothermal, land_based_wind, natural_gas or utility_pv | none | Type: text. values: geothermal, land_based_wind, natural_gas, utility_pv (read 2026-11-20). An empty cell: never empty. |
| `x_place` | The place the value is for: us (the study's base case), a state's two-letter code, or <state>_<city> | none | Type: text. for example ak, al, al_huntsville; 113 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_dollar_year` | The dollar year of a money value (the study's 2023 dollars, a JEDI model's own year, 2025 for the gas price) | none | Type: integer. values: 2010, 2017, 2023, 2025 (read 2026-11-20). An empty cell: The value is not money and has no dollar year. |
| `x_detail` | Where the value was read: the study's table, case and basis, the city and state, or the JEDI file and cells with its arithmetic | none | Type: text. for example 01d-jedi-geothermal-model-rel-gt12-23-16.xlsm (nameplate MW (the model's 10 MW net output)), ALABAMA: Summary Results!D7 45,928,513.17 USD over 12.2262 MW, 01d-jedi-geothermal-model-rel-gt12-23-16.xlsm (nameplate MW (the model's 10 MW net output)), ALASKA: Summary Results!D7 45,928,513.17 USD over 12.2262 MW, 01d-jedi-geothermal-model-rel-gt12-23-16.xlsm (nameplate MW (the model's 10 MW net output)), ARIZONA: Summary Results!D7 45,928,513.17 USD over 12.2262 MW; 328 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_factor` | The gas plant's capacity factor, JEDI's default | ratio | 3 |
| `case_mw` | The size of the study's case for the technology | MW | 7 |
| `construction_cost` | JEDI's default construction cost per MW of its default project, by technology and location, in the model's dollar year | USD/MW | 362 |
| `construction_months` | The study case's construction period | month | 7 |
| `fuel_price` | The gas price the tool uses: the 2025 mean of Henry Hub (eia_steo_forecasts' NGHHUUS) | USD/MMBtu | 1 |
| `heat_content` | Natural gas heat content, EIA's figure | Btu/ft3 | 1 |
| `heat_rate` | The plant's heat rate from the study (higher heating value), MMBtu per MWh | MMBtu/MWh | 2 |
| `location_variation` | The location variation the study's Appendix A (labor location-based cost adjustments) gives for the city | ratio | 318 |
| `operating_life` | The study case's operating life | year | 7 |
| `overnight_cost` | EIA's overnight capital cost (financing during construction excluded), per kW, in the study's dollar year | USD/kW | 575 |
| `taxable_share` | Share of construction spending that bears sales and use tax, JEDI's own taxable base | ratio | 6 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/forecast_tool_parameters.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
