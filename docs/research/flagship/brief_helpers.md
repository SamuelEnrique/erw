# Brief for the five search helpers (chain 1004, step A)

Energy Research Warehouse (ERW), 25 December 2026. Five helpers search the public tables at once. Each brings back **two** candidate findings, ten in all. A hostile helper then tries to kill every one of them, and the best three are kept. The best one becomes the one research piece the ERW opens with on 4 January 2027.

## What a candidate is

A finding about AI's demand for power and what it does to the US energy system (large loads, queues, prices, gas, storage, imports) that would make three people stop at once: an energy investor, the energy lead of a frontier AI lab, and a grid planner. The bar is the best independent industry analysis.

A candidate is good when:

1. It **measures something people argue about and nobody has measured**, or it joins two records that nobody has joined. "Only possible with a warehouse" means two or more tables from different reports, or many years of hours.
2. It has **one number a stranger can repeat**, with a unit and a whole period.
3. It **moves a belief** that at least two of the three readers hold.
4. It survives the obvious objections: weather, one odd year, a partial 2026, a double count, a change in who reports.
5. It has a consequence: someone would plan, build, buy or write a contract differently.

Not good enough: a record, a ranking of states, a one-year change, a restatement of what EIA, Berkeley Lab, NERC, a grid operator or a bank already printed, a chart of the queue's size.

## The rules

- **Read only.** Tables are in `C:\Users\Shared\Documents\erw\warehouse\output\<table>.csv`. Never write there, never run a connector, never take the data lock, never touch another worktree. Write only in your own folder `C:\Users\Shared\Documents\erw-c997\runs\c1004\h<your number>\`.
- **Only the tables listed in `C:\Users\Shared\Documents\erw-c997\runs\c1004\public_tables.txt`** (557 of them; table, interval, first, last, rows, size, sector). A table that is not in that list is held or internal: do not open it.
- Real numbers only. Nothing filled, nothing guessed. If a table does not hold it, say so.
- No em dashes in anything you write. No personal address in any request header.
- A CSV starts with `#` lines that say what it is, where it came from and what is left out: **read them first.** Skip them by counting them. Never `read_csv(comment="#")`: it cuts rows that hold a `#`.
- Python is `C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe` (polars, pandas, numpy, scipy, pyarrow, matplotlib). Set `OPENBLAS_NUM_THREADS=1` and `POLARS_MAX_THREADS=3`. The machine has 16 GB shared by several windows: one process at a time, under 1 GB, each run about a minute at most.
- Write every script to a file with the Write tool and run it by name. No heredocs, no long `python -c`. A permission prompt would stop the run.
- Compact copies of the big hourly tables are in `C:\Users\Shared\Documents\erw-c997\runs\c1004\cache\` (parquet; `manifest.csv` says which table each is): `ba_demand` (demand and day-ahead forecast of every balancing authority, July 2018 on), `eia930_subba_demand_hourly_2019` to `_2026` (zones inside the big grids, to 27 November 2026) and `subba_demand_window` (25 September to 23 December 2026), `region_fuel` and `ba_supply` (generation by fuel), `region_hourly`, `ba_wind_solar`, `region_weather` and `grid_weather_hourly` (temperature), `ercot_zone_load`. Use them. `runs/c1004/peek.py <table> [rows]` prints any table's header, columns and variables.
- The web: up to 12 searches each, to answer one question only: has this been published? Search first, then read at most a few pages. Open nothing on a host listed in `C:\Users\Shared\Documents\erw-c997\warehouse\thesis\closed_hosts.csv`. Never sign in, never get round a refusal.

## Traps other sessions fell into

- EIA-930 has bad hours. The ERW's rule: an hour is used when it is above zero and within 25 percent of the median of the four hours around it. Read `known_data_faults` too.
- Balancing authorities change shape: members leave, new ones appear, a code stops. A step in one night is a change of reporting, not a datacenter. Look at the series before you trust a difference.
- Rooftop solar hides demand by day. It hides nothing at night.
- 2026 is not whole. Compare the same months, or a rolling twelve months.
- Weather: a hot year is not growth. Compare hours at the same temperature, or mild hours when neither heating nor cooling runs.
- "Commercial" is not "datacenter". Say what the table says.
- Statements of large-load megawatts must never be summed across utilities: they overlap.
- Two routes that read the same wrong subset agree. Print every value of the columns you filter on.

## What to hand back

In your folder: `report.md`, the scripts, and one CSV a finding. For each of your two candidates, `report.md` has:

```
finding:        one sentence with its number
number:         the figure, its unit, the period, and the range it takes under the other fair definitions you tried
tables:         each table used, and its newest date
how:            the steps, in five lines or fewer, and the script's name
second look:    how you checked it another way, and what came out
why not shown:  what you searched, the nearest thing published (with its address), and what is new here
what kills it:  the strongest objection, and what the tables say to it
who stops:      the investor, the lab, the planner: one line each, the belief it moves
chart:          the one chart, its axes, and the title in plain words
```

Look at more than two before you choose; list the ones you dropped, one line each, with the number and the reason. Your final reply is at most 45 lines: the two findings, their numbers and ranges, the strongest objection to each, and the path of the report.
