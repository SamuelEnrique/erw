# `eurostat_oil_monthly`

One European country's (or the EU's) flow of one oil product (crude oil, oil products, motor gasoline, gas and diesel oil, jet fuel, fuel oil, LPG) in one month.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 2016-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 457,009 in the staged file; 457,009 in coverage.csv; 457,009 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T08:51:54Z to 2026-10-24T08:51:54Z (each row's retrieved_at); header: Retrieved: 20261024T092323Z (UTC) by warehouse/connectors/eurostat_oil_monthly.py; the extract retrieved 2026-10-24T08:51:54Z; Eurostat's last update 23/10/26 23:00:00 |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | t |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Supply and transformation of oil and petroleum products - monthly data (nrg_cb_oilm), https://ec.europa.eu/eurostat/databrowser/view/nrg_cb_oilm/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_cb_oilm. Eurostat bears no responsibility for this reshaping (the rows filtered by country and product and renamed, the values unchanged but for the thousand tonnes written as tonnes). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_oil_monthly.md |

## Cite

Eurostat (Statistical Office of the European Union). Supply and transformation of oil and petroleum products - monthly data (nrg_cb_oilm). Via the Energy Research Warehouse (ERW), table `eurostat_oil_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_oil:<Eurostat geo code>:<SIEC code>. Type: text. for example eurostat_oil:AL:O4100_TOT, eurostat_oil:AL:O4600, eurostat_oil:AL:O4630; 252 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 129 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -23830282.0, highest 52091000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BE; 35 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <product>: <flow>, not a pricing node. Type: text. for example Crude oil: Backflows, Crude oil: Change in stock, Crude oil: Direct use; 143 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_cb_oilm (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_cb_oilm?format=SDMX-CSV&compressed=false&startPeriod=2016-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T08:51:54Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BE; 36 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_siec` | Eurostat's SIEC code of the product: O4100_TOT crude oil, O4600 oil products, O4652XR5210B motor gasoline, O4671XR5220B gas oil and diesel oil, O4661XR5230B kerosene-type jet fuel (each without its biofuel portion), O4680 fuel oil, O4630 LPG | none | Type: text. values: O4100_TOT, O4600, O4630, O4652XR5210B, O4661XR5230B, O4671XR5220B, O4680 (read 2026-11-20). An empty cell: never empty. |
| `x_nrg_bal` | Eurostat's NRG_BAL code of the flow (the part of the variable after flow:) | none | Type: text. for example BKFLOW, DU, EXP; 26 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: p provisional, e estimated | none | Type: text. values: e, p (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `flow:BKFLOW` | Backflows of the product, tonnes (NRG_BAL BKFLOW) | t | 24,335 |
| `flow:DU` | Direct use, tonnes (DU) | t | 3,894 |
| `flow:EXP` | Exports, tonnes (EXP) | t | 29,449 |
| `flow:FC_TRA_RAIL_DNAVI_E` | Final consumption by rail and domestic navigation, energy use, tonnes (FC_TRA_RAIL_DNAVI_E) | t | 3,905 |
| `flow:FC_TRA_ROAD_E` | Final consumption by road transport, energy use, tonnes (FC_TRA_ROAD_E) | t | 5,431 |
| `flow:GD_PI` | Gross deliveries to the petrochemical industry, tonnes (GD_PI) | t | 28,037 |
| `flow:GID_CAL` | Gross inland deliveries, calculated, tonnes (GID_CAL) | t | 26,861 |
| `flow:GID_OBS` | Gross inland deliveries, observed, tonnes (GID_OBS) | t | 29,680 |
| `flow:IMP` | Imports, tonnes (IMP) | t | 29,889 |
| `flow:INTAVI_E` | International aviation, energy use, tonnes (INTAVI_E) | t | 5,592 |
| `flow:INTMARB` | International maritime bunkers, tonnes (INTMARB) | t | 24,588 |
| `flow:IPRD` | Indigenous production, tonnes (IPRD) | t | 4,176 |
| `flow:IT` | Interproduct transfers, tonnes (IT) | t | 27,883 |
| `flow:ND_TP` | Net deliveries of total products, tonnes (ND_TP) | t | 4,496 |
| `flow:PPR` | Primary product receipts, tonnes (PPR) | t | 27,817 |
| `flow:PT` | Products transferred, tonnes (PT) | t | 25,010 |
| `flow:RCV_RCY` | Recovered and recycled products, tonnes (RCV_RCY) | t | 23,891 |
| `flow:RF` | Refinery fuel, tonnes (RF) | t | 24,405 |
| `flow:RI_CAL` | Refinery intake, calculated, tonnes (RI_CAL) | t | 2,788 |
| `flow:RI_OBS` | Refinery intake, observed, tonnes (RI_OBS) | t | 4,230 |
| `flow:RL` | Refinery losses, tonnes (RL) | t | 4,180 |
| `flow:STATDIFF` | Statistical differences, tonnes (STATDIFF) | t | 18,583 |
| `flow:STK_CHG` | Change in stock, tonnes (STK_CHG) | t | 29,926 |
| `flow:TI_EHG_MAP` | Transformation input to electricity and heat generation, main activity producers, tonnes (TI_EHG_MAP) | t | 22,094 |
| `flow:TOS` | Transfer from other sources, tonnes (TOS) | t | 378 |
| `flow:TO_RPI_RO` | Transformation output, refinery output, tonnes (TO_RPI_RO) | t | 25,491 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_oil_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
