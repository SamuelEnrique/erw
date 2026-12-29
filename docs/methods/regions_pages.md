# The whole country's page files (`site/data/regions/`)

Session 8001, chain 501 part B, 19 November 2026. Builder: `warehouse/derived/region_files.py`. The files' shapes, keys and units: `docs/state/page_files_regions.md` (the contract the three other windows code against). No table is written and no request is made; every figure is computed from tables in `warehouse/output`.

## Inputs

| Table | What is read |
|---|---|
| `eia930_ba_demand_hourly` | each balancing authority's hourly demand (EIA's adjusted value where printed) |
| `eia930_ba_supply_hourly` | each authority's net generation (the first and last hour of a generation-only authority) |
| `eia930_region_hourly` | each region's net generation and total interchange |
| `eia930_region_fuel_hourly` | each region's net generation by source (`docs/methods/eia930_region_fuel_hourly.md`) |
| `region_weather_hourly` | each region's population-weighted temperature (`docs/methods/region_weather.md`) |
| `eia930_region_pair_hourly` | each region pair's hourly flow, both sides' reports |
| EIA-930 reference tables | codes, names, time zones, regions, "Generation Only BA", activation and retirement dates |

## A region's demand

The sum of the demand of the region's balancing authorities that file demand: U.S. authorities that EIA's reference tables do not mark "Generation Only BA", each counted from its activation date to its retirement date. An hour is written only when every one of them active that hour holds a value. Generation-only authorities file no demand, so they are not waited for.

`eia930_region_hourly` writes a region's demand only when every authority of the region holds demand, the generation-only ones included, so it holds no demand at all for the Carolinas, the Northwest, the Southeast and the Southwest, and the Midwest's only from September 2022 to May 2025. That is why the page files sum the authorities themselves.

Time zones: the zone of most of the region's demand by EIA's reference (Pacific for California and the Northwest, Arizona for the Southwest, Eastern for the Carolinas, Florida, the Mid-Atlantic, New England and New York, Central for Central, the Southeast, Tennessee and Texas), and Central for the Midwest, as the seven grids' files count MISO's days (EIA gives MISO Eastern, its market's clock). An authority's own file uses EIA's zone for it, MISO again Central.

## Demand files

- **Hours used:** those that pass the impossible-value rule of the seven grids' files (`demand_growth.screened`: held, above zero, within a quarter of the median of the four hours around, within the authority's own range).
- **Daily:** each local day from the first held to the last; the day's demand (MWh) and peak (MW, with its hour) only for a day whose every hour is used, every hour of the local calendar day (23, 24 or 25 of them), so the first and last days of a record, which it holds only in part, have none (session 8009, data request 328).
- **Which demand.** `eia930_ba_demand_hourly` holds EIA's adjusted demand where the six-month file prints it, else the demand as reported (its `x_basis` says which). No hour is moved: California's hours, which EIA's per-authority workbook dated one hour late from November 2023 to 2 December 2025 and which the seven grids' files set back, are taken as the six-month files date them. The file of each of the seven grids' authorities (`demand/ba/erco.json` and the others) carries an `alike` object setting its yearly averages beside `demand_growth.json`'s; on the build of 19 November 2026 they were equal in every whole year, California's included (session 8009, data request 329).
- **Growth:** `demand_growth.summarize`, the function that builds `site/data/demand_growth.json`, its keys unchanged: each whole year's average, peak and hourly profile, the months, the year to date, growth since 2019.
- **Weather** (regions only, built with `--weather`; without it a file keeps the weather object it had): `demand_weather.analyse`, the function behind `site/data/demand_weather.json`, with the same 48 lines fitted on 2019 to 2021 and the same years left out in turn. Two differences: the region's heating and cooling degrees are taken from its weighted temperature (base 65 F), where the seven grids' are taken at each station and then weighted, since `region_weather_hourly` holds the weighted temperature only; and no dew point term is used. A figure is written only when at least 95 percent of its hours are used, as for the seven grids; `region_weather_hourly` holds 80 to 99 percent of each region's hours, so many regions' yearly energy figures are blank by that rule, not by any fault of the fit.
- **Weather coverage** (session 8010, data request 546): each region's weather object carries `coverage`, the hours of each local year its weighted temperature holds (`region_weather_hourly`); a year under 95 percent writes no figure. On 19 November 2026 the Southeast held 94.5 percent of 2019, 95.4 of 2022, 95.5 of 2023, 90.8 of 2024 and 87.6 of 2025; a figure needs 95 percent of the hours that hold both demand and weather, which none of its years after the training years reached.
- **Where a region and a grid cover the same ground** (Texas and ERCOT, the Mid-Atlantic and PJM, New York and NYISO, New England and ISO-NE), the file's `alike` object sets the region's yearly average beside the grid's from `demand_growth.json`. Both stand. On the first build they were equal to the tenth of a megawatt in every whole year from 2019 to 2025 for all four pairs; the region sums the authorities EIA places in it from the six-month files and the grid's file reads that one authority's own workbook, so a difference would mean the region holds another authority's demand (the Mid-Atlantic also holds OVEC) or the two files hold an hour differently.

