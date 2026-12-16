# Chain 920, Part AN: twenty questions (q741 to q760), written before any table was opened for them (16 December 2026, 17:19 UTC)

The next twenty, in the way of Parts A to AM: questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened. The tables were taken from those no question had used (`runs/c920/unused_after_am.txt`, 58 tables).

**Checked against the 740 before it** (`runs/c920/all_q_titles.txt`):
- Three were replaced before this record, as repeats:
  - how many reactors are switched off around Christmas (q53, q103);
  - how many coal mines are still working (q353);
  - which ERCOT nodes ran furthest from the hub last December (q730).
- Three were turned to a measure not asked before:
  - New Year's Eve: q7, q62 and q262 asked the country's grid at midnight and against Christmas Eve; q746 asks the grids' own sub-regions, the evening against other December Thursdays;
  - Luxembourg: q589, q658 and q700 asked imports, renewables and solar; q759 asks December's use against June's;
  - coal mines: q353 asked how many are working; q755 asks where mines closed in the last ten years.

Every table named below has the ERW verdict public in `docs/licenses.md` (the "ERW verdict" column), read before this record; the tables themselves were not.

**Rules carried from earlier rounds:**
- **As since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.

## NA. Trade across the wires at the holidays

- **q741.** On Christmas Day 2023, which pair of neighbouring grids sent the most power between them, and is it the same pair as on an ordinary December weekday? (`eia930_ba_interchange_hourly_2023`)
- **q742.** Is the power traded between grids on New Year's Day higher or lower than on December weekdays, and has that changed from 2018 to 2024? (`eia930_ba_interchange_hourly_2018`, `eia930_ba_interchange_hourly_2024`)
- **q743.** In Winter Storm Elliott (23 to 25 December 2022), which grid's net imports swung furthest from its ordinary December? (`eia930_ba_interchange_hourly_2022`)
- **q744.** So far this December, which grid has taken power from its neighbours in the largest share of its hours? (`eia930_ba_interchange_hourly_2026`)

## NB. Pieces of the grid at the turn of the year

- **q745.** On Christmas Day 2020, the first Christmas of the pandemic, which piece of a big grid fell furthest below its December weekdays? (`eia930_subba_demand_hourly_2020`)
- **q746.** Which piece of a big grid ran furthest above or below its other December Thursdays on New Year's Eve 2023, from 6 pm to midnight? (`eia930_subba_demand_hourly_2023`)
- **q747.** Which pieces of the big grids peak in winter rather than in summer, in 2021 and in 2022? (`eia930_subba_demand_hourly_2021`, `eia930_subba_demand_hourly_2022`)
- **q748.** What is the highest hour of demand so far this December in any piece of a big grid, against its highest hour of last summer? (`eia930_subba_demand_hourly`)

## NC. Cold at the turn of the year

- **q749.** How many hours below freezing did each grid region have from Christmas to New Year's Day, in 2021, 2022 and 2023? (`noaa_region_station_hourly_2021`, `noaa_region_station_hourly_2022`, `noaa_region_station_hourly_2023`)
- **q750.** How far off was the forecast temperature a day ahead on the coldest days held, against ordinary days? (`weather_forecast_issued_hourly`, `noaa_station_weather_hourly`)
- **q751.** Which weather station among those the grids are measured by recorded the lowest temperature on 24 December 2022, and in which grid? (`noaa_station_weather_hourly`, `noaa_grid_weather_stations`)

## ND. Prices by the hour and the place

- **q752.** How did December's price in the hours between peak and off-peak compare with July's, and how many such hours does December hold? (`shoulder_hours_monthly`)
- **q753.** In which window of the day did power cost most in winter, against summer? (`price_years_by_window`)
- **q754.** How many ERCOT nodes averaged below the hub across December 2025, and in which counties are most of them? (`node_basis_daily`, `ercot_node_places`)

## NE. Counted at the year's end

- **q755.** Which state had the most coal mines close in the last ten years held? (`msha_coal_mines`)
- **q756.** Which metro area grew fastest in people in the latest year held, and by how many? (`census_metro_population`)
- **q757.** Which state has the most electricity distribution systems listed, and how many utilities run them? (`eia861_distribution_systems`)
- **q758.** How much storage was waiting in each grid operator's queue at the newest snapshot, against a year before? (`iso_queue_snapshot_summary`)
- **q759.** How much more electricity does Luxembourg use in December than in June? (`ilr_luxembourg_electricity`)
- **q760.** Which energy stories drew the most attention in the weeks of December held? (`attention_index_weekly`)
