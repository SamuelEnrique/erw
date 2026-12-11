# `ercot_zone_load_hourly`

ERCOT's native load in one weather zone, or ERCOT's total, for one hour, from its Hourly Load Data Archives.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC (ERCOT gives the hour's end, Central; the repeated autumn hour is in the file twice, the second marked DST). |
| Span | 2015-01-01T06:00:00Z to 2026-11-01T04:00:00Z (PT1H) |
| Rows | 933,534 in the staged file; 933,534 in coverage.csv; 933,534 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-07T01:43:07Z to 2026-11-16T11:50:31Z (each row's retrieved_at); header: Retrieved: 20261116T115028Z (UTC) by warehouse/connectors/ercot_zone_load.py |
| Revisions | Merged by (entity, variable, ts_utc) into the table held; ERCOT extends the current year's file month by month. vintage is the yearly file's publish time. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Hourly Load Data Archives, native load by weather zone [terms: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." (https://www.ercot.com/help/terms, read 6 October 2026)], https://www.ercot.com/gridinfo/load/load_hist |
| License | public. ERCOT's terms of use, item 5: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices" (https://www.ercot.com/help/terms, read 6 October 2026). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_zone_load_hourly.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Hourly Load Data Archives, native load by weather zone [terms: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." (https://www.ercot.com/help/terms, read 6 October 2026)]. Via the Energy Research Warehouse (ERW), table `ercot_zone_load_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:<weather zone> (COAST, EAST, FWEST, NCENT, NORTH, SCENT, SOUTH, WEST) or ercot:system (ERCOT's own total column, never a sum made here); weather zones are not load zones. Type: text. values: ercot:COAST, ercot:EAST, ercot:FWEST, ercot:NCENT, ercot:NORTH, ercot:SCENT, ercot:SOUTH, ercot:WEST, ercot:system (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T06:00:00Z, latest 2026-11-01T04:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 488.272293, highest 91133.727696; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_load in every row. Type: text. values: ercot_load (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The zone's column name in ERCOT's file; older files' FAR_WEST, NORTH_C, SOUTHERN and SOUTH_C are FWEST, NCENT, SOUTH and SCENT; ERCOT for the total. Type: text. values: COAST, EAST, ERCOT, FAR_WEST, FWEST, NCENT, NORTH, NORTH_C, SCENT, SOUTH, SOUTHERN, SOUTH_C, WEST (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:load_hist (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/files/docs/2016/01/07/native_load_2015.xls, https://www.ercot.com/files/docs/2017/01/10/native_Load_2016.zip, https://www.ercot.com/files/docs/2018/01/09/native_load_2017.zip, https://www.ercot.com/files/docs/2019/01/07/native_load_2018.zip, https://www.ercot.com/files/docs/2020/01/09/Native_Load_2019.zip, https://www.ercot.com/files/docs/2021/01/12/Native_Load_2020.zip, https://www.ercot.com/files/docs/2021/11/12/Native_Load_2021.zip, https://www.ercot.com/files/docs/2022/02/08/Native_Load_2022.zip, https://www.ercot.com/files/docs/2023/02/09/Native_Load_2023.zip, https://www.ercot.com/files/docs/2024/02/06/Native_Load_2024.zip, https://www.ercot.com/files/docs/2025/02/11/Native_Load_2025.zip, https://www.ercot.com/files/docs/2026/02/10/Native_Load_2026.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-07T01:43:07Z, 2026-10-07T01:43:12Z, 2026-10-07T01:43:18Z, 2026-10-07T01:43:23Z, 2026-10-07T01:43:28Z, 2026-10-07T01:43:33Z, 2026-10-07T01:43:38Z, 2026-10-07T01:43:43Z, 2026-10-07T01:43:49Z, 2026-10-07T01:43:54Z, 2026-10-07T01:43:59Z, 2026-11-16T11:50:31Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The publish time of ERCOT's yearly file. Type: utc time. values: 2021-11-13T17:29:09Z, 2021-11-13T17:30:35Z, 2021-11-13T17:31:05Z, 2021-11-13T17:31:54Z, 2021-11-13T17:32:35Z, 2021-11-13T17:34:44Z, 2022-01-07T22:39:00Z, 2023-01-31T16:39:00Z, 2024-01-08T19:15:00Z, 2025-01-10T16:32:00Z, 2026-02-04T22:35:00Z, 2026-11-06T19:50:00Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `load` | ERCOT's native load for the weather zone (or the system) and hour, MW over the hour | MW | 933,534 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_zone_load_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
