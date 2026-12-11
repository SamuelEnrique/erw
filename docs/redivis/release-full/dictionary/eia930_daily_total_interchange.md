# `eia930_daily_total_interchange`

One EIA-930 respondent's total interchange (its own reported net flow with all its neighbours) over one Eastern day, from 2019.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the day at 00:00:00Z, a label for EIA's Eastern day (x_timezone), not a UTC day. |
| Span | 2019-01-01T00:00:00Z to 2026-12-10T00:00:00Z (P1D) |
| Rows | 218,759 in the staged file; 218,329 in coverage.csv; 218,759 in the Redivis draft |
| Checked | draft = file; file 218,759 rows against coverage 218,329 (coverage's run 2026-12-05T18:36:42Z, to 2026-12-04T00:00:00Z; the file's run 2026-12-11T18:11:55Z, to 2026-12-10T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-13T03:04:09Z to 2026-12-11T18:12:01Z (each row's retrieved_at); header: Retrieved: 20261211T181155Z (UTC) by warehouse/connectors/eia930_daily_total_interchange.py (1,776 rows pulled this run; earlier months from checkpoints) |
| Revisions | Rebuilt from saved month checkpoints and the current month asked again; a revision EIA makes to an earlier month after its checkpoint was saved does not reach the table. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), EIA-930 six-month files (Hourly Electric Grid Monitor), https://www.eia.gov/electricity/gridmonitor/about; U.S. Energy Information Administration, Form EIA-930, daily total interchange by balancing authority (electricity/rto/daily-region-data, type TI), https://www.eia.gov/electricity/gridmonitor/ |
| License | public domain (U.S. Government data, EIA). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_daily_total_interchange.md |

## Cite

U.S. Energy Information Administration; U.S. Energy Information Administration (EIA). EIA-930 six-month files (Hourly Electric Grid Monitor); Form EIA-930, daily total interchange by balancing authority (electricity/rto/daily-region-data, type TI). Via the Energy Research Warehouse (ERW), table `eia930_daily_total_interchange`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<respondent>: balancing authorities and EIA's regional sums. Type: text. for example eia930:AEC, eia930:AECI, eia930:AVA; 83 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-01T00:00:00Z, latest 2026-11-18T00:00:00Z; 2879 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -365982.0, highest 324750.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia930:daily_total_interchange, eia:gridmonitor/sixMonthFiles (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://api.eia.gov/v2/electricity/rto/daily-region-data/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&facets%5Btimezone%5D%5B%5D=Eastern&facets%5Btype%5D%5B%5D=TI&start=2019-01-01&end=2019-01-31&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=respondent&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/electricity/rto/daily-region-data/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&facets%5Btimezone%5D%5B%5D=Eastern&facets%5Btype%5D%5B%5D=TI&start=2019-02-01&end=2019-02-28&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=respondent&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000, https://api.eia.gov/v2/electricity/rto/daily-region-data/data/?api_key=REDACTED&frequency=daily&data%5B0%5D=value&facets%5Btimezone%5D%5B%5D=Eastern&facets%5Btype%5D%5B%5D=TI&start=2019-03-01&end=2019-03-31&sort%5B0%5D%5Bcolumn%5D=period&sort%5B0%5D%5Bdirection%5D=asc&sort%5B1%5D%5Bcolumn%5D=respondent&sort%5B1%5D%5Bdirection%5D=asc&offset=0&length=5000; 96 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-13T03:04:09Z, latest 2026-11-19T17:38:45Z; 96 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Type: text. for example aec, aeci, ava; 83 distinct values (read 2026-11-20). |
| `x_timezone` | The time zone of EIA's day: Eastern in every row | none | Type: text. values: Eastern (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `total_interchange_mwh` | Total interchange over the day (EIA type TI), positive when the respondent exports | MWh | 218,759 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_daily_total_interchange.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
