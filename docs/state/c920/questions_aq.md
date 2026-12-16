# Chain 920, Part AQ: twenty questions (q801 to q820), written before any table was opened for them (16 December 2026, 18:14 UTC)

The next twenty, in the way of Parts A to AP: questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened. The tables are those only one question had used (`runs/c920/table_use_counts.txt`) and none of Part AP had.

**Checked against the 800 before it** (`runs/c920/all_q_titles.txt`):
- Christmas Day and the batteries' offers are left alone (21 and 3 questions asked them).
- Four were turned to a measure not asked before:
  - Britain's quarters: q581 asked gas; q805 asks electricity;
  - homes' use: q66 asked each state's homes over a year; q811 asks December alone;
  - rooftop solar: q320 asked the share of homes' use the panels make; q812 asks the share of customers who have them;
  - Texas's wind and sun held back: q781 asked California's curtailment; q820 asks ERCOT's output below what it could have made.

Every table named below has the ERW verdict public in `docs/licenses.md` (the "ERW verdict" column), read before this record; the tables themselves were not.

**Rules carried from earlier rounds:**
- **As since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.
- **As since round Y40:** a comparison of months gives the figure per day beside the month's total when the months differ in length.

## QA. Fuel for the winter

- **q801.** Going into this winter, which state's stocks of oil products fell the most against a year before? (`eia_petroleum_stocks_state_monthly`)
- **q802.** How much natural gas did the European Union import in the newest December held, against December 2020? (`eurostat_gas_imports_monthly`)
- **q803.** How much coal did America's power plants take in during the newest year held, against ten years before? (`eia_coal_receipts_annual`)
- **q804.** In which EU country do homes use the most electricity, and how much against the EU as a whole? (`eurostat_household_electricity_annual`)
- **q805.** How much more electricity does Britain use in the winter quarter than in the summer quarter? (`desnz_uk_electricity_quarterly`)

## QB. The grids at the year's turn

- **q806.** In which year were America's grids most stressed, by the ERW's measure, and where does 2026 stand? (`grid_stress_yearly`)
- **q807.** Did the extra that Texas pays for power in its peak hours rise or fall in 2026? (`ercot_peak_premium_annual`)
- **q808.** Which pair of neighbouring grids sent the most power between them in the first half of December 2026, against the same days of 2025? (`interchange_pair_daily`)
- **q809.** How far off is the central plains grid's own forecast of demand in its coldest hours, against its mildest? (`spp_mtlf_hourly`)
- **q810.** How much battery capacity did America add in 2026, against 2025? (`storage_capacity`)

## QC. Homes and the bill

- **q811.** In which state did homes use the most electricity each in the newest December held, and which the least? (`eia861m_utility_sales_monthly`)
- **q812.** In which state do the most homes have their own solar panels, as a share of homes? (`eia861_distributed_generation`)
- **q813.** Which region of Great Britain cut its electricity use the most since the earliest year held? (`desnz_gb_regional_consumption_annual`)
- **q814.** How much more electricity will American factories use by 2030 in EIA's 2026 outlook? (`eia_aeo_industrial`)

## QD. Plants and their year

- **q815.** What is the oldest generator still running in America, and how old is the typical one? (`eia860m_operating_generators`)
- **q816.** Which state's generating capacity grew the most over the last ten years held? (`eia_state_capacity_annual`)
- **q817.** On New Year's Day 2026, how much of the nuclear fleet's capacity was out, against the year's median day? (`eia_nuclear_outages_facility_daily`)
- **q818.** At what hour did California's demand peak on the shortest day of 2025, against the longest day? (`caiso_outlook_demand`)
- **q819.** In Texas's newest plan of capacity for the winter, how much comes from batteries, against gas? (`ercot_cdr_units`)
- **q820.** In which month of 2026 did Texas hold back the most wind and solar power it could have made? (`ercot_wind_solar_hsl_monthly`)
