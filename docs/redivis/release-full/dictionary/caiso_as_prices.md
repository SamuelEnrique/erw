# `caiso_as_prices`

CAISO's day-ahead clearing price of one ancillary service (regulation or a reserve) in one of its two system regions for one trading hour.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the trading hour in UTC; operating days are Pacific days. |
| Span | 2023-07-14T07:00:00Z to 2026-12-12T07:00:00Z (PT1H) |
| Rows | 238,856 in the staged file; 238,856 in coverage.csv; 238,856 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T15:22:15Z to 2026-12-11T15:21:44Z (each row's retrieved_at); header: Retrieved: 20261211T152103Z (UTC) by warehouse/connectors/caiso_as_prices.py |
| Revisions | Merged by (entity, variable, ts_utc); a day already saved in the raw files is never asked again, so a later revision by CAISO of a saved day is not taken. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | USD/MW-hour |
| Publishers | CAISO |
| Source | California Independent System Operator (CAISO), OASIS AS Clearing Prices (PRC_AS), day-ahead market (DAM), https://oasis.caiso.com/mrioasis/logon.do |
| License | public. CAISO terms of use: materials may be used provided the notices are kept intact and the California ISO is credited. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_as_prices.md |

## Cite

California Independent System Operator (CAISO). OASIS AS Clearing Prices (PRC_AS), day-ahead market (DAM). Via the Energy Research Warehouse (ERW), table `caiso_as_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:AS_CAISO or caiso:AS_CAISO_EXP, the ancillary service region. Type: text. values: caiso:AS_CAISO, caiso:AS_CAISO_EXP (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-07-14T07:00:00Z, latest 2026-11-17T07:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1011.71778; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MW-hour (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: caiso_dam in every row: CAISO's day-ahead market. Type: text. values: caiso_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The ancillary service region: AS_CAISO the CAISO system, AS_CAISO_EXP the system with the interties; the sub-regions are not pulled. Type: text. values: AS_CAISO, AS_CAISO_EXP (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:PRC_AS (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oasis.caiso.com/oasisapi/GroupZip?groupid=DAM_PRC_AS_GRP&startdatetime=20230714T07:00-0000&resultformat=6&version=12, https://oasis.caiso.com/oasisapi/GroupZip?groupid=DAM_PRC_AS_GRP&startdatetime=20230715T07:00-0000&resultformat=6&version=12, https://oasis.caiso.com/oasisapi/GroupZip?groupid=DAM_PRC_AS_GRP&startdatetime=20230716T07:00-0000&resultformat=6&version=12; 1219 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-02T15:22:15Z, latest 2026-11-16T15:04:43Z; 1219 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `as_price_dam_nr` | Day-ahead clearing price of non-spinning reserve (CAISO's Non-Spinning Reserve), USD per MW held for one hour | USD/MW-hour | 59,714 |
| `as_price_dam_rd` | Day-ahead clearing price of regulation down (CAISO's Regulation Down), USD per MW held for one hour | USD/MW-hour | 59,714 |
| `as_price_dam_ru` | Day-ahead clearing price of regulation up (CAISO's Regulation Up), USD per MW held for one hour | USD/MW-hour | 59,714 |
| `as_price_dam_sr` | Day-ahead clearing price of spinning reserve (CAISO's Spinning Reserve), USD per MW held for one hour | USD/MW-hour | 59,714 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_as_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
