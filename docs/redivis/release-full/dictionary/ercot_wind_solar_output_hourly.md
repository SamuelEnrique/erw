# `ercot_wind_solar_output_hourly`

ERCOT's system-wide wind or solar output for one hour, from ERCOT's yearly Hourly Aggregated Wind and Solar Output workbooks (2023 to 2025).

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC (the workbook's Time (Hour-Ending) is Central clock time). |
| Span | 2023-01-01T06:00:00Z to 2026-01-01T05:00:00Z (PT1H) |
| Rows | 52,608 in the staged file; 52,608 in coverage.csv; 52,608 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-07T09:22:54Z to 2026-10-07T09:32:54Z (each row's retrieved_at); header: Retrieved: 20261020T061137Z (UTC) by warehouse/connectors/ercot_wind_solar_history.py --write, from the files --pull saved |
| Revisions | Merged by (entity, variable, ts_utc); where two saved workbooks hold the same hour the later published is kept, and a new year's workbook is added when ERCOT posts it. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261020T063359Z-github (2026-10-20T06:33:59Z) |
| Units | MW |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Hourly Aggregated Wind and Solar Output (yearly workbook: system-wide hourly wind and solar output) [terms: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." (https://www.ercot.com/help/terms, read 6 October 2026)], https://www.ercot.com/mp/data-products/data-product-details?id=PG7-126-M |
| License | public. ERCOT's terms: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." (https://www.ercot.com/help/terms, read 6 October 2026). Cite "ERCOT". ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_wind_solar_output_hourly.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Hourly Aggregated Wind and Solar Output (yearly workbook: system-wide hourly wind and solar output) [terms: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." (https://www.ercot.com/help/terms, read 6 October 2026)]. Via the Energy Research Warehouse (ERW), table `ercot_wind_solar_output_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:system in every row: ERCOT's whole system. Type: text. values: ercot:system (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2023-01-01T06:00:00Z, latest 2026-01-01T05:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0000046131608542e-05, highest 29503.08663357205; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:PG7-126-M (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1068801799, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1182433954, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=971575038 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-07T09:22:54Z, 2026-10-07T09:32:46Z, 2026-10-07T09:32:54Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `solar_generation_mw` | Hourly aggregated solar output, the workbook's ERCOT.PVGR.GEN (sheet Solar Data), MW | MW | 26,304 |
| `wind_generation_mw` | Hourly aggregated wind output, the workbook's ERCOT.WIND.GEN (sheet Wind Data), MW | MW | 26,304 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_wind_solar_output_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