## Mix files

The form of `site/data/mix/*.json`. A day is complete when every one of its local hours is held in `eia930_region_fuel_hourly` (storage aside, which is blank before July 2024); a month is written when at least 90 percent of its days are complete. For each month and year, the mean of each local hour over the complete days, for each source, demand and net generation (the sum of the eight sources), and each source's energy and share. The newest 35 local days are carried hour by hour (`hourly`), with net imports (EIA's total interchange with its sign turned).

A source no authority of the region has printed in any held hour since July 2018 (every value zero) is drawn blank, not as 0 MW: its averages, energy and share are null, and the file names it in `sources_not_printed` (session 8011, data request 551; on 19 November 2026: wind in the Carolinas, Florida and the Southeast, storage in the Mid-Atlantic and Tennessee, coal, solar and storage in New York).

Check: Texas's monthly shares equal those of `site/data/mix/ercot.json` to the hundredth of a percent in every month read.

## The hours are as EIA stamps them (chain 1010, 29 December 2026)

These files move no hour. Two regions hold hours that stand an hour off in EIA's files, and the Grid tool says so under their views:

- **California.** California's demand stands an hour late from June 2022 and its generation from November 2023, both to 2 December 2025. The days and how they were measured, against CAISO's own load and supply, are in [eia930_caiso_break.md](eia930_caiso_break.md), "The late hours by column". In this file the average day of July has its solar centred at 12.9 to 13.0 on the Pacific clock in 2022, 2023 and 2026 and at 13.8 in 2024 and in 2025.
- **The Mid-Atlantic.** PJM's generation by fuel stands an hour early to 11 February 2025. No second source of PJM's hours by fuel is held, so the sun is the clock: for each day, the clock time of the centre of PJM's solar output in Eastern standard time, set beside that of Duke Energy Carolinas, which lies in the same band of longitude (`eia930_ba_wind_solar_hourly`). By the median of the days PJM's stands 1.04 to 1.17 hours earlier than Duke's in every year from July 2018 to 11 February 2025 (the seven days to 11 February: 1.06 earlier) and 0.06 and 0.05 hours later from 12 February to December 2025 and in 2026 (the seven days from 12 February: 0.10 later). In this file the Mid-Atlantic's July solar is centred at 12.2 to 12.4 in each year from 2019 to 2024 and at 13.5 in 2025 and 2026; the Carolinas' is at 13.2 to 13.3 in every year. It is measured on solar, the one fuel the sun gives a clock for; the other fuels come in the same file of EIA's.

Both are in the register of known faults (`eia930_ciso_hours_one_hour_late`, `eia930_pjm_fuel_hours_one_hour_early`), and the page's days are the register's. Setting the hours right in these files (California's rows taken off the region, set back and added again; PJM's days turned by one hour) waits for a rebuild; the sentence under the views then changes with the files.

## Trade files

From `eia930_region_pair_hourly`, by EIA's Eastern month. For a pair A-B (A before B by EIA's code), the table's first report is A's, read as power from A to B, and its second report is B's with its sign turned to the same direction. For region A, net imports from B by its own report are the first report with its sign turned and the neighbour's report is the second turned; for region B, its own report is the second and the neighbour's the first. The gap is the region's own report less the neighbour's, over the hours both reported. A region's total net imports for a month are written only when every neighbour's own report holds at least half the month's hours.

## Event files

The nine events of `/events`, their windows and baselines from `warehouse/derived/event_window.py` (the definitions the event pages are built on): Uri against the same calendar days of 2019 and 2020; the other eight against the same weekday 364 and 728 days earlier. So that every region's local days are inside it, an event's window runs from midnight of its first day in Eastern time to midnight after its last day in Pacific time, hour by hour. For each region: demand, net generation, net imports and generation by source; for each region pair, the flow from the first region to the second (the first side's report where held, else the second's). The baseline of an hour is the mean of the same hour at each baseline offset that holds it. Values are whole megawatts. Beside each pair's flow, `flow_mw_a` is the first region's own report and `flow_mw_b` the second's, turned to the same direction (session 8010, data request 545): a pair's flow and a region's net imports can differ because they rest on different reports, and these say which.

## Sizes (first build)

107 files, 28.7 MB: 13 region and 58 authority demand files (about 260 KB each), 13 mix files (145 to 300 KB), 13 trade files (6 to 22 KB), 9 event files (360 KB to 3.6 MB, COVID-19's 92 days the largest), the index (22 KB) and the boundaries (979 KB, `docs/methods/ba_boundaries.md`).

## Build

    python warehouse/derived/region_files.py --weather       # every file
    python warehouse/derived/region_files.py                 # every file, each keeping the weather object it had

The data machine's daily run calls the second form after the EIA-930 tables are brought to the newest hour (`docs/machines.md`).
