Q1. What does it cost to run Christmas lights for a month?
status: answered
finding: One 100-bulb LED string left on day and night for a month costs about 95 cents at the US household price, not adjusted for inflation.
numbers: assumption 7 W per set of 100 LED mini lights (DOE, below); on 24 hours a day for 31 days = 5.208 kWh. US household price September 2026 (newest month held) 18.17 cents/kWh, not adjusted for inflation: USD 0.95 for the month. Dearest state Hawaii 48.31 cents/kWh: USD 2.52. Cheapest state Nevada 13.25 cents/kWh: USD 0.69 (Tennessee 13.29 and Louisiana 13.33 are close behind). For 6 hours a night instead (our choice of hours, not sourced): USD 0.24 US, 0.63 Hawaii, 0.17 Nevada. Newest date used 2026-09-01 (September 2026).
tables: eia_retail_electricity_prices, entity eia:retail_price:<state>:RES and eia:retail_price:US:RES, variable retail_price (USD/MWh), month 2026-09; 51 entities compared (50 states and DC; census divisions excluded).
route 1: pandas on the RES extract (analysis.py, misc.py): US 181.7 USD/MWh, max HI 483.1, min NV 132.5; cost 0.946, 2.516, 0.690 USD.
route 2: awk on the raw table rows (route2.awk): US 181.7, max HI 483.1, min NV 132.5, agree; arithmetic by hand 7 x 24 x 31 = 5,208 Wh x 0.1817 = 0.946 USD, agree.
comparison: the average US home's whole monthly electricity bill, USD 159.80 (October 2025 to September 2026, Q14, from eia_retail_sales_monthly and eia_retail_electricity_prices): one string is about 0.6% of it. Wattage source: US Department of Energy, Office of Nuclear Energy, "INFOGRAPHIC: How Many Holiday Lights Can a Nuclear Reactor Power?", 23 December 2025, https://www.energy.gov/ne/articles/infographic-how-many-holiday-lights-can-nuclear-reactor-power ("A set of LED mini lights can use up to 7 watts of power", 100-count set), read 11 December 2026.
chart idea: bars, one per string count (1, 5, 20 strings) and three prices (Hawaii, US, Nevada); height is dollars a month.
careful: the price is September's; December household prices run a little different by season. 7 W is DOE's upper figure for an LED set; old incandescent strings draw several times more (not sourced here, so not computed). Round the clock is an upper bound on hours. Price is the average revenue per kWh, which includes fixed charges spread over use, so the true extra cost of one more kWh may differ.
surprise, your own honest view, 1 to 5: 3
license: eia_retail_electricity_prices: public (EIA, public domain; verdict "may be public"; credit "Source: U.S. Energy Information Administration"). DOE page: US government work.

Q13. Did the US average household electricity price rise again in 2026, and for how many years in a row?
status: answered
finding: The US household price rose for an eighth straight year in 2026 (January to September), to 18.19 cents a kilowatt-hour, not adjusted for inflation.
numbers: US residential price, January to September of each year, sales-weighted (revenue over sales), cents/kWh, not adjusted for inflation: 2018 12.92, 2019 13.07, 2020 13.14, 2021 13.58, 2022 14.92, 2023 15.97, 2024 16.41, 2025 17.14, 2026 18.19 (+6.1% on 2025; +40.8% on 2018). Every year 2019 to 2026 above the year before: 8 rises in a row. Falls in the table's record: 2002, 2010, 2016, 2018. Table goes back to January 2001. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:US:RES, retail_price) and eia_retail_sales_monthly (eia:retail_sales:US:RES, retail_sales, MWh) as weights.
route 1: pandas (analysis.py): weighted Jan to Sep for 2001 to 2026, 2026 = 181.86 USD/MWh, 2025 = 171.39, streak 8; the plain mean of the nine monthly prices gives the same streak (2026 182.21, 2025 171.48).
route 2: awk on the raw rows of both tables (route2.awk): every year identical to two decimals (2026 181.86, 2025 171.39), agree.
comparison: the reader's memory of the bill; a price index would be the fair one and the warehouse holds none (stated, not computed). EIA's own December 2026 outlook says residential prices averaged 18 cents in 2026, "a 5.3% increase from last year" (https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf, page 11 of the report, read 11 December 2026).
chart idea: one bar a year 2001 to 2026, height the January to September price; the last eight bars each step up.
careful: dollars of the day, not adjusted for inflation; part of the rise is general inflation. Same nine months each year because 2026 ends in September; a full calendar year could differ slightly (full 2025 is 17.24). The streak is for this January to September measure; 2018 was a hair below 2017 (12.916 against 12.941), so a different span could move where the streak starts.
surprise, your own honest view, 1 to 5: 2
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public").

