# Chain 920, Part BH: twenty questions (q1141 to q1160), written before any table was opened for them (17 December 2026, about 01:30 UTC)

The next twenty, in the way of Parts A to BG: questions a reader of December, the holidays and the turn of the year might ask. Each was written down before any of its tables was opened.

**Which tables.**
- Each table is public in `docs/licenses.md` (its verdict column).
- No table's data was read before this file was committed. What was read:
  - `coverage.csv`'s spans and row counts;
  - `runs/c920/least_used_bh.out`: each public table's count of earlier questions, Part BG's included;
  - the connectors' own descriptions of their columns.
- Tables the ERW computes from forecasts or models, and its own indexes of attention, are left out.
- Every table below was asked once before.

**Each question names its span.** The span comes from the newest year, quarter, month or week that `coverage.csv` gives for its table (round Y48's lesson).

**Checked against the 1,140 questions before them,** by subject and by table (round Y51's lesson). The sources were `runs/c920/all_q_from_csv.txt` and `all_q_titles.txt`, searched with broad words: longest, biogas, data centre with Europe, winter, the uranium's countries.

| Question | Subject | The earlier question it differs from |
|---|---|---|
| q1141 | the states where heating oil and propane cost the most and the least | q90 asked dearer this winter than last |
| q1142 | the week Norway's hydropower lakes are fullest, and 2026's peak | q342 asked how full going into winter |
| q1143 | the months winter storms and freezes cost America a billion dollars | q362 asked how many disasters in a year |
| q1144 | gas burned by homes against power plants, and the year they crossed | q369 asked wells |
| q1145 | the energy tax credits by kind, and their money | q377 asked how many claimed |
| q1146 | the European countries that added the most public charging | q568 asked how fast it grows, in total |
| q1147 | the countries America's reactors buy uranium from | q351 asked the share from American mines |
| q1148 | the oil and gas wells drilled in America, by month | q352 asked rigs |
| q1149 | renewable natural gas in America's fuel | q409 asked biodiesel and renewable diesel |
| q1150 | the regions where wind and solar contracts sign at the lowest price | q415 asked the price against ten years ago |
| q1151 | the Atlantic storms that lasted the longest | q366 asked how many hurricanes |
| q1152 | the months of the year offshore platforms have the most incidents | q371 asked fires, injuries and spills in a year |
| q1153 | the nuclear plants with the most inspection findings | q367 asked how many findings in a year |
| q1154 | the grids that call alerts in winter | q57 asked any alert this year against last |
| q1155 | the grids that use more electricity than in 2019 | q677 asked the most growth in one year |
| q1156 | who uses the Faroe Islands' electricity | q588 asked wind and water |
| q1157 | the Åland Islands' electricity brought by cable | q614 asked their own wind; q660 (another table) the homes |
| q1158 | the countries Luxembourg buys its electricity from | q589 asked the share brought in |
| q1159 | Tajikistan's electricity made, against 1991 | q616 asked the share sold abroad |
| q1160 | the European countries whose data centres use the most | q356 asked Ireland against its homes |

## BH1. Winter at home

- **q1141.** In the newest week held (to 19 October 2026), in which states did homes pay the most and the least for heating oil and for propane, and how wide is each gap? (`eia_heating_fuel_prices_weekly`)
- **q1142.** In which week of the year are Norway's hydropower lakes usually fullest (1995 to 2025), and was 2026's highest filling to mid-October lower than every year's held? (`nve_norway_reservoirs_weekly`)
- **q1143.** In which months of the year have winter storms and freezes cost America a billion dollars or more, from 1980 to October 2024, and what did they cost in all? (`noaa_ncei_billion_disasters`)
- **q1144.** How much natural gas did America's homes burn in 2025, against its power plants, and in which year did power plants first burn more than homes? (`eia_gas_balance_annual`)
- **q1145.** Which energy tax credit took the most money on America's tax returns in 2023, the clean energy credit for homes or the home improvement credit, against 2022? (`irs_soi_energy_credits_annual`)

## BH2. Fuels, contracts and charging

- **q1146.** Which European countries added the most public charging power for electric cars in 2025, and which the most since 2019? (`eurostat_ev_recharging_power_annual`)
- **q1147.** From which countries did America's reactor owners buy their uranium in 2025, and how much from Russia against 2015? (`eia_uranium_marketing_annual`)
- **q1148.** How many oil and gas wells were drilled in America in February 2026, against February of each year held? (`eia_drilling_monthly`)
- **q1149.** How much renewable natural gas went into America's fuel in 2025, against 2015, and how much of all renewable fuel was it? (`epa_rfs_fuel_annual`)
- **q1150.** In which region of America did wind contracts, and solar contracts, sign at the lowest price in the newest years held (2023 to June 2025)? (`lbnl_ppa_prices`)

## BH3. Storms, platforms, plants and grids

- **q1151.** Which Atlantic storms from 2000 to 2025 lasted the longest, and how long did 2025's longest last? (`nhc_hurdat2_track_points`)
- **q1152.** In which months of the year did America's offshore oil and gas platforms report the most incidents, 2018 to 2024, and how quiet is December? (`bsee_offshore_incidents`)
- **q1153.** Which of America's nuclear plants had the most inspection findings from 2015 to 2024, and how many of them were more serious than green? (`nrc_rop_findings`)
- **q1154.** Which of America's grids have called alerts in December, January and February, and on how many winter days since 1998? (`grid_all_alerts`)
- **q1155.** How many of America's grids used more electricity in 2025 than in 2019, and which grew the most over the six years? (`eia930_demand_growth`)

## BH4. Islands and small countries

- **q1156.** Who used the Faroe Islands' electricity in 2025, homes, fishing and industry or others, against 2015? (`hagstova_faroe_electricity_annual`)
- **q1157.** How much of the Åland Islands' electricity came by cable from Sweden or Finland in 2025, against 2000? (`asub_aland_electricity_annual`)
- **q1158.** From which countries did Luxembourg bring its electricity in 2024, and how did Germany's share change since 1990? (`statec_lu_electricity_trade_annual`)
- **q1159.** How much electricity did Tajikistan make in 2025, against 1991, and in which year the least? (`stat_tj_tajikistan_electricity_annual`)
- **q1160.** Which European countries' data centres used the most electricity in 2024, and how much did each grow since 2020? (`eurostat_data_centre_electricity_annual`)
