# The flagship research piece (chain 1004)

Energy Research Warehouse (ERW), December 2026. One piece in full and two of a page each, written for the opening of 4 January 2027. Nothing here is published until Samuel says so.

| File | What it is |
|---|---|
| `draft.md` | The piece: *What the grid does at three in the morning* |
| `page_texas.md` | The second finalist, one page |
| `page_forecasts.md` | The third finalist, one page |
| `candidates.md` | The ten candidate findings, as the helpers handed them in |
| `verdicts.md` | What a hostile helper did to them |
| `recount.md` | Every number of the piece, worked out again by a second helper who had not seen the code |
| `readers.md` | What the fresh readers said, pass by pass, and what was changed |
| `brief_*.md` | What each helper was told |

## Data, scripts and charts

`python scripts/run_all.py` reads the ERW's public tables (the folder named by `ERW_OUTPUT`), writes every file in `data/`, draws every chart and ends with `scripts/sums.py` and `scripts/sums_pages.py`, which work out each figure of the piece and of the two pages from `data/` alone and fail if the text says anything else. It takes about four minutes. Nothing is written to the warehouse.

| Data file | Script | Used by |
|---|---|---|
| `quietest_hour_of_the_year`, `hundred_quietest_hours` | `one_moment.py` | piece, chart 1 |
| `quietest_day` | `quietest_day.py` | piece |
| `quietest_hour_by_grid`, `quietest_hour_since_2016` | `one_grid_at_a_time.py` | piece |
| `quietest_hours_by_region`, `_by_place`, `_by_pjm_zone`, `_by_texas_zone` | `by_place.py` | piece, chart 3 |
| `quietest_hour` | `quietest_hour.py` | piece (Dominion) |
| `shape_of_growth` | `shape.py` | piece, chart 2 |
| `repair_season` | `repair_season.py` | piece |
| `same_temperature` | `same_temperature.py` | piece |
| `floor_average_peak`, `quiet_nights_by_month` | `floor_and_peak.py` | piece |
| `gas_night_days`, `gas_by_hour`, `night_growth_by_fuel` | `gas_night.py` | piece, chart 4 |
| `gas_fleet`, `batteries`, `bills`, `rooftop_solar` | the script of the same name | piece |
| `ercot_large_loads` | `texas_zones.py` | piece |
| `two_counts` | `night_floor.py` | piece (Berkeley Lab's count) |
| `texas_free_power`, `_by_hour`, `_other_rules` | `texas_free_power.py` | piece, page on Texas, charts 5 and 6 |
| `texas_why` | `texas_why.py` | page on Texas |
| `forecasts_graded`, `forecasts_in_short` | `forecasts_graded.py` | page on forecasts, chart 7 |

Kept from earlier drafts and used by neither: `night_floor_by_region`, `_by_place`, `_by_pjm_zone`, `_by_texas_zone`, `_other_rules`, `bills_by_state`, `texas_nights`, and the pictures in `charts/earlier/`. They count each region on its own quietest nights, which gives nearly the same rise (41 GW) and a level that no one night ever had.

## Three rules the counts share (`scripts/common.py`)

1. A reading is used when it is above zero, within 25 percent of the median of the four hours around it, and has not stood still for six hours or more.
2. A gap is filled with that authority's own average for the hour and month, and for the bounds with the value that hurts the claim.
3. Two faults of EIA's file in California are put right: its demand is too low from January to May 2019, and its hours of November 2023 to December 2025 stand one hour late.