Q14. What did the average US home pay a month for electricity in the newest twelve months held against the twelve before?
status: answered
finding: The average US home paid USD 160 a month for electricity in the year to September 2026, USD 11 more, not adjusted for inflation.
numbers: October 2025 to September 2026: USD 159.80 a month per residential customer; October 2024 to September 2025: USD 148.59; +USD 11.21 a month (+7.5%), about USD 134 more over the year, not adjusted for inflation. Use per home 885 kWh a month against 872 (+1.6%); price 18.05 against 17.04 cents/kWh (+5.9%). Residential revenue USD 278.8 billion against 257.4 billion; mean customers 145.4 million against 144.3 million. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:US:RES), eia_retail_sales_monthly (eia:retail_sales:US:RES, eia:customers:US:RES).
route 1: pandas (analysis.py): revenue = price x sales summed over 12 months, over mean customers, over 12: 159.80 and 148.59; mean of the 12 monthly revenue-per-customer figures: 159.76 and 148.53.
route 2: awk on the raw rows (route2.awk): 159.80 and 148.59, revenue 278,770,884,635 and 257,374,390,164 USD, agree.
comparison: the reader's own bill; the rise splits into price (+5.9%) and use per home (+1.6%), both from the same tables.
chart idea: two bars (the two twelve-month windows), each split into kWh used and price; or one line of the monthly bill per home, October 2024 to September 2026.
careful: revenue is rebuilt as price times sales; EIA's published price is rounded to 0.01 cents, so revenue here can differ from EIA's own revenue by a fraction of a percent (EIA's revenue is not held). A customer is an account, not a household. Weather moves use (a hotter summer or colder winter raises the bill without any price change). Not adjusted for inflation.
surprise, your own honest view, 1 to 5: 2
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public").

Q15. In which state did the household price rise most over the newest twelve months held against the twelve before, and where did it fall?
status: answered
finding: Household power rose most in Washington, DC (18%) and New Hampshire (13%); it fell in Connecticut (9%) and was flat in Nevada, not adjusted for inflation.
numbers: October 2025 to September 2026 against October 2024 to September 2025, sales-weighted, cents/kWh, not adjusted for inflation: DC 20.86 to 24.65 (+18.2%); New Hampshire 23.88 to 27.06 (+13.3%); Pennsylvania +11.9%; Maryland +11.7%; Washington +11.7%; Ohio +11.5%; Virginia +11.4%; Hawaii +11.1%. Fell: Connecticut 29.94 to 27.19 (-9.2%); Nevada 13.47 to 13.44 (-0.2%). US 17.04 to 18.05 (+5.9%). 47 of the 49 places compared rose. Colorado and New Mexico left out: Colorado lacks May 2026 sales, New Mexico lacks March to June 2026 sales in the table. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:<state>:RES), eia_retail_sales_monthly (eia:retail_sales:<state>:RES).
route 1: pandas (analysis.py, q15_state_change.csv): DC +18.165%, NH +13.300%, CT -9.164%, NV -0.185%.
route 2: awk on the raw rows (route2.awk): DC +18.165, NH +13.300, CT -9.164, NV -0.185, CO and NM flagged missing, agree.
comparison: each state against the US average rise, +5.9% (same tables).
chart idea: a map or a sorted bar of each state's percent change, with a line at the US +5.9%.
careful: Connecticut's monthly price fell from mid 2025 (about 30 cents to about 24 to 27 cents in June to September 2026); a change in how charges are billed or a state policy could be behind it, and this table does not show why. DC is a city, not a state. Not adjusted for inflation. Two states missing months are left out, not filled.
surprise, your own honest view, 1 to 5: 3
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public").

