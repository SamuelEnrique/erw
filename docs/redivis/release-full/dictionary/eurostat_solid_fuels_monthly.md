# `eurostat_solid_fuels_monthly`

One European country's (or the EU's) flow of one solid fuel (hard coal, brown coal, coke oven coke, peat, oil shale and oil sands) in one month.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 2016-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 209,040 in the staged file; 209,040 in coverage.csv; 209,040 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T08:58:15Z to 2026-10-24T08:58:15Z (each row's retrieved_at); header: Retrieved: 20261024T092356Z (UTC) by warehouse/connectors/eurostat_solid_fuels_monthly.py; the data retrieved 2026-10-24T08:58:15Z; Eurostat's last update 23/10/26 23:00:00 |
| Revisions | Merged by key (entity, variable, ts_utc): a revised month replaces the old figure; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | t |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Supply and transformation of solid fuels - monthly data (nrg_cb_sffm), https://ec.europa.eu/eurostat/databrowser/view/nrg_cb_sffm/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_cb_sffm. Eurostat bears no responsibility for this reshaping (the rows filtered by country and renamed, the values unchanged but for the thousand tonnes written as tonnes). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_solid_fuels_monthly.md |

## Cite

Eurostat (Statistical Office of the European Union). Supply and transformation of solid fuels - monthly data (nrg_cb_sffm). Via the Energy Research Warehouse (ERW), table `eurostat_solid_fuels_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_sff:<Eurostat geo code>:<SIEC code>. Type: text. for example eurostat_sff:AL:C0100, eurostat_sff:AL:C0200, eurostat_sff:AL:C0311; 190 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 129 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2828701.0, highest 42801000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BA; 37 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <fuel>: <flow>, not a pricing node. Type: text. for example Brown coal: Change in stock, Brown coal: Closing stocks on national territory, Brown coal: Exports; 49 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_cb_sffm (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_cb_sffm?format=SDMX-CSV&compressed=false&startPeriod=2016-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T08:58:15Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 38 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_siec` | Eurostat's SIEC code of the fuel: C0100 hard coal, C0200 brown coal, C0311 coke oven coke, P1100 peat, S2000 oil shale and oil sands | none | Type: text. values: C0100, C0200, C0311, P1100, S2000 (read 2026-11-20). An empty cell: never empty. |
| `x_nrg_bal` | Eurostat's NRG_BAL code of the flow (the part of the variable after flow:) | none | Type: text. values: EXP, FC_IND, FC_IND_IS, FC_OTH, GID_CAL, GID_OBS, IMP, IMP_FROM_NEU, IPRD, RCV_RCY, STATDIFF, STKCL_NAT, STKOP_NAT, STK_CHG, TI_CO, TI_EHG_MAP (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: e estimated, n not significant, p provisional, b break in series, d definition differs, u low reliability, and the pairs be and bn | none | Type: text. values: b, be, bn, d, e, n, p, u (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation: C confidential | none | Type: text. values: C (read 2026-11-20). An empty cell: Not confidential. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `flow:EXP` | Exports, tonnes (NRG_BAL EXP) | t | 22,238 |
| `flow:FC_IND` | Final consumption by the industry sector, tonnes (FC_IND) | t | 4,358 |
| `flow:FC_IND_IS` | Final consumption by iron and steel, tonnes (FC_IND_IS) | t | 8,685 |
| `flow:FC_OTH` | Final consumption by other sectors, tonnes (FC_OTH) | t | 4,442 |
| `flow:GID_CAL` | Gross inland deliveries, calculated, tonnes (GID_CAL) | t | 22,450 |
| `flow:GID_OBS` | Gross inland deliveries, observed, tonnes (GID_OBS) | t | 4,199 |
| `flow:IMP` | Imports, tonnes (IMP) | t | 22,435 |
| `flow:IMP_FROM_NEU` | Imports from outside the EU, tonnes (IMP_FROM_NEU) | t | 8,161 |
| `flow:IPRD` | Indigenous production, tonnes (IPRD) | t | 22,239 |
| `flow:RCV_RCY` | Recovered and recycled products, tonnes (RCV_RCY) | t | 4,575 |
| `flow:STATDIFF` | Statistical differences, tonnes (STATDIFF) | t | 4,192 |
| `flow:STKCL_NAT` | Closing stocks on national territory, tonnes (STKCL_NAT) | t | 18,173 |
| `flow:STKOP_NAT` | Opening stocks on national territory, tonnes (STKOP_NAT) | t | 18,174 |
| `flow:STK_CHG` | Change in stock, tonnes (STK_CHG) | t | 22,429 |
| `flow:TI_CO` | Transformation input to coke ovens, tonnes (TI_CO) | t | 4,413 |
| `flow:TI_EHG_MAP` | Transformation input to electricity and heat generation, main activity producers, tonnes (TI_EHG_MAP) | t | 17,877 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_solid_fuels_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
