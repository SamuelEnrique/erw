# The numbers a visitor will read on 4 January

For Samuel. Chain 1003, from 25 December 2026. Internal. Nothing was landed; each mend is a row for window 1.

**The four `/demos` pages are public today, and each film says something that is not so.** No film has to come down: one line under each makes it true, and the three lines are written in rows C1003-71 to 73.
**The branch `wip/c970-demos`, which waits for your word, would print two of the same faults as text. It should not land as written.**

**The one to read first: Generators (`/cost-of-power/seller`) should not open as it stands.** You said yes to it on 22 December. Its solar figures divide one set of plants' output by
another set's size: a Texas solar plant is shown producing and earning about a fifth too much, a California one about an eighth too little. Three separate counts agree. Texas wind, the battery
and the gas peaker are sound. The mend is row C1003-19.

**The network page (`/grid?view=network`) should not open with its first sentence.** It says PJM sent out 3,577 MW; EIA's own total for that hour is 1,124. The same way of adding is behind the
film on `/demos/network`, which visitors can watch today (C1003-41).

**California's grid page (`/grid?grid=caiso`) should not open as it stands.** Its demand counts batteries charging and calls it what customers use, and its clean view lacks the CO2 rate you ruled on
22 December (C1003-51 and 52). The same demand makes the ERW's forecast look better than California's own on `/forecast`.

**No `/grid` page may open before row C1003-65 is mended:** a visitor could reach prices held for a license. The details are on lab-desktop in `runs/c1003/held_page_files.md` and not in this public file.

**The supply page (`/supply`) should not open as it stands.** Gas in storage reads 265 Bcf over normal and is 221 by EIA's own method, which the page says it follows; its oil, gas and production rows are a report behind (C1003-100 to 102).

**The forecast page (`/forecast`) should not open as it stands.** It says the ERW beat the operator in 19 places and the claim stands in 2; the operators of California and SPP are closer than the ERW. The mend is words and one condition (C1003-105).

**So far: 21 read. Right: 0. Right with a named mend: 16. Do not open: 5.**

## One line a page

| Page | Verdict | Why |
|---|---|---|
| `/cost-of-power/seller` | **Do not open** | Texas solar, the page's first view, is shown producing and earning about a fifth too much; California solar about an eighth too little; California wind and SPP solar are wrong too (C1003-19). Texas wind, the battery and the gas peaker are sound |
| `/grid?view=network` | **Do not open** | Its first sentence says how much each grid sent out and took in, and is far from EIA's own totals for California and PJM (C1003-41). With the sentence taken out it is right with named mends |
| `/grid?grid=caiso` | **Do not open** | California's demand counts batteries charging under the words "how much power customers use", its forecast error and evening ramps are therefore not real (C1003-51), and the clean view's 2024 and 2025 lack the CO2 rate you ruled (C1003-52) |
| `/supply` | **Do not open** | Its first figure, gas in storage against normal, is not worked the way EIA does, and the page says it is (C1003-100); half its rows are a report behind |
| `/forecast` | **Do not open** | It says the ERW's forecast beat the operator's in 19 places and the claim stands in 2 (C1003-105). The mend is words and one condition, no new data; Texas, the view a visitor meets, is right on who was closer |
| `/curtailment` | **Right with a named mend** | The California share is said to cover January to November and covers January to October (C1003-1); SPP's western area: a reason that is not true (C1003-2); Texas, "the last 88 days" are 88 of 97 (C1003-3) |
| `/storage` | **Right with a named mend** | The owners tab is two inventories old, under the words "Operating MW today" (C1003-7); Early batteries: energy called unreported that EIA reports (C1003-8); "The last 24 hours": California's line holds 8 of them (C1003-9) |
| `/board` | **Right with a named mend** | Texas power on the price board is a day behind, against the board's own week table (C1003-11); The data machine still holds the closed-day gas prices, and could bring them back (C1003-12); World Bank prices stop at September and are not marked old (C1003-13) |
| `/cost-of-power/battery` | **Right with a named mend** | The Texas storm case pays reserve prices that today's cap forbids (C1003-24); USD 1.64 billion supposes the 2021 storm every year for twenty years (C1003-25); California's "Price years" disagree with the page's own figures (C1003-26) |
| `/grid?grid=ercot` | **Right with a named mend** | Records set on days when the data was misfiled (C1003-31); What is being built: nuclear shown as hybrid, hydrogen as hydro (C1003-32); California's row shows the EIA series the site says it withholds (C1003-33) |
| `/grid (the Lower 48)` | **Right with a named mend** | "The latest day EIA has published" was two days old (C1003-38); A visitor's "other" is not EIA's, under the head "Fuel, as EIA names it" (C1003-39); Regions count authorities that closed years ago (C1003-40) |
| `/datacenters` | **Right with a named mend** | Two utilities with signed load are shown as "none stated" (C1003-46); Five companies with figures are left out and not named (C1003-47); Kentucky Power is given another company's tariff (C1003-48) |
| `/cost-of-power?view=allgrids and view=grids` | **Right with a named mend** | Rebuild `headroom.json` before it opens (C1003-57) |
| `/grid?grid=spp` | **Right with a named mend** | No grid page may open before C1003-65 is mended |
| `/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)` | **Right with a named mend** | One line under each film makes it true; no film has to come down (C1003-71 to 73) |
| `/cost-of-power` | **Right with a named mend** | Choosing 2026 charges ten months as a whole year, for twenty years (C1003-75); "Off in the 100 most expensive hours of each year" (C1003-76); A method note prints figures of prices held for a license (C1003-81) |
| `/queues` | **Right with a named mend** | Build the table again with each request once before it opens (C1003-83): the default view moves by 0.4 of a point, New York's by half |
| `/demand, as metered and with the weather taken out` | **Right with a named mend** | Texas, the view a visitor meets, has no fault; California's growth is batteries (C1003-87) |
| `/demand, consumption by state and by region` | **Right with a named mend** | "Oregon +17.3 percent" heads a list and is not growth (C1003-91) |
| `/prices, /prices?tab=ercot, /prices/compare` | **Right with a named mend** | The comparison of hubs is a month old, and a name changes (C1003-95); The page says it prices more than it does (C1003-96); One hub's December stops three days early (C1003-97) |
| `/cost-of-power/battery/awards` | **Right with a named mend** | The fleet does not beat the model once both pay for charging alike (C1003-112). The site has no page of public grants or contracts |

## For Samuel to rule

1. **ERCOT's report paths.** Your ruling 2 of 6 November says no new request goes to `/misapp` and `/misdownload`, but for the daily price pull. The daily run still asks them each day for battery offers
   (`run_daily.sh:462`, `ercot_dam_esr.py --daily`) and a weekly job does too (`dm_ercot_sced_pull`), while three method notes say that nothing does. The daily one was approved in the prompt of session 116, before the ruling, and the ruling does not name it. Its runs since 22 November timed out. Stop both, or allow them? This chain stopped nothing.
2. **SPP's wind and solar shares** (C1003-66): SPP's own file, or months left blank where EIA repeats hours? SPP's file is the better record.
3. **ERCOT's day-ahead prices of 7 and 8 November** (C1003-80): fill them from the yearly workbook already on the machine? Your default of 17 November was not to.
4. **ComEd's signed load** (C1003-46): about 45 percent of 9 GW from its deck, or the 6,500 MW under agreement in the ERW's table?
5. **The board's off-peak change across a holiday** (C1003-14): leave it blank when one of the two days is a holiday and the other is not?
6. **EIA's archive of state sales.** EIA's robots file now refuses `/electricity/data/eia861m/archive/`, which `eia861m_sales.py` reads. The copy held stays good; the connector should not ask again without your word.

## The faults, worst first

### A main figure or sentence is wrong (23)

**C1003-71. Public now, the datacenter film: "the 100 most expensive hours" are not** (`/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)`)

- It says: Turns off in the 100 most expensive hours of each year: USD 31.80 per MWh, 2.27 saved, 4.37 "if perfectly foreseen"
- Right: The load follows a rule on day-ahead prices, and 38 of its 100 hours are among the 100 dearest. The true 100 give 30.10, 3.97 saved; the "foreseen" figure turns off 125 hours.
- Cause: `site/lib/datacenter.ts:280`, and `weights()`, whose 100 hours start again each calendar year. Also `/cost-of-power` and `/start`.
- Mend: Under the film: "The load follows a rule using day-ahead prices; it caught 38 of the 100 dearest hours. Avoiding all 100 would give USD 30.10. The foreseen figure turns off 125 hours." Then the tool's own sentence.

**C1003-72. Public now, the network film: California's imports are short of EIA's total** (`/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)`)

