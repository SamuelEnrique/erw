# Chain 920, Part BE: twenty questions (q1081 to q1100), written before any table was opened for them (17 December 2026, about 00:01 UTC)

The next twenty, in the way of Parts A to BD. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column). No table's data was read before this file was committed: only `coverage.csv`'s spans and row counts (`runs/c920/least_used_be.txt`, the count of each table's earlier questions, Part BD's included). Tables the ERW computes from forecasts or models of its own are left out: a post should carry a publisher's figure. Every table below was also looked up by name in `runs/c920/all_q_from_csv.txt`.

**Each question names its span**, from the newest month, quarter, week or day that `coverage.csv` gives for its table (round Y48's lesson). A day the coverage gives as the last may be partial, so a span ends the day before it.

**Checked three ways** (round Y51's lesson): against the 1,080 questions before them by subject and by table (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`), and against the bodies of the kept findings in `candidates.md`, not their titles alone. Each table below was asked once before; each question asks it a new measure:

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1081 | price spikes at Texas's hubs this autumn | q842 asked the dearest place in the first half of December |
| q1082 | the warmest autumn where each grid's weather is measured | q459 asked Christmas Day |
| q1083 | the Pacific's El Nino index this summer against each year since 1950 | q365 asked whether this winter is El Nino or La Nina |
| q1084 | the gasoline America bought this year so far | q359 asked each state, per person |
| q1085 | the crude oil America's refineries ran this autumn | q685 asked jet fuel made before Christmas |
| q1086 | the gasoline held in America's tanks | q641 asked jet fuel |
| q1087 | the company that added the most battery power | q454 asked the owners of the most |
| q1088 | Glen Canyon Dam's electricity | q341 asked Hoover Dam |
| q1089 | the state whose federal land and water gave the most gas | q559 asked the oil, against ten years ago |
| q1090 | America's largest refinery | q388 asked the number of refineries |
| q1091 | the country with the most power from the wind | q426 asked the sun |
| q1092 | the EU country that added the most public chargers | q394 asked Europe against America |
| q1093 | the EU country that heats and cools most from renewables | q598 asked all energy |
| q1094 | Luxembourg's imports this year | q759 asked December against June |
| q1095 | Austria's sun this year | q549 asked its dams |
| q1096 | Britain's offshore wind this spring | q633 asked all renewables |
| q1097 | Britain's own gas, from the North Sea | q581 asked winter against summer use |
| q1098 | the country whose CO2 from energy rose most in 2025 | q420 asked each person's |
| q1099 | the province with the most of Canada's power stations | q574 asked wind and solar |
| q1100 | the state that gained the most energy jobs | q114 asked clean energy against fossil fuels |

**Considered, and not asked,** because an earlier question or a kept finding holds the subject:
- West Texas below zero (F3, q64), Austria's net exports (q653), Botswana (q593), diesel and heating oil (E1, q50; q90), propane (q90);
- uranium production (q456, the same measure again), the Strategic Petroleum Reserve (J1, q141), Norway's reservoirs (q342);
- smart meters (q113), new homes (q350), large loads (V2).

## BE1. America this autumn

- **q1081.** How many quarter-hours from 1 October to 15 December 2026 did real-time power at each of Texas's hubs sell above USD 1,000 a MWh, and which month had the most? (`ercot_rtm_node_prices`)
- **q1082.** Where the grid's weather is measured, which region had its warmest autumn of the years held, 1 September to 5 November 2026, against the same days since 2019? (`noaa_grid_weather_daily`)
- **q1083.** How warm or cool was the Pacific's El Nino index for June to August 2026, against the same season of each year since 1950? (`noaa_cpc_oni_monthly`)
- **q1084.** How much gasoline did America buy from January to May 2026, against the same months of each year held? (`fhwa_motor_fuel_monthly`)
- **q1085.** How much crude oil did America's refineries run from 1 September to 16 October 2026, against the same weeks of each year held? (`eia_refinery_weekly`)
- **q1086.** How much gasoline did America hold in its tanks at the end of July 2026, against the end of July of each year held? (`eia_petroleum_stocks_monthly`)

## BE2. What America has built

- **q1087.** Which company added the most battery power to America's grids from August to October 2026, and how much? (`storage_owners_monthly`)
- **q1088.** How much electricity did Glen Canyon Dam make in the water year to September 2025, against each water year held? (`usbr_hydropower_monthly`)
- **q1089.** Which state's federal land and waters gave the most natural gas in 2025, and how much against 2024? (`onrr_production_annual`)
- **q1090.** Which is America's largest oil refinery on 1 January 2026, and what share of the country's capacity is it? (`eia_refinery_capacity_annual`)

## BE3. The world's power

- **q1091.** Which country made the largest share of its electricity from the wind in 2025, and whose share rose the most from 2024? (`owid_ember_electricity_annual`)
- **q1092.** Which European Union country added the most public charging points for electric cars in 2025, against 2024? (`eurostat_ev_recharging_annual`)
- **q1093.** Which European Union country took the largest share of its heating and cooling from renewables in 2025, and the smallest? (`eurostat_renewable_shares_annual`)
- **q1094.** How much of the electricity Luxembourg used from January to June 2026 came from abroad, against the same months of each year held? (`ilr_luxembourg_electricity`)
- **q1095.** How much electricity did Austria make from the sun from January to July 2026, against the same months of each year held? (`statat_austria_electricity_monthly`)
- **q1096.** How much electricity did Britain's offshore wind make in April to June 2026, against the same quarter of each year held? (`desnz_uk_renewables_quarterly`)
- **q1097.** How much gas did Britain produce from its own fields in April to June 2026, against the same quarter of each year since 1998? (`desnz_uk_gas_quarterly`)

## BE4. Carbon, capacity and jobs

- **q1098.** Which country's carbon dioxide from energy rose the most from 2024 to 2025, and how much did the world's? (`eia_world_energy_co2_annual`)
- **q1099.** Which Canadian province held the most of Canada's power station capacity in 2025, and how much of it was hydro? (`statcan_generating_capacity_annual`)
- **q1100.** Which state gained the most energy jobs from 2024 to 2025, and which lost the most? (`doe_useer_employment`)
