# Chain 920, Part AR: twenty questions (q821 to q840), written before any table was opened for them (16 December 2026, 18:45 UTC)

The next twenty, in the way of Parts A to AQ. They are questions a reader of December, the holidays and the turn of the year might ask, written down before any of their tables was opened.

**Which tables.** Those only one question had used, none of them by Part AP or AQ (`runs/c920/used_once_after_aq.txt`). Since round Y41 there is one more condition: coverage must say the table is held to late November or December 2026. In Y41 four readers marked every post that quoted a year-old figure on its date as stale.

**Checked against the 820 before it** (`runs/c920/all_q_titles.txt`). Four were turned to a measure not asked before:
- **Ten-year borrowing:** q445 asked what the government pays now. q824 is turned to demand instead, so the Treasury table is not used.
- **California's low-carbon fuel credit:** q437 asked its price against its highest. q826 asks how many credits changed hands.
- **California's carbon allowances:** q393 asked the price against the market's start. q825 asks the newest auction against the floor and how much sold.
- **The coldest hours:** these were asked 21 times, always as prices or forecasts. q840 asks only the temperature.

**Licenses.** Every table named below has the ERW verdict public in `docs/licenses.md` (the "ERW verdict" column), read before this record. The tables themselves were not read.

**Rules carried from earlier rounds:**
- **Since round Y29:** every part column of a table is listed whole before a figure is defined, and the months each year holds are listed before a span of years is compared.
- **Since round Y40:** a comparison of months gives the figure per day beside the month's total when the months differ in length.
- **New since round Y41:** a question about "this December" compares the same calendar days of December 2025 and names the last day held. A figure older than this year is never put first.

## AR1. Fuel and money going into the winter

- **q821.** What did a gallon of jet fuel cost on the Gulf Coast in the first weeks of December 2026, before the holiday flights, against the same weeks of 2025? (`eia_product_spot_prices`)
- **q822.** Are the funds that trade natural gas futures betting on a higher or a lower price going into this winter, against last December and every December held? (`cftc_cot_positions`)
- **q823.** How much distillate (diesel and heating oil) did America ship abroad each week in November 2026, against November 2025? (`eia_petroleum_trade_weekly`)
- **q824.** In the first two weeks of December 2026, which of the country's large grids used the most more power than in the same days of 2025? (`eia930_all_demand`)
- **q825.** At California's newest carbon allowance auction, how far above the floor price did allowances sell, and how much of what was offered sold, against the same auction a year earlier? (`carb_auction_allowance_prices`)
- **q826.** How many California low-carbon fuel credits changed hands in 2026 so far, and at what average price, against the same months of 2025? (`carb_lcfs_credit_prices`)
- **q827.** In November 2026, how much more did gas cost in Europe and in Asia than in the United States, against November 2025? (`imf_commodity_prices`)

## AR2. The grid's year, to November

- **q828.** Which grid held back the most wind and solar power from January to November 2026, and did it hold back more than in the same months of 2025? (`iso_curtailment_monthly`)
- **q829.** Which pair of neighbouring grids traded the most power in November 2026, and how did it compare with November 2025? (`interchange_pair_monthly`)
- **q830.** Which of Texas's weather zones used the most more power from January to November 2026 than in the same months of 2025? (`ercot_zone_load_hourly`)

## AR3. This December, day by day

- **q831.** How much power did California's batteries send to the grid in the evening peak of the first two weeks of December 2026, against the same days of 2025? (`caiso_battery_storage`)
- **q832.** Which grids' batteries sent out the most power in the first days of December 2026, and by how much more than in the same days of 2025? (`eia930_all_storage`)
- **q833.** How much wind power did the central plains grid hold back in the first half of December 2026, against the same days of 2025? (`spp_curtailment_daily`)
- **q834.** How much solar and wind power did California hold back in 2026 so far, against the same span of 2025, and how much of it in December? (`caiso_curtailment_daily`)
- **q835.** How much generating capacity was out of service in the first half of December 2026, against the same days of 2025, in each grid held? (`generation_outages_hourly`)
- **q836.** Which grid's own day-ahead forecast of demand missed by the most in the first days of December 2026, and was it further off than in the same days of 2025? (`eia930_forecast_error_hourly`)
- **q837.** Which grid's power gave off the least carbon dioxide for each MWh in the first days of December 2026, and which the most, against the same days of 2025? (`carbon_intensity_hourly`)
- **q838.** How much did Texas's reserve price adder add to its real-time power price in 2026 so far, against the same span of 2025? (`ercot_rtm_price_adders`)
- **q839.** What did California pay for its regulation reserves in 2026 so far, against the same span of 2025? (`caiso_as_prices`)
- **q840.** How cold was the coldest hour of the first two weeks of December 2026 at the airports beside each grid, against the same days of 2025? (`weather_obs_hourly`)
