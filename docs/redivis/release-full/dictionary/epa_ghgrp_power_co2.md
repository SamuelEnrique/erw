# `epa_ghgrp_power_co2`

One power plant's (a GHGRP facility reporting under subpart D, electricity generation) reported CO2 of one kind in one reporting year, 2010 to 2023.

| | |
|---|---|
| Shape | series (epa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the reporting year's 1 January (UTC), naming the year; freq P1Y. |
| Span | 2010-01-01T00:00:00Z to 2023-01-01T00:00:00Z (P1Y) |
| Rows | 17,035 in the staged file; 17,035 in coverage.csv; 17,035 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T17:42:37Z to 2026-10-21T17:42:37Z (each row's retrieved_at); header: Retrieved: 20261021T183252Z (UTC) by warehouse/connectors/ghgrp_power.py |
| Revisions | Rewritten whole by each run from the newest summary zip, so EPA's revisions replace earlier figures; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | tCO2 |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), Greenhouse Gas Reporting Program, data summary spreadsheets, https://www.epa.gov/ghgreporting/data-sets |
| License | public (a work of the U.S. government; cite "U.S. EPA, Greenhouse Gas Reporting Program, data summary 2023"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epa_ghgrp_power_co2.md |

## Cite

U.S. Environmental Protection Agency (EPA). Greenhouse Gas Reporting Program, data summary spreadsheets. Via the Energy Research Warehouse (ERW), table `epa_ghgrp_power_co2`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ghgrp:<GHGRP facility id>. Type: text. for example ghgrp:1000001, ghgrp:1000049, ghgrp:1000050; 1443 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 22800874.9; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: tCO2 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> of the facility. Type: text. for example US-AL, US-AR, US-AZ; 49 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The facility's name, not a pricing node. Type: text. for example 23rd and 3rd, 48th Street Peaking Station, A B Brown Generating Station; 1509 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:ghgrp (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epa.gov/system/files/other-files/2024-10/2023_data_summary_spreadsheets.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T17:42:37Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_frs_id` | The facility's id in EPA's Facility Registry Service (FRS) | none | Type: integer. lowest 110000308444, highest 110071542884; 1790 distinct values (read 2026-11-20). An empty cell: EPA gives no FRS id. The source's name: FRS Id. |
| `x_oris` | The plant's ORIS codes from EPA's GHGRP-to-ORIS power plant crosswalk, joined with ';' | none | Type: text. for example 10, 1001, 10030; 1418 distinct values (read 2026-11-20). An empty cell: The facility has no ORIS code in EPA's crosswalk (21 facilities). |
| `x_subparts` | The facility's industry type that year, as the GHGRP subpart letters it reported under (D is electricity generation) | none | Type: text. for example C,D, C,D,DD, C,D,DD,MM-REF,P,Y; 35 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Industry Type (subparts). |
| `x_naics` | The facility's primary NAICS (industry classification) code | none | Type: integer. lowest 211112, highest 926130; 33 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Primary NAICS Code. |
| `x_reporting_year` | The reporting year of the workbook the row was read from | none | Type: integer. values: 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `co2_biogenic` | The facility's reported biogenic CO2 emissions | tCO2 | 500 |
| `co2_non_biogenic` | The facility's reported CO2 emissions, non-biogenic (from fossil and other non-biological carbon) | tCO2 | 16,535 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epa_ghgrp_power_co2.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
