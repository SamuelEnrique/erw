# `eurostat_electricity_monthly`

One European country's (or the EU's) net electricity production from one fuel, or one electricity flow, in one month.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 2016-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 130,025 in the staged file; 130,025 in coverage.csv; 130,025 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T02:05:25Z to 2026-10-24T02:05:57Z (each row's retrieved_at); header: Retrieved: 20261024T021336Z (UTC) by warehouse/connectors/eurostat_electricity_monthly.py; nrg_cb_pem retrieved 2026-10-24T02:05:57Z, nrg_cb_em 2026-10-24T02:05:25Z; Eurostat's last update 23/10/26 23:00:00 |
| Revisions | A snapshot, the whole table replaced by each run; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Net electricity generation by type of fuel, monthly (nrg_cb_pem); Supply, transformation and consumption of electricity, monthly (nrg_cb_em), https://ec.europa.eu/eurostat/databrowser/view/nrg_cb_pem/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_cb_pem and nrg_cb_em. Eurostat bears no responsibility for this reshaping (the rows filtered by country, GWh written as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_electricity_monthly.md |

## Cite

Eurostat (Statistical Office of the European Union). Net electricity generation by type of fuel, monthly (nrg_cb_pem); Supply, transformation and consumption of electricity, monthly (nrg_cb_em). Via the Energy Research Warehouse (ERW), table `eurostat_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_elec:<Eurostat geo code>. Type: text. for example eurostat_elec:AL, eurostat_elec:AT, eurostat_elec:BA; 40 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 128 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2538.0, highest 271874687.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BA; 39 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The SIEC or NRG_BAL code's English name, not a pricing node. Type: text. for example Available to internal market, Coal and manufactured gases, Combustible fuels; 30 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_cb_pem_nrg_cb_em (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_cb_em?format=SDMX-CSV&compressed=false&startPeriod=2016-01, https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_cb_pem?format=SDMX-CSV&compressed=false&startPeriod=2016-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T02:05:25Z, 2026-10-24T02:05:57Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 40 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_dataset` | The Eurostat dataset the row came from: nrg_cb_pem (net production by fuel) or nrg_cb_em (the flows) | none | Type: text. values: nrg_cb_em, nrg_cb_pem (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: e estimated, p provisional, n not significant, u low reliability, d definition differs, b break in series | none | Type: text. values: b, d, e, n, p, u (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `flow:AIM` | Electricity available to the internal market (NRG_BAL AIM) | MWh | 4,746 |
| `flow:DL` | Distribution losses (NRG_BAL DL) | MWh | 4,145 |
| `flow:EXP` | Exports of electricity (NRG_BAL EXP) | MWh | 4,745 |
| `flow:EXP_TO_EU` | Exports of electricity to the EU (NRG_BAL EXP_TO_EU) | MWh | 4,337 |
| `flow:IMP` | Imports of electricity (NRG_BAL IMP) | MWh | 4,745 |
| `flow:IMP_FROM_EU` | Imports of electricity from the EU (NRG_BAL IMP_FROM_EU) | MWh | 4,337 |
| `flow:TI_EHG_EPS` | Transformation input, electricity for pumped storage (NRG_BAL TI_EHG_EPS) | MWh | 4,734 |
| `net_production:C0000` | Net electricity production from coal and manufactured gases (SIEC C0000) | MWh | 4,259 |
| `net_production:CF` | Net electricity production from combustible fuels (SIEC CF) | MWh | 4,746 |
| `net_production:CF_NR_OTH` | Net electricity production from other non-renewable combustible fuels (SIEC CF_NR_OTH) | MWh | 4,270 |
| `net_production:CF_R` | Net electricity production from renewable combustible fuels (SIEC CF_R) | MWh | 4,294 |
| `net_production:FE` | Net electricity production from fossil energy (SIEC FE) | MWh | 1,212 |
| `net_production:G3000` | Net electricity production from natural gas (SIEC G3000) | MWh | 4,201 |
| `net_production:N9000` | Net electricity production from nuclear fuels and other fuels n.e.c. (SIEC N9000) | MWh | 4,746 |
| `net_production:O4000XBIO` | Net electricity production from oil and petroleum products, excluding biofuel portion (SIEC O4000XBIO) | MWh | 4,120 |
| `net_production:RA000` | Net electricity production from renewables and biofuels (SIEC RA000) | MWh | 4,350 |
| `net_production:RA100` | Net electricity production from hydro (SIEC RA100) | MWh | 4,746 |
| `net_production:RA110` | Net electricity production from pure hydro power (SIEC RA110) | MWh | 4,350 |
| `net_production:RA120` | Net electricity production from mixed hydro power (SIEC RA120) | MWh | 4,230 |
| `net_production:RA130` | Net electricity production from pumped hydro power (SIEC RA130) | MWh | 4,350 |
| `net_production:RA200` | Net electricity production from geothermal (SIEC RA200) | MWh | 4,746 |
| `net_production:RA300` | Net electricity production from wind (SIEC RA300) | MWh | 4,746 |
| `net_production:RA310` | Net electricity production from wind on shore (SIEC RA310) | MWh | 4,311 |
| `net_production:RA320` | Net electricity production from wind off shore (SIEC RA320) | MWh | 4,311 |
| `net_production:RA400` | Net electricity production from solar (SIEC RA400) | MWh | 4,281 |
| `net_production:RA410` | Net electricity production from solar thermal (SIEC RA410) | MWh | 4,261 |
| `net_production:RA420` | Net electricity production from solar photovoltaic (SIEC RA420) | MWh | 4,317 |
| `net_production:RA500_5160` | Net electricity production from other renewable energies (SIEC RA500_5160) | MWh | 4,293 |
| `net_production:TOTAL` | Net electricity production, all fuels (SIEC TOTAL) | MWh | 4,746 |
| `net_production:X9900` | Net electricity production from other fuels n.e.c. (SIEC X9900) | MWh | 4,350 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
