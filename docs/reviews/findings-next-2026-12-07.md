# The next findings to read: the hunt's drafts outside the forty (7 December 2026)

Written by chain 805 (session 14505, part D) on lab-desktop, 7 December 2026 UTC, for Samuel. Nothing here is approved, posted or sent: each line is a draft of the findings hunt until Samuel approves it at `/internal/findings`, having run its Stata file himself (the ruling of 12 October 2026). The order is the hunt's own reading order (`warehouse/analysis/findings/deep/rank.py`: consequence, novelty, strength), not a judgement of which finding is better. No table was written, no page a reviewer sees was touched, no model was asked.

## In one screen

- **What was done.** The audit of 26 November ([`analysis-model-audit-2026-11-26.md`](https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/analysis-model-audit-2026-11-26.md)) found what the hunt's five tests let through. Its findings are now checks that a script runs over every draft's own yearly file: `warehouse/analysis/findings/deep/review.py` (branch `wip/c805-partd`, tests `tests/test_session14505_review.py`). A flag names what to look at before a sentence is used. It does not say the figure is wrong, it changes no draft's state, and a draft with no flag is not approved.
- **Your rulings of 29 November and your answers of 30 November hold here** ([`rulings-decided-2026-11-29.md`](https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/rulings-decided-2026-11-29.md), Automated Analysis; [`for-samuel-2026-11-30.md`](https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/for-samuel-2026-11-30.md), answer 4). No floor of eight years: a draft of fewer than eight full years is on the list with a note, 27 of them. Tight hours stay by net load: the flag says how the hours are chosen and asks nothing. The test against chance was left: no check here is one. A draft that names a held grid's area carries a note and is on the list (5 of them): EIA's own figures for New York, New England and the Midwest are public by your answer 4, and 1 of the listed rests on a table that is not EIA's (`region_weather_hourly`), which no answer names. Each is listed by name with its count of years, its strength and its p; this file repeats no sentence and no yearly value of one. The statistics block you ruled in (the step-or-trend shape and the hunt's count of claims on each deep draft's card) is the lasting place for the shape; on 7 December no card of the 549 held it (the open-items file, item 8), so the same rule is read here from each draft's yearly file.
- **The counts.** 549 drafts in `docs/findings`. Of the sheet's forty, 21 carry no flag and 19 carry at least one. Of the other 509, 177 carry no flag; at two regions a candidate (the builder's own rule) that is the list below: **147 drafts**.
- **Against today's tables.** All 147 were run again from the tables on the data machine, each with its own `reproduce.py`: 147 give the sentence's figures at the sentence's decimals (one of them by a rule added for a rounding tie), none moved, none could not be run. None has a newer full year in today's table than the sentence uses; for 5 (drafts of the interconnection queue table, whose scripts stop at 2024 while the table now holds requests through 2025) the script's output cannot say. The run is weaker than it sounds: for 105 of the 147 the table's file is older than the draft, so nothing could have moved; in the other 42 no full year changed. (`findings-next-2026-12-07/working/`: `d9_result.csv`, `d13_result_public.csv`, `d16_result.csv`.)
- **Already printed by a publisher?** By the draft audit's search of 19 November: 20 of the 147 were not found printed ("new as far as found"), 71 are known in part, 56 are known. The list is given in those three groups. The verdict is of a search, region by region: one candidate can be "new" in one state and "known" in the next.
- **What the list is not.** It is not a test against chance. The hunt of 19 November tested 2,277 claims over 26 families and 1,418 passed (`whole_hunt.py --chain 502`, the count your ruling put on the cards); among the 23 families tested by the five tests, 2,140 were tested and 1,360 passed, 63.6 percent (the open-items file, item 1). A straight line's p under 0.05, the nearest thing here to a test, is passed by 58 percent of random walks of 11 years (the audit's finding 1); the list's drafts run from 6 to 53 years. 125 of the 147 have a p under 0.001. And a rerun is the hunt's own script on the ERW's own copy of a table: not a second source.

## The checks

Each is a pure function of the draft's yearly file (the full years from the claim's first to its last), its candidate and its words. The thresholds are named constants at the top of `review.py`. A draft with any flag is left off the list below and stays a draft on the review page, as it was.

| Flag | What it is | Of the forty | Of the other 509 |
|---|---|---:|---:|
| Draft audit | the audit of 19 November: not checked, held, or withdrawn | 0 | 110 |
| License | the inventory's license column: a table that needs a license or is internal | 0 | 13 |
| Battery or storage word | this chain's rule for what a reviewer is shown, kept here by my choice; no ruling takes these drafts off a list of yours (for your ruling, 3) | 1 | 21 |
| Yearly file | the claim's first or last year is not a full year of the file | 1 | 15 |
| An event study | one event against other years, not a yearly series: no check of a trend reads it, so it is neither passed nor failed here | 2 | 28 |
| A step | finding 6: `findings_common.step_or_trend`, the weekly hunt's own rule and the statistics block's | 12 | 203 |
| A year alone | new: the moves into and out of one year are each over 3 typical moves and point opposite ways | 0 | 29 |
| Typical move near zero | new: 40 percent or more of the yearly moves are zero, so the strength divides by almost nothing | 0 | 4 |
| Years missing | new: a year inside the window is not a full year of the file | 1 | 29 |
| Years do not follow | new: `findings_common.trend_p` above 0.05; the two end years differ, the years between follow no line | 2 | 88 |
| Clock hours | finding 4: a plain mean of clock hours. The measure is a circular mean since 29 November; the stored draft moves when the hunt next runs | 1 | 1 |
| Net load | finding 3: the hours are chosen by demand less wind less solar, as the method note defines them (ruled 29 November to stay so) | 1 | 2 |

Four notes stand beside a draft and keep none off the list:

| Note | What it is | Of the forty | Of the other 509 | Of the list |
|---|---|---:|---:|---:|
| Under eight years | finding 7's count. Not a floor: "A floor of eight years? No" (ruled 29 November) | 9 | 139 | 27 |
| One observation a year | a yearly table, where the test "sample large enough" cannot fail (finding 3, "also") | 10 | 220 | 67 |
| A held grid's area | the words name a held grid, or the region of one (New York, New England, the Midwest, Central) on EIA's tables or the regional weather table. Of the 31: 22 on EIA's tables alone, 6 on FERC Form 714's filed forecasts, 3 on the ERW's regional weather table. EIA's figures are public by your answer 4 of 30 November, which names the first three regions and no other publisher. Listed by name; no sentence and no yearly value repeated here | 2 | 29 | 5 |
| One year larger than the change | one yearly move is larger than the whole change the sentence states | 4 | 76 | 5 |

## What the checks say of the sheet's forty

