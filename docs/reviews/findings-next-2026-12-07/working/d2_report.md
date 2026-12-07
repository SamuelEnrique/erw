# Part D, item D2: solar in ERCOT's 100 hours of highest demand, beside the table's tightest hours

Chain 805, 7 December 2026 (UTC). Data request 2 of `docs/reviews/analysis-model-audit-2026-11-26.md` (finding 3). An internal working paper. Every figure below was printed by a script in `runs/c805/partd/`; the script and the file are named with it. Nothing outside `runs/c805/partd/` was written, no request was made, no git command that changes anything was run.

## In one screen

- **The table's figure is reproduced.** From the hourly input the stored table was built from (ERCOT's EIA-930 workbook of 4 October 2026), with the table's hour filter and capacity copied line for line, solar's output in ERCOT's 100 hours of highest net load is 71.103 percent of solar capacity in 2019 and 5.022 in 2025: the stored `tight_solar_share_of_capacity_pct` of `grid_stress_yearly.csv` to the third decimal in every full year 2019 to 2025 (`d2_compute.py`, `d2_compute.out`; `d2_tables.out`).
- **On the 100 hours of highest demand, same hours used, same capacity: 68.884 percent in 2019 and 85.446 in 2025.** By year: 68.9, 75.8, 74.7, 79.9, 90.9, 88.7, 85.4; 2026 to 4 October (a part year): 87.0. The series by net load: 71.1, 73.8, 71.4, 57.6, 48.7, 33.1, 5.0; part year 5.2 (`d2_result.csv`, columns `demand_share_pct` and `net_load_share_pct`, grid `ercot`, fuel `solar`, basis `wb20261004`).
- **The two sets of hours part as solar grows.** Of the 100 highest-demand hours, 54 are also among the 100 highest-net-load hours in 2019, 54 in 2020, 42, 44, 27, 31, and 0 in 2025 (3 in the part year 2026). In 2019 both sets are hours starting 12:00 to 19:00 Central. In 2025 the demand set is hours starting 13:00 to 19:00 (all in July and August), and the net-load set hours starting 18:00 to 23:00 (87 hours) and 00:00 to 08:00 (13 hours); 24 of its 100 hours are in January and February (`d2_compute.out`, the lines "hours in both sets", "local hour of day", "local month").
- **The same data three ways.** The warehouse's hourly CSV tables of 6 December 2026 and the workbook of 30 November 2026 give the same figures as the 4 October workbook in every full year, to the third decimal: no hour of ERCOT's demand, wind, solar or gas differs between them in the hours they share (`d2_compute.out`, "the three bases hour by hour"; `d2_tables.out`).
- **One thing about the named tables.** `eia930_ba_supply_hourly.csv` holds net generation and total interchange only, no solar. Solar and wind were read from `eia930_ba_wind_solar_hourly.csv`, the other sources (the table's hour filter needs them, and gas) from `eia930_region_fuel_hourly.csv`, region TEX (one authority in all 537,868 rows) (`d2_extract.out`, `d2_compute.out`).
- **A limit of the shared denominator.** ERCOT's hourly solar output stands above 100 percent of the inventory's solar capacity of the hour's month in 31 to 380 used hours of each year 2020 to 2025 (233 in 2025; none in 2019; highest hour 117.8 percent, in 2020). The capacity the table divides by is short of the fleet that produced those hours. Both choices of hours divide by it, so the comparison holds; the level of "percent of capacity" in the demand hours does not (`d2_checks.py`, `d2_checks.out`, section 3).

### Draft 3's sentence, as it reads and on hours chosen by demand

Draft 3 is `docs/findings/markets_operations/tight-solar-ercot-tight-solar.md`.

| | The sentence | The figure by full year, 2019 to 2025 |
|---|---|---|
| As it reads (hours of highest net load) | "Solar's output in ERCOT's tightest hours, as a share of its solar capacity, was 5.0 percent of solar capacity in 2025, against 71.1 percent of solar capacity in 2019, the first year the ERW's table holds." | 71.1, 73.8, 71.4, 57.6, 48.7, 33.1, 5.0 |
| The same sentence with the hours chosen by demand | "Solar's output in ERCOT's tightest hours, as a share of its solar capacity, was 85.4 percent of solar capacity in 2025, against 68.9 percent of solar capacity in 2019, the first year the ERW's table holds." | 68.9, 75.8, 74.7, 79.9, 90.9, 88.7, 85.4 |

The first row is the draft's own text and `grid_stress_yearly.csv`; the second is `d2_result.csv` (`demand_share_pct`), printed at the foot of `d2_compute.out`. The change from 2019 to 2025 is minus 66.1 points on net load and plus 16.6 points on demand. The hunt's five tests were not run on the demand series, so whether it would have been drafted is not known.

The other two measures of the ruling question, ERCOT, 2025 against 2019 (basis `wb20261004`; `d2_result.csv`):

| Measure | Stored table | By net load, recomputed with today's inventory | By demand |
|---|---|---|---|
| `tight_wind`, percent of wind capacity | 20.6 against 17.7 (the draft `tight-wind-ercot-tight-wind.md` reads so) | 20.6 against 17.7 (20.555, 17.683) | 23.8 against 29.7 |
| `tight_gas`, percent of gas capacity | 65.9 against 70.4 (no ERCOT gas draft was found in `docs/findings/`) | 65.3 against 69.7 | 52.1 against 67.7 |

## The tables

All from `d2_result.csv`, printed by `d2_tables.py` into `d2_tables.out`. "Table, stored" is `grid_stress_yearly.csv` (`tight_<fuel>_share_of_capacity_pct`, every row retrieved 2026-10-06T09:50:58Z). "By net load, recomputed" and "By demand" are `d2_compute.py`'s. Basis `wb20261004` is the workbook the stored table names in its header.

### ERCOT, solar: percent of installed solar capacity in the 100 hours

| Year | Table, stored | By net load, recomputed | By demand | Capacity, net-load hours, MW | Capacity, demand hours, MW | Hours in both sets | Hours used of due |
|---|---|---|---|---|---|---|---|
| 2019 | 71.103 | 71.103 | 68.884 | 1,912.8 | 1,913.5 | 54 | 8,760 of 8,760 |
| 2020 | 73.844 | 73.844 | 75.836 | 3,979.9 | 3,954.7 | 54 | 8,784 of 8,784 |
| 2021 | 71.434 | 71.434 | 74.727 | 6,388.2 | 6,997.3 | 42 | 8,760 of 8,760 |
| 2022 | 57.590 | 57.590 | 79.858 | 10,100.4 | 9,953.6 | 44 | 8,760 of 8,760 |
| 2023 | 48.655 | 48.655 | 90.870 | 12,316.7 | 12,321.9 | 27 | 8,760 of 8,760 |
| 2024 | 33.139 | 33.139 | 88.656 | 18,027.5 | 18,549.8 | 31 | 8,784 of 8,784 |
| 2025 | 5.022 | 5.022 | 85.446 | 25,938.5 | 26,507.5 | 0 | 8,665 of 8,760 |
| 2026 (part year, to 4 October) | 5.215 | 5.187 | 87.013 | 32,754.8 | 32,654.8 | 3 | 6,599 of 6,623 |

The part year's recomputed 5.187 against the stored 5.215: the same 1,704.970 MW of solar over a larger capacity (32,754.8 MW today against the stored `capacity_solar_mw` 32,469.199), the inventory having gained 2026 units since 6 October (`d2_compute.out`).

### ERCOT, wind: percent of installed wind capacity in the 100 hours

| Year | Table, stored | By net load, recomputed | By demand | Capacity, net-load hours, MW | Capacity, demand hours, MW |
|---|---|---|---|---|---|
| 2019 | 17.693 | 17.683 | 29.655 | 23,947.9 | 23,848.3 |
| 2020 | 18.126 | 18.116 | 32.489 | 26,668.1 | 26,668.1 |
| 2021 | 12.345 | 12.339 | 29.935 | 29,762.2 | 30,139.3 |
| 2022 | 17.647 | 17.640 | 27.334 | 34,237.2 | 34,122.7 |
| 2023 | 19.608 | 19.600 | 27.112 | 36,435.1 | 36,435.1 |
| 2024 | 19.530 | 19.523 | 22.571 | 38,303.0 | 38,545.7 |
| 2025 | 20.562 | 20.555 | 23.818 | 39,528.2 | 39,656.8 |
| 2026 (part year, to 4 October) | 25.804 | 25.795 | 22.143 | 40,479.2 | 40,470.1 |

### ERCOT, natural gas: percent of installed gas capacity in the 100 hours

| Year | Table, stored | By net load, recomputed | By demand | Capacity, net-load hours, MW | Capacity, demand hours, MW |
|---|---|---|---|---|---|
| 2019 | 70.398 | 69.671 | 67.740 | 65,456.6 | 65,446.0 |
| 2020 | 66.825 | 66.138 | 63.334 | 65,702.8 | 65,701.8 |
| 2021 | 67.999 | 67.304 | 61.435 | 66,103.3 | 66,285.8 |
| 2022 | 69.206 | 68.507 | 64.171 | 66,826.4 | 66,784.1 |
| 2023 | 71.696 | 70.982 | 66.941 | 67,814.7 | 67,814.7 |
| 2024 | 66.657 | 65.997 | 59.946 | 68,245.4 | 68,317.7 |
| 2025 | 65.917 | 65.269 | 52.097 | 68,683.5 | 68,701.5 |
| 2026 (part year, to 4 October) | 64.422 | 63.799 | 53.067 | 69,800.6 | 69,929.6 |

Wind and gas: the MW in the 100 net-load hours equal the stored `tight_wind_mw` and `tight_natural_gas_mw` to the third decimal in every year; the shares differ because today's inventory holds 14.0 MW more ERCO wind and 675.6 MW more ERCO gas in every year than the stored `capacity_wind_mw` and `capacity_natural_gas_mw` (0.006 to 0.010 points for wind, 0.648 to 0.727 for gas, full years). The "By demand" column uses today's inventory too, so the two computed columns are like for like.

### Local hour of day (US Central) of each set, ERCOT, hour:count

| Year | 100 hours of highest net load | 100 hours of highest demand |
|---|---|---|
| 2019 | 12:1 13:10 14:19 15:24 16:22 17:17 18:7 | 13:4 14:10 15:24 16:26 17:21 18:12 19:3 |
| 2025 | 00:1 01:1 02:1 03:1 04:1 05:1 06:2 07:3 08:2 18:5 19:33 20:29 21:15 22:4 23:1 | 13:5 14:14 15:21 16:24 17:22 18:12 19:2 |

The hour is the hour's start. Months, 2019: net load July 20, August 68, September 12; demand July 13, August 87. Months, 2025: net load January 2, February 22, July 13, August 44, September 17, October 2; demand July 27, August 73. Every year's lists are in `d2_tables.out` and `d2_result.csv` (`net_load_hours_local`, `demand_hours_local`).

Mean demand and net load of each set, 2025 (`d2_compute.out`): the 100 net-load hours average 63,596.750 MW of net load and 73,036.070 MW of demand; the 100 demand hours average 81,524.290 MW of demand and 49,443.170 MW of net load.

### CAISO, the second grid: percent of installed capacity in the 100 hours

Basis `wb20261004` (CISO's workbook of 4 October 2026, with CAISO's own supply in the hydro gap and from the join, as the builder reads them).

| Year | Solar, stored | Solar, net load | Solar, demand | Wind, stored | Wind, net load | Wind, demand | Gas, stored | Gas, net load | Gas, demand | Hours in both sets |
|---|---|---|---|---|---|---|---|---|---|---|
| 2019 | 7.054 | 7.054 | 30.844 | 34.538 | 34.538 | 35.419 | 54.285 | 54.285 | 54.325 | 55 |
| 2020 | 11.860 | 11.860 | 36.507 | 29.433 | 29.433 | 27.083 | 68.533 | 68.533 | 69.101 | 56 |
| 2021 | 4.173 | 4.173 | 30.574 | 41.581 | 41.581 | 41.405 | 63.542 | 63.542 | 64.659 | 46 |
| 2022 | 7.341 | 7.341 | 25.224 | 32.925 | 32.925 | 29.016 | 67.938 | 67.938 | 69.131 | 65 |
| 2023 | 3.111 | 3.111 | 17.548 | 35.281 | 35.281 | 38.532 | 65.655 | 65.651 | 67.805 | 67 |
| 2024 | 4.214 | 4.214 | 32.455 | 40.316 | 40.316 | 35.392 | 64.554 | 64.547 | 65.060 | 45 |
| 2025 | 3.140 | 3.140 | 29.144 | 31.570 | 31.570 | 30.012 | 53.516 | 53.511 | 55.093 | 44 |
| 2026 (part year, to 4 October) | 3.278 | 3.260 | 46.705 | 36.130 | 36.040 | 32.970 | 51.690 | 51.685 | 50.513 | 28 |

CAISO's local hours (US Pacific), 2019: net load 16:1 17:17 18:34 19:23 20:21 21:4; demand 14:3 15:12 16:19 17:25 18:22 19:13 20:6. 2025: net load 17:1 18:20 19:32 20:25 21:18 22:4; demand 14:4 15:8 16:13 17:24 18:22 19:16 20:11 21:2. CAISO's net-load hours were already evening hours in 2019, so its stored solar figure is low in every year (7.1 to 3.1); on demand it is 30.8 in 2019 and 29.1 in 2025. No CAISO draft of these measures was found in `docs/findings/`.

No figure of ISO-NE, MISO, NYISO or SPP was computed or read: the scripts keep only the rows of ERCO, CISO and region TEX, the two capacity series, and the stored table's `iso:ercot` and `iso:caiso` rows.

## How the figure was made

Each step names its script; the outputs sit beside it in `runs/c805/partd/`.

1. **Read the definitions.** `docs/methods/grid_stress.md` (net load: demand less wind less solar; the tightest hours: the 100 used hours of the year with the highest net load; a fuel in those hours: its mean output over the 100 hours, over its installed capacity in each hour's month). `warehouse/derived/mix_stress.py` (`grid_rows`, `capacity`) builds the table from `warehouse/derived/mix_profile.py` (`hours_of`). `warehouse/analysis/findings/deep/stress.py` reads `tight_solar`, `tight_wind` and `tight_gas` straight from the stored `tight_solar_share_of_capacity_pct`, `tight_wind_share_of_capacity_pct` and `tight_natural_gas_share_of_capacity_pct`: all three are defined the same way, so all three were computed.
2. **What the table is built from.** Not the hourly CSV tables: the per-authority EIA-930 workbooks (`warehouse/raw/eia930_emissions/<run>/<BA>.xlsx`, sheet Published Hourly Data, EIA's Adjusted columns). The stored table's header names the run of 4 October 2026 (`20261004T021545Z`), and every row is retrieved 2026-10-06T09:50:58Z. That workbook is still on the disk.
3. **Cut the rows** (`d2_extract.py`, `d2_extract.out`). A binary line scan of four large tables, header lines counted (25, 25, 25 and 10), entities listed before filtering: `eia930_ba_demand_hourly.csv` (7,878,046 rows, 58 entities; ERCO 147,650 rows, CISO 147,697), `eia930_ba_supply_hourly.csv` (9,191,596 rows; ERCO 147,638), `eia930_ba_wind_solar_hourly.csv` (5,079,131 rows; ERCO 147,698), `eia930_region_fuel_hourly.csv` (6,776,803 rows; region TEX 537,868). Written as `d2_x_<table>.csv`. Eight seconds; a few MB of memory.
4. **Write out the workbooks' hours** (`d2_workbook.py`, four `d2_workbook_*.out`). A copy of `mix_profile.eia_hourly`'s reading (the hour dated by its start: UTC time less one hour) for ERCO and CISO, runs of 4 October and 30 November 2026: `d2_wb_<ba>_<day>.csv` (ERCO 76,758 and 78,151 hours).
5. **The hours, the filter, the capacity** (`d2_compute.py`). Copied from the worktree, not imported (the modules import the connectors' module, which holds the writers): the demand screen (`impossible_hours.screen`), the held flag (`mix_profile.flags`: net generation positive, the sources within 5 percent of it, no main source blank), the used-hours filter (`mix_stress.grid_rows` lines 192 to 234: EIA's balance within 20 percent of demand, no stale hour, no hour with wind or solar blank), the local year, the nine-tenths rule, `mix_stress.capacity` (nameplate MW by balancing authority and month from `eia860m_operating_generators.csv` and `eia860m_retired_generators_all.csv`, the fuel's capacity in each hour's month), and the tight block (lines 276 to 289: the mean over the 100 hours of each hour's output over its month's capacity). For CAISO also `caiso_join.true_hours`, `mix_profile.caiso_gap`, `caiso_own` and `own_impossible`.
6. **The one change.** The table's `y.nlargest(100, "net")` is computed, and beside it `y.nlargest(100, "demand")`, on the same used hours `y`, through the same function (`tight_block`, its `by` argument).
7. **Proof that the copy is the table's** (`d2_compute.out`, each year's first lines). On basis `wb20261004`, ERCOT, every year 2019 to 2026: hours used equal the stored `hours_held` (8,760; 8,784; 8,760; 8,760; 8,760; 8,784; 8,665; 6,599) and `hours_in_year`; peak demand and its hour, the net-load peak and its hour, and `tight_net_load_mw` equal the stored values; the MW of solar, wind and gas in the 100 hours equal `tight_solar_mw`, `tight_wind_mw` and `tight_natural_gas_mw` to the third decimal. Used-hours counts in the log lines match the method note's ("Texas 22 and 0"; "California 127 for the balance and 20 stale"). CAISO the same for 2019 to 2025; in the part year 2026 it uses 6,550 hours against the stored 6,527 (`caiso_fuel_supply.csv` has gained hours since 6 October) with the same solar MW (845.981).
8. **Where the recomputed share and the stored share differ, and why.** Solar, both grids, full years: no difference (largest gap 0.000 points). ERCOT wind 0.006 to 0.010 points and gas 0.648 to 0.727; CAISO gas up to 0.007: in each case the MW are identical and the capacity is not (ERCO wind 14.0 MW and ERCO gas 675.6 MW more in every year 2019 to 2026; CISO gas 2.0 to 3.2 MW more from 2023). So the hour filter, the time zone and the hourly data are not the cause; the inventory file is (`eia860m_operating_generators.csv` is vintage 2026-10 today, retrieved 2026-11-25; the table read it on 6 October). Which units make the difference was not found: `d2_checks.py` section 2 looked for units listed in both inventory files (none for ERCO or CISO), units with a generator id NA (none among ERCO and CISO solar, wind and gas) and retired units with no retirement month (none).
9. **The same from the hourly CSV tables** (`d2_compute.py`, basis `csv20261206`, ERCOT only). Demand from `eia930_ba_demand_hourly` (`demand_mw`, all 73,849 rows `x_basis` adjusted), net generation and total interchange from `eia930_ba_supply_hourly`, wind and solar from `eia930_ba_wind_solar_hourly`, natural gas, coal, nuclear, hydro, storage and other from `eia930_region_fuel_hourly` region TEX (`x_bas` 1 in every row; its wind and solar equal ERCO's in all 73,800 hours both hold). Every figure of 2019 to 2025 equals the workbook basis's. Hour by hour, the 4 October workbook and the CSV tables share 67,991 hours: demand, net generation, interchange, wind, solar and gas differ in none. The only hours held in one and not the other: each workbook's last day is blank (24 hours), and 73 hours of December 2025 that the region table leaves out and the builder's held flag refuses anyway (`d2_checks.out`, section 1).
10. **The context** (`d2_compute.py`): the hours in both sets, the local hour of day and the local month of each set, each year.
11. **The denominator** (`d2_checks.py` section 3): by year, the highest hourly output over the capacity of the hour's month. ERCOT solar: 87.4 percent in 2019 and no hour above 100; then 117.8 (124 hours above 100), 111.3 (124), 104.4 (31), 110.9 (380), 114.3 (353), 112.6 (233), and 107.5 (181) in the part year 2026. ERCOT wind: no hour above 100 percent in any year. CAISO solar: none. CAISO wind: none in a full year (33 hours in the part year 2026, when the hours are CAISO's own supply).
12. **The result file and the tables.** `d2_result.csv` (120 rows: grid, basis, year, fuel; its `#` header names the source tables, their modification times and the run, 2026-12-07T00:16:24Z). `d2_tables.py` prints this report's tables from it (`d2_tables.out`), so no figure was retyped from the log.

Source files and their modification times (UTC), from `d2_extract.out`, `d2_compute.out` and the head of `d2_result.csv`: `eia930_ba_demand_hourly.csv` 2026-12-06T18:37:09Z; `eia930_ba_supply_hourly.csv` 2026-12-06T18:37:10Z; `eia930_ba_wind_solar_hourly.csv` 2026-12-06T18:39:47Z; `eia930_region_fuel_hourly.csv` 2026-12-06T18:38:23Z; `grid_stress_yearly.csv` 2026-10-10T21:11:53Z; `eia860m_operating_generators.csv` 2026-12-06T17:31:35Z; `eia860m_retired_generators_all.csv` 2026-10-10T20:49:31Z; the ERCO workbooks 2026-10-04T02:16:15Z and 2026-11-30T19:00:26Z. One Python process at a time, `OPENBLAS_NUM_THREADS=1`; the longest run took 38 seconds (the three later workbooks), the computation 11.

## What could not be done

- **Not from the two tables the request names alone.** `eia930_ba_supply_hourly` has no solar. The answer needed `eia930_ba_wind_solar_hourly` and, for the table's hour filter and for gas, `eia930_region_fuel_hourly` (region TEX) or the workbook. The audit's data request 2 names the wrong table for solar.
- **CAISO from the CSV tables.** No table on the disk holds CISO's other sources alone from the six-month files (region CAL is a sum of several authorities), so the held flag cannot be taken there. CAISO is given on the workbook bases only.
- **The cause of the capacity difference for wind and gas** (step 8). The inventory as it stood on 6 October 2026 is not on the disk, so the 14.0 MW of ERCO wind and 675.6 MW of ERCO gas were not traced to units. Solar is not touched by it.
- **Whether the capacity is right.** The request asks for the table's denominator, and that is what was used. It is short of ERCOT's solar fleet in some months (step 11); how short, and why (units under another authority's code, output before a unit's first listed month), was not examined. A figure near 90 percent of capacity in the demand hours should be read with that.
- **The hunt's tests on the demand series.** Not run: the hunt's builder was not called. The series is in `d2_result.csv` for whoever does.
- **2026.** A part year in every basis, to that basis's last hour (4 October, 30 November, 6 December); the three give the same ERCOT figures because no hour after 4 October enters either set. CAISO's part year differs between the two workbooks (wind by net load 36.040 to 4 October, 29.324 to 30 November).
- **PJM.** The hunt also drafted PJM's solar (`tight-solar-pjm-tight-solar.md`). Not asked, not computed.
- **Files left in `runs/c805/partd/`.** The extracts (`d2_x_*.csv`, 39 to 74 MB each, 207 MB together) and the workbook hours (`d2_wb_*.csv`, 7 to 8 MB each) are kept so that `d2_compute.py` can be rerun without the large tables; a `__pycache__` folder holds `d2_compute`'s compiled copy (from `d2_checks.py`'s import).
