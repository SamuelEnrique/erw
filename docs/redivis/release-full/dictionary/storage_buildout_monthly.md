# `storage_buildout_monthly`

One grid's (or the US's) value of one measure of the battery fleet, or of solar, at one month's end, rebuilt from one EIA-860M inventory.

| | |
|---|---|
| Shape | series (storage family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first of the month at 00:00:00Z, and the value is the fleet at that month's end (freq P1M); the planned rows stand at the inventory month only. |
| Span | 2015-01-01T00:00:00Z to 2026-10-01T00:00:00Z (P1M) |
| Rows | 21,535 in the staged file; 21,535 in coverage.csv; 21,535 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-03T08:00:34Z to 2026-11-25T15:07:41Z (each row's retrieved_at); header: Retrieved: 20261125T150739Z (UTC) by warehouse/derived/storage_buildout.py |
| Revisions | Merged by key (entity, variable, ts_utc), a run's rows replacing earlier rows with the same key and earlier rows otherwise kept; every month is rebuilt from the one inventory read, its month named in the header. vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261125T160125Z-github (2026-11-25T16:01:25Z) |
| Units | MW; MWh; MWh/MW; count |
| Publishers | EIA |
| Source | Energy Research Warehouse (ERW), derived, Storage build-out by grid and month (docs/methods/storage_buildout.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage_buildout.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage_buildout.md |

## Cite

Energy Research Warehouse (ERW), derived. Storage build-out by grid and month (docs/methods/storage_buildout.md). Via the Energy Research Warehouse (ERW), table `storage_buildout_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: iso:<caiso/ercot/isone/miso/nyiso/pjm/spp> by the generator's balancing authority in EIA-860M; us:outside_isos for every other code and no code; us:total for every unit. Type: text. values: iso:caiso, iso:ercot, iso:isone, iso:miso, iso:nyiso, iso:pjm, iso:spp, us:outside_isos, us:total (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 141 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 172181.6; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, MWh/MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:storage_buildout (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/storage_buildout.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-03T08:00:34Z, 2026-10-24T14:50:31Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `battery_mwh_per_solar_mw` | Operating battery MWh per MW of operating solar | MWh/MW | 1,278 |
| `battery_operating_mw` | Operating battery capacity, nameplate MW | MW | 1,278 |
| `battery_operating_mw_2to4h` | Operating battery MW of units of 2 to 4 hours | MW | 1,278 |
| `battery_operating_mw_4to6h` | Operating battery MW of units of 4 to 6 hours | MW | 1,278 |
| `battery_operating_mw_energy_not_reported` | Operating battery MW of units EIA gives no energy for (in no duration bucket) | MW | 1,278 |
| `battery_operating_mw_ge6h` | Operating battery MW of units of 6 hours and more | MW | 1,278 |
| `battery_operating_mw_lt2h` | Operating battery MW of units under 2 hours (MWh over MW) | MW | 1,278 |
| `battery_operating_mw_net_added_12m` | Operating battery MW less the value twelve months before (net of retirements) | MW | 1,170 |
| `battery_operating_mwh` | Operating battery energy capacity (EIA's Nameplate Energy Capacity) | MWh | 1,278 |
| `battery_operating_mwh_2to4h` | Operating battery MWh of units of 2 to 4 hours | MWh | 1,278 |
| `battery_operating_mwh_4to6h` | Operating battery MWh of units of 4 to 6 hours | MWh | 1,278 |
| `battery_operating_mwh_ge6h` | Operating battery MWh of units of 6 hours and more | MWh | 1,278 |
| `battery_operating_mwh_lt2h` | Operating battery MWh of units under 2 hours | MWh | 1,278 |
| `battery_operating_mwh_net_added_12m` | Operating battery MWh less the value twelve months before (net of retirements) | MWh | 1,170 |
| `battery_operating_mwh_per_mw` | Average battery duration: MWh over the MW of the units that report energy | MWh/MW | 1,222 |
| `battery_operating_units` | Operating battery units | count | 1,278 |
| `battery_planned_mw` | Planned battery capacity in the inventory month, nameplate MW | MW | 9 |
| `battery_planned_mw_online_2026` | Planned battery MW with EIA's planned operation date in 2026 | MW | 9 |
| `battery_planned_mw_online_2027` | Planned battery MW with EIA's planned operation date in 2027 | MW | 9 |
| `battery_planned_mw_online_2028` | Planned battery MW with EIA's planned operation date in 2028 | MW | 9 |
| `battery_planned_mw_online_2029` | Planned battery MW with EIA's planned operation date in 2029 | MW | 9 |
| `battery_planned_mw_online_2030` | Planned battery MW with EIA's planned operation date in 2030 | MW | 9 |
| `battery_planned_mw_online_2031` | Planned battery MW with EIA's planned operation date in 2031 | MW | 9 |
| `battery_planned_mw_under_construction` | Planned battery MW whose status is under construction | MW | 9 |
| `battery_planned_units` | Planned battery units in the inventory month | count | 9 |
| `solar_operating_mw` | Operating solar capacity (photovoltaic and solar thermal), nameplate MW | MW | 1,278 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/storage_buildout_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
