# `ercot_wind_solar_hsl_hourly`

ERCOT's wind or solar output or High Sustained Limit for one hour, system-wide or in one of ERCOT's wind or solar regions.

| | |
|---|---|
| Shape | series (ercot family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC (ERCOT's DELIVERY_DATE and HOUR_ENDING are Central time, the hour named by its end). |
| Span | 2026-09-28T05:00:00Z to 2026-12-11T13:00:00Z (PT1H) |
| Rows | 26,772 in the staged file; 26,772 in coverage.csv; 26,772 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-07T09:32:02Z to 2026-12-11T15:02:25Z (each row's retrieved_at); header: Retrieved: 20261211T150246Z (UTC) by warehouse/connectors/ercot_wind_solar_history.py --write, from the files --pull saved |
| Revisions | Merged by (entity, variable, ts_utc); an hour's value is the newest posting's that holds it. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MW |
| Publishers | ERCOT |
| Source | Electric Reliability Council of Texas (ERCOT), Wind and Solar Power Production, Hourly Averaged Actual and Forecasted Values by Geographical Region (NP4-742-CD, NP4-745-CD) [terms: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." (https://www.ercot.com/help/terms, read 6 October 2026)], https://www.ercot.com/mp/data-products/data-product-details?id=NP4-742-CD |
| License | public. ERCOT's terms: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." (https://www.ercot.com/help/terms, read 6 October 2026). Cite "ERCOT". ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_wind_solar_hsl_hourly.md |

## Cite

Electric Reliability Council of Texas (ERCOT). Wind and Solar Power Production, Hourly Averaged Actual and Forecasted Values by Geographical Region (NP4-742-CD, NP4-745-CD) [terms: "raw data provided in public portions of this website may be used, reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices." (https://www.ercot.com/help/terms, read 6 October 2026)]. Via the Energy Research Warehouse (ERW), table `ercot_wind_solar_hsl_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:system (ERCOT's SYSTEM_WIDE columns), ercot:wind:<REGION> (PANHANDLE, COASTAL, SOUTH, WEST, NORTH) or ercot:solar:<Region> (CenterWest, NorthWest, FarWest, FarEast, SouthEast, CenterEast): ERCOT's wind and solar regions, not its weather zones. Type: text. values: ercot:solar:CenterEast, ercot:solar:CenterWest, ercot:solar:FarEast, ercot:solar:FarWest, ercot:solar:NorthWest, ercot:solar:SouthEast, ercot:system, ercot:wind:COASTAL, ercot:wind:NORTH, ercot:wind:PANHANDLE, ercot:wind:SOUTH, ercot:wind:WEST (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-09-28T05:00:00Z, latest 2026-11-16T12:00:00Z; 1184 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 33464.82; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The region as ERCOT prints it; empty on the system-wide rows. Type: text. values: COASTAL, CenterEast, CenterWest, FarEast, FarWest, NORTH, NorthWest, PANHANDLE, SOUTH, SouthEast, WEST (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ercot:np4_742_745_region (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1280661939, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1280661943, https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=1281045111; 146 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-07T09:32:02Z, latest 2026-11-16T14:51:24Z; 172 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `solar_generation_mw` | ERCOT's GEN for solar: the hourly average of actual output, MW | MW | 12,495 |
| `solar_hsl_mw` | ERCOT's SYSTEM_WIDE_HSL for solar: the hourly average of the High Sustained Limit, MW (system-wide only) | MW | 1,783 |
| `wind_generation_mw` | ERCOT's GEN for wind: the hourly average of actual output, MW | MW | 10,710 |
| `wind_hsl_mw` | ERCOT's SYSTEM_WIDE_HSL for wind: the hourly average of the High Sustained Limit, the output the resources report they could sustain, MW (system-wide only) | MW | 1,784 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_wind_solar_hsl_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
