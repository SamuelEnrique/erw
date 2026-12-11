# `eurostat_crude_imports_monthly`

One European country's (or EU aggregate's) crude oil imports from one partner in one month.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 2016-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 565,941 in the staged file; 565,941 in coverage.csv; 565,941 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T09:40:02Z to 2026-10-24T09:40:02Z (each row's retrieved_at); header: Retrieved: 20261024T115201Z (UTC) by warehouse/connectors/eurostat_crude_imports.py; the answer retrieved 2026-10-24T09:40:02Z; Eurostat's update 2026-10-23T23:00:00+0200 |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | t |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Oil and petroleum products imports - monthly data (nrg_ti_oilm), crude oil by partner, https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_oilm/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ti_oilm. Eurostat bears no responsibility for this reshaping (the rows filtered to crude oil and by country and renamed, the values unchanged but for the thousand tonnes written as tonnes). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_crude_imports_monthly.md |

## Cite

Eurostat (Statistical Office of the European Union). Oil and petroleum products imports - monthly data (nrg_ti_oilm), crude oil by partner. Via the Energy Research Warehouse (ERW), table `eurostat_crude_imports_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_crude_imp:<Eurostat geo code>:<partner code>. Type: text. for example eurostat_crude_imp:AL:AD, eurostat_crude_imp:AL:AE, eurostat_crude_imp:AL:AFR_OTH; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 129 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 46193000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The importing country's ISO alpha-2 code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020 and EA21. Type: text. for example AL, AT, BE; 35 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Crude oil imports from <partner>, not a pricing node. Type: text. for example Crude oil imports from Albania, Crude oil imports from Algeria, Crude oil imports from Andorra; 173 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ti_oilm_crude (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_oilm?format=JSON&lang=EN&siec=O4100_TOT&sinceTimePeriod=2016-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T09:40:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the importing country or aggregate (EL for Greece; EU27_2020, EA21) | none | Type: text. for example AL, AT, BE; 37 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_partner` | Eurostat's partner code (a country, or an aggregate: TOTAL every partner, NSP not specified, _OTH groups; NA is Namibia) | none | Type: text. for example AD, AE, AFR_OTH; 173 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_partner_name` | Eurostat's name of the partner | none | Type: text. for example Albania, Algeria, Andorra; 173 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's status of the observation: p provisional | none | Type: text. values: p (read 2026-11-20). An empty cell: No flag on the observation. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `imports` | Crude oil imported from the partner, tonnes (Eurostat's thousand tonnes times 1,000) | t | 565,941 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_crude_imports_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