- It says: Net imports 6,337 MW at 17:00 and 6,740 MW at 18:00 (28.52 percent of demand)
- Right: 6,931 and 7,434 (31.46 percent), by California's own filing. Every other figure of the film stands.
- Cause: As C1003-41: Arizona's report of one tie is read (1,646 MW), not California's (2,329).
- Mend: Under the film: "California's net imports here use some neighbors' reports. The California operator's own report to EIA is higher: 6,931 MW at 17:00 and 7,434 MW at 18:00 (31.46 percent of demand).".

**C1003-73. Public now, the battery film: "earned" is a model, and the plant loses money** (`/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)`)

- It says: Earned USD 80.40 per kW; covered its debt 2.58 times
- Right: A model that knows each price ahead (the last case is a day-ahead schedule), with debt at 20 percent of cost. Over 20 years at the page's own costs all three cases lose: USD 58.4, 24.6 and 28.4 million after tax, for 100 MW.
- Cause: The film was made before the tool's words became "would have earned" (22 December).
- Mend: Under the film: "A model, not a real battery; the first two results know every price ahead. Debt is 20 percent of cost. Over 20 years at these revenues, all three lose money.".

**C1003-19. Solar plants produce and earn the wrong amount: Texas a fifth too much, California an eighth too little** (`/cost-of-power/seller`)

- It says: Texas solar 2,538 MWh per MW, USD 58.54 per kW over twelve months, debt coverage 0.65. California solar 2,046, USD 30.84, 0.26
- Right: Texas 2,067 to 2,238 MWh, USD 47.73 to 51.65, coverage 0.50 to 0.55. California 2,306 to 2,329, USD 34.44 to 35.14, 0.31 to 0.32. For 2025, page against EIA's plant survey: Texas solar 2,597 and 2,114; California solar 2,080 and 2,362; SPP solar 2,334 and 2,003; California wind 3,128 and 2,361. Texas wind is right (2,902 and 2,951). The page has Texas sun ahead of California's; the survey has it behind.
- Cause: `warehouse/derived/merchant_revenue.py:112-116` and `:219-224` divide the hourly output of one set of plants by the nameplate of another. In Texas EIA lists 7,269 MW as not yet in commercial operation, much of it already generating: its output is counted and its size is not (this explains 2025 and 2026, less of 2023 and 2024). In California EIA-930 holds 12 percent less solar than CAISO's own supply and the survey. `page.tsx:441` says CAISO's own supply is used; it feeds only the price received.
- Mend: California solar: CAISO's own hours. Texas: count those plants from the month they generate, or scale each year to the survey. California wind: show none until plants and output match. Correct the source line. **If not done by 4 January, open the page without solar and without California wind, or keep it shut**.

**C1003-65. Once `/grid` is live, a visitor can reach prices held for a license** (`/grid?grid=spp`)

- It says: Nothing today: the page is in review
- Right: No held price for any visitor. Shown by running the site's own functions, not on the live site. The files and the way in are in `runs/c1003/held_page_files.md` on lab-desktop, not here, because this repository is public.
- Cause: `site/proxy.ts` lets a live page through before it reads the address's choices, and one drawing function has no license test.
- Mend: The license test in that function, and the held values out of the page files and their builder.

**C1003-105. The ERW is said to beat operators whose forecast is scored against another demand** (`/forecast`)

- It says: The ERW's was closer, in 19 of 64 places: California 3.30 percent against 10.02, SPP 3.75 against 9.09
- Right: The claim stands in 2 (PacifiCorp East and Western Lower Colorado). Against its own demand California's operator misses by 2.25 percent, and SPP's by 1.43: both closer than the ERW. The page's own check flags 17 of the 19. "The operator's was closer" held in all 45 places where it is said.
- Cause: `site/app/forecast/view.tsx:329-357` never reads the flag. The problem set "A forecast's report card" repeats it for California (4.08 against 4.71; on sound months the operator is closer).
- Mend: Name no winner where a month of the 30 days is flagged. In the problem set take Tennessee, or sound months only.

**C1003-100. Gas in storage against "Normal" is not EIA's comparison** (`/supply`)

- It says: Lower 48, 11 December: 265 Bcf over normal (+7.6 percent), 187 over the year before (+5.2)
- Right: 221 (+6.3) and 163 (+4.5) by EIA's method: the same calendar date, worked between two weeks. The method gives the figures EIA printed for 16 January 2026 (2,924 and 2,888 Bcf); the page's gives 2,892 and 2,791. One region's word turns from looser to tighter; in five weeks of 2026 the national word would reverse.
- Cause: `back()` in `supply_page.py:138` steps 364 days. The hover (`page.tsx:34`), the method note and `decisions.ts` say it is EIA's way. Also `board_page.py:199` (the board's gas storage), `gas_balance_weekly.py`, `q_gas_storage.py:135`, `q_crude_stocks.py:72`.
- Mend: The calendar date for gas, in `compare()` and `season()`, and the three sentences.

**C1003-51. California's demand counts batteries charging, and calls it what customers use** (`/grid?grid=caiso`)

- It says: How much power customers use: peak 30,618 MW at 9:00 on 24 December; forecast error +7,272 MW (23.8 percent); evening ramps from -2,314 to +2,035 MW
- Right: CAISO's own demand at 9:00 was 23,212 and its peak 26,473 at 17:00. EIA's figure also holds batteries charging and pumps: 2,776 MW on average on 1 to 18 December, 8,890 at noon. Like for like, the forecast error is 0.6 percent, and the ramps are +5,789 to +10,329.
- Cause: `YourGrid.tsx:117`; `Conditions.tsx:175-187` sets that demand against a forecast without charging; `caiso_reliability.py:52`. Also `/conditions`, cost of power's load weights (a little low), and **`/forecast`, which shows the operator missing by 5.14 percent and the ERW by 4.14: the comparison flatters the ERW**.
- Mend: Say it beside the figure, take California's forecast error off, take the ramp less charging, take the operator's line for California off `/forecast`.

**C1003-52. The CO2 rate Samuel ruled for California is missing from "How clean, and when"** (`/grid?grid=caiso`)

- It says: Flat load 188.2 kg per MWh in 2024 and 178.4 in 2025; carbon-free 53.2 and 54.7 percent; cleanest hours of April 2024 at 8, 15, 16 and 17
- Right: 146.4 and 127.9; 60.0 and 65.3 percent; 12 to 15. The live monthly table is right, so the view disagrees with itself (May 2025: 79.6 and 139.7).
- Cause: `mix_clean.py:141` reads an old local carbon table, `mix_profile.py:267` keeps EIA's generation to December 2025, and no job runs the snapshot. Also `/cost-of-power`, "How clean?" and its row of seven grids.
- Mend: Refresh the table, take CAISO's supply from 12 December 2023, build and load. **A trap: `mix_clean.py:150` would shift the refreshed hours a second time; take it out.** Until then hide 2024 and 2025.

**C1003-41. Who sent out the most power: the figures are far from EIA's own totals** (`/grid?view=network`)

- It says: CAISO took in the most, 4,892 MW; PJM sent out the most, 3,577 MW
- Right: EIA's totals for that hour: 5,693 and 1,124. Over twelve months the grid named as the largest sender is EIA's in 64.5 percent of hours. PJM's own filings do not agree with each other, so 1,124 is what PJM files and not proof of the flow.
- Cause: Each tie is read from the authority first in the alphabet (`warehouse/derived/grid_network.py:161-164`, `pair_flows` in `network_hourly.py`), and the two ends can differ even in direction. It is said only in a closed fold. The ruling of 29 November (`rulings-decided-2026-11-29.md`) asked for the grid's own total beside the sum; it is not built. Also the network and exchange views of every grid, `/learn/problems` set E question 2, the replication file, and **the film on `/demos/network`, which is public now** (by its written list of figures; the film was not watched).
- Mend: Read EIA's total interchange (type TI) for the sentence and the table's first column. With no time, take the sentence out.

**C1003-57. ERCOT's queue is short by 131,627 MW** (`/cost-of-power?view=allgrids and view=grids`)

- It says: 298,606 MW and 1,169 requests waiting, on all 14 ERCOT rows
- Right: 430,233 MW and 1,639 requests, as `/datacenters` prints for the same queue. SPP's and California's are two months old and dated.
- Cause: Signed agreements were counted as completed. The connector was mended on 16 November; `iso_queue_snapshot_summary` (6 November) and `headroom.json` (22 October) were not built again, and nothing schedules them.
- Mend: Build both, in that order, and put them in the daily run.

**C1003-66. SPP's wind and carbon-free shares are up to six points low** (`/grid?grid=spp`)

