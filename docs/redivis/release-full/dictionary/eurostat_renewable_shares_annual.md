# `eurostat_renewable_shares_annual`

One European country's (or the EU's) renewable share of gross final energy consumption, overall or for one sector, in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2004-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 3,095 in the staged file; 3,095 in coverage.csv; 3,095 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T22:32:49Z to 2026-10-25T22:32:49Z (each row's retrieved_at); header: Retrieved: 20261025T223442Z (UTC) by warehouse/connectors/eurostat_renewable_shares.py; the file retrieved 2026-10-25T22:32:49Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Share of energy from renewable sources (nrg_ind_ren), https://ec.europa.eu/eurostat/databrowser/view/nrg_ind_ren/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ind_ren. Eurostat bears no responsibility for this reshaping. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_renewable_shares_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Share of energy from renewable sources (nrg_ind_ren). Via the Energy Research Warehouse (ERW), table `eurostat_renewable_shares_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_renewable_shares:<geo>. Type: text. for example eurostat_renewable_shares:AL, eurostat_renewable_shares:AT, eurostat_renewable_shares:BA; 37 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 122.0; 2950 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BA; 36 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> share, <the item's name>, not a pricing node. Type: text. for example AL share, Renewable energy - electricity, AL share, Renewable energy - heating and cooling, AL share, Renewable energy - overall; 163 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ind_ren (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_ind_ren/A...?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T22:32:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 37 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_nrg_bal` | Eurostat's NRG_BAL code of the share (REN, REN_ELC, REN_HEAT_CL, REN_TRA, REN_WHC_DHEAT_DCL, REN_HEAT_CL_WHC) | none | Type: text. values: REN, REN_ELC, REN_HEAT_CL, REN_HEAT_CL_WHC, REN_TRA, REN_WHC_DHEAT_DCL (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: p provisional | none | Type: text. values: p (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `renewable_share_electricity` | Renewable share of gross final consumption of electricity (REN_ELC) | pct | 774 |
| `renewable_share_heating_cooling` | Renewable share of gross final consumption for heating and cooling (REN_HEAT_CL) | pct | 744 |
| `renewable_share_overall` | Renewable share of gross final energy consumption, overall (REN), Eurostat's directive method | pct | 774 |
| `renewable_share_transport` | Renewable share of gross final consumption in transport (REN_TRA), with the directive's multipliers | pct | 743 |
| `renewable_waste_heat_share_district_heating_cooling` | Renewable and waste heat share of district heating and cooling (REN_WHC_DHEAT_DCL) | pct | 32 |
| `waste_heat_share_heating_cooling` | Waste heat share of heating and cooling (REN_HEAT_CL_WHC) | pct | 28 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_renewable_shares_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
