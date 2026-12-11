# `grid_stress_yearly`

One ISO grid's value of one measure of how hard the grid works in one local year (evening ramp, lowest net load, the tightest hours, dark and calm stretches).

| | |
|---|---|
| Shape | series (grid family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the grid's local year at 00:00:00Z, a label (freq P1Y); the newest year is not whole. x_at is an hour's start, UTC. |
| Span | 2019-01-01T00:00:00Z to 2026-01-01T00:00:00Z (P1Y) |
| Rows | 2,394 in the staged file; 2,394 in coverage.csv; 2,394 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-06T09:50:58Z to 2026-10-06T09:50:58Z (each row's retrieved_at); header: Retrieved: 20261006T095058Z (UTC) by warehouse/derived/mix_stress.py |
| Revisions | Rebuilt whole by each run of the builder, so a year that no longer passes leaves the table; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count; hour; pct; ratio |
| Publishers | CAISO; EIA |
| Source | Energy Research Warehouse (ERW), derived, How hard each grid works by year: evening ramp, lowest net load, fuels in the tightest hours, dark and calm stretches (docs/methods/grid_stress.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_stress.md |
| License | public ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_stress.md |

## Cite

Energy Research Warehouse (ERW), derived. How hard each grid works by year: evening ramp, lowest net load, fuels in the tightest hours, dark and calm stretches (docs/methods/grid_stress.md). Via the Energy Research Warehouse (ERW), table `grid_stress_yearly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: iso:<grid> (caiso, ercot, isone, miso, nyiso, pjm, spp). Type: text. values: iso:caiso, iso:ercot, iso:isone, iso:miso, iso:nyiso, iso:pjm, iso:spp (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z, 2026-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1341.5, highest 856240.952; 1962 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count, hour, pct, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US, US-CA, US-NY, US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:grid_stress (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_stress.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-06T09:50:58Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_at` | The hour a record or a stretch begins at, its start in UTC | none | Type: utc time. earliest 2019-01-01T19:00:00Z, latest 2026-09-10T02:00:00Z; 288 distinct values (read 2026-11-20). An empty cell: Empty on rows that are not a record (peak, net load peak or minimum, largest ramp) or the longest stretch. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `calm_hours` | Dark, calm hours: wind and solar together under a tenth of their installed capacity of that month | count | 54 |
| `calm_longest_fleet_energy_multiples` | The longest stretch's missing energy over the fleet's energy: how many times the fleet would have to be emptied | ratio | 54 |
| `calm_longest_fleet_full_power_hours` | The longest stretch's missing energy over the fleet's power: the hours the whole fleet would discharge at full power to supply it | hour | 54 |
| `calm_longest_fleet_mw` | The battery fleet's power in the longest stretch's first month | MW | 54 |
| `calm_longest_fleet_mwh` | The battery fleet's energy in the longest stretch's first month | MWh | 54 |
| `calm_longest_hours` | The length of the year's longest dark, calm stretch, hours (x_at its first hour) | hour | 54 |
| `calm_longest_missing_mwh` | Over the longest stretch, the year's average wind and solar output less what they put out, summed over its hours | MWh | 54 |
| `calm_stretches_ge24h` | Dark, calm stretches of a day or longer | count | 54 |
| `capacity_coal_mw` | Installed coal capacity, the mean over the months of the 100 tightest hours | MW | 46 |
| `capacity_hydro_storage_mw` | Installed conventional hydro, pumped storage, battery and flywheel capacity together, the mean over the months of the 100 tightest hours | MW | 54 |
| `capacity_natural_gas_mw` | Installed natural gas capacity (EIA's generator inventory, nameplate), the mean over the months of the 100 tightest hours | MW | 54 |
| `capacity_nuclear_mw` | Installed nuclear capacity, the mean over the months of the 100 tightest hours | MW | 54 |
| `capacity_solar_mw` | Installed solar capacity, the mean over the months of the 100 tightest hours | MW | 46 |
| `capacity_wind_mw` | Installed wind capacity, the mean over the months of the 100 tightest hours | MW | 54 |
| `evening_ramp_3h_max_mw` | The year's largest rise of net load over three hours in the same evening window (x_at its start) | MW | 54 |
| `evening_ramp_3h_max_share_of_peak_pct` | evening_ramp_3h_max_mw as a percent of the year's peak demand | pct | 54 |
| `evening_ramp_max_mw_per_h` | The year's largest rise of net load from one hour to the next between the local hours starting 14:00 and 22:00, MW in one hour (x_at the hour the rise starts) | MW | 54 |
| `evening_ramp_max_share_of_peak_pct` | evening_ramp_max_mw_per_h as a percent of the year's peak demand | pct | 54 |
| `evening_ramp_median_mw_per_h` | The median over the year's days of each day's largest one-hour evening rise of net load | MW | 54 |
| `hours_held` | The year's hours used | count | 54 |
| `hours_in_year` | The year's hours to date | count | 54 |
| `months_held` | The months with an hour used | count | 54 |
| `net_load_min_mw` | The year's lowest hour of net load (x_at that hour) | MW | 54 |
| `net_load_min_share_of_peak_pct` | net_load_min_mw as a percent of the year's peak demand | pct | 54 |
| `net_load_min_wind_solar_share_pct` | Wind and solar over demand in the hour of the lowest net load, percent | pct | 54 |
| `net_load_peak_mw` | The year's highest hour of net load, demand less wind less solar (x_at that hour) | MW | 54 |
| `peak_demand_mw` | The year's highest hour of demand (x_at that hour) | MW | 54 |
| `solar_reported` | 1 when the file reports solar in the year, else 0 | count | 54 |
| `tight_coal_mw` | Mean coal output over the 100 tightest hours | MW | 46 |
| `tight_coal_share_of_capacity_pct` | Coal output in the 100 tightest hours over its installed capacity in each hour's month, mean percent | pct | 46 |
| `tight_hydro_mw` | Mean hydro output over the 100 tightest hours | MW | 54 |
| `tight_hydro_storage_mw` | Mean hydro and storage output together over the 100 tightest hours | MW | 54 |
| `tight_hydro_storage_share_of_capacity_pct` | Hydro and storage output in the 100 tightest hours over their installed capacity together, mean percent | pct | 54 |
| `tight_natural_gas_mw` | Mean natural gas output over the 100 tightest hours | MW | 54 |
| `tight_natural_gas_share_of_capacity_pct` | Natural gas output in the 100 tightest hours over its installed capacity in each hour's month, mean percent | pct | 54 |
| `tight_net_load_mw` | The mean net load of the year's 100 tightest hours (the 100 used hours with the highest net load) | MW | 54 |
| `tight_nuclear_mw` | Mean nuclear output over the 100 tightest hours | MW | 54 |
| `tight_nuclear_share_of_capacity_pct` | Nuclear output in the 100 tightest hours over its installed capacity in each hour's month, mean percent | pct | 54 |
| `tight_solar_mw` | Mean solar output over the 100 tightest hours | MW | 46 |
| `tight_solar_share_of_capacity_pct` | Solar output in the 100 tightest hours over its installed capacity in each hour's month, mean percent | pct | 46 |
| `tight_storage_mw` | Mean storage output over the 100 tightest hours | MW | 12 |
| `tight_wind_mw` | Mean wind output over the 100 tightest hours | MW | 54 |
| `tight_wind_share_of_capacity_pct` | Wind output in the 100 tightest hours over its installed capacity in each hour's month, mean percent | pct | 54 |
| `wind_reported` | 1 when the file reports wind in the year, else 0 | count | 54 |
| `wind_solar_capacity_mw` | Installed wind and solar capacity at the year's end (or its last month held) | MW | 54 |
| `wind_solar_mean_mw` | The year's average output of wind and solar together, over its used hours | MW | 54 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/grid_stress_yearly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
