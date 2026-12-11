# `eurostat_electricity_capacity_annual`

One European country's (or EU aggregate's) net electricity production capacity, or capacity commissioned or decommissioned, for one fuel group and operator type in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 159,060 in the staged file; 159,060 in coverage.csv; 159,060 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T07:17:31Z to 2026-10-24T07:17:31Z (each row's retrieved_at); header: Retrieved: 20261024T092414Z (UTC) by warehouse/connectors/eurostat_capacity.py; the data retrieved 2026-10-24T07:17:31Z; Eurostat's last update 22/10/26 23:00:00 |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Electricity production capacities by main fuel groups and operator (nrg_inf_epc), https://ec.europa.eu/eurostat/databrowser/view/nrg_inf_epc/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_inf_epc. Eurostat bears no responsibility for this reshaping (the rows filtered by country and renamed, the values unchanged). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_electricity_capacity_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Electricity production capacities by main fuel groups and operator (nrg_inf_epc). Via the Energy Research Warehouse (ERW), table `eurostat_electricity_capacity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_epc:<Eurostat geo code>:<SIEC code>; fuel groups overlap, so a sum double counts. Type: text. for example eurostat_epc:AL:C0000, eurostat_epc:AL:CF, eurostat_epc:AL:G3000; 1072 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 35 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1169867.024; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020 and EA21. Type: text. for example AL, AT, BA; 38 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The SIEC code's English name (the fuel group), not a pricing node. Type: text. for example Biofuels and waste, Coal and manufactured gases, Combustible fuels; 27 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_inf_epc (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_inf_epc?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T07:17:31Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 40 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_siec` | Eurostat's SIEC code of the fuel group | none | Type: text. for example C0000, CF, G3000; 27 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_plant_tec` | Eurostat's capacity code: CAP_NET_ELC net capacity, CAP_NET_ELC_C commissioned, CAP_NET_ELC_DCM decommissioned | none | Type: text. values: CAP_NET_ELC, CAP_NET_ELC_C, CAP_NET_ELC_DCM (read 2026-11-20). An empty cell: never empty. |
| `x_operator` | Eurostat's operator code: TOTAL, PRR_MAIN main activity producers, PRR_AUTO autoproducers | none | Type: text. values: PRR_AUTO, PRR_MAIN, TOTAL (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: p provisional | none | Type: text. values: p (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_capacity_autoproducers` | Net capacity of autoproducers (producing mainly for their own use) | MW | 30,450 |
| `net_capacity_commissioned_autoproducers` | Net capacity commissioned in the year, autoproducers | MW | 11,285 |
| `net_capacity_commissioned_main_producers` | Net capacity commissioned in the year, main activity producers | MW | 11,280 |
| `net_capacity_commissioned_total` | Net capacity commissioned in the year, all operators | MW | 11,287 |
| `net_capacity_decommissioned_autoproducers` | Net capacity decommissioned in the year, autoproducers | MW | 11,285 |
| `net_capacity_decommissioned_main_producers` | Net capacity decommissioned in the year, main activity producers | MW | 11,286 |
| `net_capacity_decommissioned_total` | Net capacity decommissioned in the year, all operators | MW | 11,287 |
| `net_capacity_main_producers` | Net capacity of main activity producers | MW | 30,450 |
| `net_capacity_total` | Net maximum electrical capacity, all operators | MW | 30,450 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_electricity_capacity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