- It says: Wind: October 2025 38.3 percent, December 41.1, January 2026 33.3; carbon-free in January 42.3; solar in March 0.86
- Right: SPP's own file: 42.4, 43.3, 39.1; 47.3; 1.59. Months without repeats agree to about 0.1.
- Cause: EIA repeats whole hours for days (243 hours in January 2026), and `flags()` (`warehouse/derived/mix_profile.py:245`) counts them as real. Also the clean view, `/cost-of-power/seller`, the Central region and `carbon_intensity_monthly`.
- Mend: **A choice for Samuel:** SPP's own file for the shares (better), or leave repeated hours out, which blanks five of the last 14 months.

**C1003-75. Choosing 2026 charges ten months as a whole year, for twenty years** (`/cost-of-power`)

- It says: A year's energy: USD 24.91 million; present value USD 218.02 million
- Right: 29.91 and about 261.8. Three labels also say "last twelve months" for any window chosen.
- Cause: `site/app/cost-of-power/model.ts:81` (k = 1); fixed words in `LoadScenarios.tsx`. By reading, the same in `seller/model.ts` and `battery/Scenarios.tsx:96`.
- Mend: Scale by the hours held, and take the labels from the window.

**C1003-87. California's growth in demand is batteries charging** (`/demand, as metered and with the weather taken out`)

- It says: 2025 against 2019: +4.45 percent as metered, and +4.6 more than the temperature explains, a finding; 2024 and 2026 too
- Right: Without charging (1,621 MW on average in 2025): -2.1 percent, and -1.8, give or take 2.8: no growth in any year. Four of seven grids grew beyond temperature in 2025, not five.
- Cause: EIA's demand counts charging, as C1003-51. The metered view says it in one hover, the weather view nowhere. Also `/demand?view=country`, `/cost-of-power?view=allgrids` and Research's `q_demand_growth`.
- Mend: Take charging off before the fit in `demand_weather.py`; print the figure without it beside the metered one and in the ranking.

**C1003-83. 138 requests are counted twice, 104 of them in New York** (`/queues`)

- It says: A request is counted once. New York: 19.42 percent of 1,035 reached operation, 71.98 withdrawn; the United States 18.78
- Right: New York 11.09 percent of 938, and 79.42 withdrawn (gas 25, not 40; wind 17, not 29); the United States 18.41. Active MW and the median waits do not move.
- Cause: Berkeley Lab's file repeats them (New York 104, TVA 29, Puget 3, Duke 2) against its own codebook, and `prepared()` in `warehouse/derived/queue_summary.py` counts rows. Also `/queues/places` (TVA in operation 31,683 MW, should be 18,850), New York on `/cost-of-power`'s regions (withdrawn 87.1, should be 93.1), the finding `queue_divorce` (its 85 percent becomes 86) and the draft `ai-gigawatts`.
- Mend: One row for each operator and request number, the fuller one; build again. `queue_outcomes` must equal Berkeley Lab's own sheets and needs its own decision.

**C1003-91. The fastest growing industrial load is a change of billing class** (`/demand, consumption by state and by region`)

- It says: Oregon, industrial: +17.3 percent, first of the list
- Right: Flat on like months (+0.1 and +0.3 percent), and -1.6 over two years. Oregon's growth is commercial, printed as +0.9. Texas's commercial +8.0 is +0.6 with industrial added; South Dakota is +6.2 over one year and -0.8 over two. The other rows stand.
- Cause: EIA has revised 2025's months and not yet those to August 2026; one utility filed 1,263 GWh as industrial in 2024 and 1,790 as commercial in 2025. `site/app/consumption/view.tsx:84-88` and `:155` rank one class alone.
- Mend: Both classes together and the two-year change in each row; leave out a row whose two-year sign is opposite.

**C1003-92. An operator is said to miss a peak by 50 percent on one bad hour** (`/demand, consumption by state and by region`)

- It says: Tennessee, COVID-19: the peak missed by -50.26 percent
- Right: -1.77. EIA prints 43,225 MW for 21 April 2020, 14:00 UTC, between 14,516 and 14,733; the page's own table of years leaves it out. Seven more places move, among them Nevada in January 2026 (-33.69, should be -7.36) and Sacramento's area in Uri (-29.24, should be -1.77).
- Cause: `warehouse/derived/forecast_error.py:92-101` and `:182-183` do not screen demand.
- Mend: `impossible_hours.screen` first, with a test of one lone hour for small places, whose real hours the rule would drop.

**C1003-112. The fleet is said to earn more per MWh than the model** (`/cost-of-power/battery/awards`)

- It says: The fleet netted USD 45.97 per MWh against the model's 38.45, so price narrows the gap by 0.74
- Right: The fleet's figure pays for 0.71 MWh of charging for each MWh sold, the model's for 1.16. Charged alike the fleet nets about 36.5, and price widens the gap by about 0.19.
- Cause: `site/lib/storageawards.ts:320-321`, `Offers.tsx:72-73`; `tests/test_session116_page.py:246-247` and `:343` hold the old rule.
- Mend: Charge the fleet 1/0.86 MWh for each MWh sold, or take the price row out.

**C1003-101. Last week's reports are shown as the newest** (`/supply`)

- It says: Gas and crude of 11 December, futures positions of 16 December; crude -2.1, tighter
- Right: 18 and 21 December, out on 23 December: crude turned looser, West Coast refineries went from -8.0 to +5.6.
- Cause: Read on Saturdays only (`run_daily.sh:404`, `run_data_machine.sh:412`). The commission also issues more than one report a week now, and "period before" skips one.
- Mend: Refresh before it opens, then run when a report's hour has passed.

**C1003-102. Oil and gas production is from November's Outlook** (`/supply`)

- It says: Bakken crude 1,208 thousand barrels a day, -10, outside its range; Permian +15, looser
- Right: December's Outlook came out on 8 December: 1,227 and +3.5; Permian -1. All 12 rows moved and six words reverse.
- Cause: `classify()` in `scripts/sync.py:159` calls a table current when its rows and newest date are equal, so **any table a publisher revises in place can stay old on the data machine**.
- Mend: Compare the time it was read too; print the issue.

**C1003-106. "The last 30 days" were not forecast ahead** (`/forecast`)

- It says: Over the last 30 days the ERW's forecast missed by 4.68 percent
- Right: All 30 were run afterwards, as if made the day before. Texas has 9 made ahead, 4.56 percent (its operator 1.24); SPP 9, 6.08.
- Cause: `warehouse/predict/run.py:447`.
- Mend: Say so, and give the count and the error of those made ahead.

**C1003-20. "Price years" offers part of a year as a whole one** (`/cost-of-power/seller`)

- It says: California 2024: 11.26; 2026: 21.83. Texas 2026: 47.04
- Right: The page's own chart has twelve months of 2024 at 19.39; to October 2026 is 25.99, and Texas 51.74. A reader who picks California 2024 prices every year of the plant's life on four months: coverage -0.02, not 0.10.
- Cause: `price_years_by_window` was built on 27 November from a snapshot of 4 October, and nothing schedules it.
- Mend: Compute the choices from the page's own months and offer whole years only.

**C1003-11. Texas power on the price board is a day behind, against the board's own week table** (`/board`)

- It says: ERCOT day-ahead 27.88, 24 December, day +13.36; spark spread 8.98
- Right: 9.37 for 25 December, day -18.51, spark spread -9.53; the tables held it an hour before the build and the page's own week table prints 9.37. 62 daily power rows are behind.
- Cause: `page_keep.py:84` keeps the old row whenever the runner's history is shorter, and `:138` then holds Henry Hub and every spark and heat row to it. ERCOT was behind in all seven builds checked since 18 December.
- Mend: Join the new days to the held series and work the row out again.

### A statement is untrue (42)

**C1003-24. The Texas storm case pays reserve prices that today's cap forbids** (`/cost-of-power/battery`)

- It says: reserve prices stood near the cap (February 2021); one repeat of that week pays USD 3,105.51 per kW
- Right: The cap was 9,000 and Responsive Reserve cleared above it in 114 of 120 hours, up to 25,674. Prices are now held to the cap, 5,000, falling to 2,000 after 12 hours: the week would pay at most about 1,274 per kW. The page's lifetime value goes from -58.4 to +33.2 million with one repeat as printed, and stays below zero (-20.8) when capped.
- Cause: `site/app/cost-of-power/battery/page.tsx:248`, `finance.ts:96`, `Scenarios.tsx:365`.
- Mend: Say the prices went far above the cap; show the capped figure, or say beside it that today's rules forbid it.

**C1003-76. "Off in the 100 most expensive hours of each year"** (`/cost-of-power`)

