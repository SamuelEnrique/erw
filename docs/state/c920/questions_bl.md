# Chain 920, Part BL: twenty questions (q1221 to q1240), written before any table was opened for them (17 December 2026, about 02:50 UTC)

The next twenty, in the way of Parts A to BK: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - `runs/c920/least_used_bl.out`: each public table's count of earlier questions, Part BK's included.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out.
- Every table below was asked once or twice before. Most of them run to 2025 or 2026: round Y61's readers called a 2024 figure posted at the end of 2026 stale.

**Each question names its span.** The span comes from the newest year, quarter, month, week or day that `coverage.csv` gives for its table (round Y48's lesson).

**Checked against the 1,220 questions before them,** by subject and by table (round Y51's lesson). The sources were `runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`, searched by each table's name. Each question below takes an angle its table's earlier questions did not.

**Round Y61's lessons, applied to the choice:** no question asks for a pattern the trade knows already (summer gas burn, Europe's coal decline, the Plains' wind); a question about a total asks which part moved it.

| Question | Subject | The earlier questions it differs from |
|---|---|---|
| q1221 | propane's price for homes, against every October since 2012 | q90 asked this winter against last; q1141 the states' gap |
| q1222 | wind's largest share of an hour in December 2026 | q841 asked each fuel's share of two weeks |
| q1223 | Britain's homes' electricity in the winter quarter, ten years on | q699 asked imports; q805 winter against summer |
| q1224 | the utility whose sales to businesses grew most | q575 asked the largest seller; q811 homes by state |
| q1225 | Texas's batteries' day-ahead sales by month, December to August | q447 asked this year against last |
| q1226 | the days a tenth of the nuclear fleet was out | q621 asked the longest outage; q817 New Year's Day |
| q1227 | the oldest generator retired in 2025 | q1015 asked the megawatts retired |
| q1228 | the kind of event that cut power to the most customers | q111 asked the count; q344 winter storms |
| q1229 | the wood pellets America sold abroad | q725 asked the price; q1135 the mills |
| q1230 | the balancing areas that made less electricity | q694 asked the most and the fastest growing |
| q1231 | the states where very large new loads were made public | q580 asked Texas only |
| q1232 | small businesses' electricity prices in the EU | q634 asked mid-sized factories |
| q1233 | the countries that bought America's coal | q515 asked its price |
| q1234 | Canada's electricity sold abroad, against its most | q720 asked its losses |
| q1235 | Canada's electricity from the wind | q651 asked industry's own power |
| q1236 | Scotland's electricity sent to the rest of the UK | q400 asked its renewables' share |
| q1237 | the part of Britain making the most from the sun | q610 asked all renewables |
| q1238 | the Brazilian region whose use grew most | q591 asked homes against industry; q785 December against June |
| q1239 | the Netherlands' electricity from natural gas | q509 asked wind and sun; q957 wind in a month |
| q1240 | southeast Europe's electricity from coal | q590 asked the sun in December; q1019 the sun by country |

## BL1. Winter, the holidays and the home

- **q1221.** How much did a gallon of propane cost America's homes in the week of 19 October 2026, against the same week of each year since 2012? (`eia_heating_fuel_prices_weekly`)
- **q1222.** In which hour from 1 to 13 December 2026 did wind make its largest share of the lower 48's electricity, and how large was that share? (`eia930_all_generation`)
- **q1223.** How much electricity did Britain's homes use in January to March 2026, against the same quarter of 2016? (`desnz_uk_electricity_quarterly`)
- **q1224.** Which American utility's sales to businesses grew the most from January to July 2019 to the same months of 2026? (`eia861m_utility_sales_monthly`)
- **q1225.** In which month from December 2025 to August 2026 did Texas's batteries sell the most energy a day ahead, and how much against December 2025? (`ercot_storage_dam_awards_monthly`)

## BL2. Plants, outages and fuel

- **q1226.** On how many days of 2026, to 21 October, was a tenth or more of America's nuclear capacity out of service, against the same days of 2016? (`eia_nuclear_outages_facility_daily`)
- **q1227.** What was the oldest generator America retired in 2025, and how many years had it run? (`eia860m_retired_generators_all`)
- **q1228.** Which kind of event cut power to the most American customers in 2025, against 2016? (`doe_oe417_events`)
- **q1229.** How much of the wood pellets America made from January to May 2026 was sold abroad, against the same months of 2016? (`eia_wood_pellets_monthly`)
- **q1230.** Which of America's balancing areas made less electricity in 2025 than in 2023, and by how much? (`eia_annual_generation_ba`)

## BL3. Data, money and trade

- **q1231.** Which state had the most very large new loads, such as data centres, made public from May 2024 to September 2026, and how many megawatts did they ask for? (`large_load_public`)
- **q1232.** In which EU country did the smallest businesses pay the most for electricity in 2025, against 2021? (`eurostat_nonhousehold_bands_annual`)
- **q1233.** Which country bought the most American coal in 2025, against 2015? (`eia_coal_trade_price_annual`)
- **q1234.** How much electricity did Canada sell abroad in 2025, against the year it sold the most? (`statcan_power_disposition_annual`)
- **q1235.** How much of Canada's electricity came from the wind in 2025, against 2005? (`statcan_generation_class_annual`)

## BL4. Abroad

- **q1236.** How much electricity did Scotland send to the rest of the UK in 2025, against 2010? (`desnz_uk_nations_electricity_annual`)
- **q1237.** Which part of Britain made the most electricity from the sun in 2025, against 2015? (`desnz_regional_renewables_annual`)
- **q1238.** Which Brazilian region used the most more electricity in 2025 than in 2015? (`epe_brazil_consumption_monthly`)
- **q1239.** How much of the Netherlands' electricity came from natural gas from January to July 2026, against the same months of 2016? (`cbs_netherlands_electricity_monthly`)
- **q1240.** How much of southeast Europe's electricity came from coal from 1 January to 22 October 2026, against the same span of 2020? (`energy_charts_southeast_europe_daily`)
