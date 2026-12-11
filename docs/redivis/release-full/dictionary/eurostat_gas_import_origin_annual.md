# `eurostat_gas_import_origin_annual`

One European country's (or the EU's) natural gas import dependency on one country of origin in one year, 2015 to 2020.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2015-01-01T00:00:00Z to 2020-01-01T00:00:00Z (P1Y) |
| Rows | 1,253 in the staged file; 1,253 in coverage.csv; 1,253 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T06:35:59Z to 2026-10-26T06:35:59Z (each row's retrieved_at); header: Retrieved: 20261026T063828Z (UTC) by warehouse/connectors/eurostat_gas_import_origin.py; the file retrieved 2026-10-26T06:35:59Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Natural gas import dependency by country of origin (nrg_ind_idogas), https://ec.europa.eu/eurostat/databrowser/view/nrg_ind_idogas/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ind_idogas. Eurostat bears no responsibility for this reshaping. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_gas_import_origin_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Natural gas import dependency by country of origin (nrg_ind_idogas). Via the Energy Research Warehouse (ERW), table `eurostat_gas_import_origin_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_gas_origin:<geo>:<partner>. Type: text. for example eurostat_gas_origin:BA:DZ, eurostat_gas_origin:BA:NG, eurostat_gas_origin:BA:NO; 224 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 100.0; 432 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example BA, BE, BG; 32 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> natural gas import dependency on <origin>, not a pricing node. Type: text. for example BA natural gas import dependency on Algeria, BA natural gas import dependency on Nigeria, BA natural gas import dependency on Norway; 224 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ind_idogas (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_ind_idogas?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T06:35:59Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example BA, BE, BG; 32 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_partner` | Eurostat's code of the country of origin: DZ Algeria, NG Nigeria, NO Norway, QA Qatar, RU Russia, UK the United Kingdom, US the United States | none | Type: text. values: DZ, NG, NO, QA, RU, UK, US (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: i value imputed by Eurostat or other receiving agencies (on every row) | none | Type: text. values: i (read 2026-11-20). An empty cell: never empty. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `import_dependency_by_origin` | Natural gas (G3000) import dependency on the country of origin, percent, as Eurostat gives it | pct | 1,253 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_gas_import_origin_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