21 of the forty carry no flag. The other 19, by their number on the sheet ([`findings-shortlist-2026-11-19.md`](https://github.com/SamuelEnrique/erw/blob/main/docs/reviews/findings-shortlist-2026-11-19.md)). A draft with a battery or storage word is named by its number only.

| Sheet | Draft | Flags | Years | Straight line's p |
|---:|---|---|---|---:|
| 3 | `markets_operations/tight-solar-ercot-tight-solar` | net load | 7, 2019 to 2025 | 0.003 |
| 5 | `prices/evening-premium-ercot-hb-south` | a step | 11, 2015 to 2025 | 0.014 |
| 6 | `prices/cheapest-hour-ercot-hb-north` | clock hours | 11, 2015 to 2025 | under 0.001 |
| 7 | `other_us/util-commercial-u861-14127-ne` | a step | 9, 2017 to 2025 | 0.024 |
| 8 | `trade/pair-flow-rp-can-ny` | a step | 7, 2019 to 2025 | 0.001 |
| 9 | `trade/region-against-rn-ne` | a step | 7, 2019 to 2025 | 0.020 |
| 10 | (a battery or storage word: see the sheet) | battery or storage word | 7, 2019 to 2025 | under 0.001 |
| 12 | `queues_deals_datacenters/dc-construction-us-dc-build` | a step | 12, 2014 to 2025 | under 0.001 |
| 16 | `prices/henry-hub-volatility-us-henry-hub` | a step; years do not follow | 29, 1997 to 2025 | 0.150 |
| 18 | `large_load/tariff-min-bill-pct` | yearly file | not read |  |
| 21 | `events/cold-2026-tex` | an event study | not a yearly series |  |
| 22 | `events/elliott-2022-car` | an event study | not a yearly series |  |
| 23 | `coal_uranium_metals/uranium-price-us-uranium-price` | a step | 23, 2003 to 2025 | 0.008 |
| 24 | `coal_uranium_metals/us-origin-uranium-us-uranium-origin` | years missing | 20, 2003 to 2025 | under 0.001 |
| 27 | `coal_uranium_metals/us-enrichment-share-us-enrich-origin` | a step | 23, 2003 to 2025 | 0.002 |
| 33 | `weather/cdd-wd-tex` | a step | 6, 2019 to 2024 | 0.044 |
| 37 | `oil_products_world/us-liquids-share-us-world-liquids` | a step | 33, 1993 to 2025 | under 0.001 |
| 38 | `gas/wog-gas-exports-wog-usa` | a step | 45, 1980 to 2024 | under 0.001 |
| 39 | `markets_operations/reactor-power-rp-us` | a step; years do not follow | 6, 2020 to 2025 | 0.081 |

Noted on the forty: under eight years on 9 (the audit's nine); a held grid's area in EIA's rows on 2 (drafts 8 and 9, public by your answer 4); one year larger than the whole change on 4. All forty give their sentence's figures again from today's tables (40 of 40; the open-items file, item 3); draft 6 does so by its stored script, the plain mean the code no longer uses.

## The list

Each entry: the sentence as the draft holds it; the figure by year from the draft's own yearly file (every year when twelve or fewer, else the first, the years ending in 0 or 5, and the last); the draft's own limits; the table; the strength in typical yearly moves; the straight line's p; the notes; what today's table gives. The draft, its chart, its Stata and Python files are at `docs/findings/<family>/<slug>` with the endings `.md`, `.png`, `.reproduce.do` and `.reproduce.py`; the review is at `/internal/findings`, where each draft carries the line "Read again" on the branch `wip/c805-partd` (not landed).

The last 6 of the list (142 to 147) have no consequence score on file, so they stand after the ranked drafts, by strength.

### A. Not found printed, by the draft audit's search (20)

"New as far as found" is the draft audit's verdict of 19 November (its part C): its search found no publisher printing the figure. It is a statement about a search, not about the world; for 13 of the candidates below the same measure is "known" or "known in part" in another region.

**31. The gas fleet's heat rate: Florida** (`generation_pipeline/gas-heat-rate-hr-gas-fl`, `scan-deep-9fd4e326766e`)

- The gas-fired fleet's fuel per MWh in Florida was 7.48 MMBtu per MWh in 2024, against 9.39 MMBtu per MWh in 2001, the first full year the ERW holds.
- By year: 2001: 9.39, 2005: 7.98, 2010: 7.98, 2015: 7.81, 2020: 7.58, 2024: 7.48.
- Its limits, in the draft's words: EIA-923's total fuel consumed, which at combined heat and power plants includes fuel for their useful heat, so a fleet with more such plants shows a higher figure.
- Table `eia923_plant_fuel_annual`; 24 full years; 20.3 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**49. The year's top days of demand: ERCOT** (`demand/top-days-ercot-ba`, `scan-deep-fd75816434cd`)

- The mean of the ten highest days of demand in ERCOT was 1,675.5 GWh a day in 2025, against 1,418.7 GWh a day in 2019, the first full year the ERW holds.
- By year: 2019: 1,419, 2020: 1,418, 2021: 1,428, 2022: 1,559, 2023: 1,684, 2024: 1,694, 2025: 1,676.
- Its limits, in the draft's words: EIA-930 as the respondent reported it, by EIA's Eastern day; days of reporting faults are dropped by a rule, and a respondent that changed its footprint changes its demand.
- Table `eia930_daily_demand`; 7 full years; 12.5 typical yearly moves; straight line's p 0.003; noted: under eight years.
- Today's table: the sentence's figures again.

**58. What a utility sells to industry: MidAmerican Energy Co in IA** (`other_us/util-industrial-u861-12341-ia`, `scan-deep-99bfc0c7e209`)

- The retail electricity sales to industrial customers of MidAmerican Energy Co in IA were 19.38 TWh in 2025, against 12.18 TWh in 2017, the first full year the ERW holds.
- By year: 2017: 12.18, 2018: 12.83, 2019: 13.38, 2020: 13.87, 2021: 15.11, 2022: 15.73, 2023: 16.51, 2024: 16.99, 2025: 19.38.
- Its limits, in the draft's words: EIA Form 861M as the utility filed it, in one state, its sales to the customers it serves; states with retail or community choice are not read; a utility that merged or changed its EIA number starts again under its new number; the latest year's months may be preliminary.
- Table `eia861m_utility_sales_monthly`; 9 full years; 7.6 typical yearly moves; straight line's p under 0.001.
- Today's table: the sentence's figures again.

**81. What power plants report to epa: the power plants of Alabama that report to EPA** (`emissions_climate/ghg-power-state-ghgpp-al`, `scan-deep-2380949dc720`)

- The sum of the direct emissions reported by the power plants of Alabama that report to EPA was 45.4 million t CO2e in 2023, against 66.9 million t CO2e in 2015, the first year the ERW holds.
- By year: 2015: 66.88, 2016: 60.15, 2017: 55.87, 2018: 57.10, 2019: 51.60, 2020: 45.35, 2021: 49.67, 2022: 52.65, 2023: 45.38.
- Its limits, in the draft's words: EPA's Greenhouse Gas Reporting Program as the facilities reported it (facilities above its 25,000 t threshold); a facility that drops below it leaves the sum.
- Table `epa_ghgrp_facility_emissions`; 9 full years; 3.0 typical yearly moves; straight line's p 0.003; noted: one observation a year.
- Today's table: the sentence's figures again.

**82. Who sends power to whom: the Southeast to the Carolinas** (`trade/pair-flow-rp-se-car`, `scan-deep-d074479d2458`)

- The mean hourly flow of power from the Southeast to the Carolinas (EIA's regions) was 1,059 MW in 2025, against 414 MW in 2019, the first full year the ERW holds.
- By year: 2019: 414.0, 2020: 216.5, 2021: 464.2, 2022: 635.3, 2023: 783.2, 2024: 957.0, 2025: 1,059.
- Its limits, in the draft's words: EIA-930 as the balancing authorities report it, each region's figure summed from its authorities' reports; the ties between two regions can change over the years; a mean of the hours held, not a metered annual total. A negative mean is a year power flowed the other way on balance.
- Table `eia930_region_pair_hourly`; 7 full years; 2.5 typical yearly moves; straight line's p 0.001; noted: under eight years.
- Today's table: the sentence's figures again.

**104. Jobs in data processing and hosting: California** (`queues_deals_datacenters/hosting-jobs-jobs518-ca`, `scan-deep-4b922e23058f`)

- The mid-March employment of data processing and hosting establishments in California was 123,859 employees in 2023, against 70,508 employees in 2012, the first full year the ERW holds.
- By year: 2012: 70,508, 2013: 75,253, 2014: 83,660, 2015: 86,606, 2016: 78,464, 2017: 90,616, 2018: 92,485, 2019: 93,391, 2020: 97,978, 2021: 100,903, 2022: 104,709, 2023: 123,859.
- Its limits, in the draft's words: County Business Patterns counts establishments by their main activity, so a data center run inside another firm's establishment is not in it; the Census Bureau adds noise to protect respondents, and NAICS 518210's definition widened with the 2022 codes.
- Table `census_cbp_hosting_annual`; 12 full years; 7.8 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**108. A sub-region's night: Baltimore Gas & Electric zone (BC, a sub-region of PJM)** (`demand/sub-night-share-pjm-sub-bc`, `scan-deep-0f5a1fecd0f8`)

- The mean night demand (midnight to 6 AM) in Baltimore Gas & Electric zone (BC, a sub-region of PJM) was 86.9 percent of the all-hours mean in 2025, against 84.2 percent of the all-hours mean in 2019, the first full year the ERW holds.
- By year: 2019: 84.17, 2020: 84.45, 2021: 84.51, 2022: 85.51, 2023: 85.35, 2024: 85.64, 2025: 86.88.
- Its limits, in the draft's words: A ratio of two means: demand that grows in every hour alike leaves it where it was, and demand that grows by day lowers it.
- Table `eia930_subba_demand_hourly_2019`, `eia930_subba_demand_hourly_2020`, `eia930_subba_demand_hourly_2021`, `eia930_subba_demand_hourly_2022`, `eia930_subba_demand_hourly_2023`, `eia930_subba_demand_hourly_2024`, `eia930_subba_demand_hourly_2025`; 7 full years; 6.4 typical yearly moves; straight line's p 0.002; noted: under eight years.
- Today's table: the sentence's figures again.

**111. What commercial customers pay: Northern Indiana Pub Serv Co in IN** (`other_us/util-commercial-price-u861-13756-in`, `scan-deep-7ea1d0afa8f1`)

- The average price of electricity to commercial customers of Northern Indiana Pub Serv Co in IN (revenue over sales, nominal) was 192.4 USD per MWh in 2025, against 132.6 USD per MWh in 2017, the first full year the ERW holds.
- By year: 2017: 132.6, 2018: 128.6, 2019: 129.9, 2020: 135.8, 2021: 145.1, 2022: 154.7, 2023: 160.5, 2024: 168.3, 2025: 192.4.
- Its limits, in the draft's words: EIA Form 861M as the utility filed it, in one state, its sales to the customers it serves; states with retail or community choice are not read; a utility that merged or changed its EIA number starts again under its new number; the latest year's months may be preliminary. Nominal dollars.
- Table `eia861m_utility_sales_monthly`; 9 full years; 5.9 typical yearly moves; straight line's p under 0.001.
- Today's table: the sentence's figures again.

**112. What commercial customers pay: Puget Sound Energy Inc in WA** (`other_us/util-commercial-price-u861-15500-wa`, `scan-deep-78d7e812ebe9`)

- The average price of electricity to commercial customers of Puget Sound Energy Inc in WA (revenue over sales, nominal) was 156.6 USD per MWh in 2025, against 99.4 USD per MWh in 2017, the first full year the ERW holds.
- By year: 2017: 99.44, 2018: 100.5, 2019: 97.92, 2020: 101.1, 2021: 108.6, 2022: 114.3, 2023: 125.5, 2024: 148.4, 2025: 156.6.
- Its limits, in the draft's words: EIA Form 861M as the utility filed it, in one state, its sales to the customers it serves; states with retail or community choice are not read; a utility that merged or changed its EIA number starts again under its new number; the latest year's months may be preliminary. Nominal dollars.
- Table `eia861m_utility_sales_monthly`; 9 full years; 5.9 typical yearly moves; straight line's p under 0.001.
- Today's table: the sentence's figures again.

**114. A sub-region's night: Commonwealth Edison zone (CE, a sub-region of PJM)** (`demand/sub-night-share-pjm-sub-ce`, `scan-deep-d52decf44c60`)

- The mean night demand (midnight to 6 AM) in Commonwealth Edison zone (CE, a sub-region of PJM) was 88.0 percent of the all-hours mean in 2025, against 85.4 percent of the all-hours mean in 2019, the first full year the ERW holds.
- By year: 2019: 85.40, 2020: 85.61, 2021: 85.67, 2022: 86.31, 2023: 86.48, 2024: 86.88, 2025: 87.95.
- Its limits, in the draft's words: A ratio of two means: demand that grows in every hour alike leaves it where it was, and demand that grows by day lowers it.
- Table `eia930_subba_demand_hourly_2019`, `eia930_subba_demand_hourly_2020`, `eia930_subba_demand_hourly_2021`, `eia930_subba_demand_hourly_2022`, `eia930_subba_demand_hourly_2023`, `eia930_subba_demand_hourly_2024`, `eia930_subba_demand_hourly_2025`; 7 full years; 5.6 typical yearly moves; straight line's p under 0.001; noted: under eight years.
- Today's table: the sentence's figures again.

**117. Summer hours a flow runs the other way: the Southeast to the Carolinas** (`trade/pair-against-summer-rp-se-car`, `scan-deep-690abcb5ea2a`)

- The share of June to August hours in which power flowed the other way to its usual direction, from the Southeast to the Carolinas was 7.9 percent of hours in 2025, against 39.2 percent of hours in 2019, the first full year the ERW holds.
- By year: 2019: 39.22, 2020: 33.38, 2021: 25.45, 2022: 23.05, 2023: 23.23, 2024: 8.79, 2025: 7.88.
- Its limits, in the draft's words: EIA-930 as the balancing authorities report it, each region's figure summed from its authorities' reports; the ties between two regions can change over the years; months are UTC months.
- Table `eia930_region_pair_hourly`; 7 full years; 5.1 typical yearly moves; straight line's p under 0.001; noted: under eight years.
- Today's table: the sentence's figures again.

**122. Where the two sides' reports disagree: the Midwest and the Southeast** (`trade/pair-side-gap-rg-midw-se`, `scan-deep-b78c565774a1`)

- Its sentence and figures are in the draft: it names a held grid's area on EIA's rows (public by your answer 4 of 30 November); this file repeats none.
- Table `eia930_region_pair_hourly`; 7 full years; 4.6 typical yearly moves; straight line's p under 0.001; noted: under eight years, a held grid's area.
- Today's table: the sentence's figures again.

**124. The size of a request: wind requests in the United States** (`queues_deals_datacenters/request-size-us-type-wind-size`, `scan-deep-b02935a8e929`)

- The median size of wind requests in the United States was 200.0 MW in 2024, against 81.0 MW in 2005, the first year of the window the hunt read; the table holds the measure from 2000.
- By year: 2005: 81.00, 2010: 100.8, 2015: 197.8, 2020: 199.2, 2024: 200.0.
- Its limits, in the draft's words: Berkeley Lab's Queued Up as the ERW holds it (CC BY 4.0, Lawrence Berkeley National Laboratory and GridTracker); a request's dates are those its transmission provider published, and some providers list no withdrawal date. A request's MW is its first type's; a year needs at least ten requests of the type.
- Table `lbnl_interconnection_queue`; 20 full years; 4.2 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again; the table now holds 2025 and the script stops at 2024.

**132. Wind and solar's capacity factor: ERCOT** (`markets_operations/wind-solar-cf-ercot-wind-solar-cf`, `scan-deep-691859bc9a8b`)

- Wind and solar's mean output in ERCOT as a share of their capacity was 29.7 percent of capacity in 2025, against 32.6 percent of capacity in 2019, the first year the ERW's table holds.
- By year: 2019: 32.59, 2020: 33.26, 2021: 31.31, 2022: 32.01, 2023: 30.85, 2024: 29.87, 2025: 29.71.
- Its limits, in the draft's words: The ERW's derived grid_stress_yearly (EIA-930 hourly by source, EIA's generator inventory); the tightest hours are the year's hours of highest net load, and a grid whose capacity grew late in a year shows a share of a capacity it held only in part.
- Table `grid_stress_yearly`; 7 full years; 2.3 typical yearly moves; straight line's p 0.004; noted: under eight years, one observation a year.
- Today's table: the sentence's figures again.

**135. Coal piled at power plants: the power plants of Ohio** (`markets_operations/coal-stocks-dec-cst-oh`, `scan-deep-525a21b9fc5c`)

- The coal held by the power plants of Ohio at the end of December was 4.0 million short tons in 2025, against 7.4 million short tons in 2008, the first full year the ERW holds.
- By year: 2008: 7.40, 2010: 9.13, 2015: 8.58, 2020: 4.69, 2025: 4.03.
- Its limits, in the draft's words: EIA's stocks at power plants of the electric power sector (code 98), coal excluding waste coal, at the end of December.
- Table `eia_power_fuel_stocks_monthly`; 18 full years; 1.3 typical yearly moves; straight line's p under 0.001; noted: one observation a year, the move into 2019 is 114 percent of the whole change.
- Today's table: the sentence's figures again.

**137. Pay in data processing and hosting: New York** (`queues_deals_datacenters/hosting-pay-pay518-ny`, `scan-deep-5617da2c6d05`)

- The annual payroll per employee of data processing and hosting establishments in New York was 247.2 USD thousand a year in 2023, against 101.1 USD thousand a year in 2012, the first full year the ERW holds.
- By year: 2012: 101.1, 2013: 109.1, 2014: 95.77, 2015: 105.8, 2016: 106.9, 2017: 137.5, 2018: 156.7, 2019: 172.4, 2020: 175.1, 2021: 258.4, 2022: 238.9, 2023: 247.2.
- Its limits, in the draft's words: County Business Patterns counts establishments by their main activity, so a data center run inside another firm's establishment is not in it; the Census Bureau adds noise to protect respondents, and NAICS 518210's definition widened with the 2022 codes. Nominal dollars.
- Table `census_cbp_hosting_annual`; 12 full years; 7.4 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**140. Day-ahead above real time: ERCOT's South load zone (LZ_SOUTH)** (`prices/da-above-rt-share-ercot-lz-south`, `scan-deep-8144236bc4fd`)

- The share of hours in which the day-ahead price at ERCOT's South load zone (LZ_SOUTH) was above the real-time price was 60.9 percent of hours in 2025, against 67.9 percent of hours in 2015, the first full year the ERW holds.
- By year: 2015: 67.89, 2016: 71.81, 2017: 78.01, 2018: 77.93, 2019: 69.78, 2020: 69.32, 2021: 65.15, 2022: 66.21, 2023: 61.52, 2024: 57.97, 2025: 60.86.
- Its limits, in the draft's words: A count of hours, not of dollars: it says how often the day-ahead price was the higher, not by how much.
- Table `ercot_zone_prices_history`; 11 full years; 1.3 typical yearly moves; straight line's p 0.005; noted: the move into 2019 is 116 percent of the whole change.
- Today's table: the sentence's figures again.

**141. The year's hottest hour: the Midwest (EIA's region)** (`weather/max-temp-wt-midw`, `scan-deep-feb9754d6bbb`)

- Its sentence and figures are in the draft: it names a held grid's area on `region_weather_hourly`, which is no grid's own figure and which no answer of yours names; this file repeats none.
- Table `region_weather_hourly`; 7 full years; 1.7 typical yearly moves; straight line's p 0.049; noted: under eight years, a held grid's area.
- Today's table: the sentence's figures again.

**142. An authority's mean hour: Florida Power and Light (FPL, EIA-930 balancing authority)** (`authorities/ba-mean-mw-ba-fpl`, `scan-deep-472be85a818a`)

- The mean hour of demand of Florida Power and Light (FPL, EIA-930 balancing authority) was 16,730 MW in 2025, against 14,640 MW in 2019, the first full year the ERW holds.
- By year: 2019: 14,640, 2020: 14,836, 2021: 14,704, 2022: 15,705, 2023: 16,433, 2024: 16,528, 2025: 16,730.
- Its limits, in the draft's words: EIA-930 as the authority filed it; an authority whose footprint changed (one that absorbed another) changes its figures with it; not adjusted for weather.
- Table `eia930_ba_demand_hourly`; 7 full years; 7.1 typical yearly moves; straight line's p 0.001; noted: under eight years.
- Today's table: the sentence's figures again.

**143. An authority's mean hour: Santee Cooper (SC, EIA-930 balancing authority)** (`authorities/ba-mean-mw-ba-sc`, `scan-deep-51d81ab35c9f`)

- The mean hour of demand of Santee Cooper (SC, EIA-930 balancing authority) was 3,147 MW in 2025, against 2,453 MW in 2019, the first full year the ERW holds.
- By year: 2019: 2,453, 2020: 2,492, 2021: 2,839, 2022: 2,982, 2023: 2,978, 2024: 3,056, 2025: 3,147.
- Its limits, in the draft's words: EIA-930 as the authority filed it; an authority whose footprint changed (one that absorbed another) changes its figures with it; not adjusted for weather.
- Table `eia930_ba_demand_hourly`; 7 full years; 5.6 typical yearly moves; straight line's p 0.001; noted: under eight years.
- Today's table: the sentence's figures again.

### B. Known in part (71)

A publisher prints something near it (another cut, another year, a wider region). The first 15 in full, the other 56 as rows.

**1. By country: dry natural gas production: China** (`gas/wog-gas-wog-chn`, `scan-deep-a9bbf9d408aa`)

- The dry natural gas production of China was 9,127 billion cubic feet in 2024, against 505 billion cubic feet in 1980, the first full year the ERW holds.
- By year: 1980: 505.0, 1985: 457.0, 1990: 508.0, 1995: 601.4, 2000: 962.3, 2005: 1,763, 2010: 3,324, 2015: 4,671, 2020: 6,922, 2024: 9,127.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them; a country's recent years are often EIA's estimates; from 1980, when the series begin for every country.
- Table `eia_world_oil_gas_annual`; 45 full years; 53.2 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**2. Co2 by country: co2 from coal and coke: India** (`emissions_climate/co2-coal-co2-ind`, `scan-deep-f414f9db7079`)

- The CO2 from coal and coke of India was 2,117.1 million t CO2 in 2024, against 175.2 million t CO2 in 1980, the first full year the ERW holds.
- By year: 1980: 175.2, 1985: 253.4, 1990: 357.0, 1995: 465.4, 2000: 560.5, 2005: 727.6, 2010: 1,102, 2015: 1,534, 2020: 1,661, 2024: 2,117.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them: CO2 from the energy a country consumes, not its land use or industrial processes; recent years are often EIA's estimates.
- Table `eia_world_energy_co2_annual`; 45 full years; 52.8 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**3. Co2 by country: co2 from all energy: Indonesia** (`emissions_climate/co2-total-co2-idn`, `scan-deep-6037e2f7f846`)

- The CO2 from all energy of Indonesia was 886.8 million t CO2 in 2024, against 72.2 million t CO2 in 1980, the first full year the ERW holds.
- By year: 1980: 72.18, 1985: 96.58, 1990: 148.6, 1995: 201.7, 2000: 256.0, 2005: 300.7, 2010: 409.4, 2015: 460.6, 2020: 536.1, 2024: 886.8.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them: CO2 from the energy a country consumes, not its land use or industrial processes; recent years are often EIA's estimates.
- Table `eia_world_energy_co2_annual`; 45 full years; 46.5 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**4. Co2 by country: co2 from natural gas: Iran** (`emissions_climate/co2-gas-co2-irn`, `scan-deep-dd61393bae46`)

- The CO2 from natural gas of Iran was 521.9 million t CO2 in 2024, against 13.0 million t CO2 in 1980, the first full year the ERW holds.
- By year: 1980: 13.00, 1985: 33.62, 1990: 42.84, 1995: 69.65, 2000: 124.4, 2005: 207.7, 2010: 286.1, 2015: 368.0, 2020: 461.0, 2024: 521.9.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them: CO2 from the energy a country consumes, not its land use or industrial processes; recent years are often EIA's estimates.
- Table `eia_world_energy_co2_annual`; 45 full years; 44.7 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**5. Co2 by country: co2 from all energy: India** (`emissions_climate/co2-total-co2-ind`, `scan-deep-d2a51e0b9f3d`)

- The CO2 from all energy of India was 2,871.8 million t CO2 in 2024, against 270.0 million t CO2 in 1980, the first full year the ERW holds.
- By year: 1980: 270.0, 1985: 388.5, 1990: 541.3, 1995: 720.7, 2000: 886.0, 2005: 1,119, 2010: 1,648, 2015: 2,145, 2020: 2,344, 2024: 2,872.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them: CO2 from the energy a country consumes, not its land use or industrial processes; recent years are often EIA's estimates.
- Table `eia_world_energy_co2_annual`; 45 full years; 43.2 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**6. Coal by country: consumption: China** (`coal_uranium_metals/wc-consumption-wc-chn`, `scan-deep-4a7ff3a1ff65`)

- The coal consumption of China was 5,453.4 million short tons in 2024, against 678.8 million short tons in 1980, the first full year the ERW holds.
- By year: 1980: 678.8, 1985: 911.6, 1990: 1,057, 1995: 1,374, 2000: 1,468, 2005: 2,683, 2010: 3,985, 2015: 4,407, 2020: 4,538, 2024: 5,453.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them; short tons of all coal, not its heat; a country's recent years are often EIA's estimates.
- Table `eia_world_coal_annual`; 45 full years; 39.9 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**8. By country: dry natural gas production: Iran** (`gas/wog-gas-wog-irn`, `scan-deep-a94309fbefae`)

- The dry natural gas production of Iran was 9,853 billion cubic feet in 2024, against 250 billion cubic feet in 1980, the first full year the ERW holds.
- By year: 1980: 250.0, 1985: 600.0, 1990: 817.5, 1995: 1,247, 2000: 2,127, 2005: 3,655, 2010: 5,161, 2015: 6,526, 2020: 8,788, 2024: 9,853.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them; a country's recent years are often EIA's estimates; from 1980, when the series begin for every country.
- Table `eia_world_oil_gas_annual`; 45 full years; 37.2 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**9. Co2 by country: co2 from coal and coke: China** (`emissions_climate/co2-coal-co2-chn`, `scan-deep-a33f01717c2b`)

- The CO2 from coal and coke of China was 9,949.7 million t CO2 in 2024, against 1,310.0 million t CO2 in 1980, the first full year the ERW holds.
- By year: 1980: 1,310, 1985: 1,765, 1990: 2,052, 1995: 2,628, 2000: 2,790, 2005: 5,139, 2010: 7,692, 2015: 8,646, 2020: 8,934, 2024: 9,950.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them: CO2 from the energy a country consumes, not its land use or industrial processes; recent years are often EIA's estimates.
- Table `eia_world_energy_co2_annual`; 45 full years; 36.9 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**15. Coal by country: production: China** (`coal_uranium_metals/wc-production-wc-chn`, `scan-deep-b175c5885e51`)

- The coal production of China was 4,852.9 million short tons in 2024, against 683.6 million short tons in 1980, the first full year the ERW holds.
- By year: 1980: 683.6, 1985: 961.5, 1990: 1,190, 1995: 1,424, 2000: 1,526, 2005: 2,607, 2010: 3,779, 2015: 4,130, 2020: 4,301, 2024: 4,853.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them; short tons of all coal, not its heat; a country's recent years are often EIA's estimates.
- Table `eia_world_coal_annual`; 45 full years; 32.5 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**16. A state's share of us gas: West Virginia** (`gas/state-production-share-prod-wv`, `scan-deep-0578ec6db1b6`)

- West Virginia's share of US marketed gas production was 8.3 percent of US marketed production in 2025, against 0.9 percent of US marketed production in 2001, the first full year the ERW holds.
- By year: 2001: 0.902, 2005: 1.13, 2010: 1.18, 2015: 4.57, 2020: 7.03, 2025: 8.33.
- Its limits, in the draft's words: EIA's monthly figures as published, the latest months preliminary and EIA's estimates where a state does not report. The US total is EIA's own US row.
- Table `eia_gas_production_state_monthly`; 25 full years; 30.1 typical yearly moves; straight line's p under 0.001.
- Today's table: the sentence's figures again.

**18. Gas burned for power: Pennsylvania** (`demand/seds-gas-power-sd-pa`, `scan-deep-a590d871ffdb`)

- The natural gas consumed by the electric power sector of Pennsylvania was 1,032 TBtu in 2024, against 14 TBtu in 1990, the first full year the ERW holds.
- By year: 1990: 13.97, 1995: 40.62, 2000: 21.30, 2005: 83.53, 2010: 252.2, 2015: 456.2, 2020: 859.2, 2024: 1,032.
- Its limits, in the draft's words: EIA's State Energy Data System, the latest release; the newest year is revised with each release; a state's consumption, wherever the energy was produced.
- Table `eia_seds_state_energy`; 35 full years; 28.7 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**20. Co2 by country: co2 from natural gas: the world** (`emissions_climate/co2-gas-co2-worl`, `scan-deep-cf8fa7dc7b5f`)

- The CO2 from natural gas of the world was 8,224.4 million t CO2 in 2024, against 2,842.3 million t CO2 in 1980, the first full year the ERW holds.
- By year: 1980: 2,842, 1985: 3,350, 1990: 3,972, 1995: 4,297, 2000: 4,736, 2005: 5,429, 2010: 6,325, 2015: 6,883, 2020: 7,656, 2024: 8,224.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them: CO2 from the energy a country consumes, not its land use or industrial processes; recent years are often EIA's estimates.
- Table `eia_world_energy_co2_annual`; 45 full years; 26.9 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**22. Gas from the gulf's federal waters: the Gulf of America's federal offshore leases** (`oil_products_world/gulf-gas-gulf`, `scan-deep-4e59592589dd`)

- The gas production of the Gulf of America's federal offshore leases was 2,079 million cubic feet a day in 2025, against 14,196 million cubic feet a day in 1996, the first full year the ERW holds.
- By year: 1996: 14,196, 2000: 13,573, 2005: 8,683, 2010: 6,188, 2015: 3,594, 2020: 2,211, 2025: 2,079.
- Its limits, in the draft's words: BOEM's OGOR-A well production as the ERW sums it by lease, the Gulf of America's federal waters only; the latest months are revised as operators report.
- Table `boem_ogor_lease_production_monthly`; 30 full years; 26.6 typical yearly moves; straight line's p under 0.001.
- Today's table: the sentence's figures again.

**25. By country: crude oil production: Canada** (`oil_products_world/wog-crude-wog-can`, `scan-deep-14eabd12f2fd`)

- The crude oil production of Canada was 4,964 thousand barrels a day in 2025, against 1,435 thousand barrels a day in 1980, the first full year the ERW holds.
- By year: 1980: 1,435, 1985: 1,639, 1990: 1,761, 1995: 1,816, 2000: 2,012, 2005: 2,452, 2010: 2,741, 2015: 3,677, 2020: 4,180, 2025: 4,964.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them; a country's recent years are often EIA's estimates; from 1980, when the series begin for every country.
- Table `eia_world_oil_gas_annual`; 46 full years; 24.5 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

**28. Coal by country: exports: Australia** (`coal_uranium_metals/wc-exports-wc-aus`, `scan-deep-2beb8a1fa493`)

- The coal exports of Australia were 399.1 million short tons in 2024, against 46.7 million short tons in 1980, the first full year the ERW holds.
- By year: 1980: 46.72, 1985: 97.71, 1990: 114.0, 1995: 150.7, 2000: 206.1, 2005: 256.1, 2010: 322.6, 2015: 432.5, 2020: 418.0, 2024: 399.1.
- Its limits, in the draft's words: EIA's international energy data as the latest bulk file holds them; short tons of all coal, not its heat; a country's recent years are often EIA's estimates.
- Table `eia_world_coal_annual`; 45 full years; 22.3 typical yearly moves; straight line's p under 0.001; noted: one observation a year.
- Today's table: the sentence's figures again.

| List | Draft | The sentence | Years | Moves | p | Noted | Today |
|---:|---|---|---:|---:|---:|---|---|
| 33 | `queues_deals_datacenters/dc-share-us-dc-share` | Data centers' share of US private nonresidential construction was 6.35 percent of private nonresidential construction in 2025, against 0.50 percent of private nonresidential construction in 2014, the first full year the ERW holds. | 12 | 19.1 | under 0.001 |  | the sentence's figures again |
| 35 | `gas/wog-gas-exports-wog-worl` | The dry natural gas exports of the world were 43,810 billion cubic feet in 2024, against 10,898 billion cubic feet in 1990, the first full year the ERW holds. | 35 | 18.9 | under 0.001 | one observation a year | the sentence's figures again |
| 36 | `tariffs_policy/commercial-sales-com-sales-tx` | Retail electricity sales to the commercial sector in Texas were 174.7 TWh in 2025, against 87.9 TWh in 2001, the first full year the ERW holds. | 25 | 18.9 | under 0.001 |  | the sentence's figures again |
| 37 | `demand/seds-elec-comm-sd-ga` | The electricity sold to the commercial sector of Georgia was 55.2 TWh in 2024, against 23.7 TWh in 1990, the first full year the ERW holds. | 35 | 18.2 | under 0.001 | one observation a year | the sentence's figures again |
| 38 | `regions/coal-share-st-sw-cow` | Coal's share of the net generation of Arizona and New Mexico (the core of EIA's Southwest region) was 11.2 percent in 2025, against 55.4 percent in 2001, the first full year the ERW holds. | 25 | 18.1 | under 0.001 |  | the sentence's figures again |
| 46 | `regions/gas-share-st-car-ng` | Natural gas's share of the net generation of North and South Carolina (EIA's Carolinas region) was 32.4 percent in 2025, against 1.3 percent in 2001, the first full year the ERW holds. | 25 | 14.5 | under 0.001 |  | the sentence's figures again |
| 47 | `demand/seds-total-sd-tx` | The total energy consumption of Texas was 14,537 TBtu in 2024, against 10,080 TBtu in 1990, the first full year the ERW holds. | 35 | 14.4 | under 0.001 | one observation a year | the sentence's figures again |
| 54 | `emissions_climate/power-co2-per-mwh-co2mwh-ia` | The power sector's CO2 per MWh generated in Iowa was 282 kg CO2 per MWh in 2022, against 895 kg CO2 per MWh in 2001, the first year this measure counts. | 22 | 10.6 | under 0.001 | one observation a year | the sentence's figures again |
| 56 | `queues_deals_datacenters/months-by-type-us-type-wind-months` | The median months from interconnection request to commercial operation of wind projects in the United States was 81.1 months in 2024, against 21.1 months in 2005, the first year of the window the hunt read; the table holds the measure from 2003. | 20 | 8.2 | under 0.001 | one observation a year | the sentence's figures again; the table now holds 2025 and the script stops at 2024 |
| 63 | `tariffs_policy/res-price-res-price-hi` | The average residential electricity price in Hawaii was 404.7 USD per MWh in 2025, against 163.4 USD per MWh in 2001, the first full year the ERW holds. | 25 | 6.9 | under 0.001 |  | the sentence's figures again |
| 65 | `queues_deals_datacenters/months-by-region-pjm-lbnl-months` | The median months from interconnection request to commercial operation in PJM was 70.3 months in 2024, against 15.0 months in 2005, the first year of the window the hunt read; the table holds the measure from 2000. | 20 | 6.6 | under 0.001 | one observation a year | the sentence's figures again; the table now holds 2025 and the script stops at 2024 |
| 67 | `other_us/util-industrial-u861-15248-or` | The retail electricity sales to industrial customers of Portland General Electric Co in OR were 5.98 TWh in 2025, against 3.00 TWh in 2017, the first full year the ERW holds. | 9 | 6.1 | under 0.001 |  | the sentence's figures again |
| 68 | `other_us/util-commercial-u861-16572-az` | The retail electricity sales to commercial customers of Salt River Project in AZ were 14.70 TWh in 2025, against 11.54 TWh in 2017, the first full year the ERW holds. | 9 | 6.1 | 0.002 |  | the sentence's figures again |
| 70 | `emissions_climate/ghg-onshore-basin-ghgon-345` | The sum of the emissions reported for onshore oil and gas production in the Arkoma Basin was 0.51 million t CO2e in 2023, against 3.20 million t CO2e in 2015, the first full year the ERW holds. | 9 | 5.6 | under 0.001 | one observation a year | the sentence's figures again |
| 73 | `emissions_climate/ghg-onshore-basin-ghgon-535` | The sum of the emissions reported for onshore oil and gas production in the Green River Basin was 1.45 million t CO2e in 2023, against 3.21 million t CO2e in 2015, the first full year the ERW holds. | 9 | 4.4 | under 0.001 | one observation a year | the sentence's figures again |
| 74 | `demand/sub-p99-pjm-sub-dom` | The 99th-percentile hour of demand in Dominion Virginia Power zone (DOM, a sub-region of PJM) was 22,436 MW in 2025, against 18,003 MW in 2019, the first full year the ERW holds. | 7 | 4.1 | under 0.001 | under eight years | the sentence's figures again |
| 76 | `other_us/util-total-u861-14063-ok` | The retail electricity sales of Oklahoma Gas & Electric Co in OK were 30.92 TWh in 2025, against 23.73 TWh in 2017, the first full year the ERW holds. | 9 | 3.5 | under 0.001 |  | the sentence's figures again |
| 78 | `demand/sub-mean-ercot-sub-fwes` | The mean hour of demand in Far West (FWES, a sub-region of ERCO) was 7,606 MW in 2025, against 3,682 MW in 2020, the first full year the ERW holds. | 6 | 3.2 | under 0.001 | under eight years | the sentence's figures again |
| 79 | `emissions_climate/ghg-power-state-ghgpp-ky` | The sum of the direct emissions reported by the power plants of Kentucky that report to EPA was 50.4 million t CO2e in 2023, against 77.0 million t CO2e in 2015, the first year the ERW holds. | 9 | 3.1 | under 0.001 | one observation a year | the sentence's figures again |
| 80 | `demand/sub-p99-ercot-sub-fwes` | The 99th-percentile hour of demand in Far West (FWES, a sub-region of ERCO) was 8,763 MW in 2025, against 4,337 MW in 2020, the first full year the ERW holds. | 6 | 3.0 | under 0.001 | under eight years | the sentence's figures again |
| 83 | `demand/top-days-us48` | The mean of the ten highest days of demand in the lower 48 states (EIA's US48 total) was 14,903.8 GWh a day in 2025, against 13,745.7 GWh a day in 2019, the first full year the ERW holds. | 7 | 2.5 | 0.001 | under eight years | the sentence's figures again |
| 84 | `prices/residential-markup-state-res-ca` | The mean residential gas price in California above its citygate price was 15.51 USD per Mcf in 2024, against 3.96 USD per Mcf in 2001, the first full year the ERW holds. | 24 | 22.4 | under 0.001 |  | the sentence's figures again |
| 87 | `oil_products_world/gulf-leases-gulf` | The count of the Gulf of America's federal offshore leases that produced any oil or gas was 526 leases in 2025, against 1,752 leases in 1996, the first full year the ERW holds. | 30 | 18.8 | under 0.001 |  | the sentence's figures again |
| 88 | `prices/residential-markup-state-res-vt` | The mean residential gas price in Vermont above its citygate price was 16.98 USD per Mcf in 2025, against 6.54 USD per Mcf in 2001, the first full year the ERW holds. | 25 | 18.3 | under 0.001 |  | the sentence's figures again |
| 89 | `generation_pipeline/turbine-kw-us-turbine-kw` | The mean rated capacity of the US onshore wind turbines of the year's projects was 3,804 kW in 2025, against 1,512 kW in 2005, the first year of the window the hunt read; the table holds the measure from 1982. | 21 | 16.2 | under 0.001 | one observation a year | the sentence's figures again |
| 90 | `tariffs_policy/res-over-ind-res-ind-gap-mi` | The residential electricity price in Michigan above the industrial price was 115.2 USD per MWh in 2025, against 31.4 USD per MWh in 2001, the first full year the ERW holds. | 25 | 15.8 | under 0.001 |  | the sentence's figures again |
| 91 | `prices/industrial-vs-citygate-state-ind-ca` | The mean industrial gas price in California against the state's citygate price was 7.85 USD per Mcf in 2024, against 0.47 USD per Mcf in 2001, the first full year the ERW holds. | 24 | 15.6 | under 0.001 |  | the sentence's figures again |
| 92 | `prices/industrial-vs-citygate-state-ind-mi` | The mean industrial gas price in Michigan against the state's citygate price was 4.56 USD per Mcf in 2025, against 0.95 USD per Mcf in 2001, the first full year the ERW holds. | 25 | 15.2 | under 0.001 |  | the sentence's figures again |
| 93 | `generation_pipeline/turbine-rotor-us-turbine-rotor` | The mean rotor diameter of the US onshore wind turbines of the year's projects was 141.0 m in 2025, against 80.6 m in 2005, the first year of the window the hunt read; the table holds the measure from 1984. | 21 | 13.7 | under 0.001 | one observation a year | the sentence's figures again |
| 95 | `oil_products_world/pump-over-spot-us-pump-spot` | The mean US retail price of regular gasoline above the Gulf Coast spot price was 1.080 USD per gallon in 2025, against 0.462 USD per gallon in 1991, the first full year the ERW holds. | 35 | 12.6 | under 0.001 |  | the sentence's figures again |
| 96 | `generation_pipeline/res-pv-price-tts-res-ma` | The median installed price of residential systems in Massachusetts was 3,916 USD per kW DC in 2023, against 8,025 USD per kW DC in 2009, the first year this measure counts. | 15 | 12.1 | under 0.001 | one observation a year | the sentence's figures again |
| 97 | `demand/seds-renew-share-sd-sd` | Renewable energy's share of the total energy consumption of South Dakota was 40.7 percent in 2024, against 8.7 percent in 1990, the first full year the ERW holds. | 35 | 10.8 | under 0.001 | one observation a year | the sentence's figures again |
| 99 | `gas/state-power-share-burn-pa` | The share of Pennsylvania's delivered gas that went to power plants was 61.6 percent of delivered gas in 2025, against 3.8 percent of delivered gas in 2001, the first full year the ERW holds. | 25 | 10.0 | under 0.001 |  | the sentence's figures again |
| 100 | `oil_products_world/refining-capacity-us-refining-capacity` | US operable crude oil distillation capacity was 18,181 thousand barrels a day in 2025, against 15,671 thousand barrels a day in 1985, the first full year the ERW holds. | 41 | 9.2 | under 0.001 |  | the sentence's figures again |
| 101 | `generation_pipeline/small-solar-ratio-state-dpv-ma` | EIA's estimate of small-scale solar generation in Massachusetts, as a percent of the state's net generation, was 18.7 percent of net generation in 2025, against 2.0 percent of net generation in 2014, the first full year the ERW holds. | 12 | 9.1 | under 0.001 |  | the sentence's figures again |
| 105 | `other_us/dcfast-ports-dcfast-ca` | The count of public DC fast charging ports in California was 17,344 ports in 2025, against 381 ports in 2014, the first year the ERW's table holds. | 12 | 7.8 | under 0.001 | one observation a year | the sentence's figures again |
| 106 | `tariffs_policy/net-metered-nem-ca` | The net-metered capacity in California was 18,822 MW in 2024, against 2,125 MW in 2013, the first year EIA's net metering table holds. | 12 | 7.8 | under 0.001 | one observation a year | the sentence's figures again |
| 109 | `generation_pipeline/hydro-share-state-hyc-id` | Conventional hydro's share of net generation in Idaho was 43.6 percent of net generation in 2025, against 77.3 percent of net generation in 2001, the first full year the ERW holds. | 25 | 6.3 | under 0.001 |  | the sentence's figures again |
| 110 | `queues_deals_datacenters/hosting-jobs-jobs518-us` | The mid-March employment of data processing and hosting establishments in the United States was 629,527 employees in 2023, against 433,438 employees in 2012, the first full year the ERW holds. | 12 | 6.2 | under 0.001 | one observation a year | the sentence's figures again |
| 115 | `world_power/eu-share-solar-eu-nl` | The share of solar in the net electricity production of the Netherlands was 19.4 percent in 2025, against 1.7 percent in 2017, the first full year the ERW holds. | 9 | 5.4 | under 0.001 |  | the sentence's figures again |
| 116 | `generation_pipeline/coal-heat-rate-hr-coal-us` | The coal-fired fleet's fuel per MWh in the United States was 11.02 MMBtu per MWh in 2024, against 10.63 MMBtu per MWh in 2001, the first full year the ERW holds. | 24 | 5.4 | under 0.001 | one observation a year | the sentence's figures again |
| 118 | `generation_pipeline/solar-midday-share-ercot-mix` | Solar's share of ERCOT's generation from 11 AM to 4 PM was 32.4 percent of generation in 2025, against 2.5 percent of generation in 2019, the first full year the ERW holds. | 7 | 5.0 | under 0.001 | under eight years | the sentence's figures again |
| 123 | `oil_products_world/jet-crack-crack-jet` | The mean spread of Gulf Coast jet fuel over WTI crude was 23.40 USD per barrel in 2025, against 3.99 USD per barrel in 1991, the first full year the ERW holds. | 35 | 4.2 | under 0.001 | the move into 2022 is 189 percent of the whole change | the sentence's figures again |
| 125 | `tariffs_policy/ami-share-ami-il` | The share of meters in Illinois that are advanced (AMI) was 92.8 percent of meters in 2019, against 6.4 percent of meters in 2013, the first year EIA's meter table holds. | 7 | 3.9 | under 0.001 | under eight years; one observation a year | the sentence's figures again |
| 126 | `tariffs_policy/ami-share-ami-us` | The share of meters in the United States that are advanced (AMI) was 60.5 percent of meters in 2019, against 38.6 percent of meters in 2013, the first year EIA's meter table holds. | 7 | 3.7 | under 0.001 | under eight years; one observation a year | the sentence's figures again |
| 127 | `regions/nuclear-share-st-se-nuc` | Nuclear's share of the net generation of Georgia and Alabama (the core of EIA's Southeast region) was 32.5 percent in 2025, against 26.3 percent in 2001, the first full year the ERW holds. | 25 | 3.6 | under 0.001 |  | the sentence's figures again |
| 128 | `generation_pipeline/solar-midday-share-caiso-mix` | Solar's share of CAISO's generation from 11 AM to 4 PM was 47.9 percent of generation in 2025, against 37.0 percent of generation in 2019, the first full year the ERW holds. | 7 | 2.9 | 0.002 | under eight years | the sentence's figures again |
| 131 | `coal_uranium_metals/coal-mode-share-cm-truck` | The share of coal delivered by truck in the coal US power plants received was 7.6 percent in 2025, against 9.9 percent in 2008, the first full year the ERW holds. | 18 | 2.4 | under 0.001 | one observation a year; the move into 2009 is 125 percent of the whole change | the sentence's figures again |
| 133 | `trade/pair-flow-rp-can-midw` | (a held grid's area: see the draft) | 7 | 1.9 | 0.019 | under eight years; a held grid's area | the sentence's figures again |
| 134 | `demand/mean-day-us48` | The mean day of demand in the lower 48 states (EIA's US48 total) was 11,776.2 GWh a day in 2025, against 11,004.9 GWh a day in 2019, the first full year the ERW holds. | 7 | 1.6 | 0.012 | under eight years | the sentence's figures again |
| 136 | `queues_deals_datacenters/hosting-pay-pay518-us` | The annual payroll per employee of data processing and hosting establishments in the United States was 147.7 USD thousand a year in 2023, against 90.0 USD thousand a year in 2012, the first full year the ERW holds. | 12 | 11.2 | under 0.001 | one observation a year | the sentence's figures again |
| 138 | `weather/winter-temp-wt-sw` | The mean temperature of January, February and December in the Southwest (EIA's region) was 57.0 F in 2025, against 51.7 F in 2019, the first full year the ERW holds. | 7 | 2.3 | 0.026 | under eight years | the sentence's figures again |
| 144 | `authorities/ba-peak-mw-ba-gcpd` | The highest hour of demand of Grant County PUD (GCPD, EIA-930 balancing authority) was 1,053 MW in 2025, against 846 MW in 2019, the first full year the ERW holds. | 7 | 5.0 | under 0.001 | under eight years | the sentence's figures again |
| 145 | `authorities/ba-peak-mw-ba-srp` | The highest hour of demand of the Salt River Project (SRP, EIA-930 balancing authority) was 8,784 MW in 2025, against 7,347 MW in 2019, the first full year the ERW holds. | 7 | 4.7 | 0.002 | under eight years | the sentence's figures again |
| 146 | `authorities/ba-co2-intensity-ba-isne` | (a held grid's area: see the draft) | 7 | 4.3 | 0.005 | under eight years; a held grid's area | the sentence's figures again |
| 147 | `authorities/ba-co2-intensity-ba-miso` | (a held grid's area: see the draft) | 7 | 2.2 | 0.005 | under eight years; a held grid's area | the sentence's figures again |

### C. Known (56)

By the draft audit's search a publisher prints the figure. Rows only. No figure was compared with a publisher's on 7 December.

| List | Draft | The sentence | Years | Moves | p | Noted | Today |
|---:|---|---|---:|---:|---:|---|---|
| 7 | `coal_uranium_metals/wc-production-wc-ind` | The coal production of India was 1,116.6 million short tons in 2024, against 121.5 million short tons in 1980, the first full year the ERW holds. | 45 | 39.6 | under 0.001 | one observation a year | the sentence's figures again |
| 10 | `oil_products_world/wog-crude-wog-bra` | The crude oil production of Brazil was 3,769 thousand barrels a day in 2025, against 460 thousand barrels a day in 1984, the first full year the ERW holds. | 42 | 36.8 | under 0.001 | one observation a year | the sentence's figures again |
| 11 | `generation_pipeline/solar-share-state-sun-nv` | Utility-scale solar's share of net generation in Nevada was 30.8 percent of net generation in 2025, against 0.0 percent of net generation in 2001, the first full year the ERW holds. | 25 | 36.6 | under 0.001 |  | the sentence's figures again |
| 12 | `oil_products_world/wog-oil-use-wog-chn` | The petroleum and other liquids consumption of China was 16,371 thousand barrels a day in 2024, against 1,940 thousand barrels a day in 1980, the first full year the ERW holds. | 45 | 34.6 | under 0.001 | one observation a year | the sentence's figures again |
| 13 | `oil_products_world/wog-oil-use-wog-ind` | The petroleum and other liquids consumption of India was 5,599 thousand barrels a day in 2024, against 643 thousand barrels a day in 1980, the first full year the ERW holds. | 45 | 34.0 | under 0.001 | one observation a year | the sentence's figures again |
| 14 | `tariffs_policy/seds-elec-spend-sd-ca` | The total expenditure on electricity of California was 66.02 billion USD in 2024, against 18.42 billion USD in 1990, the first full year the ERW holds. | 35 | 33.9 | under 0.001 | one observation a year | the sentence's figures again |
| 17 | `coal_uranium_metals/wc-consumption-wc-worl` | The coal consumption of the world was 9,717.9 million short tons in 2024, against 4,060.6 million short tons in 1980, the first full year the ERW holds. | 45 | 28.8 | under 0.001 | one observation a year | the sentence's figures again |
| 19 | `coal_uranium_metals/wc-exports-wc-worl` | The coal exports of the world were 1,688.1 million short tons in 2024, against 298.2 million short tons in 1980, the first full year the ERW holds. | 45 | 27.6 | under 0.001 | one observation a year | the sentence's figures again |
| 21 | `tariffs_policy/seds-price-ind-sd-ca` | The average electricity price to the industrial sector of California was 215.3 USD per MWh in 2024, against 72.8 USD per MWh in 1990, the first full year the ERW holds. | 35 | 26.7 | under 0.001 | one observation a year | the sentence's figures again |
| 23 | `tariffs_policy/seds-elec-spend-sd-us` | The total expenditure on electricity of the United States was 511.10 billion USD in 2024, against 176.69 billion USD in 1990, the first full year the ERW holds. | 35 | 25.5 | under 0.001 | one observation a year | the sentence's figures again |
| 24 | `tariffs_policy/seds-price-comm-sd-ak` | The average electricity price to the commercial sector of Alaska was 215.7 USD per MWh in 2024, against 93.2 USD per MWh in 1990, the first full year the ERW holds. | 35 | 25.3 | under 0.001 | one observation a year | the sentence's figures again |
| 26 | `tariffs_policy/seds-price-comm-sd-us` | The average electricity price to the commercial sector of the United States was 127.5 USD per MWh in 2024, against 72.3 USD per MWh in 1990, the first full year the ERW holds. | 35 | 23.2 | under 0.001 | one observation a year | the sentence's figures again |
| 27 | `tariffs_policy/res-price-res-price-us` | The average residential electricity price in the United States was 172.6 USD per MWh in 2025, against 85.8 USD per MWh in 2001, the first full year the ERW holds. | 25 | 22.3 | under 0.001 |  | the sentence's figures again |
| 29 | `gas/gas-net-receipts-gn-nd` | The net of the interstate receipts and deliveries of natural gas of North Dakota (negative: it sent more to other states than it received) was -1,234 Bcf in 2024, against -47 Bcf in 1997, the first full year the ERW holds. | 28 | 21.2 | under 0.001 | one observation a year | the sentence's figures again |
| 30 | `demand/seds-gas-power-sd-fl` | The natural gas consumed by the electric power sector of Florida was 1,493 TBtu in 2024, against 192 TBtu in 1990, the first full year the ERW holds. | 35 | 20.9 | under 0.001 | one observation a year | the sentence's figures again |
| 32 | `demand/seds-elec-comm-sd-fl` | The electricity sold to the commercial sector of Florida was 99.2 TWh in 2024, against 55.8 TWh in 1990, the first full year the ERW holds. | 35 | 19.1 | under 0.001 | one observation a year | the sentence's figures again |
| 34 | `oil_products_world/state-crude-share-crude-tx` | Texas's share of US crude oil production was 42.2 percent of US crude production in 2025, against 20.0 percent of US crude production in 2001, the first full year the ERW holds. | 25 | 19.1 | under 0.001 |  | the sentence's figures again |
| 39 | `gas/gas-net-receipts-gn-fl` | The net of the interstate receipts and deliveries of natural gas of Florida (negative: it sent more to other states than it received) was 1,731 Bcf in 2024, against 503 Bcf in 1997, the first full year the ERW holds. | 28 | 17.5 | under 0.001 | one observation a year | the sentence's figures again |
| 40 | `queues_deals_datacenters/power-construction-us-power-build` | The value of private electric power construction put in place in the US was 128.04 USD billion in 2025, against 16.39 USD billion in 1993, the first full year the ERW holds. | 33 | 16.9 | under 0.001 |  | the sentence's figures again |
| 41 | `demand/seds-elec-ind-sd-tx` | The electricity sold to the industrial sector of Texas was 176.1 TWh in 2024, against 84.1 TWh in 1990, the first full year the ERW holds. | 35 | 16.9 | under 0.001 | one observation a year | the sentence's figures again |
| 42 | `generation_pipeline/wind-share-state-wnd-us` | Wind's share of net generation in the United States was 10.4 percent of net generation in 2025, against 0.2 percent of net generation in 2001, the first full year the ERW holds. | 25 | 16.4 | under 0.001 |  | the sentence's figures again |
| 43 | `tariffs_policy/seds-price-ind-sd-us` | The average electricity price to the industrial sector of the United States was 81.5 USD per MWh in 2024, against 47.5 USD per MWh in 1990, the first full year the ERW holds. | 35 | 16.2 | under 0.001 | one observation a year | the sentence's figures again |
| 44 | `generation_pipeline/coal-share-state-cow-us` | Coal's share of net generation in the United States was 16.6 percent of net generation in 2025, against 51.0 percent of net generation in 2001, the first full year the ERW holds. | 25 | 15.7 | under 0.001 |  | the sentence's figures again |
| 45 | `emissions_climate/coal-co2-share-us-coal-co2-share` | Coal's share of US energy-related CO2 was 19.2 percent of US energy CO2 in 2022, against 36.2 percent of US energy CO2 in 2001, the first year of the window the hunt read; the table holds the measure from 1970. | 22 | 15.5 | under 0.001 | one observation a year | the sentence's figures again |
| 48 | `generation_pipeline/added-mw-add-solar-us` | The nameplate capacity of the solar photovoltaic units in the United States that entered service in the year and still operate was 29,709 MW in 2025, against 243 MW in 2010, the first year of the window the hunt read; the table holds the measure from 2001. | 16 | 13.6 | under 0.001 | one observation a year | the sentence's figures again |
| 50 | `other_us/renewable-share-us-renewable-share` | Renewables' share of US primary energy production was 8.6 percent of primary energy production in 2025, against 4.0 percent of primary energy production in 1973, the first full year the ERW holds. | 53 | 12.2 | under 0.001 |  | the sentence's figures again |
| 51 | `gas/shale-share-us-shale` | Shale gas's share of US gross gas withdrawals was 76.5 percent of gross withdrawals in 2024, against 8.1 percent of gross withdrawals in 2007, the first full year the ERW holds. | 18 | 11.5 | under 0.001 |  | the sentence's figures again |
| 52 | `generation_pipeline/gas-share-state-ng-us` | Natural gas's share of net generation in the United States was 40.9 percent of net generation in 2025, against 17.1 percent of net generation in 2001, the first full year the ERW holds. | 25 | 11.0 | under 0.001 |  | the sentence's figures again |
| 53 | `generation_pipeline/wind-share-state-wnd-sd` | Wind's share of net generation in South Dakota was 58.2 percent of net generation in 2025, against 0.0 percent of net generation in 2001, the first full year the ERW holds. | 25 | 10.6 | under 0.001 |  | the sentence's figures again |
| 55 | `queues_deals_datacenters/months-by-region-us-lbnl-months` | The median months from interconnection request to commercial operation in the United States was 62.8 months in 2024, against 17.6 months in 2005, the first year of the window the hunt read; the table holds the measure from 2000. | 20 | 8.4 | under 0.001 | one observation a year | the sentence's figures again; the table now holds 2025 and the script stops at 2024 |
| 57 | `oil_products_world/net-imports-us-net-imports` | US net imports of crude oil and petroleum products were -2,850 thousand barrels a day in 2025, against 9,440 thousand barrels a day in 2010, the first year the ERW's table holds. | 16 | 8.0 | under 0.001 |  | the sentence's figures again |
| 59 | `gas/power-share-us-power-burn` | The gas burned for power as a share of US gas consumption was 38.9 percent of consumption in 2025, against 24.0 percent of consumption in 2001, the first full year the ERW holds. | 25 | 7.5 | under 0.001 |  | the sentence's figures again |
| 60 | `emissions_climate/power-co2-us-power-co2` | The CO2 the US electric power sector emitted was 1,532.0 million tCO2 in 2022, against 2,258.7 million tCO2 in 2001, the first year of the window the hunt read; the table holds the measure from 1970. | 22 | 7.4 | under 0.001 | one observation a year | the sentence's figures again |
| 61 | `oil_products_world/exp-crude-dest-xc-nnl` | US crude oil exports to the Netherlands were 862 thousand barrels a day in 2025, against 92 thousand barrels a day in 2017, the first year with all twelve months listed. | 9 | 7.1 | under 0.001 |  | the sentence's figures again |
| 62 | `other_us/util-total-u861-12341-ia` | The retail electricity sales of MidAmerican Energy Co in IA were 30.81 TWh in 2025, against 22.37 TWh in 2017, the first full year the ERW holds. | 9 | 6.9 | under 0.001 |  | the sentence's figures again |
| 64 | `oil_products_world/exp-product-xp-epllea` | US exports of ethane were 577 thousand barrels a day in 2025, against 65 thousand barrels a day in 2015, the first full year the ERW holds. | 11 | 6.8 | under 0.001 |  | the sentence's figures again |
| 66 | `oil_products_world/exp-product-xp-epc0` | US exports of crude oil were 3,961 thousand barrels a day in 2025, against 465 thousand barrels a day in 2015, the first full year the ERW holds. | 11 | 6.3 | under 0.001 |  | the sentence's figures again |
| 69 | `oil_products_world/import-share-imp-ni` | Nigeria's share of US crude oil imports was 2.2 percent of US crude imports in 2025, against 13.8 percent of US crude imports in 1973, the first full year the ERW holds. | 53 | 6.0 | under 0.001 |  | the sentence's figures again |
| 71 | `markets_operations/coal-stocks-dec-cst-mi` | The coal held by the power plants of Michigan at the end of December was 2.6 million short tons in 2025, against 7.7 million short tons in 2008, the first full year the ERW holds. | 18 | 4.7 | under 0.001 | one observation a year | the sentence's figures again |
| 72 | `demand/mean-day-ercot-ba` | The mean day of demand in ERCOT was 1,339.2 GWh a day in 2025, against 1,051.1 GWh a day in 2019, the first full year the ERW holds. | 7 | 4.4 | under 0.001 | under eight years | the sentence's figures again |
| 75 | `oil_products_world/exp-crude-dest-xc-nks` | US crude oil exports to South Korea were 505 thousand barrels a day in 2025, against 56 thousand barrels a day in 2017, the first year with all twelve months listed. | 9 | 4.0 | 0.004 |  | the sentence's figures again |
| 77 | `queues_deals_datacenters/months-by-type-us-type-solar-months` | The median months from interconnection request to commercial operation of solar projects in the United States was 69.8 months in 2024, against 22.2 months in 2011, the first year this measure counts. | 14 | 3.5 | 0.003 | one observation a year | the sentence's figures again; the table now holds 2025 and the script stops at 2024 |
| 85 | `tariffs_policy/res-over-ind-res-ind-gap-us` | The residential electricity price in the United States above the industrial price was 87.7 USD per MWh in 2025, against 35.4 USD per MWh in 2001, the first full year the ERW holds. | 25 | 21.9 | under 0.001 |  | the sentence's figures again |
| 86 | `queues_deals_datacenters/hosting-revenue-us-rev518` | The revenue of US data processing and hosting firms (NAICS 518) was 374.9 USD billion in 2024, against 55.4 USD billion in 2004, the first full year the ERW holds. | 21 | 21.8 | under 0.001 |  | the sentence's figures again |
| 94 | `gas/flared-share-flare-la` | The share of Louisiana's gross gas withdrawals vented or flared was 0.05 percent of gross withdrawals in 2024, against 0.77 percent of gross withdrawals in 2001, the first full year the ERW holds. | 24 | 12.6 | under 0.001 |  | the sentence's figures again |
| 98 | `other_us/dcfast-ports-dcfast-us` | The count of public DC fast charging ports in the United States was 68,599 ports in 2025, against 1,494 ports in 2014, the first year the ERW's table holds. | 12 | 10.3 | under 0.001 | one observation a year | the sentence's figures again |
| 102 | `tariffs_policy/net-metered-nem-us` | The net-metered capacity in the United States was 55,809 MW in 2024, against 5,462 MW in 2013, the first year EIA's net metering table holds. | 12 | 8.8 | under 0.001 | one observation a year | the sentence's figures again |
| 103 | `generation_pipeline/small-solar-ratio-state-dpv-us` | EIA's estimate of small-scale solar generation in the United States, as a percent of the state's net generation, was 2.1 percent of net generation in 2025, against 0.3 percent of net generation in 2014, the first full year the ERW holds. | 12 | 8.0 | under 0.001 |  | the sentence's figures again |
| 107 | `prices/lcfs-credit-price-us-ca-lcfs` | The mean weekly price of California's Low Carbon Fuel Standard credits was 59.26 USD per tCO2 in 2025, against 191.60 USD per tCO2 in 2019, the first full year the ERW holds. | 7 | 7.1 | 0.001 | under eight years | the sentence's figures again |
| 113 | `coal_uranium_metals/underground-share-us-underground` | The share of US coal mined underground was 40.2 percent of US coal production in 2024, against 33.8 percent of US coal production in 2001, the first full year the ERW holds. | 24 | 5.6 | under 0.001 | one observation a year | the sentence's figures again |
| 119 | `world_power/eu-share-coal-eu-pl` | The share of coal and manufactured gases in the net electricity production of Poland was 51.1 percent in 2025, against 78.2 percent in 2017, the first full year the ERW holds. | 9 | 4.6 | under 0.001 |  | the sentence's figures again |
| 120 | `world_power/eu-share-wind-eu-nl` | The share of wind in the net electricity production of the Netherlands was 24.3 percent in 2025, against 7.2 percent in 2016, the first full year the ERW holds. | 10 | 4.6 | under 0.001 |  | the sentence's figures again |
| 121 | `world_power/eu-share-wind-eu-eu27-2020` | The share of wind in the net electricity production of the European Union (27) was 17.7 percent in 2025, against 10.0 percent in 2016, the first full year the ERW holds. | 10 | 4.6 | under 0.001 |  | the sentence's figures again |
| 129 | `regions/nuclear-share-st-ten-nuc` | Nuclear's share of the net generation of Tennessee (the state, the core of the Tennessee Valley Authority) was 38.9 percent in 2025, against 29.7 percent in 2001, the first full year the ERW holds. | 25 | 2.8 | under 0.001 |  | the sentence's figures again |
| 130 | `oil_products_world/propane-to-crude-us-propane-crude` | The Mont Belvieu propane price as a share of WTI's, a barrel against a barrel, was 48.0 percent of WTI in 2025, against 71.0 percent of WTI in 1993, the first full year the ERW holds. | 33 | 2.5 | under 0.001 |  | the sentence's figures again |
| 139 | `emissions_climate/conus-temperature-conus-temp` | The contiguous US's average temperature was 2.61 degrees F above the 1901 to 2000 mean in 2025, against 1.24 degrees F above the 1901 to 2000 mean in 2000, the first year this measure counts. | 26 | 1.5 | 0.022 | the move into 2013 is 209 percent of the whole change | the sentence's figures again |

## Where today's table differs from the draft

- **The table has moved on:** 55, `queues_deals_datacenters/months-by-region-us-lbnl-months`: the sentence ends in 2024 and its script reads no later year; the table now holds requests through 2025. Whether 2025 is a full year by the draft's rule cannot be told from the script's output (a variant with the window lifted gives 2025, 60.829569).
- **The table has moved on:** 56, `queues_deals_datacenters/months-by-type-us-type-wind-months`: the sentence ends in 2024 and its script reads no later year; the table now holds requests through 2025. Whether 2025 is a full year by the draft's rule cannot be told from the script's output (a variant with the window lifted gives 2025, 85.322382).
- **The table has moved on:** 65, `queues_deals_datacenters/months-by-region-pjm-lbnl-months`: the sentence ends in 2024 and its script reads no later year; the table now holds requests through 2025. Whether 2025 is a full year by the draft's rule cannot be told from the script's output (a variant with the window lifted gives 2025, 83.088296).
- **The table has moved on:** 77, `queues_deals_datacenters/months-by-type-us-type-solar-months`: the sentence ends in 2024 and its script reads no later year; the table now holds requests through 2025. Whether 2025 is a full year by the draft's rule cannot be told from the script's output (a variant with the window lifted gives 2025, 71.030801).
- **The table has moved on:** 124, `queues_deals_datacenters/request-size-us-type-wind-size`: the sentence ends in 2024 and its script reads no later year; the table now holds requests through 2025. Whether 2025 is a full year by the draft's rule cannot be told from the script's output (a variant with the window lifted gives 2025, 250.000000).

## Read with care: seen by a reader, not caught by a check

None of these carries a flag, and each is on the list above. The reader went through section A as it stood before the drafts of under eight years entered; of the ten that entered it then, only those named below were read this way.

- **132** (`wind-solar-cf-ercot-wind-solar-cf`): divides by the installed capacity of `grid_stress_yearly`. The open-items file (item 2) found that capacity short for ERCOT's solar from 2020 on (output above 100 percent of it in up to 380 hours a year; no such hour for wind). A capacity that is short raises the later years' figure, so it would understate a fall, not make one; by how much was not tested.
- **124** (`request-size-us-type-wind-size`): is a median of request sizes that stands at or within 1 MW of 200 MW in seven of the eight years from 2017 to 2024 (250 MW in 2023): the values sit at round sizes, the change the sentence states had happened by 2017, and the year the window ends in decides the figure. The table now holds 2025.
- **104** (`hosting-jobs-jobs518-ca`): by the draft's own limit the industry's definition widened with the 2022 codes; 36 percent of the 2012 to 2023 change is the one move into 2023 (the cold read's count from the draft's file).
- **118, 128** (`solar-midday-share-ercot-mix`, `solar-midday-share-caiso-mix`): the sentence's last year, 2025, rests on 11 of 12 months: December 2025 is not in `generation_mix_hourly_profile` for either grid (found by the rerun).
- **125, 126** (`ami-share-ami-il`, `ami-share-ami-us`): the series ends in 2019 because the table's advanced meter rows stop there, while its all-meters rows run to 2024; the sentence does not say so, the draft's limits line does, and these two stand in section B's rows, where no limits are printed (found by the rerun).
- **111, 112** (`util-commercial-price-u861-13756-in`, `util-commercial-price-u861-15500-wa`): the measure is revenue over sales in nominal dollars, not a tariff; the title, "What commercial customers pay", says more than the measure.
- **65, 74, 108, 114** (`months-by-region-pjm-lbnl-months`, `sub-p99-pjm-sub-dom`, `sub-night-share-pjm-sub-bc`, `sub-night-share-pjm-sub-ce`): name PJM or one of its zones (EIA's and LBNL's rows). PJM is not on the hunt's list of held grids, and the method note says PJM is drafted; it is on the site's list of grids a reviewer is not shown (`site/lib/reviewer.ts`). The sheet's draft 1 is of the same kind.
- **55, 56, 77, 124** (`months-by-region-us-lbnl-months`, `months-by-type-us-type-wind-months`, `months-by-type-us-type-solar-months`, `request-size-us-type-wind-size`): are national medians over every region's requests in LBNL's table, the held grids' regions among them. No single grid's figure is in them.

## What the checks do not do

- **They do not test against chance.** See "What the list is not" above. Which test against chance the hunt should carry was left open on 29 November; nothing here settles it.
- **They do not read the table.** A check reads the draft's yearly file. A fault in how the year's figure was made from the table (a filter, a unit, a double count) passes every check here; the draft audit of 19 November read the scripts for that, once.
- **They do not know the subject.** A series can pass every check and still be a definition at work, as finding 3 was, and as the section above shows for drafts on this list. Two flags (clock hours, net load) name the two cases the audit found; a third of the same kind would not be caught.
- **They do not read an event study.** 30 drafts are one event against other years; they are neither passed nor failed here and are on no list of this file.
- **They do not find a second source.** "Known" and "known in part" are the draft audit's; nothing was searched on 7 December.
- **The thresholds are choices.** Three typical moves, a p of 0.05, forty percent of moves at zero: each is one line of `review.py` and each moves the list.

## For Samuel's ruling

1. **Whether the line "Read again" stays beside each draft at `/internal/findings`.** Built on `wip/c805-partd` (one line a draft, hover for what was measured; it stops no approval and changes no state). Default: not landed until you say; it touches the internal view only. Once the statistics block is written to the cards (the open-items file, item 8), the shape is said twice; the line's other flags and its notes are said nowhere else.
2. **The forty.** 19 carry a flag, 12 of them the step the audit named. Default: the sheet stays as it is, with the flags shown.
3. **Drafts with a battery or storage word** (22). They are off this list by this chain's rule for what a reviewer is shown, which no ruling extends to a list of yours. Default: off, and counted above.
4. **The three thresholds** named above. Default: as written.
5. **Which of the list go to a Stata run.** The list is an order to read in. Default: none is sent anywhere.

## Files

- `warehouse/analysis/findings/deep/review.py`: the checks, the notes and the two lists. `tests/test_session14505_review.py`: 19 tests. `site/scripts/test-findings-review-render.mjs`: 25 checks.
- `docs/reviews/findings-next-2026-12-07/all_drafts.csv`: all 549 drafts, one row each, with every measure, flag and note. A row on a licensed table, a held grid's area or a battery word repeats no sentence and no yearly value; its count of years, its strength and its p are kept.
- `docs/reviews/findings-next-2026-12-07/reading_list.csv`: the list above, one row each.
- `docs/reviews/findings-next-2026-12-07/consequence_2026-11-19.csv`: the consequence each draft of 19 November was given, copied from its card on the data machine.
- `docs/reviews/findings-next-2026-12-07/working/`: the working papers and scripts of 7 December (each number's script and output), the two cold reads of this file among them (`d10_report.md`, `d17_report.md`).
- `site/data/findings_review.json`: what the internal page draws; no sentence and no figure in it.
