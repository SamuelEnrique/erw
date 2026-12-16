# Chain 920, Part AO: twenty questions (q761 to q780), written before any table was opened for them (16 December 2026, 17:40 UTC)

The next twenty, in the way of Parts A to AN: questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened. The tables were taken from those no question had used (`runs/c920/unused_after_an.txt`, 32 tables).

**Checked against the 760 before it** (`runs/c920/all_q_titles.txt`):
- Four were turned to a measure not asked before:
  - Canada: q157 asked whether the US buys more from Canada than it sells; q765 asks which December took the most, month by month over the years held;
  - Christmas week's cold: q459 asked Christmas Day, q749 the week in 2021 to 2023; q771 asks 2019 against 2024;
  - reactors: q53 and q103 asked how many are switched off; q777 asks which reactor ran below full power on the most days;
  - forecasts: q481 asked how far off the grid's own forecast of Christmas Day was; q769 asks what the ERW's forecast expects for this Christmas.

Every table named below has the ERW verdict public in `docs/licenses.md` (the "ERW verdict" column), read before this record; the tables themselves were not.

**Rules carried from earlier rounds:**
- **As since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.

## OA. The grids' trade, the winters before

- **q761.** On Christmas Day 2019, which grid took in the most power from its neighbours, against its ordinary December weekdays? (`eia930_ba_interchange_hourly_2019`)
- **q762.** In December 2020, the first winter of the pandemic, did the grids trade more or less power with each other than in December 2021? (`eia930_ba_interchange_hourly_2020`, `eia930_ba_interchange_hourly_2021`)
- **q763.** In the winter events the ERW lists, which pair of grids carried the most power between them? (`interchange_event_pairs`)
- **q764.** Which grid trades power with the most neighbours, and how many of its neighbours are across the border in Canada or Mexico? (`ba_trade_partners`)
- **q765.** In which December of the years held did the lower 48 states take the most power from Canada, net? (`eia930_all_interchange`)

## OB. Demand and the ERW's own forecasts

- **q766.** Which December had the highest single hour of demand in the lower 48 states, and how near did it come to that year's summer peak? (`eia930_all_history`)
- **q767.** In the latest day held, what share of the lower 48's power came from gas, from coal and from the wind? (`eia930_generation_latest`)
- **q768.** For which grids do EIA's hourly figures, added up over a year, differ most from their annual totals? (`eia_annual_crosscheck_ba`)
- **q769.** What does the ERW's own demand forecast expect for Christmas Day 2026, against the days around it? (`predict_demand_forecasts`)
- **q770.** What does the ERW's own price forecast expect for the last week of December 2026, against the first? (`predict_price_forecasts`)

## OC. Cold and alerts

- **q771.** Was the week from Christmas to New Year's Day warmer in 2024 than in 2019, region by region? (`noaa_region_station_hourly_2019`, `noaa_region_station_hourly_2024`, `noaa_region_stations`)
- **q772.** In which months does the ERW's model of California's Flex Alerts put the risk highest, and is December ever among them? (`flex_alert_model`)
- **q773.** Which week of the year drew the most stories about friction in the energy news, and was any in December? (`friction_index_weekly`)

## OD. Places, wires and companies

- **q774.** Which state is split among the most electric utilities' service territories? (`utility_service_territories`)
- **q775.** Which wires company serves the most of ERCOT's price nodes? (`ercot_node_wires_utilities`)
- **q776.** How many of ERCOT's price nodes sit on the highest-voltage lines, against lower voltages? (`ercot_node_transmission`)
- **q777.** Which nuclear reactor ran below full power on the most days held? (`nrc_reactor_status`)
- **q778.** Which state is home to the most of the energy companies the ERW lists, and of what kind are they? (`energy_companies`)
- **q779.** How many jobs does building a wind farm carry for each MW, against a solar farm, by the JEDI models' multipliers? (`nlr_jedi_multipliers`)
- **q780.** Which source has the most known data faults the ERW records? (`known_data_faults`)