- It says: Off in the 100 most expensive hours of each year: USD 31.66 against 33.93
- Right: The figures are right and the words are not: the hours are picked from day-ahead prices and 38 are among the 100 dearest. Hindsight with 100 hours saves 4.04, not 2.27; the page's "foreseen" 4.34 uses 119 hours.
- Cause: `model.ts:170`, `site/lib/datacenter.ts:33` and `:280`, as C1003-71.
- Mend: "Off in up to 100 hours a year, chosen from day-ahead prices".

**C1003-31. Records set on days when the data was misfiled** (`/grid?grid=ercot`)

- It says: ERCOT, lowest share of natural gas in an hour: 1.0 percent, 22 January 2020; cleanest hours of 2019 and 2020
- Right: 7.1 percent, 18 March 2025. On five days (18 December 2019; 8, 15, 22 January and 18 March 2020) EIA files ERCOT's gas under "Other". SPP's highest day of solar is false in five years too: EIA repeats one value all night, 34,656 MWh on 4 June 2026 against a true 26,785 on 17 October 2026. Four more records, of grids whose own data is held, have the same fault.
- Cause: `warehouse/derived/mix_views.py:221-233` and `mix_profile.py` `flags()` drop only zeros; `site/data/mixplus` was last built on 6 October. The five days are also in ERCOT's monthly mix and carbon rate (January 2020: 334.9, about 352 without them).
- Mend: Rank no hour that repeats all night, no day with sun at night, no ERCOT hour with "Other" over 10 percent; build the files again; add the days to the known faults.

**C1003-12. The data machine still holds the closed-day gas prices, and could bring them back** (`/board`)

- It says: Henry Hub, 12-month mean 3.38
- Right: 3.39 on 249 trading days; the board's series holds 7 closed days, 3 July and 7 September 2026 among them. The live set is mended.
- Cause: `scripts/sync.py:159` calls the longer, unmended local `eia_fuel_spot_prices` "ahead" and never replaces it; its log advises uploading it, which would undo the mend. Inferred, not seen: after EIA's next release the table reads as "diverged" and Henry Hub and the spark rows could stand at 22 December across the opening.
- Mend: **Before the next nightly run: do not upload it; build `eia_fuel_spot_prices` from the archive on the data machine.** Then let the later retrieval win in `classify`.

**C1003-32. What is being built: nuclear shown as hybrid, hydrogen as hydro** (`/grid?grid=ercot`)

- It says: hybrid 2 projects, 2,657 MW; hydro 2 projects, 1,312 MW
- Right: Nuclear 2 projects, 2,656.5 MW (a turbine upgrade at South Texas and Blue Energy Center); hydro 1, 1,232 MW; other 5, 279.6 MW; no hybrid.
- Cause: `warehouse/derived/energy_projects.py`, `QUEUE_TECH`: "other than Combined-Cycle" matches gas and "hydro" matches "hydrogen". `/map` and every reader of `technology_group` takes it.
- Mend: Read ERCOT's fuel before " - "; match `hydro(?!gen)`.

**C1003-42. The balls keep one hour's carbon color for a whole week** (`/grid?view=network`)

- It says: 117 to 341 kg CO2 per MWh; Texas the reddest at 341
- Right: The hour is 23:00 UTC of 23 December, sunset in Texas (22 December for California, unsaid). Over the day Texas averages 212 and over the week 281, fourth of seven; MISO is the highest on both. The week runs from 83 to 571.
- Cause: `Network.tsx:167`, `latest()` in `grid_network.py:182-198`; also the map, the gravity view, the hover and the panel.
- Mend: Color by `carbon_intensity_daily` of the day shown, as the stories do.

**C1003-58. Orders that only open a case are shown as the newest decided rule** (`/cost-of-power?view=allgrids and view=grids`)

- It says: Newest decided: SPP, docket 60332; California, EL26-71
- Right: The first is a procedural order and the second opens a proceeding. SPP's newest decided in the file is ER26-247-000, 14 January 2026; California has none.
- Cause: `status_class` in `data/datacenter/rules.json`, read at `lib/siting.ts:636`; "Your load" reads the same file.
- Mend: Set six such rows to open.

**C1003-7. The owners tab is two inventories old, under the words "Operating MW today"** (`/storage`)

- It says: 56,121 MW, 662 companies, ten largest hold 18.1 percent; Florida Power & Light fifth with 1,014.5 MW
- Right: November's inventory, which the other two tabs show: 58,038 MW, 682 companies, ten largest 18.9 percent; Florida Power & Light second with 1,834.0 MW.
- Cause: The step runs monthly, before EIA's release (`run_data_machine_tables.sh:142`, `:175`). October's copy was left on the branch `wip/red-dm-2026-12-04`. Ask reads the live table, which stands at October.
- Mend: Run the step daily, build `site/data/storage_owners.json` again once, and drop "today" (`owners/view.tsx:131`).

**C1003-25. USD 1.64 billion supposes the 2021 storm every year for twenty years** (`/cost-of-power/battery`)

- It says: At 2021's prices the project's lifetime value is USD 1.64 billion
- Right: The sum is right and the sentence leaves out that 2021 is repeated 20 times. 2021 once, then the last twelve months, gives 178 million. The lead and three more sentences say "earned" of a modeled plant.
- Cause: `Scenarios.tsx:537`, `:542`, `:196`; `page.tsx:214`, `:274`.
- Mend: "If every year were like it", and "would have earned".

**C1003-59. Gaps in what a utility files are shown as its forecast error** (`/cost-of-power?view=allgrids and view=grids`)

- It says: Operator's forecast error: Duke Energy Florida 23.68 percent, Colorado 14.12, SPP 8.53
- Right: Duke's filing is below demand in every hour (3.85 percent once set to the same level). Colorado, Salt River, California, SPP and LG&E are largely gaps of level too. ERCOT, PJM, MISO and Southern stand.
- Cause: `siting_regions.py:1125-1141` drops the flag that `/forecast` prints.
- Mend: Carry the flag into the cell.

**C1003-67. SPP's forecast error is not a miss** (`/grid?grid=spp`)

- It says: Forecast 47,178 MW, demand 40,669, error -16.0 percent
- Right: SPP's own forecast for the hour was 40,131, a miss of 1.0 percent. What is filed with EIA has run 4 to 14 percent above SPP's own since May 2025; why is not known.
- Cause: `site/components/grid/Conditions.tsx:133-187`; `/conditions` reads the same filing.
- Mend: Read `spp_mtlf_hourly`, or show no error and say why.

**C1003-26. California's "Price years" disagree with the page's own figures** (`/cost-of-power/battery`)

- It says: Last twelve months 80.12; 2026 71.68; every month 102.08
- Right: 81.18, 77.69 and 101.64; the page prints the first two itself. `/cost-of-power` has the same (34.07 beside 33.93).
- Cause: `price_years_by_window` is built by hand, last on 27 November.
- Mend: `scripts/price_years_rebuild.py --apply` before 4 January, then a daily step.

**C1003-46. Two utilities with signed load are shown as "none stated"** (`/datacenters`)

- It says: Signed: none stated, for ComEd and CenterPoint Houston
- Right: ComEd's own deck, which the page links, says about 45 percent of about 9 GW has signed security agreements; the ERW's table holds 6,500 MW under agreement. CenterPoint's quarterly report says its 12,000 MW, shown as "asked for", has executed agreements. Which of ComEd's two figures to print is a choice.
- Cause: Lines chosen by hand in `lines_980.csv`; `UtilityFilings.tsx:56` prints "none stated" for any gap.
- Mend: Add both lines; print "not shown" where a figure is held and not drawn.

**C1003-93. "The three coldest whole days" leave out the coldest** (`/demand, consumption by state and by region`)

- It says: Tennessee: 16 January 2024, 14.1 F
- Right: 23 December 2022, 7.4 F, the page's own day of most demand. The Carolinas lack 24 December 2022, and Texas lacks 15 and 16 February 2021. No reader is told.
- Cause: An hour of weather counts only if every station holds it (`noaa_region_weather.py`), and a day needs 20 of them (`forecast_error.py:138-147`).
- Mend: Take hours with 80 percent of the stations' weight, and name the days left out. The weather table itself feeds other fits: change it only by a ruling.

**C1003-53. California's evening ramps of the 2022 and 2024 peaks are read an hour late** (`/grid?grid=caiso`)

- It says: 6 September 2022: 6,269 MW; 5 September 2024: 9,530
- Right: 3,485 and 7,477. EIA's California demand is an hour late from 14 June 2022 to 2 December 2025; the site's known faults say from 1 November 2023, which is right for generation only.
- Cause: `caiso_reliability.py` never calls `true_hours`. The late hours are also in `/grid/caiso/alerts`, `/demand` for 2022 and 2023, and the hourly curve of the 2022 heat event.
- Mend: A start date of its own for demand, there and in the known faults.

