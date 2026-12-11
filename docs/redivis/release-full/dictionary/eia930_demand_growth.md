# `eia930_demand_growth`

One area's (seven ISO balancing authorities and the Lower 48) value of one demand measure for one local year, its months or its hours, from 2019.

| | |
|---|---|
| Shape | series (eia930 family; tier derived) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the local year written as midnight UTC, a label (freq P1Y); months and hours of the day are the area's local time; x_at is a peak hour's start, UTC. |
| Span | 2019-01-01T00:00:00Z to 2026-01-01T00:00:00Z (P1Y) |
| Rows | 24,147 in the staged file; 24,147 in coverage.csv; 24,147 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-04T17:15:46Z to 2026-12-03T16:39:26Z (each row's retrieved_at); header: Retrieved: 20261203T163926Z (UTC) by warehouse/derived/demand_growth.py |
| Revisions | Rebuilt whole by each run of the builder from the newest EIA workbooks; vintage is blank. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261203T165327Z-github (2026-12-03T16:53:27Z) |
| Units | MW; count; pct |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Demand growth since 2019: annual and peak demand from EIA-930 hourly demand (docs/methods/demand_growth.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/demand_growth.md |
| License | public (EIA publications are in the public domain) ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_demand_growth.md |

## Cite

Energy Research Warehouse (ERW), derived. Demand growth since 2019: annual and peak demand from EIA-930 hourly demand (docs/methods/demand_growth.md). Via the Energy Research Warehouse (ERW), table `eia930_demand_growth`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<area> (CISO, ERCO, ISNE, MISO, NYIS, PJM, SWPP, US48). Type: text. values: eia930:CISO, eia930:ERCO, eia930:ISNE, eia930:MISO, eia930:NYIS, eia930:PJM, eia930:SWPP, eia930:US48 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z, 2026-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -5282.0, highest 694899.5; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-TX (ERCO), US-CA (CISO), US-NY (NYIS), US for the other five. Type: text. values: US, US-CA, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:demand_growth (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/demand_growth.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-04T17:15:46Z, 2026-10-21T08:07:02Z, 2026-11-06T00:25:59Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_at` | The peak hour's start, UTC | none | Type: utc time. earliest 2019-07-19T20:00:00Z, latest 2026-09-10T00:00:00Z; 50 distinct values (read 2026-11-20). An empty cell: Empty on every row but peak_demand_mw and ytd_peak_demand_mw. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `avg_demand_growth_since_2019_mw` | not labelled in the codebook yet | MW | 8 |
| `avg_demand_growth_since_2019_pct` | Growth of the year's mean demand since 2019, percent | pct | 48 |
| `avg_demand_growth_yoy_pct` | Growth of the year's mean demand on the year before, percent | pct | 48 |
| `avg_demand_mw` | Mean hourly demand over the local year's used hours (a year written when at least 95 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_h00` | Mean demand of local hour 00:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h01` | Mean demand of local hour 01:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h02` | Mean demand of local hour 02:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h03` | Mean demand of local hour 03:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h04` | Mean demand of local hour 04:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h05` | Mean demand of local hour 05:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h06` | Mean demand of local hour 06:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h07` | Mean demand of local hour 07:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h08` | Mean demand of local hour 08:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h09` | Mean demand of local hour 09:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h10` | Mean demand of local hour 10:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h11` | Mean demand of local hour 11:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h12` | Mean demand of local hour 12:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h13` | Mean demand of local hour 13:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h14` | Mean demand of local hour 14:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h15` | Mean demand of local hour 15:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h16` | Mean demand of local hour 16:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h17` | Mean demand of local hour 17:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h18` | Mean demand of local hour 18:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h19` | Mean demand of local hour 19:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h20` | Mean demand of local hour 20:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h21` | Mean demand of local hour 21:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h22` | Mean demand of local hour 22:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_h23` | Mean demand of local hour 23:00 (its start) over the year | MW | 56 |
| `avg_demand_mw_m01` | Mean demand of January, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m01_h00` | Mean demand of local hour 00:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h01` | Mean demand of local hour 01:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h02` | Mean demand of local hour 02:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h03` | Mean demand of local hour 03:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h04` | Mean demand of local hour 04:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h05` | Mean demand of local hour 05:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h06` | Mean demand of local hour 06:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h07` | Mean demand of local hour 07:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h08` | Mean demand of local hour 08:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h09` | Mean demand of local hour 09:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h10` | Mean demand of local hour 10:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h11` | Mean demand of local hour 11:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h12` | Mean demand of local hour 12:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h13` | Mean demand of local hour 13:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h14` | Mean demand of local hour 14:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h15` | Mean demand of local hour 15:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h16` | Mean demand of local hour 16:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h17` | Mean demand of local hour 17:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h18` | Mean demand of local hour 18:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h19` | Mean demand of local hour 19:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h20` | Mean demand of local hour 20:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h21` | Mean demand of local hour 21:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h22` | Mean demand of local hour 22:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m01_h23` | Mean demand of local hour 23:00 in January over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02` | Mean demand of February, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m02_h00` | Mean demand of local hour 00:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h01` | Mean demand of local hour 01:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h02` | Mean demand of local hour 02:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h03` | Mean demand of local hour 03:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h04` | Mean demand of local hour 04:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h05` | Mean demand of local hour 05:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h06` | Mean demand of local hour 06:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h07` | Mean demand of local hour 07:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h08` | Mean demand of local hour 08:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h09` | Mean demand of local hour 09:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h10` | Mean demand of local hour 10:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h11` | Mean demand of local hour 11:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h12` | Mean demand of local hour 12:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h13` | Mean demand of local hour 13:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h14` | Mean demand of local hour 14:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h15` | Mean demand of local hour 15:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h16` | Mean demand of local hour 16:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h17` | Mean demand of local hour 17:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h18` | Mean demand of local hour 18:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h19` | Mean demand of local hour 19:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h20` | Mean demand of local hour 20:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h21` | Mean demand of local hour 21:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h22` | Mean demand of local hour 22:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m02_h23` | Mean demand of local hour 23:00 in February over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03` | Mean demand of March, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m03_h00` | Mean demand of local hour 00:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h01` | Mean demand of local hour 01:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h02` | Mean demand of local hour 02:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h03` | Mean demand of local hour 03:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h04` | Mean demand of local hour 04:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h05` | Mean demand of local hour 05:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h06` | Mean demand of local hour 06:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h07` | Mean demand of local hour 07:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h08` | Mean demand of local hour 08:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h09` | Mean demand of local hour 09:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h10` | Mean demand of local hour 10:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h11` | Mean demand of local hour 11:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h12` | Mean demand of local hour 12:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h13` | Mean demand of local hour 13:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h14` | Mean demand of local hour 14:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h15` | Mean demand of local hour 15:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h16` | Mean demand of local hour 16:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h17` | Mean demand of local hour 17:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h18` | Mean demand of local hour 18:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h19` | Mean demand of local hour 19:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h20` | Mean demand of local hour 20:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h21` | Mean demand of local hour 21:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h22` | Mean demand of local hour 22:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m03_h23` | Mean demand of local hour 23:00 in March over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04` | Mean demand of April, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m04_h00` | Mean demand of local hour 00:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h01` | Mean demand of local hour 01:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h02` | Mean demand of local hour 02:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h03` | Mean demand of local hour 03:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h04` | Mean demand of local hour 04:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h05` | Mean demand of local hour 05:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h06` | Mean demand of local hour 06:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h07` | Mean demand of local hour 07:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h08` | Mean demand of local hour 08:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h09` | Mean demand of local hour 09:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h10` | Mean demand of local hour 10:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h11` | Mean demand of local hour 11:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h12` | Mean demand of local hour 12:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h13` | Mean demand of local hour 13:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h14` | Mean demand of local hour 14:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h15` | Mean demand of local hour 15:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h16` | Mean demand of local hour 16:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h17` | Mean demand of local hour 17:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h18` | Mean demand of local hour 18:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h19` | Mean demand of local hour 19:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h20` | Mean demand of local hour 20:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h21` | Mean demand of local hour 21:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h22` | Mean demand of local hour 22:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m04_h23` | Mean demand of local hour 23:00 in April over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05` | Mean demand of May, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m05_h00` | Mean demand of local hour 00:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h01` | Mean demand of local hour 01:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h02` | Mean demand of local hour 02:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h03` | Mean demand of local hour 03:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h04` | Mean demand of local hour 04:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h05` | Mean demand of local hour 05:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h06` | Mean demand of local hour 06:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h07` | Mean demand of local hour 07:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h08` | Mean demand of local hour 08:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h09` | Mean demand of local hour 09:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h10` | Mean demand of local hour 10:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h11` | Mean demand of local hour 11:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h12` | Mean demand of local hour 12:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h13` | Mean demand of local hour 13:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h14` | Mean demand of local hour 14:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h15` | Mean demand of local hour 15:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h16` | Mean demand of local hour 16:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h17` | Mean demand of local hour 17:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h18` | Mean demand of local hour 18:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h19` | Mean demand of local hour 19:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h20` | Mean demand of local hour 20:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h21` | Mean demand of local hour 21:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h22` | Mean demand of local hour 22:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m05_h23` | Mean demand of local hour 23:00 in May over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06` | Mean demand of June, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m06_h00` | Mean demand of local hour 00:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h01` | Mean demand of local hour 01:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h02` | Mean demand of local hour 02:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h03` | Mean demand of local hour 03:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h04` | Mean demand of local hour 04:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h05` | Mean demand of local hour 05:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h06` | Mean demand of local hour 06:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h07` | Mean demand of local hour 07:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h08` | Mean demand of local hour 08:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h09` | Mean demand of local hour 09:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h10` | Mean demand of local hour 10:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h11` | Mean demand of local hour 11:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h12` | Mean demand of local hour 12:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h13` | Mean demand of local hour 13:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h14` | Mean demand of local hour 14:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h15` | Mean demand of local hour 15:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h16` | Mean demand of local hour 16:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h17` | Mean demand of local hour 17:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h18` | Mean demand of local hour 18:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h19` | Mean demand of local hour 19:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h20` | Mean demand of local hour 20:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h21` | Mean demand of local hour 21:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h22` | Mean demand of local hour 22:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m06_h23` | Mean demand of local hour 23:00 in June over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07` | Mean demand of July, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m07_h00` | Mean demand of local hour 00:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h01` | Mean demand of local hour 01:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h02` | Mean demand of local hour 02:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h03` | Mean demand of local hour 03:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h04` | Mean demand of local hour 04:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h05` | Mean demand of local hour 05:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h06` | Mean demand of local hour 06:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h07` | Mean demand of local hour 07:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h08` | Mean demand of local hour 08:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h09` | Mean demand of local hour 09:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h10` | Mean demand of local hour 10:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h11` | Mean demand of local hour 11:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h12` | Mean demand of local hour 12:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h13` | Mean demand of local hour 13:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h14` | Mean demand of local hour 14:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h15` | Mean demand of local hour 15:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h16` | Mean demand of local hour 16:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h17` | Mean demand of local hour 17:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h18` | Mean demand of local hour 18:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h19` | Mean demand of local hour 19:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h20` | Mean demand of local hour 20:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h21` | Mean demand of local hour 21:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h22` | Mean demand of local hour 22:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m07_h23` | Mean demand of local hour 23:00 in July over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08` | Mean demand of August, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m08_h00` | Mean demand of local hour 00:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h01` | Mean demand of local hour 01:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h02` | Mean demand of local hour 02:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h03` | Mean demand of local hour 03:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h04` | Mean demand of local hour 04:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h05` | Mean demand of local hour 05:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h06` | Mean demand of local hour 06:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h07` | Mean demand of local hour 07:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h08` | Mean demand of local hour 08:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h09` | Mean demand of local hour 09:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h10` | Mean demand of local hour 10:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h11` | Mean demand of local hour 11:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h12` | Mean demand of local hour 12:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h13` | Mean demand of local hour 13:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h14` | Mean demand of local hour 14:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h15` | Mean demand of local hour 15:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h16` | Mean demand of local hour 16:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h17` | Mean demand of local hour 17:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h18` | Mean demand of local hour 18:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h19` | Mean demand of local hour 19:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h20` | Mean demand of local hour 20:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h21` | Mean demand of local hour 21:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h22` | Mean demand of local hour 22:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m08_h23` | Mean demand of local hour 23:00 in August over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09` | Mean demand of September, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m09_h00` | Mean demand of local hour 00:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h01` | Mean demand of local hour 01:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h02` | Mean demand of local hour 02:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h03` | Mean demand of local hour 03:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h04` | Mean demand of local hour 04:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h05` | Mean demand of local hour 05:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h06` | Mean demand of local hour 06:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h07` | Mean demand of local hour 07:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h08` | Mean demand of local hour 08:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h09` | Mean demand of local hour 09:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h10` | Mean demand of local hour 10:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h11` | Mean demand of local hour 11:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h12` | Mean demand of local hour 12:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h13` | Mean demand of local hour 13:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h14` | Mean demand of local hour 14:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h15` | Mean demand of local hour 15:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h16` | Mean demand of local hour 16:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h17` | Mean demand of local hour 17:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h18` | Mean demand of local hour 18:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h19` | Mean demand of local hour 19:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h20` | Mean demand of local hour 20:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h21` | Mean demand of local hour 21:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h22` | Mean demand of local hour 22:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m09_h23` | Mean demand of local hour 23:00 in September over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10` | Mean demand of October, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m10_h00` | Mean demand of local hour 00:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h01` | Mean demand of local hour 01:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h02` | Mean demand of local hour 02:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h03` | Mean demand of local hour 03:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h04` | Mean demand of local hour 04:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h05` | Mean demand of local hour 05:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h06` | Mean demand of local hour 06:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h07` | Mean demand of local hour 07:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h08` | Mean demand of local hour 08:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h09` | Mean demand of local hour 09:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h10` | Mean demand of local hour 10:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h11` | Mean demand of local hour 11:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h12` | Mean demand of local hour 12:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h13` | Mean demand of local hour 13:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h14` | Mean demand of local hour 14:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h15` | Mean demand of local hour 15:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h16` | Mean demand of local hour 16:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h17` | Mean demand of local hour 17:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h18` | Mean demand of local hour 18:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h19` | Mean demand of local hour 19:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h20` | Mean demand of local hour 20:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h21` | Mean demand of local hour 21:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h22` | Mean demand of local hour 22:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m10_h23` | Mean demand of local hour 23:00 in October over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11` | Mean demand of November, local time (written when at least 95 percent of its hours are used) | MW | 64 |
| `avg_demand_mw_m11_h00` | Mean demand of local hour 00:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h01` | Mean demand of local hour 01:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h02` | Mean demand of local hour 02:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h03` | Mean demand of local hour 03:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h04` | Mean demand of local hour 04:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h05` | Mean demand of local hour 05:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h06` | Mean demand of local hour 06:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h07` | Mean demand of local hour 07:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h08` | Mean demand of local hour 08:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h09` | Mean demand of local hour 09:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h10` | Mean demand of local hour 10:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h11` | Mean demand of local hour 11:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h12` | Mean demand of local hour 12:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h13` | Mean demand of local hour 13:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h14` | Mean demand of local hour 14:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h15` | Mean demand of local hour 15:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h16` | Mean demand of local hour 16:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h17` | Mean demand of local hour 17:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h18` | Mean demand of local hour 18:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h19` | Mean demand of local hour 19:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h20` | Mean demand of local hour 20:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h21` | Mean demand of local hour 21:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h22` | Mean demand of local hour 22:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m11_h23` | Mean demand of local hour 23:00 in November over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12` | Mean demand of December, local time (written when at least 95 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h00` | Mean demand of local hour 00:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h01` | Mean demand of local hour 01:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h02` | Mean demand of local hour 02:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h03` | Mean demand of local hour 03:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h04` | Mean demand of local hour 04:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h05` | Mean demand of local hour 05:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h06` | Mean demand of local hour 06:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h07` | Mean demand of local hour 07:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h08` | Mean demand of local hour 08:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h09` | Mean demand of local hour 09:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h10` | Mean demand of local hour 10:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h11` | Mean demand of local hour 11:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h12` | Mean demand of local hour 12:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h13` | Mean demand of local hour 13:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h14` | Mean demand of local hour 14:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h15` | Mean demand of local hour 15:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h16` | Mean demand of local hour 16:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h17` | Mean demand of local hour 17:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h18` | Mean demand of local hour 18:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h19` | Mean demand of local hour 19:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h20` | Mean demand of local hour 20:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h21` | Mean demand of local hour 21:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h22` | Mean demand of local hour 22:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `avg_demand_mw_m12_h23` | Mean demand of local hour 23:00 in December over the year (a cell written when at least 90 percent of its hours are used) | MW | 56 |
| `growth_mw_h00` | Change of the mean demand of local hour 00:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h01` | Change of the mean demand of local hour 01:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h02` | Change of the mean demand of local hour 02:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h03` | Change of the mean demand of local hour 03:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h04` | Change of the mean demand of local hour 04:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h05` | Change of the mean demand of local hour 05:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h06` | Change of the mean demand of local hour 06:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h07` | Change of the mean demand of local hour 07:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h08` | Change of the mean demand of local hour 08:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h09` | Change of the mean demand of local hour 09:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h10` | Change of the mean demand of local hour 10:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h11` | Change of the mean demand of local hour 11:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h12` | Change of the mean demand of local hour 12:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h13` | Change of the mean demand of local hour 13:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h14` | Change of the mean demand of local hour 14:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h15` | Change of the mean demand of local hour 15:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h16` | Change of the mean demand of local hour 16:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h17` | Change of the mean demand of local hour 17:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h18` | Change of the mean demand of local hour 18:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h19` | Change of the mean demand of local hour 19:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h20` | Change of the mean demand of local hour 20:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h21` | Change of the mean demand of local hour 21:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h22` | Change of the mean demand of local hour 22:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_h23` | Change of the mean demand of local hour 23:00 from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01` | Change of the mean demand of January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h00` | Change of the mean demand of local hour 00:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h01` | Change of the mean demand of local hour 01:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h02` | Change of the mean demand of local hour 02:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h03` | Change of the mean demand of local hour 03:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h04` | Change of the mean demand of local hour 04:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h05` | Change of the mean demand of local hour 05:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h06` | Change of the mean demand of local hour 06:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h07` | Change of the mean demand of local hour 07:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h08` | Change of the mean demand of local hour 08:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h09` | Change of the mean demand of local hour 09:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h10` | Change of the mean demand of local hour 10:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h11` | Change of the mean demand of local hour 11:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h12` | Change of the mean demand of local hour 12:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h13` | Change of the mean demand of local hour 13:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h14` | Change of the mean demand of local hour 14:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h15` | Change of the mean demand of local hour 15:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h16` | Change of the mean demand of local hour 16:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h17` | Change of the mean demand of local hour 17:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h18` | Change of the mean demand of local hour 18:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h19` | Change of the mean demand of local hour 19:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h20` | Change of the mean demand of local hour 20:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h21` | Change of the mean demand of local hour 21:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h22` | Change of the mean demand of local hour 22:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m01_h23` | Change of the mean demand of local hour 23:00 in January from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02` | Change of the mean demand of February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h00` | Change of the mean demand of local hour 00:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h01` | Change of the mean demand of local hour 01:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h02` | Change of the mean demand of local hour 02:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h03` | Change of the mean demand of local hour 03:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h04` | Change of the mean demand of local hour 04:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h05` | Change of the mean demand of local hour 05:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h06` | Change of the mean demand of local hour 06:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h07` | Change of the mean demand of local hour 07:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h08` | Change of the mean demand of local hour 08:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h09` | Change of the mean demand of local hour 09:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h10` | Change of the mean demand of local hour 10:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h11` | Change of the mean demand of local hour 11:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h12` | Change of the mean demand of local hour 12:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h13` | Change of the mean demand of local hour 13:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h14` | Change of the mean demand of local hour 14:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h15` | Change of the mean demand of local hour 15:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h16` | Change of the mean demand of local hour 16:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h17` | Change of the mean demand of local hour 17:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h18` | Change of the mean demand of local hour 18:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h19` | Change of the mean demand of local hour 19:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h20` | Change of the mean demand of local hour 20:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h21` | Change of the mean demand of local hour 21:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h22` | Change of the mean demand of local hour 22:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m02_h23` | Change of the mean demand of local hour 23:00 in February from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03` | Change of the mean demand of March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h00` | Change of the mean demand of local hour 00:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h01` | Change of the mean demand of local hour 01:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h02` | Change of the mean demand of local hour 02:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h03` | Change of the mean demand of local hour 03:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h04` | Change of the mean demand of local hour 04:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h05` | Change of the mean demand of local hour 05:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h06` | Change of the mean demand of local hour 06:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h07` | Change of the mean demand of local hour 07:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h08` | Change of the mean demand of local hour 08:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h09` | Change of the mean demand of local hour 09:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h10` | Change of the mean demand of local hour 10:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h11` | Change of the mean demand of local hour 11:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h12` | Change of the mean demand of local hour 12:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h13` | Change of the mean demand of local hour 13:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h14` | Change of the mean demand of local hour 14:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h15` | Change of the mean demand of local hour 15:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h16` | Change of the mean demand of local hour 16:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h17` | Change of the mean demand of local hour 17:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h18` | Change of the mean demand of local hour 18:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h19` | Change of the mean demand of local hour 19:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h20` | Change of the mean demand of local hour 20:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h21` | Change of the mean demand of local hour 21:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h22` | Change of the mean demand of local hour 22:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m03_h23` | Change of the mean demand of local hour 23:00 in March from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04` | Change of the mean demand of April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h00` | Change of the mean demand of local hour 00:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h01` | Change of the mean demand of local hour 01:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h02` | Change of the mean demand of local hour 02:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h03` | Change of the mean demand of local hour 03:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h04` | Change of the mean demand of local hour 04:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h05` | Change of the mean demand of local hour 05:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h06` | Change of the mean demand of local hour 06:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h07` | Change of the mean demand of local hour 07:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h08` | Change of the mean demand of local hour 08:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h09` | Change of the mean demand of local hour 09:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h10` | Change of the mean demand of local hour 10:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h11` | Change of the mean demand of local hour 11:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h12` | Change of the mean demand of local hour 12:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h13` | Change of the mean demand of local hour 13:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h14` | Change of the mean demand of local hour 14:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h15` | Change of the mean demand of local hour 15:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h16` | Change of the mean demand of local hour 16:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h17` | Change of the mean demand of local hour 17:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h18` | Change of the mean demand of local hour 18:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h19` | Change of the mean demand of local hour 19:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h20` | Change of the mean demand of local hour 20:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h21` | Change of the mean demand of local hour 21:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h22` | Change of the mean demand of local hour 22:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m04_h23` | Change of the mean demand of local hour 23:00 in April from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05` | Change of the mean demand of May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h00` | Change of the mean demand of local hour 00:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h01` | Change of the mean demand of local hour 01:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h02` | Change of the mean demand of local hour 02:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h03` | Change of the mean demand of local hour 03:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h04` | Change of the mean demand of local hour 04:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h05` | Change of the mean demand of local hour 05:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h06` | Change of the mean demand of local hour 06:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h07` | Change of the mean demand of local hour 07:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h08` | Change of the mean demand of local hour 08:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h09` | Change of the mean demand of local hour 09:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h10` | Change of the mean demand of local hour 10:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h11` | Change of the mean demand of local hour 11:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h12` | Change of the mean demand of local hour 12:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h13` | Change of the mean demand of local hour 13:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h14` | Change of the mean demand of local hour 14:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h15` | Change of the mean demand of local hour 15:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h16` | Change of the mean demand of local hour 16:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h17` | Change of the mean demand of local hour 17:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h18` | Change of the mean demand of local hour 18:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h19` | Change of the mean demand of local hour 19:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h20` | Change of the mean demand of local hour 20:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h21` | Change of the mean demand of local hour 21:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h22` | Change of the mean demand of local hour 22:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m05_h23` | Change of the mean demand of local hour 23:00 in May from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06` | Change of the mean demand of June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h00` | Change of the mean demand of local hour 00:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h01` | Change of the mean demand of local hour 01:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h02` | Change of the mean demand of local hour 02:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h03` | Change of the mean demand of local hour 03:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h04` | Change of the mean demand of local hour 04:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h05` | Change of the mean demand of local hour 05:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h06` | Change of the mean demand of local hour 06:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h07` | Change of the mean demand of local hour 07:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h08` | Change of the mean demand of local hour 08:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h09` | Change of the mean demand of local hour 09:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h10` | Change of the mean demand of local hour 10:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h11` | Change of the mean demand of local hour 11:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h12` | Change of the mean demand of local hour 12:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h13` | Change of the mean demand of local hour 13:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h14` | Change of the mean demand of local hour 14:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h15` | Change of the mean demand of local hour 15:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h16` | Change of the mean demand of local hour 16:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h17` | Change of the mean demand of local hour 17:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h18` | Change of the mean demand of local hour 18:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h19` | Change of the mean demand of local hour 19:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h20` | Change of the mean demand of local hour 20:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h21` | Change of the mean demand of local hour 21:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h22` | Change of the mean demand of local hour 22:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m06_h23` | Change of the mean demand of local hour 23:00 in June from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07` | Change of the mean demand of July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h00` | Change of the mean demand of local hour 00:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h01` | Change of the mean demand of local hour 01:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h02` | Change of the mean demand of local hour 02:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h03` | Change of the mean demand of local hour 03:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h04` | Change of the mean demand of local hour 04:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h05` | Change of the mean demand of local hour 05:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h06` | Change of the mean demand of local hour 06:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h07` | Change of the mean demand of local hour 07:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h08` | Change of the mean demand of local hour 08:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h09` | Change of the mean demand of local hour 09:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h10` | Change of the mean demand of local hour 10:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h11` | Change of the mean demand of local hour 11:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h12` | Change of the mean demand of local hour 12:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h13` | Change of the mean demand of local hour 13:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h14` | Change of the mean demand of local hour 14:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h15` | Change of the mean demand of local hour 15:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h16` | Change of the mean demand of local hour 16:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h17` | Change of the mean demand of local hour 17:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h18` | Change of the mean demand of local hour 18:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h19` | Change of the mean demand of local hour 19:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h20` | Change of the mean demand of local hour 20:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h21` | Change of the mean demand of local hour 21:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h22` | Change of the mean demand of local hour 22:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m07_h23` | Change of the mean demand of local hour 23:00 in July from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08` | Change of the mean demand of August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h00` | Change of the mean demand of local hour 00:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h01` | Change of the mean demand of local hour 01:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h02` | Change of the mean demand of local hour 02:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h03` | Change of the mean demand of local hour 03:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h04` | Change of the mean demand of local hour 04:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h05` | Change of the mean demand of local hour 05:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h06` | Change of the mean demand of local hour 06:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h07` | Change of the mean demand of local hour 07:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h08` | Change of the mean demand of local hour 08:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h09` | Change of the mean demand of local hour 09:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h10` | Change of the mean demand of local hour 10:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h11` | Change of the mean demand of local hour 11:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h12` | Change of the mean demand of local hour 12:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h13` | Change of the mean demand of local hour 13:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h14` | Change of the mean demand of local hour 14:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h15` | Change of the mean demand of local hour 15:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h16` | Change of the mean demand of local hour 16:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h17` | Change of the mean demand of local hour 17:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h18` | Change of the mean demand of local hour 18:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h19` | Change of the mean demand of local hour 19:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h20` | Change of the mean demand of local hour 20:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h21` | Change of the mean demand of local hour 21:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h22` | Change of the mean demand of local hour 22:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m08_h23` | Change of the mean demand of local hour 23:00 in August from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09` | Change of the mean demand of September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h00` | Change of the mean demand of local hour 00:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h01` | Change of the mean demand of local hour 01:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h02` | Change of the mean demand of local hour 02:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h03` | Change of the mean demand of local hour 03:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h04` | Change of the mean demand of local hour 04:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h05` | Change of the mean demand of local hour 05:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h06` | Change of the mean demand of local hour 06:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h07` | Change of the mean demand of local hour 07:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h08` | Change of the mean demand of local hour 08:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h09` | Change of the mean demand of local hour 09:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h10` | Change of the mean demand of local hour 10:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h11` | Change of the mean demand of local hour 11:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h12` | Change of the mean demand of local hour 12:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h13` | Change of the mean demand of local hour 13:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h14` | Change of the mean demand of local hour 14:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h15` | Change of the mean demand of local hour 15:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h16` | Change of the mean demand of local hour 16:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h17` | Change of the mean demand of local hour 17:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h18` | Change of the mean demand of local hour 18:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h19` | Change of the mean demand of local hour 19:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h20` | Change of the mean demand of local hour 20:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h21` | Change of the mean demand of local hour 21:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h22` | Change of the mean demand of local hour 22:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m09_h23` | Change of the mean demand of local hour 23:00 in September from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10` | Change of the mean demand of October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h00` | Change of the mean demand of local hour 00:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h01` | Change of the mean demand of local hour 01:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h02` | Change of the mean demand of local hour 02:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h03` | Change of the mean demand of local hour 03:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h04` | Change of the mean demand of local hour 04:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h05` | Change of the mean demand of local hour 05:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h06` | Change of the mean demand of local hour 06:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h07` | Change of the mean demand of local hour 07:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h08` | Change of the mean demand of local hour 08:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h09` | Change of the mean demand of local hour 09:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h10` | Change of the mean demand of local hour 10:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h11` | Change of the mean demand of local hour 11:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h12` | Change of the mean demand of local hour 12:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h13` | Change of the mean demand of local hour 13:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h14` | Change of the mean demand of local hour 14:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h15` | Change of the mean demand of local hour 15:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h16` | Change of the mean demand of local hour 16:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h17` | Change of the mean demand of local hour 17:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h18` | Change of the mean demand of local hour 18:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h19` | Change of the mean demand of local hour 19:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h20` | Change of the mean demand of local hour 20:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h21` | Change of the mean demand of local hour 21:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h22` | Change of the mean demand of local hour 22:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m10_h23` | Change of the mean demand of local hour 23:00 in October from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11` | Change of the mean demand of November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h00` | Change of the mean demand of local hour 00:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h01` | Change of the mean demand of local hour 01:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h02` | Change of the mean demand of local hour 02:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h03` | Change of the mean demand of local hour 03:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h04` | Change of the mean demand of local hour 04:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h05` | Change of the mean demand of local hour 05:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h06` | Change of the mean demand of local hour 06:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h07` | Change of the mean demand of local hour 07:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h08` | Change of the mean demand of local hour 08:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h09` | Change of the mean demand of local hour 09:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h10` | Change of the mean demand of local hour 10:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h11` | Change of the mean demand of local hour 11:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h12` | Change of the mean demand of local hour 12:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h13` | Change of the mean demand of local hour 13:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h14` | Change of the mean demand of local hour 14:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h15` | Change of the mean demand of local hour 15:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h16` | Change of the mean demand of local hour 16:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h17` | Change of the mean demand of local hour 17:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h18` | Change of the mean demand of local hour 18:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h19` | Change of the mean demand of local hour 19:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h20` | Change of the mean demand of local hour 20:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h21` | Change of the mean demand of local hour 21:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h22` | Change of the mean demand of local hour 22:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m11_h23` | Change of the mean demand of local hour 23:00 in November from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12` | Change of the mean demand of December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h00` | Change of the mean demand of local hour 00:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h01` | Change of the mean demand of local hour 01:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h02` | Change of the mean demand of local hour 02:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h03` | Change of the mean demand of local hour 03:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h04` | Change of the mean demand of local hour 04:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h05` | Change of the mean demand of local hour 05:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h06` | Change of the mean demand of local hour 06:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h07` | Change of the mean demand of local hour 07:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h08` | Change of the mean demand of local hour 08:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h09` | Change of the mean demand of local hour 09:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h10` | Change of the mean demand of local hour 10:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h11` | Change of the mean demand of local hour 11:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h12` | Change of the mean demand of local hour 12:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h13` | Change of the mean demand of local hour 13:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h14` | Change of the mean demand of local hour 14:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h15` | Change of the mean demand of local hour 15:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h16` | Change of the mean demand of local hour 16:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h17` | Change of the mean demand of local hour 17:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h18` | Change of the mean demand of local hour 18:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h19` | Change of the mean demand of local hour 19:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h20` | Change of the mean demand of local hour 20:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h21` | Change of the mean demand of local hour 21:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h22` | Change of the mean demand of local hour 22:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_mw_m12_h23` | Change of the mean demand of local hour 23:00 in December from 2019 to the last whole year, MW (on that year's row) | MW | 8 |
| `growth_pct_h00` | Change of the mean demand of local hour 00:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h01` | Change of the mean demand of local hour 01:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h02` | Change of the mean demand of local hour 02:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h03` | Change of the mean demand of local hour 03:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h04` | Change of the mean demand of local hour 04:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h05` | Change of the mean demand of local hour 05:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h06` | Change of the mean demand of local hour 06:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h07` | Change of the mean demand of local hour 07:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h08` | Change of the mean demand of local hour 08:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h09` | Change of the mean demand of local hour 09:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h10` | Change of the mean demand of local hour 10:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h11` | Change of the mean demand of local hour 11:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h12` | Change of the mean demand of local hour 12:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h13` | Change of the mean demand of local hour 13:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h14` | Change of the mean demand of local hour 14:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h15` | Change of the mean demand of local hour 15:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h16` | Change of the mean demand of local hour 16:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h17` | Change of the mean demand of local hour 17:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h18` | Change of the mean demand of local hour 18:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h19` | Change of the mean demand of local hour 19:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h20` | Change of the mean demand of local hour 20:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h21` | Change of the mean demand of local hour 21:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h22` | Change of the mean demand of local hour 22:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_h23` | Change of the mean demand of local hour 23:00 from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01` | Change of the mean demand of January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h00` | Change of the mean demand of local hour 00:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h01` | Change of the mean demand of local hour 01:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h02` | Change of the mean demand of local hour 02:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h03` | Change of the mean demand of local hour 03:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h04` | Change of the mean demand of local hour 04:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h05` | Change of the mean demand of local hour 05:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h06` | Change of the mean demand of local hour 06:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h07` | Change of the mean demand of local hour 07:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h08` | Change of the mean demand of local hour 08:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h09` | Change of the mean demand of local hour 09:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h10` | Change of the mean demand of local hour 10:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h11` | Change of the mean demand of local hour 11:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h12` | Change of the mean demand of local hour 12:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h13` | Change of the mean demand of local hour 13:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h14` | Change of the mean demand of local hour 14:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h15` | Change of the mean demand of local hour 15:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h16` | Change of the mean demand of local hour 16:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h17` | Change of the mean demand of local hour 17:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h18` | Change of the mean demand of local hour 18:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h19` | Change of the mean demand of local hour 19:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h20` | Change of the mean demand of local hour 20:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h21` | Change of the mean demand of local hour 21:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h22` | Change of the mean demand of local hour 22:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m01_h23` | Change of the mean demand of local hour 23:00 in January from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02` | Change of the mean demand of February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h00` | Change of the mean demand of local hour 00:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h01` | Change of the mean demand of local hour 01:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h02` | Change of the mean demand of local hour 02:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h03` | Change of the mean demand of local hour 03:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h04` | Change of the mean demand of local hour 04:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h05` | Change of the mean demand of local hour 05:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h06` | Change of the mean demand of local hour 06:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h07` | Change of the mean demand of local hour 07:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h08` | Change of the mean demand of local hour 08:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h09` | Change of the mean demand of local hour 09:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h10` | Change of the mean demand of local hour 10:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h11` | Change of the mean demand of local hour 11:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h12` | Change of the mean demand of local hour 12:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h13` | Change of the mean demand of local hour 13:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h14` | Change of the mean demand of local hour 14:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h15` | Change of the mean demand of local hour 15:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h16` | Change of the mean demand of local hour 16:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h17` | Change of the mean demand of local hour 17:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h18` | Change of the mean demand of local hour 18:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h19` | Change of the mean demand of local hour 19:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h20` | Change of the mean demand of local hour 20:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h21` | Change of the mean demand of local hour 21:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h22` | Change of the mean demand of local hour 22:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m02_h23` | Change of the mean demand of local hour 23:00 in February from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03` | Change of the mean demand of March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h00` | Change of the mean demand of local hour 00:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h01` | Change of the mean demand of local hour 01:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h02` | Change of the mean demand of local hour 02:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h03` | Change of the mean demand of local hour 03:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h04` | Change of the mean demand of local hour 04:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h05` | Change of the mean demand of local hour 05:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h06` | Change of the mean demand of local hour 06:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h07` | Change of the mean demand of local hour 07:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h08` | Change of the mean demand of local hour 08:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h09` | Change of the mean demand of local hour 09:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h10` | Change of the mean demand of local hour 10:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h11` | Change of the mean demand of local hour 11:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h12` | Change of the mean demand of local hour 12:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h13` | Change of the mean demand of local hour 13:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h14` | Change of the mean demand of local hour 14:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h15` | Change of the mean demand of local hour 15:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h16` | Change of the mean demand of local hour 16:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h17` | Change of the mean demand of local hour 17:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h18` | Change of the mean demand of local hour 18:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h19` | Change of the mean demand of local hour 19:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h20` | Change of the mean demand of local hour 20:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h21` | Change of the mean demand of local hour 21:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h22` | Change of the mean demand of local hour 22:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m03_h23` | Change of the mean demand of local hour 23:00 in March from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04` | Change of the mean demand of April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h00` | Change of the mean demand of local hour 00:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h01` | Change of the mean demand of local hour 01:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h02` | Change of the mean demand of local hour 02:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h03` | Change of the mean demand of local hour 03:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h04` | Change of the mean demand of local hour 04:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h05` | Change of the mean demand of local hour 05:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h06` | Change of the mean demand of local hour 06:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h07` | Change of the mean demand of local hour 07:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h08` | Change of the mean demand of local hour 08:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h09` | Change of the mean demand of local hour 09:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h10` | Change of the mean demand of local hour 10:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h11` | Change of the mean demand of local hour 11:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h12` | Change of the mean demand of local hour 12:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h13` | Change of the mean demand of local hour 13:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h14` | Change of the mean demand of local hour 14:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h15` | Change of the mean demand of local hour 15:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h16` | Change of the mean demand of local hour 16:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h17` | Change of the mean demand of local hour 17:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h18` | Change of the mean demand of local hour 18:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h19` | Change of the mean demand of local hour 19:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h20` | Change of the mean demand of local hour 20:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h21` | Change of the mean demand of local hour 21:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h22` | Change of the mean demand of local hour 22:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m04_h23` | Change of the mean demand of local hour 23:00 in April from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05` | Change of the mean demand of May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h00` | Change of the mean demand of local hour 00:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h01` | Change of the mean demand of local hour 01:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h02` | Change of the mean demand of local hour 02:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h03` | Change of the mean demand of local hour 03:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h04` | Change of the mean demand of local hour 04:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h05` | Change of the mean demand of local hour 05:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h06` | Change of the mean demand of local hour 06:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h07` | Change of the mean demand of local hour 07:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h08` | Change of the mean demand of local hour 08:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h09` | Change of the mean demand of local hour 09:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h10` | Change of the mean demand of local hour 10:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h11` | Change of the mean demand of local hour 11:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h12` | Change of the mean demand of local hour 12:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h13` | Change of the mean demand of local hour 13:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h14` | Change of the mean demand of local hour 14:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h15` | Change of the mean demand of local hour 15:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h16` | Change of the mean demand of local hour 16:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h17` | Change of the mean demand of local hour 17:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h18` | Change of the mean demand of local hour 18:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h19` | Change of the mean demand of local hour 19:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h20` | Change of the mean demand of local hour 20:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h21` | Change of the mean demand of local hour 21:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h22` | Change of the mean demand of local hour 22:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m05_h23` | Change of the mean demand of local hour 23:00 in May from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06` | Change of the mean demand of June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h00` | Change of the mean demand of local hour 00:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h01` | Change of the mean demand of local hour 01:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h02` | Change of the mean demand of local hour 02:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h03` | Change of the mean demand of local hour 03:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h04` | Change of the mean demand of local hour 04:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h05` | Change of the mean demand of local hour 05:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h06` | Change of the mean demand of local hour 06:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h07` | Change of the mean demand of local hour 07:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h08` | Change of the mean demand of local hour 08:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h09` | Change of the mean demand of local hour 09:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h10` | Change of the mean demand of local hour 10:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h11` | Change of the mean demand of local hour 11:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h12` | Change of the mean demand of local hour 12:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h13` | Change of the mean demand of local hour 13:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h14` | Change of the mean demand of local hour 14:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h15` | Change of the mean demand of local hour 15:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h16` | Change of the mean demand of local hour 16:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h17` | Change of the mean demand of local hour 17:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h18` | Change of the mean demand of local hour 18:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h19` | Change of the mean demand of local hour 19:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h20` | Change of the mean demand of local hour 20:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h21` | Change of the mean demand of local hour 21:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h22` | Change of the mean demand of local hour 22:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m06_h23` | Change of the mean demand of local hour 23:00 in June from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07` | Change of the mean demand of July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h00` | Change of the mean demand of local hour 00:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h01` | Change of the mean demand of local hour 01:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h02` | Change of the mean demand of local hour 02:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h03` | Change of the mean demand of local hour 03:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h04` | Change of the mean demand of local hour 04:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h05` | Change of the mean demand of local hour 05:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h06` | Change of the mean demand of local hour 06:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h07` | Change of the mean demand of local hour 07:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h08` | Change of the mean demand of local hour 08:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h09` | Change of the mean demand of local hour 09:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h10` | Change of the mean demand of local hour 10:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h11` | Change of the mean demand of local hour 11:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h12` | Change of the mean demand of local hour 12:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h13` | Change of the mean demand of local hour 13:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h14` | Change of the mean demand of local hour 14:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h15` | Change of the mean demand of local hour 15:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h16` | Change of the mean demand of local hour 16:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h17` | Change of the mean demand of local hour 17:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h18` | Change of the mean demand of local hour 18:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h19` | Change of the mean demand of local hour 19:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h20` | Change of the mean demand of local hour 20:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h21` | Change of the mean demand of local hour 21:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h22` | Change of the mean demand of local hour 22:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m07_h23` | Change of the mean demand of local hour 23:00 in July from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08` | Change of the mean demand of August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h00` | Change of the mean demand of local hour 00:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h01` | Change of the mean demand of local hour 01:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h02` | Change of the mean demand of local hour 02:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h03` | Change of the mean demand of local hour 03:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h04` | Change of the mean demand of local hour 04:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h05` | Change of the mean demand of local hour 05:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h06` | Change of the mean demand of local hour 06:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h07` | Change of the mean demand of local hour 07:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h08` | Change of the mean demand of local hour 08:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h09` | Change of the mean demand of local hour 09:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h10` | Change of the mean demand of local hour 10:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h11` | Change of the mean demand of local hour 11:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h12` | Change of the mean demand of local hour 12:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h13` | Change of the mean demand of local hour 13:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h14` | Change of the mean demand of local hour 14:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h15` | Change of the mean demand of local hour 15:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h16` | Change of the mean demand of local hour 16:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h17` | Change of the mean demand of local hour 17:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h18` | Change of the mean demand of local hour 18:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h19` | Change of the mean demand of local hour 19:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h20` | Change of the mean demand of local hour 20:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h21` | Change of the mean demand of local hour 21:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h22` | Change of the mean demand of local hour 22:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m08_h23` | Change of the mean demand of local hour 23:00 in August from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09` | Change of the mean demand of September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h00` | Change of the mean demand of local hour 00:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h01` | Change of the mean demand of local hour 01:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h02` | Change of the mean demand of local hour 02:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h03` | Change of the mean demand of local hour 03:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h04` | Change of the mean demand of local hour 04:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h05` | Change of the mean demand of local hour 05:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h06` | Change of the mean demand of local hour 06:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h07` | Change of the mean demand of local hour 07:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h08` | Change of the mean demand of local hour 08:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h09` | Change of the mean demand of local hour 09:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h10` | Change of the mean demand of local hour 10:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h11` | Change of the mean demand of local hour 11:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h12` | Change of the mean demand of local hour 12:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h13` | Change of the mean demand of local hour 13:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h14` | Change of the mean demand of local hour 14:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h15` | Change of the mean demand of local hour 15:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h16` | Change of the mean demand of local hour 16:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h17` | Change of the mean demand of local hour 17:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h18` | Change of the mean demand of local hour 18:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h19` | Change of the mean demand of local hour 19:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h20` | Change of the mean demand of local hour 20:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h21` | Change of the mean demand of local hour 21:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h22` | Change of the mean demand of local hour 22:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m09_h23` | Change of the mean demand of local hour 23:00 in September from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10` | Change of the mean demand of October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h00` | Change of the mean demand of local hour 00:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h01` | Change of the mean demand of local hour 01:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h02` | Change of the mean demand of local hour 02:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h03` | Change of the mean demand of local hour 03:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h04` | Change of the mean demand of local hour 04:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h05` | Change of the mean demand of local hour 05:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h06` | Change of the mean demand of local hour 06:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h07` | Change of the mean demand of local hour 07:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h08` | Change of the mean demand of local hour 08:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h09` | Change of the mean demand of local hour 09:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h10` | Change of the mean demand of local hour 10:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h11` | Change of the mean demand of local hour 11:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h12` | Change of the mean demand of local hour 12:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h13` | Change of the mean demand of local hour 13:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h14` | Change of the mean demand of local hour 14:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h15` | Change of the mean demand of local hour 15:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h16` | Change of the mean demand of local hour 16:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h17` | Change of the mean demand of local hour 17:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h18` | Change of the mean demand of local hour 18:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h19` | Change of the mean demand of local hour 19:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h20` | Change of the mean demand of local hour 20:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h21` | Change of the mean demand of local hour 21:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h22` | Change of the mean demand of local hour 22:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m10_h23` | Change of the mean demand of local hour 23:00 in October from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11` | Change of the mean demand of November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h00` | Change of the mean demand of local hour 00:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h01` | Change of the mean demand of local hour 01:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h02` | Change of the mean demand of local hour 02:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h03` | Change of the mean demand of local hour 03:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h04` | Change of the mean demand of local hour 04:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h05` | Change of the mean demand of local hour 05:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h06` | Change of the mean demand of local hour 06:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h07` | Change of the mean demand of local hour 07:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h08` | Change of the mean demand of local hour 08:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h09` | Change of the mean demand of local hour 09:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h10` | Change of the mean demand of local hour 10:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h11` | Change of the mean demand of local hour 11:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h12` | Change of the mean demand of local hour 12:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h13` | Change of the mean demand of local hour 13:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h14` | Change of the mean demand of local hour 14:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h15` | Change of the mean demand of local hour 15:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h16` | Change of the mean demand of local hour 16:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h17` | Change of the mean demand of local hour 17:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h18` | Change of the mean demand of local hour 18:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h19` | Change of the mean demand of local hour 19:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h20` | Change of the mean demand of local hour 20:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h21` | Change of the mean demand of local hour 21:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h22` | Change of the mean demand of local hour 22:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m11_h23` | Change of the mean demand of local hour 23:00 in November from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12` | Change of the mean demand of December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h00` | Change of the mean demand of local hour 00:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h01` | Change of the mean demand of local hour 01:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h02` | Change of the mean demand of local hour 02:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h03` | Change of the mean demand of local hour 03:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h04` | Change of the mean demand of local hour 04:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h05` | Change of the mean demand of local hour 05:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h06` | Change of the mean demand of local hour 06:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h07` | Change of the mean demand of local hour 07:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h08` | Change of the mean demand of local hour 08:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h09` | Change of the mean demand of local hour 09:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h10` | Change of the mean demand of local hour 10:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h11` | Change of the mean demand of local hour 11:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h12` | Change of the mean demand of local hour 12:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h13` | Change of the mean demand of local hour 13:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h14` | Change of the mean demand of local hour 14:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h15` | Change of the mean demand of local hour 15:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h16` | Change of the mean demand of local hour 16:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h17` | Change of the mean demand of local hour 17:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h18` | Change of the mean demand of local hour 18:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h19` | Change of the mean demand of local hour 19:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h20` | Change of the mean demand of local hour 20:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h21` | Change of the mean demand of local hour 21:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h22` | Change of the mean demand of local hour 22:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `growth_pct_m12_h23` | Change of the mean demand of local hour 23:00 in December from 2019 to the last whole year, percent (on that year's row) | pct | 8 |
| `hours_in_year` | Hours in the local year | count | 56 |
| `hours_used` | Hours of the local year's used | count | 56 |
| `peak_demand_growth_since_2019_mw` | not labelled in the codebook yet | MW | 7 |
| `peak_demand_growth_since_2019_pct` | Growth of the year's peak demand since 2019, percent | pct | 42 |
| `peak_demand_mw` | The year's highest used hour of demand (x_at its start); none for US48 | MW | 49 |
| `ytd_avg_demand_growth_since_2019_mw` | not labelled in the codebook yet | MW | 8 |
| `ytd_avg_demand_growth_since_2019_pct` | Growth of the year-to-date mean demand since the same months of 2019, percent | pct | 56 |
| `ytd_avg_demand_mw` | Mean demand over 1 January to the end of the newest year's last whole month, for every year | MW | 64 |
| `ytd_hours_in_window` | Hours in the year-to-date window | count | 64 |
| `ytd_hours_used` | Hours used in the year-to-date window | count | 64 |
| `ytd_peak_demand_growth_since_2019_pct` | Growth of the year-to-date peak since the same months of 2019, percent | pct | 49 |
| `ytd_peak_demand_mw` | The highest used hour over the same year-to-date window (x_at its start); none for US48 | MW | 56 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_demand_growth.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
