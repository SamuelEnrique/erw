# `eurostat_import_dependency_annual`

One European country's (or the EU's) import dependency for one fuel (SIEC product) in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 16,627 in the staged file; 16,627 in coverage.csv; 16,627 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T02:04:16Z to 2026-10-26T02:04:16Z (each row's retrieved_at); header: Retrieved: 20261026T020614Z (UTC) by warehouse/connectors/eurostat_import_dependency.py; the file retrieved 2026-10-26T02:04:16Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Energy imports dependency (nrg_ind_id), https://ec.europa.eu/eurostat/databrowser/view/nrg_ind_id/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ind_id. Eurostat bears no responsibility for this reshaping. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_import_dependency_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Energy imports dependency (nrg_ind_id). Via the Energy Research Warehouse (ERW), table `eurostat_import_dependency_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_import_dependency:<geo>:<SIEC>. Type: text. for example eurostat_import_dependency:AL:C0000X0350-0370, eurostat_import_dependency:AL:C0110, eurostat_import_dependency:AL:C0121; 507 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 35 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -31930.25, highest 3600.913; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BA; 38 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> import dependency, <the SIEC product's name>, not a pricing node. Type: text. for example AL import dependency, Anthracite, AL import dependency, Coking coal, AL import dependency, Crude oil; 507 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ind_id (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_ind_id/A...?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T02:04:16Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 39 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_siec` | Eurostat's SIEC product code of the fuel | none | Type: text. values: C0000X0350-0370, C0110, C0121, C0129, C0210, C0220, G3000, O4000XBIO, O4100_TOT, O4200, P1100, S2000, TOTAL (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `import_dependency` | Net imports over gross available energy, times 100; negative for a net exporter | pct | 16,627 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_import_dependency_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