**C1003-33. California's row shows the EIA series the site says it withholds** (`/grid?grid=ercot`)

- It says: California: natural gas 43.5 percent, solar 22.2 percent (24 December)
- Right: EIA's figures for California broke on 16 December 2025 (554 to 454 GWh a day). By CAISO's own supply gas was 40.6 percent on 23 December where EIA gives 43.9. The California page withholds the series for this reason.
- Cause: `MixTable`, `site/components/grid/Conditions.tsx:288`, lacks the test that line 229 has. It stands on every grid's mix view, the Lower 48's and California's own.
- Mend: Withhold the row, or draw `caiso_fuel_supply`.

**C1003-88. California's peaks of 2022 and 2023 are timed an hour late** (`/demand, as metered and with the weather taken out`)

- It says: 6 September 2022, 17:00; 16 August 2023, 18:00
- Right: 16:00 and 17:00; California's own list says 16:57 and 17:59. The MW stand.
- Cause: `warehouse/derived/caiso_join.py:365` starts at November 2023, as C1003-53.
- Mend: As C1003-53, and the "late-hours" decision in `site/lib/decisions.ts`.

**C1003-60. The Northwest's carbon rate is a tenth too high** (`/cost-of-power?view=allgrids and view=grids`)

- It says: 256.2 kg per MWh; peak 60,319 MW
- Right: 233.9, from EIA's own sheet; 66,146. The other twelve regions are within 0.4 percent.
- Cause: `siting_regions.py:1296` divides the whole region's CO2 by 91.4 percent of its demand; 2021 to 2025 are high too.
- Mend: Divide by the demand in EIA's workbook.

**C1003-68. SPP's highest hour of wind is not the highest** (`/grid?grid=spp`)

- It says: 24,779 MW, 3 September 2026
- Right: 26,086 MW, 20 December 2025, 00:00 UTC, in SPP's own files. EIA repeated 15,786 through that storm. Solar's highest hour is out of date too (2,724; EIA now 3,011).
- Cause: `warehouse/derived/mix_views.py:221-233`; files of 6 October, as C1003-31.
- Mend: Build again with SPP's file, or with a note. A plain rebuild would make 10 December 2026 the top day of solar on a bad figure of EIA's.

**C1003-89. The Lower 48's fall of 2020 leaves out Puget Sound Energy** (`/demand, as metered and with the weather taken out`)

- It says: 2020 -3.30 percent, 2021 +3.26
- Right: About -2.6 and +2.5. EIA's hourly file holds 109 of the year's 8,784 hours for Puget; its daily one holds all. 2025's +7.03 stands.
- Cause: EIA's national total lacks it. Also `/explore/demand-growth`, `q_demand_growth`, and `/events` on COVID-19 (-6.06 percent, about -5.3 with Puget).
- Mend: Add Puget's daily figures, or a note beside both years.

**C1003-107. "The filed forecast is not the operator's own" is false for California and Texas** (`/forecast`)

- It says: In those months the filed forecast is not the operator's own forecast
- Right: California's equals its own in 720 of 720 hours; EIA's demand is what differs. In February 2021 Texas cut load. True for SPP.
- Cause: `lines.tsx:307`; `tests/test_session10409_forecast_lines.py:60` holds the words.
- Mend: "The two do not measure the same demand, or demand was cut".

**C1003-13. World Bank prices stop at September and are not marked old** (`/board`)

- It says: Brent 116.80; LNG Japan 14.25; Europe less US 22.47, Japan less US 11.30, Japan less Europe -11.17
- Right: November is published: Brent 95.3, LNG Japan 16.66 (September itself revised to 16.26), spreads 25.43, 13.72 and -11.71. 16 rows.
- Cause: No schedule runs `wb_pink_sheet.py`, and its line 126 would use October's saved workbook again. The 132-day limit marks the rows only from 12 January.
- Mend: Ask for the workbook afresh, on a schedule, with a limit of about 75 days.

**C1003-95. The comparison of hubs is a month old, and a name changes** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: Twelve months to October 2026: most hours below zero, SP15, 11.79 percent
- Right: To November: SPP South, 12.27 (SP15 11.87). In real time for the month the widest day goes from SPP North to ERCOT's West zone.
- Cause: `price_compare` runs only on GitHub's machine, which lacks one table and skips it; the file is of 30 November.
- Mend: A step in `run_data_machine.sh`, and one rebuild. ERCOT's hubs then read "not held" for November until C1003-80 is answered.

**C1003-108. California's highest hour is demand with batteries charging** (`/forecast`)

- It says: 27,016 MW at 14:00
- Right: Customers' demand was highest from 17:00 to 19:00 on all 30 days, 27,266 MW on average.
- Cause: As C1003-51; the page never names batteries.
- Mend: Say so under the figure, or leave it out.

**C1003-113. "A floor on market revenue" is not a floor** (`/cost-of-power/battery/awards`)

- It says: So this is a floor on market revenue
- Right: At the hub's price, real time took money away on 26,918 of 68,255 days of a battery, and from 72 of 342 batteries over the whole 208 days. The fleet as a whole gained in each month.
- Cause: `page.tsx:158-159` and `:201`, `RealTime.tsx`; `tests/test_session115_page.py:112` and `:121` ask for the word.
- Mend: "One part of market revenue; real time can add or take away".

**C1003-21. "Every month held" is only the full years** (`/cost-of-power/seller`)

- It says: Every month held: 130.80 (Texas solar), 29.66 (California)
- Right: 130.80 averages 84 of 100 months; all 100 give 121.51. California's is 2025 alone, 12 of 39 months.
- Cause: `price-years.mjs:124`, `site/lib/priceyears.ts:83`.
- Mend: Say "Every full year held, averaged".

**C1003-54. A stored answer of Ask is no longer true** (`/grid?grid=caiso`)

- It says: 69 monthly values; the lowest before 2026 is 94.5725, May 2019
- Right: 53 values; 79.6187, May 2025. The answer on SP15 for March 2025 is partly old too.
- Cause: q12 and q15 in `eval_s302_fixtures.json`.
- Mend: Take both off, or run them again.

**C1003-109. PJM's operator is said to miss the peak's hour, on clocks that differ** (`/forecast`)

- It says: Its hour, exactly: the ERW 50.5 percent, PJM 12.4
- Right: With PJM's filing moved by one hour it is 63.2, and the order turns. California before December 2025 and Arizona are the same. Which clock is wrong is not settled.
- Cause: The two series are stamped an hour apart.
- Mend: "Not compared" for PJM, Arizona, California and their regions.

**C1003-47. Five companies with figures are left out and not named** (`/datacenters`)

- It says: Missing: Google with Black Hills
- Right: Arizona Public Service (5,800 MW committed), WEC in Wisconsin (3,200 and 1,300), Black Hills (over 3,000), ALLETE and Otter Tail have figures and no line.
- Cause: Typed words in `UtilityFilings.tsx`, and `lines_980.csv`.
- Mend: Draw Arizona and Wisconsin, name the rest.

**C1003-84. The words on hybrids are not true of ERCOT** (`/queues`)

- It says: ERCOT's count one figure; 1,507 requests, 326.2 GW, with a battery of no stated size; the summary does not say how
- Right: ERCOT files the solar and the battery as two requests, each with its MW. Without them it is 968 requests and 210.6 GW. The file's codebook does say how.
- Cause: `site/app/queues/page.tsx` lines 32, 246, 271, 286, `site/lib/decisions.ts`, the method note; `tests/test_audit_queues_1.py` holds the wrong words.
- Mend: Words only.

**C1003-14. Off-peak moves compare a holiday's 24 hours with a night's 8** (`/board`)

- It says: SP15 off-peak: day -25.63, week -24.06; SPP North 7-day average 10.11
- Right: On the same 8 hours -9.18 and -7.62. SPP North's average by hours is 13.87, as the page's week table says.
- Cause: `board_page.py:185` gives a day of 24 off-peak hours the weight of a night of 8.
- Mend: Weigh the averages by hours. Whether to leave a move blank between a holiday and a weekday is Samuel's to say.

**C1003-48. Kentucky Power is given another company's tariff** (`/datacenters`)

- It says: Rate DCP (in effect)
- Right: Tariff I.G.S. only. Rate DCP is East Kentucky Power Cooperative's.
- Cause: `site/lib/datacenter/filings.ts:29`, `includes("Kentucky Power")`.
- Mend: `startsWith`.

