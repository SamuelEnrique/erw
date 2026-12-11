# `eurostat_nuclear_fuel_cycle_annual`

One European country's (or the EU's) value of one nuclear fuel cycle measure (enrichment, fuel fabrication, reprocessing, nuclear heat) in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2009-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 4,247 in the staged file; 4,247 in coverage.csv; 4,247 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T05:15:23Z to 2026-10-26T05:15:23Z (each row's retrieved_at); header: Retrieved: 20261026T051746Z (UTC) by warehouse/connectors/eurostat_nuclear_facilities.py; the file retrieved 2026-10-26T05:15:23Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh; SWU; t |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Nuclear energy facilities (nrg_inf_nuc), https://ec.europa.eu/eurostat/databrowser/view/nrg_inf_nuc/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_inf_nuc. Eurostat bears no responsibility for this reshaping (tSWU written as SWU, ktoe as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_nuclear_fuel_cycle_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Nuclear energy facilities (nrg_inf_nuc). Via the Energy Research Warehouse (ERW), table `eurostat_nuclear_fuel_cycle_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_nuclear:<geo>. Type: text. for example eurostat_nuclear:AL, eurostat_nuclear:AT, eurostat_nuclear:BA; 40 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 2554188950.34; 421 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, SWU, t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BA; 39 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> nuclear facilities, <the measure's name>, not a pricing node. Type: text. for example AL nuclear facilities, Capacity (uranium and plutonium) of reprocessing plants (tHM), AL nuclear facilities, Enrichment capacity (tSWU), AL nuclear facilities, Production capacity of MOX fuel fabrication plants (tHM); 313 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_inf_nuc (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_inf_nuc?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T05:15:23Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 40 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_plant_tec` | Eurostat's PLANT_TEC code of the measure (CAP_EN, PRD_FF, PRDCAP_FF, PRD_MOXF, PRDCAP_MOXF, PRD_UP, CAP_UP, PRD_NUCH) | none | Type: text. values: CAP_EN, CAP_UP, PRDCAP_FF, PRDCAP_MOXF, PRD_FF, PRD_MOXF, PRD_NUCH, PRD_UP (read 2026-11-20). An empty cell: never empty. |
| `x_unit` | Eurostat's unit code of the figure as published: TSWU tonnes of separative work, THM tonnes of heavy metal, KTOE thousand tonnes of oil equivalent | none | Type: text. values: KTOE, THM, TSWU (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: p provisional | none | Type: text. values: p (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `enrichment_capacity` | Enrichment capacity, separative work units (Eurostat's tSWU times 1,000; CAP_EN) | SWU | 541 |
| `fresh_fuel_production` | Production of fresh fuel elements, tonnes of heavy metal (PRD_FF) | t | 531 |
| `fresh_fuel_production_capacity` | Production capacity of fresh fuel elements, tonnes of heavy metal (PRDCAP_FF) | t | 531 |
| `mox_fuel_production` | Production of MOX fuel elements, tonnes of heavy metal (PRD_MOXF) | t | 521 |
| `mox_fuel_production_capacity` | Production capacity of MOX fuel fabrication plants, tonnes of heavy metal (PRDCAP_MOXF) | t | 521 |
| `nuclear_heat_production` | Production of nuclear heat, MWh (Eurostat's ktoe times 11,630; PRD_NUCH) | MWh | 560 |
| `reprocessing_capacity` | Capacity (uranium and plutonium) of reprocessing plants, tonnes of heavy metal (CAP_UP) | t | 521 |
| `reprocessing_production` | Production of uranium and plutonium in reprocessing plants, tonnes of heavy metal (PRD_UP) | t | 521 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_nuclear_fuel_cycle_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
