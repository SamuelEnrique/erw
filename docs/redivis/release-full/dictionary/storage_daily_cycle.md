# `storage_daily_cycle`

One balancing authority's value of one measure of its batteries' charging and discharging on one complete local day.

| | |
|---|---|
| Shape | series (storage family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the local day at 00:00:00Z (freq P1D): ERCO and SWPP America/Chicago, MISO EST, ISNE and US48 America/New_York, CISO America/Los_Angeles; only days that ended at least 48 hours before the area's newest hour held. |
| Span | 2024-11-01T00:00:00Z to 2026-12-10T00:00:00Z (P1D) |
| Rows | 15,735 in the staged file; 15,735 in coverage.csv; 15,735 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-09-29T12:39:27Z to 2026-12-11T15:03:11Z (each row's retrieved_at); header: Retrieved: 20261211T150311Z (UTC) by warehouse/derived/storage_daily_cycle.py |
| Revisions | Rewritten whole by each run of the builder; vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | MWh; hour; ratio |
| Publishers | CAISO; EIA |
| Source | Energy Research Warehouse (ERW), derived from California ISO, Battery storage daily cycle, CAISO rows, from CAISO Today's Outlook (caiso_battery_storage; docs/methods/storage.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage.md#caiso; Energy Research Warehouse (ERW), derived, Battery storage daily cycle (docs/methods/storage.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage.md |
| License | public (CAISO; EIA: may be public; docs/licenses.md). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage.md |

## Cite

Energy Research Warehouse (ERW), derived; Energy Research Warehouse (ERW), derived from California ISO. Battery storage daily cycle (docs/methods/storage.md); Battery storage daily cycle, CAISO rows, from CAISO Today's Outlook (caiso_battery_storage; docs/methods/storage.md). Via the Energy Research Warehouse (ERW), table `storage_daily_cycle`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia930:<BA> from EIA-930; caiso:ISO for CAISO's own data. Type: text. values: caiso:ISO, eia930:ERCO, eia930:ISNE, eia930:MISO, eia930:SWPP, eia930:US48 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2024-11-01T00:00:00Z, latest 2026-11-15T00:00:00Z; 745 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 65097.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, hour, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US, US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-AR,US-IL,US-IN,US-IA,US-KY,US-LA,US-MI,US-MN,US-MS,US-MO,US-MT,US-ND,US-SD,US-TX,US-WI, US-CA, US-CT,US-MA,US-ME,US-NH,US-RI,US-VT, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:storage_daily_cycle, erw:storage_daily_cycle_caiso (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage.md, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage.md#caiso (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T23:43:39Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `ba` | The balancing authority (the grid operator of an area) in EIA's code, lowercase (ciso, erco, us48) | none | Here: ciso on the caiso:ISO rows. Type: text. values: ciso, erco, isne, miso, swpp, us48 (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `mwh_charged` | Sum of the negative hourly battery net generation over the day, as a positive number (charging) | MWh | 3,749 |
| `mwh_discharged` | Sum of the positive hourly battery net generation over the day (discharging) | MWh | 3,749 |
| `peak_charge_hour` | The local hour (0 to 23, its start) of the day's largest charge | hour | 2,259 |
| `peak_discharge_hour` | The local hour (0 to 23, its start) of the day's largest discharge; the earliest on a tie | hour | 3,719 |
| `round_trip_ratio` | mwh_discharged over mwh_charged, a ratio of the day's energies as reported, not a measured efficiency | ratio | 2,259 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/storage_daily_cycle.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