**C1003-96. The page says it prices more than it does** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: Every public hub and zone of six ISOs, refreshed every 15 minutes
- Right: 11 hubs of three grids and no zone; day-ahead is read once a day, and MISO not since 4 October.
- Cause: `site/app/prices/page.tsx:96`.
- Mend: Say it from the rows.

**C1003-114. Why the data stop is not said, and what is said is not so** (`/cost-of-power/battery/awards`)

- It says: The most recent months that fit were taken
- Right: Day-ahead stops on 31 August and real time on 27 August because the pull met its own limit of 12 GB and the daily step has brought nothing since 21 November.
- Cause: `RealTime.tsx:71-73`.
- Mend: Both last days, and the limit.

**C1003-27. "Longer than any Texas then had" is untrue at 2 and 4 hours** (`/cost-of-power/battery`)

- It says: a battery longer than any Texas then had
- Right: EIA lists Castle Gap, 9.9 MW and 42 MWh (4.2 hours), running since June 2019. True at 8 hours.
- Cause: `page.tsx:193`.
- Mend: "Longer than the Texas fleet's average then (0.6 to 1.4 hours)".

**C1003-15. "The week's highest real-time intervals" is ten from each grid** (`/board`)

- It says: The week's highest real-time intervals
- Right: 18 of its 30 are among the week's true top 30; 235 higher intervals are left out, the first NP15 on 23 December at 96.47.
- Cause: `trader_view.py:191`; the heading at `BoardView.tsx:393`; also `Workbench.tsx:327`.
- Mend: Say "the ten highest in each grid".

**C1003-38. "The latest day EIA has published" was two days old** (`/grid (the Lower 48)`)

