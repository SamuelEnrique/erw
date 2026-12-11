# `caiso_dam_alert_day_hub_prices`

CAISO's day-ahead locational marginal price at the NP15 or SP15 trading hub for one hour of an alert or emergency day, or of a comparison day of the Flex Alert scorecard.

| | |
|---|---|
| Shape | series (caiso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour in UTC; the days are Pacific days, scattered, not a window. |
| Span | 2023-07-14T07:00:00Z to 2025-08-25T06:00:00Z (PT1H) |
| Rows | 3,024 in the staged file; 3,024 in coverage.csv; 3,024 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-02T04:57:02Z to 2026-10-02T05:04:36Z (each row's retrieved_at); header: Retrieved: 20261019T113142Z (UTC) by warehouse/connectors/caiso_alert_prices.py; earlier days by earlier runs (resumed) |
| Revisions | Merged by (entity, variable, ts_utc); a day once written is not asked again. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh |
| Publishers | CAISO |
| Source | California Independent System Operator (CAISO), OASIS Locational Marginal Prices, day-ahead market (DAM), https://oasis.caiso.com/mrioasis/logon.do |
| License | public. CAISO's Privacy and Terms of Use (https://www.caiso.com/privacy-terms-of-use): credit the California ISO. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_dam_alert_day_hub_prices.md |

## Cite

California Independent System Operator (CAISO). OASIS Locational Marginal Prices, day-ahead market (DAM). Via the Energy Research Warehouse (ERW), table `caiso_dam_alert_day_hub_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: caiso:<node>, the hub's CAISO name. Type: text. values: caiso:TH_NP15_GEN-APND, caiso:TH_SP15_GEN-APND (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-07-14T07:00:00Z, latest 2025-08-25T06:00:00Z; 1512 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -45.0, highest 1247.6335; 3001 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: caiso_dam in every row: CAISO's day-ahead market. Type: text. values: caiso_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: CAISO's name of the trading hub price node: TH_NP15_GEN-APND (NP15) or TH_SP15_GEN-APND (SP15). Type: text. values: TH_NP15_GEN-APND, TH_SP15_GEN-APND (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:PRC_LMP (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&market_run_id=DAM&node=TH_NP15_GEN-APND,TH_SP15_GEN-APND&startdatetime=20230714T07:00-0000&enddatetime=20230715T07:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&market_run_id=DAM&node=TH_NP15_GEN-APND,TH_SP15_GEN-APND&startdatetime=20230716T07:00-0000&enddatetime=20230717T07:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&market_run_id=DAM&node=TH_NP15_GEN-APND,TH_SP15_GEN-APND&startdatetime=20230717T07:00-0000&enddatetime=20230718T07:00-0000; 63 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-02T04:57:02Z, latest 2026-10-02T05:04:36Z; 63 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `lmp_dam` | Day-ahead locational marginal price (the price of energy at the hub in the day-ahead market), from CAISO's OASIS | USD/MWh | 3,024 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_dam_alert_day_hub_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
