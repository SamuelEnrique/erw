# `eia930_ba_wind_solar_hourly`

One balancing authority's net generation from wind, or from solar, for one UTC hour, as EIA-930's six-month file prints it (adjusted where EIA adjusts).

| | |
|---|---|
| Shape | series ( family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (the file's UTC Time at End of Hour minus one hour). |
| Span | 2018-07-01T04:00:00Z to 2026-12-11T07:00:00Z (PT1H) |
| Rows | 5,087,507 in the staged file; 5,077,427 in coverage.csv; 5,087,507 in the Redivis draft |
| Checked | draft = file; file 5,087,507 rows against coverage 5,077,427 (coverage's run 2026-12-05T19:10:39Z, to 2026-12-05T07:00:00Z; the file's run 2026-12-11T18:42:26Z, to 2026-12-11T07:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-18T00:22:46Z to 2026-12-11T18:38:04Z (each row's retrieved_at); header: Retrieved: 20261211T184226Z (UTC) by warehouse/connectors/eia930_ba_wind_solar_hourly.py, from the saved six-month files: |
| Revisions | A snapshot, rebuilt whole from the saved six-month files each run; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), EIA-930 six-month files (Hourly Electric Grid Monitor), https://www.eia.gov/electricity/gridmonitor/about |
| License | public (U.S. Energy Information Administration). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | n/a |

## Cite

EIA. Via the Energy Research Warehouse (ERW), table `eia930_ba_wind_solar_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. for example eia930:AECI, eia930:AVA, eia930:AVRN; 49 distinct values (read 2026-11-27). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-27). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-07-01T04:00:00Z, latest 2026-11-26T07:00:00Z; more than 5000 distinct values (read 2026-11-27). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest -391, highest 40767; more than 5000 distinct values (read 2026-11-27). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-27). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-27). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:gridmonitor/sixMonthFiles (read 2026-11-27). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2018_Jul_Dec.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2019_Jan_Jun.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2019_Jul_Dec.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2020_Jan_Jun.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2020_Jul_Dec.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2021_Jan_Jun.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2021_Jul_Dec.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2022_Jan_Jun.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2022_Jul_Dec.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2023_Jan_Jun.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2023_Jul_Dec.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2024_Jan_Jun.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2024_Jul_Dec.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2025_Jan_Jun.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2025_Jul_Dec.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jan_Jun.csv, https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv (read 2026-11-27). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-18T00:22:46Z, 2026-11-18T00:25:21Z, 2026-11-18T00:25:25Z, 2026-11-18T00:25:34Z, 2026-11-18T00:25:43Z, 2026-11-18T00:25:49Z, 2026-11-18T00:25:56Z, 2026-11-18T00:26:01Z, 2026-11-18T00:26:06Z, 2026-11-18T00:26:12Z, 2026-11-18T00:26:19Z, 2026-11-18T00:26:20Z, 2026-11-18T00:26:29Z, 2026-11-26T18:41:27Z, 2026-11-26T18:41:28Z (read 2026-11-27). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2026-11-17T15:39:25Z, 2026-11-17T15:39:32Z, 2026-11-17T15:39:38Z, 2026-11-17T15:39:44Z, 2026-11-17T15:39:51Z, 2026-11-17T15:39:57Z, 2026-11-17T15:40:04Z, 2026-11-17T15:40:10Z, 2026-11-17T15:40:16Z, 2026-11-17T15:40:22Z, 2026-11-17T15:40:28Z, 2026-11-17T15:40:34Z, 2026-11-17T15:40:41Z, 2026-11-17T15:40:47Z, 2026-11-17T15:40:53Z, 2026-11-26T15:41:38Z, 2026-11-26T15:41:44Z (read 2026-11-27). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Type: text. for example aeci, ava, avrn; 49 distinct values (read 2026-11-27). |
| `x_file` | The six-month file the hour was read from (2025_Jul_Dec and so on) | none | Type: text. values: 2018_Jul_Dec, 2019_Jan_Jun, 2019_Jul_Dec, 2020_Jan_Jun, 2020_Jul_Dec, 2021_Jan_Jun, 2021_Jul_Dec, 2022_Jan_Jun, 2022_Jul_Dec, 2023_Jan_Jun, 2023_Jul_Dec, 2024_Jan_Jun, 2024_Jul_Dec, 2025_Jan_Jun, 2025_Jul_Dec, 2026_Jan_Jun, 2026_Jul_Dec (read 2026-11-27). An empty cell: never blank. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `net_generation_solar_mw` | not labelled in the codebook yet | MW | 2,976,983 |
| `net_generation_wind_mw` | not labelled in the codebook yet | MW | 2,110,524 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_ba_wind_solar_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
