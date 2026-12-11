# `constraints_binding_hourly`

One transmission constraint that bound in one hour of an operator's day-ahead market (SPP or CAISO), with the shadow price the operator published.

| | |
|---|---|
| Shape | series ( family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC. |
| Span | 2014-03-01T06:00:00Z to 2026-12-11T07:00:00Z (PT1H) |
| Rows | 1,816,893 in the staged file; 1,811,563 in coverage.csv; 1,816,893 in the Redivis draft |
| Checked | draft = file; file 1,816,893 rows against coverage 1,811,563 (coverage's run 2026-11-30T01:02:08Z, to 2026-11-30T07:00:00Z; the file's run 2026-12-11T03:57:19Z, to 2026-12-11T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-20T10:41:34Z to 2026-12-11T03:57:28Z (each row's retrieved_at); header: Retrieved: 20261211T035719Z (UTC) by warehouse/connectors/grid_congestion.py |
| Revisions | Merged by (entity, variable, ts_utc); a day read again from the operator replaces the rows held for it, and rows not read again are kept. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | CAISO; SPP |
| Source | California Independent System Operator (CAISO), OASIS Nomogram/Branch Shadow Prices, day-ahead market (DAM), https://oasis.caiso.com/mrioasis/logon.do; Southwest Power Pool (SPP), Day-Ahead Binding Constraints, https://portal.spp.org/pages/da-binding-constraints |
| License | public, with citation. SPP's terms (https://www.spp.org/terms-conditions/): "Permission is implicitly granted to copy and distribute (via computer network or printed form) in whole or in part (with appropriate citation) EXCEPT when such materials will be used, in whole or in part, within a commercial publication"; CAISO: "freely available for public use consistent with the general policies of the Public Records Act" (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_congestion.md |

## Cite

CAISO; SPP. Via the Energy Research Warehouse (ERW), table `constraints_binding_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. for example caiso:18023_PAHRUMP _230_18904_BOB SS _230_BR_1 _1/Base Case, caiso:18023_PAHRUMP _230_18910_INOVATIN_230_BR_1 _1/Base Case, caiso:18076_LTHRPWLS_138_18999_VEAJAF _138_BR_1 _1/Base Case; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2014-03-01T06:00:00Z, latest 2026-11-21T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -9446.50604, highest 8529.24217; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-CA,US-NV (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: text. values: caiso_dam, spp_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:PRC_NOMOGRAM, spp:DA-BC (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_NOMOGRAM&version=1&market_run_id=DAM&startdatetime=20150101T08:00-0000&enddatetime=20150201T08:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_NOMOGRAM&version=1&market_run_id=DAM&startdatetime=20150201T08:00-0000&enddatetime=20150301T08:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_NOMOGRAM&version=1&market_run_id=DAM&startdatetime=20150301T08:00-0000&enddatetime=20150401T07:00-0000; 843 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-11-20T10:41:34Z, latest 2026-11-20T12:07:29Z; 843 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_constraint` | The constraint's name alone, as the operator prints it (SPP Constraint Name, CAISO NOMOGRAM_ID_XML) | none | Type: text. for example 021BA_LN@TULSA_NO<CON1097>, 1001_LN@COULTER<28374>, 10028A_LN@NESCTY<11922>; more than 5000 distinct values (read 2026-11-20). |
| `x_contingency` | The contingency under which the constraint bound, as the operator prints it (SPP Contingency Name, CAISO CONSTRAINT_CAUSE); empty in SPP's files before 2022, which print none | none | Type: text. for example 100, 1003, 10042; 2316 distinct values (read 2026-11-20). An empty cell: the operator's file prints no contingency for the row. |
| `x_monitored` | The monitored facility, as SPP prints it (Monitored Facility) | none | Type: text. for example LN - BEVRC7, LN - TEXAS_CO, LN 103_ROKE - MOORE; 2746 distinct values (read 2026-11-20). An empty cell: CAISO prints no such column. |
| `x_contingent_facility` | The contingent facility, as SPP prints it (Contingent Facility) | none | Type: text. for example ADD NEW EAST, AECI : 5HOLMAN MARSHFLD : 161 69 :, AECI : BLACKBRY JASPER7 : 345 : 1; 4639 distinct values (read 2026-11-20). An empty cell: CAISO prints no such column. |
| `x_constraint_type` | SPP's constraint type code as printed (FG flowgate, MA, MCE, RTCA, WRC) | none | Type: text. values: FG, MA, MCE, RTCA, WRC (read 2026-11-20). An empty cell: CAISO prints no such column. |
| `x_nerc_id` | The NERC flowgate identifier SPP prints (NERCID) | none | Type: integer. lowest 1015, highest 99995; 3287 distinct values (read 2026-11-20). An empty cell: CAISO prints no such column, or SPP printed none for the row. |
| `x_state` | SPP's state of the constraint in the hour (BINDING, BREACHED, MONITORED), not a US state | none | Type: text. values: BINDING, BREACHED, MONITORED (read 2026-11-20). An empty cell: CAISO prints no such column. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `shadow_price_dam` | The constraint's shadow price in the day-ahead market, USD/MWh, sign as printed (SPP negative, CAISO positive) | USD/MWh | 1,816,893 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/constraints_binding_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