Q27. What was the US average household price five years before the newest year held, against now and against EIA's forecast of 19 cents for 2027?
status: answered
finding: Household power cost 13.6 cents a kilowatt-hour in 2021 and 18.2 cents in 2026, a third more; the government forecasts 18.7 for 2027, not inflation-adjusted.
numbers: January to September 2021: 13.58 cents/kWh; January to September 2026: 18.19 cents/kWh (+33.9%); not adjusted for inflation. Full year 2021: 13.66; full year 2025: 17.24. EIA December 2026 outlook, Table 7c, US residential: 2025 17.24, 2026 18.15, 2027 18.66 cents/kWh (the text rounds 2027 to "19 cents"); 2027 forecast against full 2021: +36.6%. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:US:RES), eia_retail_sales_monthly (eia:retail_sales:US:RES) as weights.
route 1: pandas (analysis.py): 135.79 and 181.86 USD/MWh January to September; full 2021 136.58.
route 2: awk on the raw rows (route2.awk): 135.79 and 181.86, agree. The table's full 2025 (17.24) also matches EIA's own Table 7c 2025 figure (17.24), a third check.
comparison: EIA, Short-Term Energy Outlook, December 2026, https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf, read 11 December 2026: page 4 of the PDF, text "We forecast residential electricity prices will average 18 cents per kilowatthour (kWh) in 2026 and rise to 19 cents/kWh in 2027"; Table 7c (Cents per Kilowatthour), Residential sector, United States average, Year 2027: 18.66.
chart idea: a line of the US household price by year 2001 to 2026, with a dotted point for EIA's 2027 forecast.
careful: dollars of the day, not adjusted for inflation (EIA's outlook notes real prices fell 0.3% a year from 2011 to 2021). 2026 is January to September only. "19 cents" is EIA's rounding of 18.66.
surprise, your own honest view, 1 to 5: 2
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public"). The outlook is an EIA publication, public domain.

Q28. Are wholesale power prices falling while household prices rise?
status: answered
finding: In California, yes: January to September, wholesale fell 14% while household prices rose 4%; in Texas both rose, not adjusted for inflation.
numbers: January to September (local time), day-ahead average, USD/MWh, not adjusted for inflation: ERCOT North Hub (Texas) 33.10 in 2025, 35.08 in 2026 (+6.0%); CAISO SP15 (Southern California) 30.93 in 2025, 26.55 in 2026 (-14.2%). Household price January to September, cents/kWh, not adjusted for inflation: US 17.14 to 18.19 (+6.1%); Texas 15.25 to 16.02 (+5.0%); California 31.21 to 32.35 (+3.6%). Each hub year complete: 273 days, 6,551 hours. Newest dates used: hub 2026-09-30, household 2026-09-01.
tables: ercot_hub_prices_daily (ercot:HB_NORTH, da_mean); ercot_all_hub_prices_history (ercot:HB_NORTH, spp_dam); iso_hub_prices_history (caiso:TH_SP15_GEN-APND, lmp_dam); eia_retail_electricity_prices and eia_retail_sales_monthly (US, TX, CA RES).
route 1: pandas (hubs.py): ERCOT mean of daily day-ahead means 33.096 and 35.082; SP15 mean of hourly day-ahead prices 30.934 and 26.546. Household: analysis.py.
route 2: awk on raw hourly rows (hubs_route2.awk): ERCOT hourly table 33.095 and 35.083; SP15 30.934 and 26.546; agree. Household TX and CA by awk on raw rows: 15.251, 16.015, 31.214, 32.351, agree.
comparison: the household price in the same state over the same nine months (same tables).
chart idea: two panels (Texas, California), each a pair of bars 2025 and 2026 for the wholesale hub and the household price, indexed to 2025 = 100.
careful: a wholesale hub is one point on one grid, not what a utility pays on average; utilities buy ahead under contracts, so household prices follow wholesale late and only in part (EIA's December outlook says the same). Most of a household price is wires, not energy. Two hubs only; a different hub or real-time prices could differ. Not adjusted for inflation.
surprise, your own honest view, 1 to 5: 4
license: ercot_hub_prices_daily (derived, public) and ercot_all_hub_prices_history: ERCOT, public, verdict "may be public" (reproduce unmodified, keep notices); iso_hub_prices_history (CAISO rows): public, verdict "may be public" (credit the California ISO; its API terms forbid "benchmarking or competitive purposes", a person should read whether a post counts); EIA tables: public domain.

Q31. In the states where most homes heat with electricity, what has the household price done this past year?
status: answered
finding: In the ten states where most homes heat with electricity, household power rose 4.4% over the past year, a bit less than the US 5.9%, not adjusted for inflation.
numbers: October 2025 to September 2026 against the twelve months before, sales-weighted, cents/kWh, not adjusted for inflation: the ten states together 14.59 to 15.23 (+4.4%); US 17.04 to 18.05 (+5.9%). By state: Arizona +1.2%, Florida +2.6%, Tennessee +3.0%, Alabama +3.5%, Texas +4.4%, North Carolina +5.7%, South Carolina +5.7%, Louisiana +5.9%, Mississippi +7.5%, Washington +11.7%. Two of the ten rose faster than the US (Washington, Mississippi). Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:<state>:RES), eia_retail_sales_monthly (eia:retail_sales:<state>:RES).
route 1: pandas (misc.py): combined 14.588 to 15.232, +4.412%.
route 2: awk on the raw rows, 120 state-months each window: 14.588 to 15.232, +4.412%, agree; each state also agrees with route2.awk.
comparison: the ten states are those where electricity is the main heating fuel for over half of homes in EIA's Residential Energy Consumption Survey 2020, "Highlights for space heating fuel in U.S. homes by state, 2020" (final release March 2023), https://www.eia.gov/consumption/residential/data/2020/state/pdf/State%20Space%20Heating%20Fuels.pdf, read 11 December 2026: Florida 66%, Alabama 64%, South Carolina 64%, Louisiana 62%, North Carolina 62%, Tennessee 60%, Mississippi 56%, Washington 55%, Arizona 51%, Texas 51% (Virginia 50%, not over half, left out). Set against the US rise from the same tables.
chart idea: bars of the ten states' percent change, sorted, with a line at the US +5.9%.
careful: the heating survey is from 2020; these are mostly warm southern states, not the coldest ones, so this is not "the coldest states". Twelve months, not the winter alone; an electric-heat bill also moves with the weather, which this price does not show. Not adjusted for inflation.
surprise, your own honest view, 1 to 5: 3
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public"). RECS 2020 state highlights: EIA, public domain.

Q34. Are household prices rising faster in Virginia and Ohio than in the US?
status: answered
finding: Household power rose about 11% in Virginia and Ohio over the past year, nearly twice the US 6%, not adjusted for inflation; these figures show no cause.
numbers: October 2025 to September 2026 against October 2024 to September 2025, sales-weighted, cents/kWh, not adjusted for inflation: Virginia 15.02 to 16.73 (+11.4%); Ohio 16.62 to 18.54 (+11.5%); US 17.04 to 18.05 (+5.9%). Of 49 places compared (50 states and DC, less Colorado and New Mexico for missing months), Ohio ranks 6th and Virginia 7th by rise. Newest date used 2026-09-01.
tables: eia_retail_electricity_prices (eia:retail_price:VA:RES, OH:RES, US:RES), eia_retail_sales_monthly (eia:retail_sales:<same>).
route 1: pandas (analysis.py): VA +11.427%, OH +11.509%, US +5.907%.
route 2: awk on the raw rows (route2.awk): VA +11.427, OH +11.509, US +5.907, agree.
comparison: the US average rise, +5.9%, same tables; Virginia is still below the US average price (16.73 against 18.05).
chart idea: three lines of the monthly household price, Virginia, Ohio and the US, October 2024 to September 2026.
careful: no cause is shown: these tables say where prices rose, not why. Several other states with no particular data centre story rose as fast (DC, New Hampshire, Pennsylvania, Maryland, Washington). Not adjusted for inflation.
surprise, your own honest view, 1 to 5: 3
license: eia_retail_electricity_prices and eia_retail_sales_monthly: public (EIA, public domain; verdict "may be public").
