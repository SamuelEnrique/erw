# `noaa_isd_hourly`

One temperature or dew point observation at one airport station from NOAA's Integrated Surface Database, for the event windows of event_window_daily and their baseline days and for the California alert seasons.

| | |
|---|---|
| Shape | series (noaa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the observation's time in UTC (irregular times; freq left blank). |
| Span | 2018-03-04T05:51:00Z to 2025-08-27T06:53:00Z (n/a) |
| Rows | 412,435 in the staged file; 412,435 in coverage.csv; 412,435 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-01T03:55:28Z to 2026-10-02T04:48:18Z (each row's retrieved_at); header: Retrieved: 20261001T035443Z (UTC) by warehouse/connectors/noaa_isd.py |
| Revisions | Merged by key across runs (entity, variable, ts_utc), a later run's rows replacing the held ones; restored from the Redivis draft by scripts/sync.py. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | degF |
| Publishers | NOAA NCEI |
| Source | NOAA National Centers for Environmental Information (NCEI), Integrated Surface Database (global-hourly), https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database |
| License | public domain (U.S. Government data, NOAA NCEI). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/noaa_isd_hourly.md |

## Cite

NOAA National Centers for Environmental Information (NCEI). Integrated Surface Database (global-hourly). Via the Energy Research Warehouse (ERW), table `noaa_isd_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: noaa:<airport code>. Type: text. values: noaa:BOS, noaa:DFW, noaa:FAT, noaa:IAH, noaa:JFK, noaa:LAX, noaa:MSP, noaa:OKC, noaa:ORD, noaa:PHL, noaa:SAC (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-03-04T05:51:00Z, latest 2025-08-27T06:53:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -20.02, highest 114.08; 201 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: degF (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Not filled: observation times are irregular. Type: empty. no cell holds a value (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ISD's report type (FM-15 the routine hourly report, FM-12 synoptic, FM-16 special, SY-MT); where two reports share an instant, FM-15 is kept. Type: text. values: FM-12, FM-15, FM-16, SY-MT (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: noaa:isd_global_hourly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.ncei.noaa.gov/access/services/data/v1?dataset=global-hourly&stations=72243012960&startDate=2019-02-07T06%3A00%3A00&endDate=2019-02-25T05%3A59%3A59&dataTypes=TMP%2CDEW&format=csv&includeStationName=true, https://www.ncei.noaa.gov/access/services/data/v1?dataset=global-hourly&stations=72243012960&startDate=2020-02-07T06%3A00%3A00&endDate=2020-02-25T05%3A59%3A59&dataTypes=TMP%2CDEW&format=csv&includeStationName=true, https://www.ncei.noaa.gov/access/services/data/v1?dataset=global-hourly&stations=72243012960&startDate=2020-12-21T06%3A00%3A00&endDate=2021-01-01T05%3A59%3A59&dataTypes=TMP%2CDEW&format=csv&includeStationName=true; 78 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-01T03:55:28Z, 2026-10-02T04:48:18Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: The grid the station stands for. Type: text. values: ciso, erco, isne, miso, nyis, pjm, swpp (read 2026-11-20). |
| `x_station_id` | NCEI's station identifier | none | Type: integer. values: 72243012960, 72259003927, 72295023174, 72353013967, 72389093193, 72408013739, 72483023232, 72509014739, 72530094846, 72658014922, 74486094789 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dew_point_f` | The observed dew point, degrees F (ISD's tenths of a degree C times 9/5 plus 32, to 2 decimals) | degF | 206,155 |
| `temperature_f` | The observed temperature, degrees F (ISD's tenths of a degree C times 9/5 plus 32, to 2 decimals); missing and quality codes 2, 3, 6, 7 not written | degF | 206,280 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/noaa_isd_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
