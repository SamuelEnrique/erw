# `epa_ghgrp_facility_emissions`

One reporting facility's (or, for transmission pipelines and gas distribution companies, one facility-state's) total reported greenhouse gas emissions in one segment of EPA's GHGRP data summary in one year, 2015 to 2023.

| | |
|---|---|
| Shape | series (epa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the reporting year's 1 January (UTC), naming the year; freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2023-01-01T00:00:00Z (P1Y) |
| Rows | 70,338 in the staged file; 70,338 in coverage.csv; 70,338 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T17:42:37Z to 2026-10-21T17:42:37Z (each row's retrieved_at); header: Retrieved: 20261023T203605Z (UTC) by warehouse/connectors/ghgrp_facilities.py; the zip retrieved 2026-10-21T17:42:37Z, last modified 2024-10-15T14:42:16Z |
| Revisions | Merged by (entity, variable, ts_utc), keeping a run's rows; earlier rows a run does not restate are kept, so a facility EPA drops stays. vintage is the zip's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | tCO2e |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), Greenhouse Gas Reporting Program, data summary spreadsheets (ghgp_data_by_year_2023.xlsx), https://www.epa.gov/ghgreporting/data-sets |
| License | public (a work of the U.S. government). Cite: U.S. EPA, Greenhouse Gas Reporting Program, data summary 2023. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epa_ghgrp_facility_emissions.md |

## Cite

U.S. Environmental Protection Agency (EPA). Greenhouse Gas Reporting Program, data summary spreadsheets (ghgp_data_by_year_2023.xlsx). Via the Energy Research Warehouse (ERW), table `epa_ghgrp_facility_emissions`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ghgrp:<facility id>, or ghgrp:<facility id>:<state> for transmission pipelines and local distribution companies, a row a state where the emissions occur. Type: text. for example ghgrp:1000001, ghgrp:1000002, ghgrp:1000003; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1196.25, highest 21775439.586; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: tCO2e (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>: the state where the emissions occur where the sheet gives it, else the facility's state. Type: text. for example US-AK, US-AL, US-AR; 54 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The facility's name, not a pricing node. Type: text. for example (430) Civitas Resources - Permian Basin, (540) Civitas Resources - Denver Basin, (540) Civitas Resources - GB - Denver Basin; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:ghgrp_facilities (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epa.gov/system/files/other-files/2024-10/2023_data_summary_spreadsheets.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T17:42:37Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The summary zip's Last-Modified time (2024-10-15). Type: utc time. values: 2024-10-15T14:42:16Z (read 2026-11-20). |
| `x_segment` | The sheet (segment) of EPA's data summary the row comes from: Direct Point Emitters, Onshore Oil & Gas Prod., Gathering & Boosting, Transmission Pipelines, LDC - Direct Emissions (local gas distribution companies), SF6 from Elec. Equip. | none | Type: text. values: Direct Point Emitters, Gathering & Boosting, LDC - Direct Emissions, Onshore Oil & Gas Prod., SF6 from Elec. Equip., Transmission Pipelines (read 2026-11-20). An empty cell: never empty. |
| `x_frs_id` | The facility's id in EPA's Facility Registry Service (FRS), which joins it to other EPA tables | none | Type: integer. lowest 110000307864, highest 110071704324; more than 5000 distinct values (read 2026-11-20). An empty cell: EPA gives no FRS id. The source's name: FRS Id. |
| `x_naics` | The facility's primary NAICS (industry classification) code | none | Type: integer. lowest 111419, highest 928110; 279 distinct values (read 2026-11-20). An empty cell: EPA gives no code. The source's name: Primary NAICS Code. |
| `x_subparts` | The facility's latest reported industry type, as the GHGRP subpart letters it reports under | none | Type: text. for example AA,C, AA,C,II, AA,C,II,TT; 165 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Latest Reported Industry Type (subparts). |
| `x_sectors` | The facility's latest reported industry type by sector (Power Plants, Chemicals and the others) | none | Type: text. for example Chemicals, Chemicals,Coal-based Liquid Fuel Supply,Suppliers of CO2, Chemicals,Industrial Gas Suppliers; 71 distinct values (read 2026-11-20). An empty cell: The segment's sheet gives no sectors (every segment but direct emitters). The source's name: Latest Reported Industry Type (sectors). |
| `x_basin` | The oil and gas basin, code and name as EPA writes it | none | Type: text. for example 140 - Florida Platform, 160 - Appalachian Basin, 160A - Appalachian Basin (Eastern Overthrust Area); 44 distinct values (read 2026-11-20). An empty cell: Not an onshore production or gathering and boosting row. The source's name: Basin. |
| `x_county` | The facility's county as EPA writes it | none | Type: text. for example ACADIA, ACADIA PARISH, ACCOMACK COUNTY; 2106 distinct values (read 2026-11-20). An empty cell: EPA gives no county. The source's name: County (or Reported County). |
| `x_emission_state` | The state where the emissions occur, two-letter code (pipelines and distribution companies, listed a row a state) | none | Type: text. for example AL, AR, AZ; 49 distinct values (read 2026-11-20). An empty cell: Not a transmission pipeline or distribution company row, or EPA names no such state (one row). The source's name: State where Emissions Occur. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `emissions_direct` | Total reported direct emissions of a direct point emitter, in CO2 equivalent (AR4 weights) | tCO2e | 59,533 |
| `emissions_gathering_boosting` | Total reported emissions of a gathering and boosting facility, in CO2 equivalent | tCO2e | 2,786 |
| `emissions_ldc` | Total reported direct emissions of a local gas distribution company in one state, in CO2 equivalent | tCO2e | 1,499 |
| `emissions_onshore_production` | Total reported emissions of an onshore oil and gas production facility, in CO2 equivalent | tCO2e | 4,429 |
| `emissions_sf6_equipment` | Total reported SF6 emissions from electrical transmission equipment, in CO2 equivalent | tCO2e | 806 |
| `emissions_transmission_pipelines` | Total reported emissions of a natural gas transmission pipeline in one state, in CO2 equivalent | tCO2e | 1,285 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epa_ghgrp_facility_emissions.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
