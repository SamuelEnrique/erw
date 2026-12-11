# `eurostat_household_electricity_annual`

One European country's (or the EU's) household electricity consumption, in total or for one end use, in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2010-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 3,150 in the staged file; 3,150 in coverage.csv; 3,150 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T03:16:41Z to 2026-10-26T03:16:41Z (each row's retrieved_at); header: Retrieved: 20261026T031957Z (UTC) by warehouse/connectors/eurostat_household_electricity.py; the file retrieved 2026-10-26T03:16:41Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Disaggregated final energy consumption in households, quantities (nrg_d_hhq), https://ec.europa.eu/eurostat/databrowser/view/nrg_d_hhq/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_d_hhq. Eurostat bears no responsibility for this reshaping (GWh written as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_household_electricity_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Disaggregated final energy consumption in households, quantities (nrg_d_hhq). Via the Energy Research Warehouse (ERW), table `eurostat_household_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_household_electricity:<geo>. Type: text. for example eurostat_household_electricity:AL, eurostat_household_electricity:AT, eurostat_household_electricity:BA; 38 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 739394380.0; 2739 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BA; 37 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> households' electricity, <the NRG_BAL name>, not a pricing node. Type: text. for example AL households' electricity, Final consumption - other sectors - households - energy use, AL households' electricity, Final consumption - other sectors - households - energy use - cooking, AL households' electricity, Final consumption - other sectors - households - energy use - lighting and electrical appliances; 266 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_d_hhq (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_d_hhq/A..E7000.GWH.?format=SDMX-CSV&compressed=false&startPeriod=1990 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T03:16:41Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 38 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_nrg_bal` | Eurostat's NRG_BAL code of the end use | none | Type: text. values: FC_OTH_HH_E, FC_OTH_HH_E_CK, FC_OTH_HH_E_LE, FC_OTH_HH_E_OE, FC_OTH_HH_E_SC, FC_OTH_HH_E_SH, FC_OTH_HH_E_WH (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: e estimated, b break in series | none | Type: text. values: b, e (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cooking` | Households' electricity for cooking (FC_OTH_HH_E_CK) | MWh | 451 |
| `lighting_appliances` | Households' electricity for lighting and appliances (FC_OTH_HH_E_LE) | MWh | 451 |
| `other_end_use` | Households' electricity for other end uses (FC_OTH_HH_E_OE) | MWh | 444 |
| `space_cooling` | Households' electricity for space cooling (FC_OTH_HH_E_SC) | MWh | 451 |
| `space_heating` | Households' electricity for space heating (FC_OTH_HH_E_SH) | MWh | 451 |
| `total` | Households' final consumption of electricity, all end uses (FC_OTH_HH_E) | MWh | 451 |
| `water_heating` | Households' electricity for water heating (FC_OTH_HH_E_WH) | MWh | 451 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_household_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
