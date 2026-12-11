# `usdm_drought_state_weekly`

One contiguous state's percent of area in one U.S. Drought Monitor category (cumulative) in one weekly map.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the map date (a Tuesday) at 00:00:00Z; freq P1W; x_valid_start and x_valid_end give the week the map is valid for. |
| Span | 2014-12-30T00:00:00Z to 2026-10-20T00:00:00Z (P1W) |
| Rows | 177,696 in the staged file; 177,696 in coverage.csv; 177,696 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T20:06:26Z to 2026-10-23T20:06:50Z (each row's retrieved_at); header: Retrieved: 20261023T205510Z (UTC) by warehouse/connectors/usdm_drought.py; the latest answer retrieved 2026-10-23T20:06:50Z |
| Revisions | Rewritten whole as one snapshot by each run from the Monitor's data services; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | U.S. Drought Monitor (National Drought Mitigation Center, USDA, NOAA) |
| Source | U.S. Drought Monitor (National Drought Mitigation Center, USDA, NOAA), U.S. Drought Monitor, state statistics: percent of area by drought category, weekly, https://droughtmonitor.unl.edu/DmData/DataDownload/WebServiceInfo.aspx |
| License | not settled (the Monitor's Permission page not yet read, session 2061); the Monitor asks credit: The U.S. Drought Monitor is jointly produced by the National Drought Mitigation Center at the University of Nebraska-Lincoln, the United States Department of Agriculture, and the National Oceanic and Atmospheric Administration. Map courtesy of NDMC. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/usdm_drought_state_weekly.md |

## Cite

U.S. Drought Monitor (National Drought Mitigation Center, USDA, NOAA). U.S. Drought Monitor, state statistics: percent of area by drought category, weekly. Via the Energy Research Warehouse (ERW), table `usdm_drought_state_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: usdm:<state postal code>. Type: text. for example usdm:AL, usdm:AR, usdm:AZ; 48 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2014-12-30T00:00:00Z, latest 2026-10-20T00:00:00Z; 617 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 100.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AL, US-AR, US-AZ; 48 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The state's postal code, not a pricing node. Type: text. for example AL, AR, AZ; 48 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usdm:state_statistics (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://usdmdataservices.unl.edu/api/StateStatistics/GetDroughtSeverityStatisticsByAreaPercent?aoi=01%2C04%2C05%2C06%2C08%2C09%2C10%2C12%2C13%2C16%2C17%2C18%2C19%2C20%2C21%2C22%2C23%2C24%2C25%2C26%2C27%2C28%2C29%2C30%2C31%2C32%2C33%2C34%2C35%2C36%2C37%2C38%2C39%2C40%2C41%2C42%2C44%2C45%2C46%2C47%2C48%2C49%2C50%2C51%2C53%2C54%2C55%2C56&startdate=1/1/2015&enddate=12/31/2018&statisticsType=1, https://usdmdataservices.unl.edu/api/StateStatistics/GetDroughtSeverityStatisticsByAreaPercent?aoi=01%2C04%2C05%2C06%2C08%2C09%2C10%2C12%2C13%2C16%2C17%2C18%2C19%2C20%2C21%2C22%2C23%2C24%2C25%2C26%2C27%2C28%2C29%2C30%2C31%2C32%2C33%2C34%2C35%2C36%2C37%2C38%2C39%2C40%2C41%2C42%2C44%2C45%2C46%2C47%2C48%2C49%2C50%2C51%2C53%2C54%2C55%2C56&startdate=1/1/2019&enddate=12/31/2022&statisticsType=1, https://usdmdataservices.unl.edu/api/StateStatistics/GetDroughtSeverityStatisticsByAreaPercent?aoi=01%2C04%2C05%2C06%2C08%2C09%2C10%2C12%2C13%2C16%2C17%2C18%2C19%2C20%2C21%2C22%2C23%2C24%2C25%2C26%2C27%2C28%2C29%2C30%2C31%2C32%2C33%2C34%2C35%2C36%2C37%2C38%2C39%2C40%2C41%2C42%2C44%2C45%2C46%2C47%2C48%2C49%2C50%2C51%2C53%2C54%2C55%2C56&startdate=1/1/2023&enddate=10/23/2026&statisticsType=1 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T20:06:26Z, 2026-10-23T20:06:43Z, 2026-10-23T20:06:50Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_valid_start` | The first day the map is valid for | none | Type: date. earliest 2014-12-30, latest 2026-10-20; 617 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: ValidStart. |
| `x_valid_end` | The last day the map is valid for | none | Type: date. earliest 2015-01-05, latest 2026-10-26; 617 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: ValidEnd. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `d0` | Percent of the state's area abnormally dry or worse | pct | 29,616 |
| `d1` | Percent of the state's area in moderate drought or worse | pct | 29,616 |
| `d2` | Percent of the state's area in severe drought or worse | pct | 29,616 |
| `d3` | Percent of the state's area in extreme drought or worse | pct | 29,616 |
| `d4` | Percent of the state's area in exceptional drought | pct | 29,616 |
| `none` | Percent of the state's area in none of the categories | pct | 29,616 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/usdm_drought_state_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