- It says: the latest day EIA has published, so far: 2026-12-23 ... 2,012,931 MWh
- Right: 25 December, 1,996,199 MWh, as the same page's mix view gave a second later; `/grid` itself drew all of 24 December lower down.
- Cause: `site/components/grid/MixView.tsx:106` asks with no date, so its kept answer never changes and is served first (inferred: the answer's headers were not kept). The strip stands on every grid's mix view but California's; `app/page.tsx:52` and `:110`, `app/start/page.tsx:69` and `lib/grid.ts:127` read the same way and were not caught old.
- Mend: `since: daysAgo(9)`, as the read beside it has.

**C1003-39. A visitor's "other" is not EIA's, under the head "Fuel, as EIA names it"** (`/grid (the Lower 48)`)

- It says: Fuel, as EIA names it: other 11,152 MW
- Right: EIA's other is 3,277; for a visitor the page folds storage into it. Read from the code, not from a visitor's page.
- Cause: `NowView.tsx:208`; the same head at `YourGrid.tsx:172`.
- Mend: Head it "Fuel" for a visitor and say what "other" holds.

**C1003-69. SPP's prices are two days old** (`/grid?grid=spp`)

- It says: Day-ahead 23 December 5.27; real time 22 December 6.40
- Right: 25 December, 15.93, held since 15:55 UTC that day.
- Cause: `site/lib/grid.ts:127` asks with no date, so an old kept answer is served first (inferred), as C1003-38. Every grid page uses it; Texas and California were current.
- Mend: `since: daysAgo(45)`.

**C1003-1. The California share is said to cover January to November and covers January to October** (`/curtailment`)

- It says: In 2026, January to November ... 6.52 percent
- Right: The MWh cover eleven months, the share ten. With the 28 days of November held it is 6.44 percent.
- Cause: `site/app/curtailment/page.tsx:291` writes the months of the MWh beside a share with fewer. November will not fill by waiting: CAISO's Outlook lacks the clock-change day and 16 November.
- Mend: Name the share's own months in the sentence.

**C1003-2. SPP's western area: a reason that is not true** (`/curtailment`)

- It says: no hourly wind and solar output is held
- Right: It is held since 1 April 2026 (`eia930_ba_wind_solar_hourly`, `eia930:SWPW`). What falls short is SPP's own curtailment, with 24 days missing; only August passes the 95 percent rule, at 2.89 percent.
- Cause: A fixed sentence at `warehouse/derived/curtailment_shares.py:298`; it is also in `shares.json`, in Ask (`pagefiles.ts:395`) and in `docs/methods/curtailment.md:99`.
- Mend: Give the true reason, or compute the share for the months that pass.

**C1003-8. Early batteries: energy called unreported that EIA reports** (`/storage`)

- It says: that list has no energy column; energy not reported 113, 126, 114, 112, 111, 106, 97, 40 and 39 MW for 2015 to 2023
- Right: EIA's retired list has the column, filled for 46 of 50 batteries. Unreported: 0 MW to 2020, then 1, 1 and 6. Average hours in 2015 are 0.74, not 0.61; in 2021 2.63, not 2.66. No MW total moves, and nothing from 2024 on.
- Cause: `warehouse/connectors/eia860m_retired_all.py:73-86` drops the column; the words stand at `buildout/view.tsx:125`. Samuel's ruling of 29 November that these stay blank was given on the same wrong premise.
- Mend: Carry the column, build and load `storage_buildout_monthly` again, correct the words.

### A date, a label or a small sum is wrong (27)

**C1003-81. A method note prints figures of prices held for a license** (`/cost-of-power`)

- It says: Nothing to a visitor today; `/data/methods` is in review
- Right: None. The lines are in `runs/c1003/held_page_files.md` on lab-desktop, not here.
- Cause: The held-data check does not know them, and `coverage.csv` still marks the tables public.
- Mend: Take the figures out before `/data/methods` opens, and the differences that give them back.

**C1003-61. Capacity "coming" is counted from a past month** (`/cost-of-power?view=allgrids and view=grids`)

- It says: ERCOT 24,269 MW, California 8,276, SPP 3,870
- Right: 24,512, 7,664 and 2,683 for December 2026 to November 2027. The page counts from September 2026.
- Cause: `headroom.json`, as C1003-57.
- Mend: Build it after each EIA inventory.

**C1003-62. "Cost against carbon, 2026-12" is a part of a month** (`/cost-of-power?view=allgrids and view=grids`)

- It says: 2026-12
- Right: 498 of 744 hours for ERCOT, 496 for California, 378 for SPP, unsaid. The newest month held for all is October.
- Cause: `GridsView.tsx:119`, and the three "cheapest hour" lines.
- Mend: The newest month at least 90 percent held.

**C1003-77. "The last twelve months" of Price years are a month behind the headline** (`/cost-of-power`)

- It says: The last twelve months, November 2025 to October 2026: 34.07 ... the page's own figure
- Right: 33.93, to November; 27 of 33 choices are behind.
- Cause: `price_years_by_window` was last built by hand on 27 November, as C1003-20 and C1003-26.
- Mend: Put it in the daily run.

**C1003-78. Two Texas delivery charges are out of date** (`/cost-of-power`)

- It says: TNMP 7.09, CenterPoint 7.67
- Right: 7.88, and 7.77 since a refund ended on 13 November; the commission's reports of 1 December.
- Cause: The table was read on 7 October with TNMP's sheet of September 2025 (`texas_delivery_charges.py:147`). Also the hover at `AllGridsView.tsx:172`, and `tables.csv`.
- Mend: Read the commission's reports, or print the dates.

**C1003-63. "The last 90 days" ended on 20 November** (`/cost-of-power?view=allgrids and view=grids`)

- It says: 95 changes in the last 90 days
- Right: They run from 18 August to 20 November; 58 fall in the 90 days to 25 December.
- Cause: Fixed words at `LargeLoadSection.tsx:131` and `LargeLoadRules.tsx:207`.
- Mend: `changesInWords()`, with the dates.

**C1003-49. ERCOT's cheapest and dearest zones are picked across two markets** (`/datacenters`)

- It says: 2021 cheapest San Antonio 146.46; 2023 dearest Austin 60.05; last twelve months 33.91 to 38.63
- Right: In real time: 2021 South 147.49, 2023 West 59.42, last twelve months 33.91 to 35.53. Day-ahead: West 144.83, West 64.68, 34.91 to 38.63.
- Cause: `ends()` in `site/app/datacenters/GridsView.tsx`.
- Mend: Compare zones of one market and name it.

**C1003-34. "Today so far" is yesterday, and "the last 24 hours EIA has published" are not the last** (`/grid?grid=ercot`)

- It says: Today so far: demand; The last 24 hours EIA has published
- Right: Served at 3:17 PM Central on 25 December, "today" was 24 December; the page's own mix block ran five hours later than the "last 24 hours".
- Cause: `site/components/grid/YourGrid.tsx:86`, `:163`, `:491`; the title came with row LA32. California's and SPP's pages have it too, and `site/lib/tour.ts:44-45`.
- Mend: Name the day in both titles.

**C1003-35. Hourly charts are in UTC under a page that says Central** (`/grid?grid=ercot`)

- It says: Times are Central time unless marked UTC
- Right: No hourly axis is marked: the peak is 7:00 AM in words and stands at 13:00 on the chart.
- Cause: `site/components/TimeChart.tsx`, `TICK.minute`; every page with that chart.
- Mend: Print "UTC" on the axis.

**C1003-36. Clean view: the 2026 bar is January to September and does not say so** (`/grid?grid=ercot`)

- It says: 2026: 47.96 percent carbon-free
- Right: 47.26 to November, held in the table. All seven grids' files stop at September: California 71.58 against 68.14, SPP has no 2026 bar.
- Cause: `CleanView` in `site/components/mix/views.tsx`; nothing schedules `mix_clean.py --snapshot`. `/cost-of-power` reads these files.
- Mend: Write the months on the bar, and schedule the step.

**C1003-55. Months "left out though the table still holds them" are not in the table** (`/grid?grid=caiso`)

- It says: though the table still holds them
- Right: The live table holds none of California's ten. Eight can now be computed from CAISO's own supply (May 2020: 111.1).
- Cause: `YourGrid.tsx:293`, `Emissions.tsx:93`; the list, `carbon_left_out.json`, is of 5 October.
- Mend: "No whole-month figure", and build the list again.

**C1003-110. "The last 30 days" are six for the Carolinas** (`/forecast`)

- It says: The last 30 days
- Right: 144 of 720 hours, none after 1 December; 15 of 64 places hold fewer than 720. The count is in the table and not in the sentence.
- Cause: `view.tsx`.
- Mend: The days held in the sentence; no sentence under half.

**C1003-97. One hub's December stops three days early** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: ERCOT West, peak median 28.475 and spread 14.05, "last input 2026-12-25"
- Right: 28.74 and 14.40; the points stop at 22 December. They are sent to the browser and not drawn at first.
- Cause: `site/lib/supabase.ts` keeps each 1,000 rows apart, as C1003-79; by the code, the same can happen at `GridsView.tsx:63`, `consumption/view.tsx:67`, `EventWindow.tsx:54`, `Emissions.tsx:118`.
- Mend: Keep the whole read as one.

**C1003-79. The hourly CO2 lacks 98 hours** (`/cost-of-power`)

- It says: 9,994 hours, 306.08 kg per MWh
- Right: 10,092 and 306.19.
- Cause: Likely, not seen: `site/lib/supabase.ts` keeps each 1,000 rows apart while the table's window slides.
- Mend: Read between fixed dates.

**C1003-80. Day-ahead prices of the six ERCOT hubs lack 7 and 8 November** (`/cost-of-power`)

- It says: Hub day-ahead stops at October: HB_NORTH 34.77
- Right: 34.54 to November, once the two days are in.
- Cause: The two days are in ERCOT's workbook on the machine and not in the table. Also C1003-64, and by search the battery page, `/prices/compare` and the board.
- Mend: **A question for Samuel:** the default since 17 November is not to fill them, because the path to them was closed. ERCOT's yearly workbook, already on the machine, holds them now: may they be filled from it? Until then, say that two days are missing.

**C1003-40. Regions count authorities that closed years ago** (`/grid (the Lower 48)`)

- It says: Northwest 24, Southwest 10, Florida 10, Midwest 6, Southeast 3, Mid-Atlantic 2
- Right: 20, 7, 9, 4, 2 and 1: EIA marks 60 active, the page counts 72. No energy sum is touched.
- Cause: `RegionViews.tsx:67` counts every code listed, though `index.json` holds which are active; also `RegionViews.tsx:81` and `:319`, `RegionTool.tsx:38`, `AuthorityFacts.tsx:156`.
- Mend: Count the active ones, name the retired with their dates.

**C1003-43. Two retired authorities are counted among those that file** (`/grid?view=network`)

- It says: 70 balancing authorities, 158 reporting pairs
- Right: 68 and 156: WWA retired on 1 October 2025 and WAUW on 1 April 2026.
- Cause: `grid_network.py:167-169`; a neighbor still files zeros for them.
- Mend: Leave out codes EIA lists as retired.

**C1003-85. 62 sums are one MW high** (`/queues`)

- It says: Active requests of 2005: 1,289 MW
- Right: 1,288 (1,288.45, rounded twice).
- Cause: The builder was mended on 29 November (7365a6c25b); the table and `site/data/queues.json` were not built again.
- Mend: With C1003-83.

**C1003-90. California's batteries are held from 2018, not "from June 2025"** (`/demand, as metered and with the weather taken out`)

- It says: from June 2025
- Right: Hourly from June 2018.
- Cause: `AGAINST_SALES`, `explore/demand-growth/Decisions.tsx:68`, `Charging.tsx:19`, `demand_growth.md`.
- Mend: The date, and whole years.

**C1003-98. A sentence on hubs "held since late August 2026" fits none** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: They are in the month and not in the twelve months
- Right: Month and year hold the same 19 names.
- Cause: Fixed words at `compare/page.tsx:205` and `:101`.
- Mend: Draw it only when the lists differ.

**C1003-103. Eight of 21 are drawn as if they were all** (`/supply`)

- It says: Changes outside the five years' range
- Right: 21 are outside; the 8 farthest are drawn.
- Cause: `page.tsx:212`.
- Mend: "The 8 farthest of 21".

**C1003-3. Texas, "the last 88 days" are 88 of 97** (`/curtailment`)

- It says: the last 88 days
- Right: 19 September to 24 December is 97 days; nine are missing (15, 30, 31 October; 1, 5, 6, 7, 8, 16 November) and the axis hides the gaps. The sums are right for the 88.
- Cause: `site/app/curtailment/page.tsx:98` and `:117`, on `ercot_wind_solar_hsl_daily`.
- Mend: Draw every calendar day and write "88 of 97 days" in the title.

**C1003-4. Texas, November 2026: one hour's wind limit is counted double** (`/curtailment`)

- It says: 7.53 percent
- Right: 7.49 percent; wind below its limit 642,712 MWh, not 649,105; 1 November alone 4.53 percent, not 5.84.
- Cause: ERCOT's limit for the second 01:00 hour of the clock change (11,385.93 MW) looks like both hours added. `build()` in `warehouse/derived/ercot_estimate_page.py` keeps it because it filters each fuel alone. `docs/reviews/curtailment-faults-2026-11-16.md` row 3 says the day "enters no month"; it does. Also `ercot_wind_solar_hsl_monthly` and Ask.
- Mend: Keep only hours that both fuels hold; correct the faults file; name the hour in the site's known faults.

**C1003-9. "The last 24 hours": California's line holds 8 of them** (`/storage`)

- It says: The last 24 hours, to 23:00 UTC
- Right: ERCOT, ISO-NE, MISO and SPP hold all 24 hours of 24 December; California ends at 07:00 UTC. The 30-day chart is short the same way (705 of 721 hours).
- Cause: CAISO's 24 December had 287 of 288 intervals, so the day was left out; `site/app/storage/page.tsx:335` never compares the two ends.
- Mend: When California ends earlier, both notes name its last hour.

**C1003-10. Nine shares of the largest owners are 0.1 too high** (`/storage`)

- It says: ten largest 18.1 percent; ERCOT's five largest 22.8
- Right: 18.0 (18.045) and 22.7 on the same inventory; seven others alike.
- Cause: Rounded twice: `storage_owners.py:70-74` keeps two decimals, `owners/view.tsx:90, 98, 99, 122` prints one.
- Mend: Keep four decimals in the table, or print two.

**C1003-16. Montana's gas price for power plants is stuck at July** (`/board`)

- It says: 2.40, July, stale
- Right: 2.21, October: held in the table, and EIA's newest.
- Cause: EIA withdrew seven months of 2025, so the series is shorter and `page_keep.py:84` keeps the old row for good.
- Mend: Apply the length rule to daily rows only.

**C1003-28. California's year chart carries a note on Texas in 2021** (`/cost-of-power/battery`)

- It says: a battery longer than any Texas then had, and 2021 is one week of February
- Right: California is held from August 2023; the note belongs to the Texas view.
- Cause: `page.tsx:190` asks the year and not the grid.
- Mend: Ask for the grid.

### True, and unclear (23)

**C1003-5. Texas zones: day-ahead and real-time prices in one table, unmarked** (`/curtailment`)

- It says: Cheapest against dearest place ... LZ WEST 35.53
- Right: The card is right for real-time prices. The table shows LZ AEN at 38.63 and three more zones above it, which are day-ahead prices.
- Cause: The hub and zone table in `site/app/curtailment/Sections.tsx` has no column for the market.
- Mend: A Market column.

**C1003-6. California's share is ERW's own and the page does not say so** (`/curtailment`)

- It says: 15.81 percent for April 2026
- Right: Right by CAISO's metered output (15.89 in its monthly report). CAISO's daily report prints 18.44 for the same month, so a reader who looks it up finds another figure.
- Cause: The line for CAISO at `site/lib/freeenergy.ts:35`; the question still stands open in `docs/methods/curtailment.md`.
- Mend: One clause: ERW's share, over metered output; CAISO's daily report uses a smaller one.

**C1003-17. Heating oil, propane and citygate gas stopped in October** (`/board`)

- It says: Heating oil 6.190 (19 October), propane 2.689, citygate gas 5.43 (July), each marked stale
- Right: EIA has 4.756 and 2.818 for 21 December and 5.30 for September.
- Cause: No schedule reads either table. Refreshing them is question 1 of the 17 December rulings, with no answer found.
- Mend: A weekly step.

**C1003-18. "Highest in its year's range" names uranium, one of five that tie** (`/board`)

- It says: Highest in its year's range: Uranium
- Right: Zinc, a fuel credit and both California allowances are at their tops too, two of the five on old rows.
- Cause: The order of the file decides (`board.ts:584`).
- Mend: Leave out old rows and state the tie.

**C1003-22. The last twelve months end in October though November is held** (`/cost-of-power/seller`)

- It says: Last twelve months (November 2025 to October 2026), beside a battery pair for December to November
- Right: Both are dated, so both are true. Through November: Texas solar 57.39 and California 30.38 on today's model.
- Cause: The snapshot's builders are switched off (`run_data_machine.sh:605-617`).
- Mend: Run them, or say in one sentence that November is left out.

**C1003-23. California's sentence on prices below zero is typed by hand** (`/cost-of-power/seller`)

- It says: 32 percent and 20.5 percent, for eleven months to September 2026
- Right: Right for those months; over the page's own twelve, 30.7 and 18.1.
- Cause: `site/app/cost-of-power/seller/page.tsx:315`.
- Mend: Compute it.

**C1003-29. Texas ends in October and a visitor is not told why** (`/cost-of-power/battery`)

- It says: Twelve months to October 2026
- Right: Texas's reserve prices are held to 30 October only (the ruling of 6 November); the reason is drawn in the internal view alone.
- Cause: `page.tsx:138`, `internal &&`.
- Mend: Show the line to everybody.

**C1003-30. Reserve products: one split of several, to the dollar** (`/cost-of-power/battery`)

- It says: ERCOT 2021 Regulation Up 10.66 million
- Right: Any split from 10.65 to 22.84 million gives the same total; the totals are right.
- Cause: Equal prices in `battery_stack.py`.
- Mend: One sentence in the table's tip (`Income.tsx`).

**C1003-37. Gravity's "last twelve months" end in September** (`/grid?grid=ercot`)

- It says: Over the last twelve months: 0.08 percent
- Right: Right for October 2025 to September 2026, said only in a closed fold; 0.10 to November 2026.
- Cause: `ba_supply_monthly` was last built on 2 October.
- Mend: The months in the title (`ExchangeView.tsx:124`), and a monthly build.

**C1003-44. Two scales of ball size in one picture** (`/grid?view=network`)

- It says: Larger where more power is used or traded
- Right: The seven grids are sized by demand and the rest by trade: Southern Company (22,382 MW) is drawn smaller than New England (12,217).
- Cause: `Network.tsx:228`.
- Mend: Say that the two are not to be compared.

**C1003-45. "The last twelve months" lack SPP's winter** (`/grid?view=network`)

- It says: Last twelve months
- Right: October 2025 to September 2026; SPP holds 204 of 365 days, none from December to February.
- Cause: The table was last built on 2 October, and no schedule builds it.
- Mend: Schedule it, print the months, and name a month with no days.

**C1003-50. Parts beside their totals, with no word** (`/datacenters`)

- It says: LG&E and KU 12,800 and 2,300 signed; AEP 84,000 beside AEP Texas 49,000
- Right: The filing calls the 2,300 part of its pipeline, and AEP Texas is inside AEP's 84,000. "Do not add" stands in the next section.
- Cause: `lines_980.csv` has the caution for PPL Electric only.
- Mend: Two cautions, and "do not add" over that table.

**C1003-56. Two views explain California's break of December 2025 in opposite ways** (`/grid?grid=caiso`)

- It says: The mix view takes EIA's earlier gas as right
- Right: The clean view is right: the earlier figure was wrong (EIA's gas 252 GWh a day, CAISO's 178).
- Cause: `CaisoMixWithheld.tsx:21`.
- Mend: One sentence.

**C1003-64. Six ERCOT hubs cover another twelve months than the other rows** (`/cost-of-power?view=allgrids and view=grids`)

- It says: One ranking by price
- Right: The hubs run November to October, the rest December to November. On the same months they fall by 0.02 to 0.28 USD, and LZ_NORTH and HB_HOUSTON change places.
- Cause: 7 and 8 November are empty by ruling, so November is 93.3 percent held, under `NEAR = 0.95` (`lib/datacenter.ts:29`). The hubs stay at October until November 2027.
- Mend: One window for all, with a floor of 0.9.

**C1003-70. SPP's western area is counted in the queue and nowhere else, unsaid** (`/grid?grid=spp`)

- It says: 133,648 MW, 621 projects
- Right: 71 of them, 14,054 MW, are in SPP's western expansion; demand, mix and price leave that area out.
- Cause: `docs/grids/spp.md`; the queue's note in `YourGrid.tsx`.
- Mend: One sentence in each.

**C1003-74. The datacenter film's GPU figures are on an older power per GPU** (`/demos, /demos/battery, /demos/network, /demos/datacenter (**public now**)`)

- It says: USD 0.0691 and 0.0645 per GPU-hour; 49,310 GPUs (1.3 kW each, which the film states)
- Right: 0.0678, 0.0633 and 50,277 at the 1.275 kW the tool uses since 4 December.
- Cause: The film is older than the change.
- Mend: A clause, or the next recording.

**C1003-82. "3 agree within USD 1" names no grid, and Texas is not one** (`/cost-of-power`)

- It says: 3 agree within USD 1
- Right: Two are California's and one New England's, day-ahead peak hours, January to September. The summer peaks also leave out 2021, unsaid.
- Cause: `crossWords` in `crosschecks.ts:70`.
- Mend: Name them; one clause for 2021.

**C1003-86. Active capacity is 196 GW below Berkeley Lab's own total, said far from the figure** (`/queues`)

- It says: 1,864,963 MW active
- Right: Right for the file. Berkeley Lab prints 2,061 GW, with its own estimate of unsized batteries added.
- Cause: `site/app/queues/page.tsx`.
- Mend: One sentence under the figure.

**C1003-94. Two small sentences** (`/demand, consumption by state and by region`)

- It says: The review lags by a few months; no change shown where the earlier total is zero
- Right: One month today, and it will grow (EIA has paused the review until spring 2027); Rhode Island's commercial lacks a month at EIA.
- Cause: `view.tsx:250`, `:187`, `:197`.
- Mend: Print both months from the rows; "or a month has no value".

**C1003-99. SPP's day-ahead lacks two days** (`/prices, /prices?tab=ercot, /prices/compare`)

- It says: South 28.95, North 34.27
- Right: 28.92 and 34.20 with 4 June and 15 October, which SPP publishes. No order moves.
- Cause: Rows missing in `iso_hub_prices_history`.
- Mend: Read the two days.

**C1003-104. A percent of a position that changes sign** (`/supply`)

- It says: Oil futures: -971.6 percent
- Right: The base was 74 contracts: the arithmetic is right and says nothing.
- Cause: `supply_page.py:164` and `:170`.
- Mend: No percent for net positions or net imports.

**C1003-111. Texas's price forecast is compared with itself** (`/forecast`)

- It says: 9.80 against 9.80 USD, did equally well
- Right: Both are yesterday's price.
- Cause: The method chosen for Texas is the simple one.
- Mend: "The ERW's forecast is the day before's price, repeated".

**C1003-115. Three small words** (`/cost-of-power/battery/awards`)

- It says: 2026: 243 of 243 days; 33 percent of what it put out had been sold; 32.2 percent and 252 batteries in the notes
- Right: 243 of 365; sales equal to 33 percent (matched by battery and hour, 23); 31.8 and 263 for August, the month the page shows.
- Cause: `storageawards.ts:124`, `RealTime.tsx:120-121`, `Decisions.tsx`.
- Mend: The words, and the notes filled from the rows.
