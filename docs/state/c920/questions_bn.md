# Chain 920, Part BN: twenty questions (q1261 to q1280), written before any table was opened for them (17 December 2026, about 03:25 UTC)

The next twenty, in the way of Parts A to BM: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - `runs/c920/least_used_bn.out`: each public table's count of earlier questions, Part BM's included.
- Tables the ERW computes from forecasts or models, its own indexes of attention, and its internal lists are left out.
- Every table below runs into 2025 or 2026: round Y61's readers called a 2024 figure posted at the end of 2026 stale.

**Each question names its span.** The span comes from the newest year, quarter, month, week or day that `coverage.csv` gives for its table (round Y48's lesson).

**Checked against the 1,260 questions before them,** by table and, since round Y63 found a repeat the table search missed (q1242 against q627), by subject words too (charger, diesel, permit, smart meter, Denmark, Kazakhstan, Brazil, jobs, pipelines and the rest), in `runs/c920/all_q_from_csv.txt`. Each question below takes an angle its table's earlier questions did not.

**Round Y63's lessons, applied to the choice:**
- Ten of the twenty are about the reader's own home, bill or drive (BN1 and BN2): round Y63's outsider stopped for nothing abroad.
- A question across years of money asks for a ratio or a price, not a sum of dollars as spent.
- A question chooses its base year by the run of years where it can (q1269 asks every year held).

| Question | Subject | The earlier questions it differs from |
|---|---|---|
| q1261 | the big utility whose homes paid the most a kilowatt-hour | q575 asked sales; q811 homes' use by state |
| q1262 | the state that added the most homes with solar sending power back | q501 asked the country; q812 the share by state; q1168 businesses |
| q1263 | the state whose homes paid the most for natural gas, against 2019 | q1002 asked the rise on 2025 |
| q1264 | the states that permitted the most more and the most fewer new homes than in 2019 | q350 asked where; q1188 the country |
| q1265 | the large utility whose customers' hours without power rose most since 2015 | q317 asked the most hours in 2025; q110 states |
| q1266 | diesel's price over gasoline's, region by region, against 2019 | q50 and q162 asked the country; q914 diesel's change |
| q1267 | the state that added the most fast chargers | q104 asked all chargers; q236 cars a charger |
| q1268 | electric cars registered, and the state whose number grew fastest | q105 asked cars per thousand people |
| q1269 | gasoline in the country's tanks in December, against every year held | q163 asked days of gasoline |
| q1270 | public stations selling fuels other than electricity | q52 asked chargers; q394 Europe |
| q1271 | the state whose power plants paid most for natural gas in 2025 | q643 asked the country in December |
| q1272 | the kind of energy job that grew most | q114 asked clean against fossil; q1100 states |
| q1273 | the length of a wind turbine's blades, 2025 against 2010 | q552 asked age; q1109 height by state |
| q1274 | the size of the average new large solar farm, 2025 against 2015 | q398 asked land; q1067 states |
| q1275 | how hard Britain's nuclear stations ran in 2025, against 2015 | q604 asked gas stations |
| q1276 | Denmark's electricity from wind, 2025 against 2005 | q612 asked imports; q1059 coal; q428 and q960 another table |
| q1277 | what Kazakhstan's growth in electricity came from | q569 asked coal's share |
| q1278 | the price of Australian coal, against 2019 | q457 uranium; q827 gas; q932 copper |
| q1279 | the Brazilian state with the most solar capacity | q698 asked plants switched on; q1040 the country's mix |
| q1280 | the Canadian gas pipeline that carried the most, against 2019 | q554 and q990 asked oil pipelines |

## BN1. The home and the bill

- **q1261.** Of the American utilities serving a million homes or more, whose homes paid the most for a kilowatt-hour from January to July 2026, and how much more than in the same months of 2019? (`eia861m_utility_sales_monthly`)
- **q1262.** Which state added the most homes sending power from their own solar panels back to the grid in 2025, against 2024? (`eia861_net_metering`)
- **q1263.** In which state did homes pay the most for natural gas from January to July 2026, and how much against the same months of 2019? (`eia_gas_prices_state_monthly`)
- **q1264.** Which state permitted the most more new homes in 2025 than in 2019, and which the most fewer? (`census_bps_state_annual`)
- **q1265.** Which large American utility's customers saw their yearly hours without power rise the most from 2015 to 2025? (`eia861_utility_reliability`)

## BN2. The drive and the holidays

- **q1266.** In the week of 7 December 2026, how much more did a gallon of diesel cost than a gallon of regular gasoline in each region, against the same week of 2019? (`eia_regional_retail_fuel_prices`)
- **q1267.** Which state added the most fast-charging ports for electric cars in 2025, against 2024? (`afdc_ev_charging_state_annual`)
- **q1268.** How many electric cars were registered in America in 2025, against 2020, and in which state did their number grow fastest? (`afdc_vehicle_registrations_annual`)
- **q1269.** How much gasoline did America hold in its tanks in the week of 4 December 2026, against the same week of each year held? (`eia_petroleum_stocks_weekly`)
- **q1270.** How many public stations sold fuels other than electricity to drivers in 2025, against 2015, and which fuel's stations grew the most? (`afdc_station_counts_annual`)

## BN3. Plants, power and work

- **q1271.** In which state did power plants pay the most for the natural gas delivered to them in 2025, and in which the least? (`eia923_fuel_receipts`)
- **q1272.** Which kind of American energy job grew the most from 2024 to 2025? (`doe_useer_employment`)
- **q1273.** How much longer are the blades of America's wind turbines that entered service in 2025 than those of 2010, in EIA's list of October 2026? (`eia860_wind_generators`)
- **q1274.** How large was the average large solar farm that entered service in 2025, against one of 2015, in the US solar facilities database of October 2026? (`uspvdb_solar_facilities`)
- **q1275.** How hard did Britain's nuclear power stations run in 2025, against 2015? (`desnz_uk_plant_loads_annual`)

## BN4. Abroad

- **q1276.** How much of Denmark's electricity came from wind in 2025, against 2005? (`dst_dk_electricity_supply_annual`)
- **q1277.** How much more electricity did Kazakhstan make in 2025 than in 2022, and from what? (`stat_kz_kazakhstan_electricity_annual`)
- **q1278.** What did a ton of Australian coal cost in November 2026, against November 2019? (`imf_commodity_prices`)
- **q1279.** Which Brazilian state has the most solar capacity in ANEEL's register of October 2026, and how much of Brazil's solar is it? (`aneel_siga_plants`)
- **q1280.** Which of Canada's natural gas pipelines carried the most from January to June 2026, and how much against the same months of 2019? (`cer_pipeline_throughput`)
