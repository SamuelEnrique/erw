# Chain 920, Part BF: twenty questions (q1101 to q1120), written before any table was opened for them (17 December 2026, about 00:30 UTC)

The next twenty, in the way of Parts A to BE. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Each is public in `docs/licenses.md` (its verdict column). No table's data was read before this file was committed: only `coverage.csv`'s spans and row counts (`runs/c920/least_used_bf.txt`, the count of each table's earlier questions, Part BE's included) and its `derived` column. Tables the ERW computes from forecasts or models of its own are left out: a post should carry a publisher's figure. Every table below was also looked up by name in `runs/c920/all_q_from_csv.txt`.

**Each question names its span**, from the newest month, week, day or list that `coverage.csv` gives for its table (round Y48's lesson). A day the coverage gives as the last may be partial, so a span ends the day before it. A list held as one snapshot is named by the month it was read.

**Checked three ways** (round Y51's lesson): against the 1,100 questions before them by subject and by table (`runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`), and against the bodies of the kept findings in `candidates.md`, not their titles alone. Each table below was asked at most once before; each question asks it a new measure:

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1101 | the year's strongest storm from the sun | q381 asked how many strong storms |
| q1102 | the sunniest year at each climate station | q361 asked December against June |
| q1103 | the coldest hour of 2026 at the grids' airport stations | q751 asked one day, 24 December 2022 |
| q1104 | all the crude in America's tank farms and pipelines | q434 asked Cushing alone |
| q1105 | what the central plains' grid paid for regulation | q467 asked its prices beside Texas's |
| q1106 | Texas's reserves by service this autumn | q601 asked 2026 against 2023, in total |
| q1107 | gas generators that can switch to oil while running | q463 asked how many can switch at all |
| q1108 | the battery energy each state holds, and beside solar | q551 asked the hours at full power |
| q1109 | the tallest wind turbines, by state | q552 asked their age |
| q1110 | solar panels that take light on both faces | q478 asked panels that follow the sun |
| q1111 | the oldest hydropower unit still turning | q513 asked the typical age |
| q1112 | gas power older than 50 years, by state | q544 asked coal set to close by 2030 |
| q1113 | pumped storage in development, by state | q496 asked all hydropower in development |
| q1114 | the single dam without power that could make the most | q564 asked the total |
| q1115 | the size of a typical large solar project | q531 asked its cost to build |
| q1116 | the utility whose territory covers the most ground | q774 asked the state split among the most utilities |
| q1117 | coal units fitted to scrub sulphur | none: the table is asked for the first time |
| q1118 | the Canadian province that bought the most power from the US | q697 asked the province that sold the most |
| q1119 | Moldova's imports this year | q573 asked how much it makes itself |
| q1120 | Malaysia's industry's electricity | q550 asked all use |

**Considered, and not asked,** because an earlier question or a kept finding holds the subject:
- heating oil and propane prices (q90; E1 kept diesel and heating oil), Norway's reservoirs (q342), the propane pipelines (q718), the grid's reserve margin for winter (q482);
- gas plants that can switch to oil, counted (q463), batteries' hours (q551), solar that follows the sun (q478).

## BF1. The sky, the cold and the oil in store

- **q1101.** What was the strongest geomagnetic storm from 1 January to 21 October 2026, and in how many years since 1932 was the year's strongest storm in the same days stronger? (`gfz_kp_index_3h`)
- **q1102.** Which of the climate reference stations held had its sunniest January to September in 2026, against the same months of each year it holds? (`noaa_uscrn_solar_monthly`)
- **q1103.** What was the coldest hour recorded at the airport stations the grids are measured by from 1 January to 6 November 2026, and where, against the coldest of each year since 2019? (`noaa_station_weather_hourly`)
- **q1104.** How much crude oil did America hold in its tank farms and pipelines at the end of July 2026, against the end of July of each year since 1981? (`eia_crude_tank_farm_stocks_monthly`)
- **q1105.** What did the central plains' grid (SPP) pay on average for an hour of regulation reserve in September 2026, against September 2025? (`spp_as_prices`)
- **q1106.** How much reserve power did Texas's grid buy on average each hour from 3 September to 12 October 2026, by service? (`ercot_as_quantities`)

## BF2. The plants that keep the lights on

- **q1107.** Of the gas generators that can switch to oil, how many can switch while running, in EIA's list of October 2026, and in which state the most? (`eia860_multifuel_generators`)
- **q1108.** Which state's batteries hold the most energy, in EIA's list of October 2026, and how much of it sits beside solar? (`eia860_storage_generators`)
- **q1109.** Which state's wind turbines stand the tallest on average, in EIA's list of October 2026? (`eia860_wind_generators`)
- **q1110.** How much of America's large solar uses panels that take light on both faces, in EIA's list of October 2026, and in which state the most? (`eia860_solar_generators`)
- **q1111.** Which is the oldest hydropower unit still in operation in America, in Oak Ridge National Laboratory's list of 2026, and how many units are 100 years old or more? (`ornl_eha_hydropower_units`)
- **q1112.** Which state has the most gas power capacity older than 50 years, in EPA's list of units of 2025? (`epa_needs_units`)

## BF3. What could be built, and who serves whom

- **q1113.** Which state has the most pumped storage hydropower in development, in Oak Ridge National Laboratory's list of 2026? (`ornl_hydropower_pipeline`)
- **q1114.** Which dam that makes no power could make the most, in Oak Ridge National Laboratory's list? (`ornl_npd_potential`)
- **q1115.** How large was the typical large solar project built in 2025, against those built in 2015? (`lbnl_solar_projects`)
- **q1116.** Which utility's service territory covers the most ground, in EIA's map of October 2026? (`utility_service_territories`)
- **q1117.** How much of America's coal power is fitted to scrub sulphur from its smoke, in EIA's list of October 2026, and in which state the most? (`eia860_emission_controls`)

## BF4. Abroad

- **q1118.** Which Canadian province bought the most electricity from the US from January to July 2026, against the same months of 2025? (`cer_electricity_trade`)
- **q1119.** How much electricity did Moldova import from January to August 2026, against the same months of each year since 2015? (`statbank_moldova_electricity_monthly`)
- **q1120.** How much electricity did Malaysia's industry use from January to June 2026, against the same months of each year since 2018? (`dosm_malaysia_electricity_monthly`)
