# `eia930_all_history`

One ISO balancing authority's hourly demand or net generation in one hour of the first half of 2018, from EIA's six-month file.

| | |
|---|---|
| Shape | series (eia930 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start (the file's UTC Time at End of Hour minus one hour). |
| Span | 2015-07-01T04:00:00Z to 2018-07-01T06:00:00Z (PT1H) |
| Rows | 4,593,954 in the staged file; 4,593,954 in coverage.csv; 4,593,954 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-27T10:26:08Z to 2026-11-27T10:31:44Z (each row's retrieved_at); header: Retrieved: 20261127T103143Z (UTC) by warehouse/connectors/eia930_history.py; file downloaded 2026-11-27T10:31:44Z |
| Revisions | Merged by key (entity, variable, ts_utc); vintage is the file's Last-Modified time, the same in every row of the one run. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), EIA-930 six-month files (Hourly Electric Grid Monitor), https://www.eia.gov/electricity/gridmonitor/about |
| License | public (U.S. Energy Information Administration). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia930_all_history.md |

## Cite

U.S. Energy Information Administration (EIA). EIA-930 six-month files (Hourly Electric Grid Monitor). Via the Energy Research Warehouse (ERW), table `eia930_all_history`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<BA>, the seven ISO balancing authorities. Type: text. values: eia930:CISO, eia930:ERCO, eia930:ISNE, eia930:MISO, eia930:NYIS, eia930:PJM, eia930:SWPP (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2018-01-01T05:00:00Z, latest 2018-07-01T06:00:00Z; 4346 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 6877, highest 150320; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-AR,US-IL,US-IN,US-IA,US-KY,US-LA,US-MI,US-MN,US-MS,US-MO,US-MT,US-ND,US-SD,US-TX,US-WI, US-CA, US-CT,US-MA,US-ME,US-NH,US-RI,US-VT, US-DE,US-DC,US-IL,US-IN,US-KY,US-MD,US-MI,US-NJ,US-NC,US-OH,US-PA,US-TN,US-VA,US-WV, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:gridmonitor/sixMonthFiles (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2018_Jan_Jun.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-01T03:48:41Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The six-month file's Last-Modified time. Type: utc time. values: 2026-09-30T14:39:43Z (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Type: text. values: ciso, erco, isne, miso, nyis, pjm, swpp (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand_forecast_mw` | not labelled in the codebook yet | MW | 1,436,020 |
| `demand_mw` | Hourly demand, the file's Adjusted column (EIA's published series), EIA's MWh per hour | MW | 1,454,709 |
| `net_generation_mw` | Hourly net generation, the file's Adjusted column (EIA's published series), EIA's MWh per hour | MW | 1,703,225 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia930_all_history.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
