# `eurostat_gas_imports_monthly`

One European country's (or EU aggregate's) imports of natural gas or of LNG from one partner in one month.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 2015-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 34,905 in the staged file; 34,905 in coverage.csv; 34,905 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:40:51Z to 2026-10-24T01:40:51Z (each row's retrieved_at); header: Retrieved: 20261024T014631Z (UTC) by warehouse/connectors/eurostat_gas_imports.py; job 7330e3ef-4d8a-41e6-af23-bdfd15c46fd7's result retrieved 2026-10-24T01:40:51Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Imports of natural gas by partner country, monthly data (nrg_ti_gasm), https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_gasm/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ti_gasm. Eurostat bears no responsibility for this reshaping (zeros left out, TJ written as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_gas_imports_monthly.md |

## Cite

Eurostat (Statistical Office of the European Union). Imports of natural gas by partner country, monthly data (nrg_ti_gasm). Via the Energy Research Warehouse (ERW), table `eurostat_gas_imports_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_gas_imports:<geo>:<SIEC>:<partner>. Type: text. for example eurostat_gas_imports:AL:G3000:EL, eurostat_gas_imports:AL:G3000:NSP, eurostat_gas_imports:AL:G3000:TOTAL; 865 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 141 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.278, highest 673357583.333; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020 and EA21. Type: text. for example AL, AT, BE; 34 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> <SIEC> from <partner>, not a pricing node. Type: text. for example AL G3000 from EL, AL G3000 from NSP, AL G3000 from TOTAL; 865 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ti_gasm (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/1.0/async/data/7330e3ef-4d8a-41e6-af23-bdfd15c46fd7 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:40:51Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the importing country or aggregate | none | Type: text. for example AL, AT, BE; 36 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_siec` | Eurostat's SIEC code: G3000 natural gas, G3200 liquefied natural gas (a part of G3000) | none | Type: text. values: G3000, G3200 (read 2026-11-20). An empty cell: never empty. |
| `x_partner` | Eurostat's partner code (a country or an aggregate such as TOTAL, NSP not specified, _OTH groups) | none | Type: text. for example AFR_OTH, AL, AME_OTH; 78 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: e estimated, p provisional | none | Type: text. values: e, p (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `imports` | Gas imported from the partner, MWh of gross calorific value (Eurostat's TJ times 277.7778) | MWh | 34,905 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_gas_imports_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
