# `eurostat_gas_balance_monthly`

One European country's (or EU aggregate's) natural gas for one balance item (production, trade, stock change, consumption, losses) in one month.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 2015-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 53,214 in the staged file; 53,214 in coverage.csv; 53,214 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T07:26:34Z to 2026-10-24T07:26:34Z (each row's retrieved_at); header: Retrieved: 20261024T074642Z (UTC) by warehouse/connectors/eurostat_gas_balance.py; the file retrieved 2026-10-24T07:26:34Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised month replaces the old figure, and a month Eurostat stops printing keeps its earlier value; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Supply, transformation and consumption of gas, monthly data (nrg_cb_gasm), https://ec.europa.eu/eurostat/databrowser/view/nrg_cb_gasm/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_cb_gasm. Eurostat bears no responsibility for this reshaping (TJ written as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_gas_balance_monthly.md |

## Cite

Eurostat (Statistical Office of the European Union). Supply, transformation and consumption of gas, monthly data (nrg_cb_gasm). Via the Energy Research Warehouse (ERW), table `eurostat_gas_balance_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_gas_balance:<geo>. Type: text. for example eurostat_gas_balance:AL, eurostat_gas_balance:AT, eurostat_gas_balance:BE; 38 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 141 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -250448694.444, highest 675186016.389; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020 and EA21. Type: text. for example AL, AT, BE; 36 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> natural gas <NRG_BAL code>, not a pricing node. Type: text. for example AL natural gas DL, AL natural gas EXP, AL natural gas FC_IND; 580 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_cb_gasm (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_cb_gasm?format=SDMX-CSV&compressed=false&startPeriod=2015-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T07:26:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BE; 38 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_nrg_bal` | Eurostat's NRG_BAL code of the balance item | none | Type: text. values: DL, EXP, FC_IND, FC_OTH, FLARE, IC_CAL_MG, IC_OBS, IMP, INTMARB, IPRD, STATDIFF, STK_CHG_CG, STK_CHG_MG, TI_EHG_MAP, TOS, VENT (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: p provisional, e estimated, n not significant | none | Type: text. values: e, n, p (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `distribution_losses` | Distribution losses (DL), MWh of gross calorific value | MWh | 4,542 |
| `exports` | Exports of natural gas (EXP), MWh of gross calorific value | MWh | 4,679 |
| `final_consumption_industry` | Final consumption by industry (FC_IND), MWh of gross calorific value | MWh | 779 |
| `final_consumption_other` | Final consumption by other sectors (FC_OTH), MWh of gross calorific value | MWh | 854 |
| `flared` | Gas flared (FLARE), MWh of gross calorific value | MWh | 2,126 |
| `imports` | Imports of natural gas (IMP), MWh of gross calorific value | MWh | 4,848 |
| `indigenous_production` | Indigenous production of natural gas (NRG_BAL IPRD), MWh of gross calorific value | MWh | 4,609 |
| `inland_consumption_calculated` | Inland consumption, calculated (IC_CAL_MG), MWh of gross calorific value | MWh | 4,871 |
| `inland_consumption_observed` | Inland consumption, observed (IC_OBS), MWh of gross calorific value | MWh | 4,868 |
| `international_maritime_bunkers` | International maritime bunkers (INTMARB), MWh of gross calorific value | MWh | 2,484 |
| `statistical_differences` | Statistical differences (STATDIFF), MWh of gross calorific value | MWh | 2,787 |
| `stock_change` | Stock change (STK_CHG_MG), MWh of gross calorific value | MWh | 4,758 |
| `stock_change_cushion_gas` | Stock change of cushion gas (STK_CHG_CG), MWh of gross calorific value | MWh | 1,485 |
| `transfer_from_other_sources` | Transfer from other sources (TOS), MWh of gross calorific value | MWh | 2,585 |
| `transformation_input_electricity_heat_main` | Transformation input to electricity and heat generation, main activity producers (TI_EHG_MAP), MWh of gross calorific value | MWh | 4,813 |
| `vented` | Gas vented (VENT), MWh of gross calorific value | MWh | 2,126 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_gas_balance_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
