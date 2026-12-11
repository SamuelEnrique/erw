# `price_congestion_hourly`

One part of the day-ahead price at one hub or load zone for one hour, as SPP or CAISO splits it.

| | |
|---|---|
| Shape | series ( family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC. |
| Span | 2014-03-01T06:00:00Z to 2026-12-11T07:00:00Z (PT1H) |
| Rows | 1,920,251 in the staged file; 1,908,899 in coverage.csv; 1,920,251 in the Redivis draft |
| Checked | draft = file; file 1,920,251 rows against coverage 1,908,899 (coverage's run 2026-11-30T01:02:08Z, to 2026-11-30T07:00:00Z; the file's run 2026-12-11T03:57:19Z, to 2026-12-11T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-20T10:42:12Z to 2026-12-11T03:59:00Z (each row's retrieved_at); header: Retrieved: 20261211T035719Z (UTC) by warehouse/connectors/grid_congestion.py |
| Revisions | Merged by (entity, variable, ts_utc); a day is written only when every hour of the operating day is there once, and a day read again replaces the one held. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | CAISO; SPP |
| Source | California Independent System Operator (CAISO), OASIS Locational Marginal Prices, day-ahead market (DAM), https://oasis.caiso.com/mrioasis/logon.do; Southwest Power Pool (SPP), Day-Ahead LMP by Settlement Location, https://portal.spp.org/pages/da-lmp-by-location |
| License | public, with citation. SPP's terms (https://www.spp.org/terms-conditions/): "Permission is implicitly granted to copy and distribute (via computer network or printed form) in whole or in part (with appropriate citation) EXCEPT when such materials will be used, in whole or in part, within a commercial publication"; CAISO: "freely available for public use consistent with the general policies of the Public Records Act" (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_congestion.md |

## Cite

CAISO; SPP. Via the Energy Research Warehouse (ERW), table `price_congestion_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. values: caiso:DLAP_PGAE-APND, caiso:DLAP_SCE-APND, caiso:DLAP_SDGE-APND, caiso:DLAP_VEA-APND, caiso:TH_NP15_GEN-APND, caiso:TH_SP15_GEN-APND, caiso:TH_ZP26_GEN-APND, spp:SPPNORTH_HUB, spp:SPPSOUTH_HUB (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-01-01T06:00:00Z, latest 2026-11-21T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -201.8997, highest 1288.8055; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-CA,US-NV (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: text. values: caiso_dam, spp_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: text. values: DLAP_PGAE-APND, DLAP_SCE-APND, DLAP_SDGE-APND, DLAP_VEA-APND, SPPNORTH_HUB, SPPSOUTH_HUB, TH_NP15_GEN-APND, TH_SP15_GEN-APND, TH_ZP26_GEN-APND (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:PRC_LMP, spp:DA-LMP-SL (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&market_run_id=DAM&node=TH_NP15_GEN-APND,TH_SP15_GEN-APND,TH_ZP26_GEN-APND,DLAP_PGAE-APND,DLAP_SCE-APND,DLAP_SDGE-APND,DLAP_VEA-APND&startdatetime=20230801T07:00-0000&enddatetime=20230901T07:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&market_run_id=DAM&node=TH_NP15_GEN-APND,TH_SP15_GEN-APND,TH_ZP26_GEN-APND,DLAP_PGAE-APND,DLAP_SCE-APND,DLAP_SDGE-APND,DLAP_VEA-APND&startdatetime=20230901T07:00-0000&enddatetime=20231001T07:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&market_run_id=DAM&node=TH_NP15_GEN-APND,TH_SP15_GEN-APND,TH_ZP26_GEN-APND,DLAP_PGAE-APND,DLAP_SCE-APND,DLAP_SDGE-APND,DLAP_VEA-APND&startdatetime=20231001T07:00-0000&enddatetime=20231101T07:00-0000; 731 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-11-20T10:42:12Z, latest 2026-11-20T12:47:00Z; 731 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `congestion_dam` | The congestion part of the day-ahead price (SPP MCC, CAISO MCC), USD/MWh | USD/MWh | 428,863 |
| `energy_dam` | The energy part of the day-ahead price (SPP MEC, CAISO MCE), USD/MWh | USD/MWh | 428,863 |
| `ghg_dam` | The greenhouse gas part of CAISO's day-ahead price (MGHG), USD/MWh | USD/MWh | 204,799 |
| `lmp_dam` | The day-ahead locational marginal price (SPP LMP, CAISO LMP), USD/MWh | USD/MWh | 428,863 |
| `loss_dam` | The loss part of the day-ahead price (SPP MLC, CAISO MCL), USD/MWh | USD/MWh | 428,863 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/price_congestion_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
