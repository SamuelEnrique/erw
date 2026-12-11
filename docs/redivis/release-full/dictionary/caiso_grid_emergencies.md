# `caiso_grid_emergencies`

One CAISO grid emergency notice (Flex Alert, Restricted Maintenance Operations, Energy Emergency Alert, stage emergency, transmission emergency and others) for one region, time frame and local day it covered.

| | |
|---|---|
| Shape | events (caiso family; tier source) |
| Keys | event_id |
| Time | event_date is the local (Pacific) day the notice covered; a notice of several days is one row a day, because CAISO counts days. |
| Span | 1998-05-30T00:00:00Z to 2026-10-08T00:00:00Z (event) |
| Rows | 1,906 in the staged file; 1,906 in coverage.csv; 1,906 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T181805Z (UTC) by warehouse/connectors/caiso_emergencies.py; the report's revision date 10/09/2026 |
| Revisions | Rewritten whole by each run from the report's current revision, so CAISO's changes to past years are taken. The table has no retrieved_at column; the header names the run and the report's revision date. |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | CAISO |
| Source | California Independent System Operator (CAISO), Grid Emergencies History Report (1998 to present), https://www.caiso.com/documents/grid-emergencies-history-report-1998-to-present.pdf |
| License | public. CAISO's Privacy and Terms of Use (https://www.caiso.com/privacy-terms-of-use): its materials may be used provided copyright notices are kept and the California ISO is credited. Credit: California ISO, Grid Emergencies History Report. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_grid_emergencies.md |

## Cite

California Independent System Operator (CAISO). Grid Emergencies History Report (1998 to present). Via the Energy Research Warehouse (ERW), table `caiso_grid_emergencies`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: caiso_awe:<day>:<type>:<key>, the key the first 10 hex characters of a SHA-1 of the day, type, region (lower case) and time frame. Type: text. for example caiso_awe:1998-05-30:alert:c7046d023c, caiso_awe:1998-07-26:alert:efb4878194, caiso_awe:1998-07-27:alert:4c4cdaae48; 1906 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 1998-05-30, latest 2026-10-08; 814 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: CAISO's notice type, lower case: flex_alert (also Power Watch), rmo (Restricted Maintenance Operations, also No Touch), transmission_emergency, eea_watch, eea1 to eea3 (Energy Emergency Alerts, May 2022 on), alert, warning, stage1 to stage3, vlrp (Voluntary Load Reduction Program), load_interruption (1-Hour Probable Load Interruptions). Type: text. values: alert, eea1, eea2, eea3, eea_watch, flex_alert, load_interruption, rmo, stage1, stage2, stage3, transmission_emergency, vlrp, warning (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Here: California ISO on every row. Type: text. values: California ISO (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: declared on every row. Type: text. values: declared (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:grid_emergencies_history (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.caiso.com/documents/grid-emergencies-history-report-1998-to-present.pdf (read 2026-11-20). |
| `x_label` | The notice's name as printed in CAISO's report (Power Watch, No Touch, RMO*, EEA1 and others) | none | Type: text. values: 1-hour Notification, Alert, EEA Watch, EEA1, EEA2, EEA3, Flex Alert, Generation RMO, No Touch, Power Watch, RMO, RMO*, Restricted Maintenance Operations, Stage 1, Stage 2, Stage 3, Transmission Emergency, VLRP, Warning (read 2026-11-20). An empty cell: never empty. |
| `x_region` | The region the notice covered, as printed (ISO, Southern CA, Northern CA, CAISO Grid and other spellings) | none | Type: text. values: CAISO Grid, ISO, Northern CA, Northern CA Region, Southern, Southern CA, Southern CA Region (read 2026-11-20). An empty cell: never empty. |
| `x_time_frame` | The notice's time frame as printed (hours such as 0000-2359, or dates and times) | none | Type: text. for example 0000-0956, 0000-0957, 0000-1220; 515 distinct values (read 2026-11-20). An empty cell: The report gives no time frame (the day lists of 1998 to 2004). |
| `x_start` | The notice's start as printed (date and 24-hour time) | none | Type: text. for example 2011-02-03 1201, 2011-02-04 1201, 2011-07-06 0800; 307 distinct values (read 2026-11-20). An empty cell: The report's table gives no start. |
| `x_end` | The notice's end as printed (date and 24-hour time) | none | Type: text. for example 2011-02-03 1200, 2011-02-04 1200, 2011-07-06 2000; 281 distinct values (read 2026-11-20). An empty cell: The report's table gives no end. |
| `x_notice` | CAISO's notice number | none | Type: text. for example 201802374, 202002406, 202002423; 82 distinct values (read 2026-11-20). An empty cell: The page gives none, or its table has more than one row. |
| `x_issued_at` | The time the notice was issued, as printed | none | Type: text. for example 01/17/2020 06:06, 02/04/2024 17:21:47, 02/12/2021 14:14; 73 distinct values (read 2026-11-20). An empty cell: The page gives none, or its table has more than one row. |
| `x_reason` | The reason for the notice as printed, cut to 300 characters | none | Type: text. for example (http://wwwcaisocom/Documents/SystemAlertsWarningsandEmergenciesFactSheetpdf) The California ISO has issued a Flex Alert for the CAISO Grid effective Friday, June 18, 2021. Californians are urged to conserve electricity from June 18 at 6:00 PM to June 18 at 9:00 PM to avoid power disruptions. A news, -, A shortage of natural gas triggered by extreme cold weather in much of the United States and Canada is impacting fuel supplies to Southern CA power plants and reducing electricity generation.; 261 distinct values (read 2026-11-20). An empty cell: The report gives no reason (layouts before 2011). |
| `x_layout` | Which of the report's table layouts the row was read from (records, stages, day_lists; matrix in no row) | none | Type: text. values: day_lists, records, stages (read 2026-11-20). An empty cell: never empty. |
| `x_page` | The page of the report's PDF the row was read from | none | Type: integer. lowest 6, highest 196; 189 distinct values (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_grid_emergencies.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
