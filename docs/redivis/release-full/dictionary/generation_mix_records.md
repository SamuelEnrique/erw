# `generation_mix_records`

One ISO grid's record of the energy mix (highest solar or wind share of an hour, cleanest or dirtiest hour) over the whole history or one local year.

| | |
|---|---|
| Shape | series (erw_derived family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour of the record (its start, UTC); freq PT1H; x_period says whether the record is of the whole history or of a local year. |
| Span | 2019-01-14T05:00:00Z to 2026-12-07T04:00:00Z (PT1H) |
| Rows | 308 in the staged file; 306 in coverage.csv; 308 in the Redivis draft |
| Checked | draft = file; file 308 rows against coverage 306 (coverage's run 2026-11-16T18:22:33Z, to 2026-10-31T06:00:00Z; the file's run 2026-12-07T18:45:34Z, to 2026-12-07T04:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-07T18:45:34Z to 2026-12-07T18:45:34Z (each row's retrieved_at); header: Retrieved: 20261207T184534Z (UTC) by warehouse/derived/mix_profile.py |
| Revisions | Rewritten whole by each run of mix_profile.py; key (entity, variable, x_period); vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kgCO2/MWh; pct |
| Publishers | CAISO; EIA |
| Source | Energy Research Warehouse (ERW), derived, The energy mix by hour: the average day of each month and the records, from EIA-930 (docs/methods/generation_mix_hourly.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix_hourly.md; Energy Research Warehouse (ERW), derived, The same for California from 2025-12-16, from CAISO's own supply by fuel (docs/methods/eia930_caiso_break.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix_hourly.md |
| License | public ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix_hourly.md |

## Cite

Energy Research Warehouse (ERW), derived. The energy mix by hour: the average day of each month and the records, from EIA-930 (docs/methods/generation_mix_hourly.md); The same for California from 2025-12-16, from CAISO's own supply by fuel (docs/methods/eia930_caiso_break.md). Via the Energy Research Warehouse (ERW), table `generation_mix_records`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: iso:<grid>, the seven ISO grids. Type: text. values: iso:caiso, iso:ercot, iso:isone, iso:miso, iso:nyiso, iso:pjm, iso:spp (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-14T05:00:00Z, latest 2026-10-31T06:00:00Z; 233 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.59, highest 766.49; 249 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kgCO2/MWh, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US, US-CA, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:generation_mix_hourly, erw:generation_mix_hourly_caiso (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/generation_mix_hourly.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T18:22:33Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_period` | The span the record is over: all (the whole history from 2019) or a local year | none | Type: text. values: 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026, all (read 2026-11-20). An empty cell: never empty. |
| `x_side` | The source of the record's hour: eia930 (EIA-930) or caiso (CAISO's own supply by fuel) | none | Type: text. values: caiso, eia930 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `cleanest_hour_kgco2_per_mwh` | The lowest carbon intensity of generation of any held hour (carbon_intensity_hourly's intensity_generation), whole history | kgCO2/MWh | 7 |
| `dirtiest_hour_kgco2_per_mwh` | The highest carbon intensity of generation of any held hour, whole history | kgCO2/MWh | 7 |
| `solar_share_max_pct` | The highest share of an hour's generation from solar, whole history | pct | 7 |
| `wind_share_max_pct` | The highest share of an hour's generation from wind, whole history | pct | 7 |
| `wind_solar_share_max_pct` | The highest share of an hour's generation from wind and solar together, whole history | pct | 7 |
| `year_cleanest_hour_kgco2_per_mwh` | The lowest carbon intensity of generation of any held hour of the local year | kgCO2/MWh | 56 |
| `year_dirtiest_hour_kgco2_per_mwh` | The highest carbon intensity of generation of any held hour of the local year | kgCO2/MWh | 56 |
| `year_solar_share_max_pct` | The highest share of an hour's generation from solar in the local year | pct | 49 |
| `year_wind_share_max_pct` | The highest share of an hour's generation from wind in the local year | pct | 56 |
| `year_wind_solar_share_max_pct` | The highest share of an hour's generation from wind and solar together in the local year | pct | 56 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/generation_mix_records.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
