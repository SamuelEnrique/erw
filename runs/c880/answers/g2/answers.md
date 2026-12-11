Q5. The drive home in gasoline, this Christmas against last
status: answered
finding: Fifteen gallons of regular cost $51.96 in the week of 7 December 2026, $7.86 more than the same week last year.
numbers: US regular, week of 7 Dec 2026: 3.464 USD/gal, 15 gal = 51.96 USD; week of 8 Dec 2025: 2.940 USD/gal, 15 gal = 44.10 USD; difference 7.86 USD (+17.8%). Newest week held: 2026-12-07.
tables: eia_retail_fuel_prices, entity eia:EMM_EPMR_PTE_NUS_DPG (U.S. Regular All Formulations Retail Gasoline Prices), variable retail_price
route 1: pandas (fuel.py): newest row 2026-12-07 3.464; reading nearest 364 days earlier 2025-12-08 2.94; 15 x each = 51.96 and 44.10
route 2: grep of the two raw rows (route2.sh) gives 3.464 and 2.94; awk arithmetic 51.96, 44.10, 7.86, 17.82%: agree
comparison: the same week of December 2025, from the same table (44.10 USD a tank)
chart idea: x = week of the year, y = USD for 15 gallons, one line for 2025 and one for 2026, 2026 ending at 7 December
careful: this is early December, not Christmas week (EIA's next readings, 14 and 21 December, are not published yet); prices were falling fast (down 17% since October), so Christmas week may be lower; a national average hides wide state differences; nominal dollars
surprise, your own honest view, 1 to 5: 2
license: eia_retail_fuel_prices: public (sources.csv, eia:petroleum/pri/gnd); verdict EIA "may be public", credit "Source: U.S. Energy Information Administration" with the date

Q6. Is gasoline cheaper this Christmas week than any since the pandemic?
status: answered
finding: No: early-December gasoline, $3.46 a gallon, is the dearest early-December price in the table, which goes back to 1990.
numbers: US regular, reading nearest 7 December each year: 2019-12-09 2.561; 2020-12-07 2.156; 2021-12-06 3.341; 2022-12-05 3.390; 2023-12-04 3.231; 2024-12-09 3.008; 2025-12-08 2.940; 2026-12-07 3.464 (USD/gal). 2026 is 0.074 above the next highest of 2019 to 2025 (2022) and 1.308 above the lowest (2020). Newest week held: 2026-12-07.
tables: eia_retail_fuel_prices, entity eia:EMM_EPMR_PTE_NUS_DPG, variable retail_price
route 1: pandas (fuel.py): the weekly reading nearest 7 December in each year 1990 to 2026; 2026's 3.464 is the highest of all 37 (next: 2022 3.39, 2012-12-10 3.349)
route 2: awk over every raw reading dated 1 to 13 December in every year (route2.sh): highest 2026-12-07 3.464, then 2012-12-03 3.394, 2022-12-05 3.39: agree (2026 highest under either rule)
comparison: the same week of each December 2019 to 2025, from the same table (listed above)
chart idea: x = year 2019 to 2026, y = USD per gallon in the first week of December, one bar a year, 2026 the tallest
careful: the question asks Christmas week but the newest week held is 7 December; nothing is said about 21 December, not yet published; nominal dollars (after inflation 2022 and 2012 may have been dearer); the table starts 20 August 1990, so "dearest" means since 1990; the price is falling week on week, so the Christmas-week answer may differ
surprise, your own honest view, 1 to 5: 4
license: eia_retail_fuel_prices: public (sources.csv); verdict EIA "may be public", credit EIA with the date

Q7. Electric or gasoline car for the drive home?
status: answered
finding: Driving 100 miles costs about $11.55 in gasoline for a Toyota RAV4 against about $5.27 in home electricity for a Tesla Model Y.
numbers: now: gasoline 3.464 USD/gal (week of 7 Dec 2026) / 30 mpg = 11.55 USD per 100 mi; electricity 181.7 USD/MWh = 18.17 cents/kWh (US residential, September 2026, newest month held) x 29 kWh/100 mi = 5.27 USD per 100 mi; gasoline 2.19 times the electricity. A year before: gasoline 2.940 (8 Dec 2025) / 30 = 9.80 USD; electricity 180.5 USD/MWh (September 2025) x 29 = 5.23 USD; gasoline 1.87 times. The electric car's cost rose 0.04 USD, the gasoline car's 1.75 USD.
tables: eia_retail_fuel_prices (eia:EMM_EPMR_PTE_NUS_DPG, retail_price); eia_retail_electricity_prices (eia:retail_price:US:RES, retail_price, USD/MWh = EIA cents/kWh x 10)
route 1: pandas (fuel.py) for the four prices; arithmetic 11.5467, 5.2693, 9.8000, 5.2345
route 2: grep of the raw rows (route2.sh): 3.464, 2.94, 181.7, 180.5; awk arithmetic gives the same four costs: agree. The car figures: two separate web searches of fueleconomy.gov returned the same ratings (30 mpg; 29 kWh/100 mi)
comparison: car ratings from fueleconomy.gov (US Department of Energy and EPA), 2025 model year: Toyota RAV4, 2.5 L 4 cyl, automatic (S8), front-wheel drive, 30 mpg combined, https://www.fueleconomy.gov/feg/Find.do?action=sbs&id=48910 ; Tesla Model Y Long Range AWD, 29 kWh/100 mi combined (117 MPGe), https://www.fueleconomy.gov/feg/Find.do?action=sbs&id=48770 ; both read on 11 December 2026 through web search results of fueleconomy.gov only: the pages themselves refused a direct read (connection reset) that day, so a person should open the two pages before posting
chart idea: x = month (2025 to 2026), y = USD per 100 miles, two lines (RAV4 on gasoline, Model Y on average home electricity)
careful: the electricity price is September (EIA's newest month) against a December gasoline week; it is the home rate, and public fast charging usually costs much more; cold weather cuts an electric car's range more than a gasoline car's; household rates differ widely by state; EPA ratings, not real driving; one model of each, both compact sport utility vehicles
surprise, your own honest view, 1 to 5: 2
license: eia_retail_fuel_prices and eia_retail_electricity_prices: public (sources.csv, eia:petroleum/pri/gnd and eia:electricity/retail-sales); verdict EIA "may be public"; fueleconomy.gov is a US government site (outside fact, cited, not held)

Q11. Heating oil in the Northeast this winter against last
status: answered (only for mid-October: the table ends 19 October 2026, read below)
finding: In mid-October, New England heating oil cost $6.11 a gallon, 77% more than the same week a year earlier ($3.45).
numbers: New England residential No. 2 heating oil, week of 19 Oct 2026: 6.112 USD/gal; week of 20 Oct 2025: 3.446 USD/gal; difference 2.666 USD (+77.4%). Newest week held: 2026-10-19 (table retrieved 22 October 2026, not refreshed since).
tables: eia_heating_fuel_prices_weekly, entity eia_heating_price:W_EPD2F_PRS_R1X_DPG (New England (PADD 1A) No. 2 Heating Oil Residential Price), variable residential_price
route 1: pandas (fuel.py): newest row 2026-10-19 6.112; reading nearest 364 days earlier 2025-10-20 3.446
route 2: grep of the two raw rows (route2.sh): 6.112 and 3.446; newest date of any row in the table 2026-10-19: agree
comparison: the same October week of 2025, from the same table; a 150-gallon fill would be about 917 USD against 517 USD (150 gallons is an illustration, not a sourced tank size: comparison not sourced)
chart idea: x = week of the heating season (October to March), y = USD per gallon, one line for winter 2025-26 and the start of 2026-27
careful: NOT this winter: the table stops at 19 October and has not been refreshed for seven weeks; gasoline fell 17% since then, so heating oil has very likely fallen too and the 77% gap may be much smaller now; do not post as "this winter" until the table is refreshed and the answer redone on December weeks
surprise, your own honest view, 1 to 5: 4
license: eia_heating_fuel_prices_weekly: public (sources.csv, eia:petroleum/pri/wfr); verdict EIA "may be public", credit "U.S. Energy Information Administration, Heating Oil and Propane Update"

Q12. Natural gas at Henry Hub this December against last
status: answered
finding: Natural gas at the main US trading hub averaged $2.88 in early December, 43% less than early December last year ($5.01).
numbers: Henry Hub spot, 1 to 8 December 2026: 6 trading days, mean 2.875 USD/MMBtu (3.14, 3.10, 2.84, 2.54, 2.54, 3.09); 1 to 8 December 2025: 6 trading days, mean 5.007 USD/MMBtu (5.08, 4.83, 4.86, 4.89, 5.19, 5.19); -42.6%. For context, 1 to 8 December 2024: 2.904. Newest day held: 2026-12-08.
tables: eia_fuel_spot_prices, entity eia:henry_hub (RNGWHHD), variable spot_price
route 1: pandas (fuel.py): means 2.8750 and 5.0067, sums 17.250 and 30.040
route 2: grep of the twelve raw rows and awk sums (route2.sh): 17.250 / 6 = 2.8750, 30.040 / 6 = 5.0067: agree
comparison: the same days of December 2025, from the same table
chart idea: x = day of December, y = USD per million Btu, one line for 2025 and one for 2026
careful: six trading days only; Henry Hub is the wholesale price, and a household gas bill is mostly delivery charges, so bills will not fall 43%; December 2025 was lifted by cold weather; daily prices jump (2.54 to 3.09 in one day)
surprise, your own honest view, 1 to 5: 3
license: eia_fuel_spot_prices: public (sources.csv, eia:natural-gas/pri/fut); verdict EIA "may be public" (EIA notes items others contributed, such as NYMEX futures, are their owners'; this is the spot series, which the ERW's retired_tables note records as EIA's own)

Q21. Average price of a gallon of regular, 2026 against 2025
status: answered
finding: Regular gasoline averaged $3.85 a gallon in 2026 through early December, 74 cents (24%) more than the same weeks of 2025.
numbers: mean of the first 49 weekly readings of each year: 2026 (5 Jan to 7 Dec) 3.8544 USD/gal; 2025 (6 Jan to 8 Dec) 3.1127 USD/gal; +0.7417 (+23.8%). Full year 2025 (52 weeks): 3.0975. Newest week held: 2026-12-07.
tables: eia_retail_fuel_prices, entity eia:EMM_EPMR_PTE_NUS_DPG, variable retail_price
route 1: pandas (fuel.py): sums 188.867 and 152.522 over 49 weeks each
route 2: awk over the raw rows, first 49 rows of each year (route2.sh): n=49, sums 188.867 and 152.522, means 3.8544 and 3.1127: agree
comparison: the same 49 weeks of 2025 (and, for scale, 2022 averaged 4.00 over its first 49 weeks, the highest since 2019)
chart idea: x = week of the year, y = USD per gallon, one line a year for 2025 and 2026
careful: three weeks of 2026 are not yet published and prices are falling, so the full-year 2026 average will end a little lower; nominal dollars; a national average
surprise, your own honest view, 1 to 5: 3
license: eia_retail_fuel_prices: public (sources.csv); verdict EIA "may be public"

Q22. Average Henry Hub price, 2026 against 2025
status: answered
finding: Natural gas at the main US hub averaged $3.39 from January to early December 2026, 3% below the same span of 2025.
numbers: Henry Hub spot, 1 January to 8 December: 2026, 236 trading days, mean 3.3861 USD/MMBtu; 2025, 232 trading days, mean 3.4897 USD/MMBtu; -2.97%. Full year 2025: 3.5186 (247 days). Newest day held: 2026-12-08.
tables: eia_fuel_spot_prices, entity eia:henry_hub, variable spot_price
route 1: pandas (fuel.py): sums 799.110 and 809.600
route 2: awk over the raw rows (route2.sh): n=236 sum 799.110 mean 3.3861; n=232 sum 809.600 mean 3.4897: agree
comparison: the same span of 2025, from the same table (2024's same span: 2.13; 2022's: 6.49)
chart idea: x = day of the year, y = USD per million Btu, one line for 2025 and one for 2026
careful: a near tie (3%) that the last three weeks could change; 2025 has four fewer trading days in the span (November 2025 holds 17 days against 20 to 22 in other months); an average of trading days, not volume-weighted; wholesale price, not a household bill
surprise, your own honest view, 1 to 5: 2
license: eia_fuel_spot_prices: public (sources.csv); verdict EIA "may be public"

Q29. How often has regular gasoline fallen about 16% in four weeks?
status: answered
finding: Since 1990, US gasoline fell as fast as this autumn's 15.6% in four weeks only five other times: 2005, 2006, 2008, 2014 and 2020.
numbers: EIA's own four-week fall this autumn: 4.153 (2 Nov 2026) to 3.505 (30 Nov 2026), -15.6% (the news figure of 16% is AAA's). Earlier episodes of -15.6% or deeper, each with its deepest four weeks: 10 Oct to 7 Nov 2005, 2.848 to 2.376, -16.6%; 28 Aug to 25 Sep 2006, 2.845 to 2.378, -16.4%; 6 Oct to 3 Nov 2008, 3.484 to 2.400, -31.1% (ten weeks in a row at -15.6% or worse, Sep to Dec 2008); 8 Dec 2014 to 5 Jan 2015, 2.679 to 2.214, -17.4%; 9 Mar to 6 Apr 2020, 2.375 to 1.924, -19.0%. 1,881 four-week spans compared, 20 August 1990 to 7 December 2026. At a -16% line exactly, the same five episodes and not 2026.
tables: eia_retail_fuel_prices, entity eia:EMM_EPMR_PTE_NUS_DPG, variable retail_price
route 1: pandas (fuel.py): price against the reading exactly 28 days before; 1,881 spans; 19 weeks at -15.6% or deeper before 2026, grouped into 5 episodes of consecutive weeks
route 2: awk by row offset of four, skipping the four rows after the one break in the weekly rows (3 Dec 1990 to 21 Jan 1991) (route2_q29.sh): 1,881 spans, 20 weeks at -15.6% or deeper (the same 19 plus 30 Nov 2026), same dates and percentages: agree
comparison: every four-week span in the table since 1990 (listed above)
chart idea: x = date 1990 to 2026, y = four-week percent change in the price of regular, a line at -15.6% with the six dips below it marked
careful: 2026's fall followed a rise to 4.478 in late September (table), so it partly undoes a spike; the earlier falls' causes are not in the table and were not checked, so do not name them without a source; the count depends on the line chosen (at -15% the earlier episodes are still the same five, only 2005 and 2006 run a week longer); weekly readings, not daily
surprise, your own honest view, 1 to 5: 4
license: eia_retail_fuel_prices: public (sources.csv); verdict EIA "may be public"
