# `eurostat_hard_coal_imports_annual`

One European country's (or EU aggregate's) hard coal imports from one partner in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2010-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 99,288 in the staged file; 99,288 in coverage.csv; 99,288 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T11:22:52Z to 2026-10-24T11:22:52Z (each row's retrieved_at); header: Retrieved: 20261024T115231Z (UTC) by warehouse/connectors/eurostat_coal_imports.py; the answer retrieved 2026-10-24T11:22:52Z; Eurostat's update 2026-10-09T23:00:00+0200 |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | t |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Solid fossil fuels imports (nrg_ti_sff), hard coal by partner, https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_sff/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ti_sff. Eurostat bears no responsibility for this reshaping (the rows filtered to hard coal and by country and renamed, the values unchanged but for the thousand tonnes written as tonnes). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_hard_coal_imports_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Solid fossil fuels imports (nrg_ti_sff), hard coal by partner. Via the Energy Research Warehouse (ERW), table `eurostat_hard_coal_imports_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_coal_imp:<Eurostat geo code>:<partner code>. Type: text. for example eurostat_coal_imp:AL:AD, eurostat_coal_imp:AL:AE, eurostat_coal_imp:AL:AFR_OTH; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 175699086.0; 3994 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The importing country's ISO alpha-2 code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020 and EA21. Type: text. for example AL, AT, BA; 39 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Hard coal imports from <partner>, not a pricing node. Type: text. for example Hard coal imports from Albania, Hard coal imports from Algeria, Hard coal imports from Andorra; 167 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ti_sff_c0100 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_sff?format=JSON&lang=EN&siec=C0100&sinceTimePeriod=2010 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T11:22:52Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the importing country or aggregate | none | Type: text. for example AL, AT, BA; 41 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_partner` | Eurostat's partner code (a country, or an aggregate: TOTAL every partner, NSP not specified, _OTH groups; NA is Namibia) | none | Type: text. for example AD, AE, AFR_OTH; 167 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_partner_name` | Eurostat's name of the partner | none | Type: text. for example Albania, Algeria, Andorra; 167 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `imports` | Hard coal (SIEC C0100) imported from the partner, tonnes (Eurostat's thousand tonnes times 1,000) | t | 99,288 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_hard_coal_imports_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
