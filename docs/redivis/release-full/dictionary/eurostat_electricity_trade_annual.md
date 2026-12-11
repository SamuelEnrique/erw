# `eurostat_electricity_trade_annual`

One European country's (or EU aggregate's) electricity imports from, or exports to, one partner in one year, as the country reports them.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2010-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 198,783 in the staged file; 198,783 in coverage.csv; 198,783 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T11:43:38Z to 2026-10-24T11:43:45Z (each row's retrieved_at); header: Retrieved: 20261024T115247Z (UTC) by warehouse/connectors/eurostat_electricity_trade.py; the answers retrieved nrg_ti_eh 2026-10-24T11:43:38Z, nrg_te_eh 2026-10-24T11:43:45Z; Eurostat's update nrg_ti_eh 2026-10-22T23:00:00+0200, nrg_te_eh 2026-10-22T23:00:00+0200 |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Electricity and derived heat imports (nrg_ti_eh) and exports (nrg_te_eh), electricity by partner, https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_eh/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ti_eh and nrg_te_eh. Eurostat bears no responsibility for this reshaping (the rows filtered to electricity in GWh and by country and renamed, the values unchanged but for the GWh written as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_electricity_trade_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Electricity and derived heat imports (nrg_ti_eh) and exports (nrg_te_eh), electricity by partner. Via the Energy Research Warehouse (ERW), table `eurostat_electricity_trade_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_elec_trade:<Eurostat geo code>:<partner code>. Type: text. for example eurostat_elec_trade:AL:AD, eurostat_elec_trade:AL:AE, eurostat_elec_trade:AL:AFR_OTH; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 452548956.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The reporting country's ISO alpha-2 code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020 and EA21. Type: text. for example AL, AT, BA; 39 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Electricity trade with <partner>, not a pricing node. Type: text. for example Electricity trade with Albania, Electricity trade with Algeria, Electricity trade with Andorra; 167 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ti_eh_nrg_te_eh (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_te_eh?format=JSON&lang=EN&siec=E7000&sinceTimePeriod=2010, https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_eh?format=JSON&lang=EN&siec=E7000&sinceTimePeriod=2010 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T11:43:38Z, 2026-10-24T11:43:45Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the reporting country or aggregate | none | Type: text. for example AL, AT, BA; 41 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_partner` | Eurostat's partner code (a country, or an aggregate: TOTAL every partner, NSP not specified, _OTH groups; NA is Namibia) | none | Type: text. for example AD, AE, AFR_OTH; 167 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_partner_name` | Eurostat's name of the partner | none | Type: text. for example Albania, Algeria, Andorra; 167 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exports` | Electricity exported to the partner, as the reporting country reports it | MWh | 99,392 |
| `imports` | Electricity imported from the partner, as the reporting country reports it | MWh | 99,391 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_electricity_trade_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
