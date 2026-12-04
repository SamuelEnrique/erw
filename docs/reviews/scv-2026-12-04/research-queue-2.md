# Research: seven more daily findings, 18 to 24 December, for your yes or no

Chain 810, part D, session 12610 (the portable laptop, on Samuel's word of 4 December 2026, 12:00 PST). All seven are written. **Default: no.** Nothing here is on the page: no file under `site/` was changed.

**To say yes:** write `yes` beside a finding's number below. They are numbered L1 to L7 (L for the laptop), so that no number is shared with window 2's seven.

- **Read this first: there are now two sevens for the same days.** Desktop window 2 had already built seven findings for 18 to 24 December before the laptop was given them (`origin/wip/c810-research`, commits `40fa4305e` and `30a676bf6`: enrichment by origin, the EU's solar share by month, the gas fleet's fuel per MWh, Henry Hub's daily move, solar in Arizona and New Mexico, the uranium price, U.S. dry gas exports). The seven below repeat none of those. Your choice: one seven takes the days, or both run, 18 to 31 December.
- Every figure is from a warehouse table read from Redivis's draft on 2026-12-04 and computed two ways: 511 of 511 figures agree.
- None is about a battery or storage. No held grid's figure is read (NYISO, ISO-NE, PJM, MISO): the only grid figures are ERCOT's and EIA's Texas region.
- **Each takes a chart form the first fourteen do not have** (and window 2's seven do not have). The cost: the page's motion frame has no part for these seven forms yet. A yes to any of them means a chart part must be built first, in files window 2 owns.
- The pictures are each finding's last frame, drawn without a browser by `stills2.py` in this machine's fonts, to the first set's frame measures.
- Two shortlisted drafts could not be used: the large-load tariffs' minimum bill and Texas's cooling degree days. Their tables (`utility_large_load_tariffs`, `region_weather_hourly`) are not in Redivis's draft, so no figure of theirs could be read here.
- Builder and checks, on `wip/c810-queue2`: `docs/reviews/scv-2026-12-04/research-queue/build_queue2.py`, `findings2.json`, `checks2.json`.

| # | Day | Finding | Chart | Yes or no |
|---|---|---|---|---|
| L1 | 2026-12-18 | Wind's share of power in EU countries, 2016 and 2025 | scatter | no (default) |
| L2 | 2026-12-19 | Omaha Public Power District sales by class, 2017-2025 | waterfall | no (default) |
| L3 | 2026-12-20 | World coal exports by country, 2024 | ring of shares | no (default) |
| L4 | 2026-12-21 | ERCOT West daily low and high power price, 2015-2025 | range bars | no (default) |
| L5 | 2026-12-22 | Georgia and Alabama power sources by rank, 2001-2025 | rank lines | no (default) |
| L6 | 2026-12-23 | Coal share of power in Greece by month, 2017-2025 | one line a year | no (default) |
| L7 | 2026-12-24 | Texas daily power demand, late January 2026 | line over a band | no (default) |

## L1. 2026-12-18: Wind's share of power in EU countries, 2016 and 2025

![Wind's share of power in EU countries, 2016 and 2025](research-queue-2-stills/eu_wind_share_by_country_wide.png)

- **The figure:** Wind generated 27.9 percent of Finland's electricity in 2025, against 4.6 percent in 2016, the largest rise in percentage points among the European Union's 27 countries.
- **Its test, in plain words:** Not a series over time, so no test against chance applies. The test is of the ranking: the builder stops if Finland's rise is not the largest of the countries drawn, and Finland's two shares must match the draft's own script.
- **Checked:** 56 of 56 figures agree two ways (the draft's reproduce script (Finland) against this file; this file: the year's rows summed, one country at a time against this file: a pivot by country and year).
- **Table:** `eurostat_electricity_monthly`. **Publisher:** Eurostat. **Read:** 2026-12-04. **Shortlist draft:** `world_power/eu-share-wind-eu-fi`.
- On a phone: [the tall frame](research-queue-2-stills/eu_wind_share_by_country_tall.png).
- **Yes or no:** no (default)

## L2. 2026-12-19: Omaha Public Power District sales by class, 2017-2025

![Omaha Public Power District sales by class, 2017-2025](research-queue-2-stills/omaha_utility_sales_by_class_wide.png)

- **The figure:** Omaha Public Power District sold 15.2 TWh of electricity in 2025, against 10.6 TWh in 2017; its sales to commercial customers were 7.9 TWh in 2025, against 3.7 TWh in 2017.
- **Its test, in plain words:** the series tested is the utility's total sales by year. If each of its 8 yearly changes (7 up, 1 down) were as likely to be up as down, a total change as large as this one would come up in about 1.6 of 100 tries (sign-flip, exact): unlikely to be chance alone. The words state the two figures only.
- **Checked:** 22 of 22 figures agree two ways (the draft's reproduce script against this file: a pivot by class and year; this file: the four classes summed against this file: the utility's own total; this file: the two years' rows summed and subtracted against this file: a pivot by class and year).
- **Table:** `eia861m_utility_sales_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04. **Shortlist draft:** `other_us/util-commercial-u861-14127-ne`.
- **Note:** In 2024 the utility's commercial sales changed by +2.64 TWh and its industrial sales by -1.47 TWh in the same year: part of the commercial rise may be customers counted in another class from that year. The finding names no cause.
- On a phone: [the tall frame](research-queue-2-stills/omaha_utility_sales_by_class_tall.png).
- **Yes or no:** no (default)

## L3. 2026-12-20: World coal exports by country, 2024

![World coal exports by country, 2024](research-queue-2-stills/world_coal_exports_by_country_wide.png)

- **The figure:** Indonesia exported 615 million short tons of coal in 2024, 36.4 percent of the world's coal exports and the most of any country.
- **Its test, in plain words:** Not a series over time, so no test against chance applies. The test is of the total and the ranking: every country's exports summed must equal the table's own world row, and the builder stops if Indonesia is not first.
- **Checked:** 8 of 8 figures agree two ways (the draft's figure over the countries summed against this file: over the world row; the draft's reproduce script (Indonesia) against this file; this file: every country's exports summed against the table's own world row; this file: the country's one row against this file: a grouped sum).
- **Table:** `eia_world_coal_annual`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04. **Shortlist draft:** `coal_uranium_metals/wc-exports-wc-idn`.
- **Repeats or differs:** Coal is also finding 14's subject (consumption by country); this one is trade.
- On a phone: [the tall frame](research-queue-2-stills/world_coal_exports_by_country_tall.png).
- **Yes or no:** no (default)

## L4. 2026-12-21: ERCOT West daily low and high power price, 2015-2025

![ERCOT West daily low and high power price, 2015-2025](research-queue-2-stills/ercot_west_daily_price_range_wide.png)

- **The figure:** On 84 percent of the days of 2025 the highest hourly real-time price in ERCOT's West load zone was at least USD 50 per MWh above the day's lowest, against 29 percent of days in 2015.
- **Its test, in plain words:** the series tested is the yearly share of days with a gap of USD 50 or more. If each of its 10 yearly changes (6 up, 4 down) were as likely to be up as down, a total change as large as this one would come up in about 22.3 of 100 tries (sign-flip, exact): the change could be chance, and the sentence claims no trend. The words state the two figures only.
- **Checked:** 44 of 44 figures agree two ways (the draft's reproduce script against this file; the draft's reproduce script against this file: each day's hours gathered one by one; this file: a grouped frame against this file: each day's hours gathered one by one).
- **Table:** `ercot_zone_prices_history`. **Publisher:** Electric Reliability Council of Texas (ERCOT). **Read:** 2026-12-04. **Shortlist draft:** `prices/wide-spread-days-ercot-lz-west`.
- **Repeats or differs:** ERCOT's West load zone is also finding 4's subject (the midday price); this one is the day's low and high.
- On a phone: [the tall frame](research-queue-2-stills/ercot_west_daily_price_range_tall.png).
- **Yes or no:** no (default)

## L5. 2026-12-22: Georgia and Alabama power sources by rank, 2001-2025

![Georgia and Alabama power sources by rank, 2001-2025](research-queue-2-stills/georgia_alabama_power_by_rank_wide.png)

- **The figure:** Coal generated 14.4 percent of the electricity of Georgia and Alabama in 2025, the third largest source after natural gas and nuclear, against 60.2 percent in 2001, when it was the largest.
- **Its test, in plain words:** the series tested is coal's yearly share in the two states. If each of its 24 yearly changes (8 up, 16 down) were as likely to be up as down, a total change as large as this one would come up in about 1.1 of 100 tries (sign-flip, 200,000 draws): unlikely to be chance alone. The words state the two figures only.
- **Checked:** 175 of 175 figures agree two ways (the draft's reproduce script against this file: a pivot by source; this file: the year's rows summed against this file: a pivot by source).
- **Table:** `eia_state_generation_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04. **Shortlist draft:** `regions/coal-share-st-se-cow`.
- **Moved since the draft:** for 2025 the draft gave 14.427176; its script gives 14.440479 on the table as read today.
- **Repeats or differs:** Coal's share is also in finding 6 (the U.S. mix); this one is two states and each source's place.
- On a phone: [the tall frame](research-queue-2-stills/georgia_alabama_power_by_rank_tall.png).
- **Yes or no:** no (default)

## L6. 2026-12-23: Coal share of power in Greece by month, 2017-2025

![Coal share of power in Greece by month, 2017-2025](research-queue-2-stills/greece_coal_share_by_month_wide.png)

- **The figure:** Coal and manufactured gases generated 5.3 percent of Greece's electricity in 2025, against 31.8 percent in 2017.
- **Its test, in plain words:** the series tested is coal's yearly share. If each of its 8 yearly changes (1 up, 7 down) were as likely to be up as down, a total change as large as this one would come up in about 2.3 of 100 tries (sign-flip, exact): unlikely to be chance alone. The words state the two figures only.
- **Checked:** 117 of 117 figures agree two ways (the draft's reproduce script against this file: a pivot by year and month, the months summed; this file: the month's two rows read alone against this file: a pivot by year and month).
- **Table:** `eurostat_electricity_monthly`. **Publisher:** Eurostat. **Read:** 2026-12-04. **Shortlist draft:** `world_power/eu-share-coal-eu-el`.
- **Repeats or differs:** A second European finding in this seven, and coal again; window 2's seven has the European Union's solar share by month.
- On a phone: [the tall frame](research-queue-2-stills/greece_coal_share_by_month_tall.png).
- **Yes or no:** no (default)

## L7. 2026-12-24: Texas daily power demand, late January 2026

![Texas daily power demand, late January 2026](research-queue-2-stills/texas_january_2026_daily_demand_wide.png)

- **The figure:** Demand in Texas (EIA's region) averaged 70,603 MW on 25 Jan 2026, its highest day from 23 Jan to 2 Feb, 42.9 percent above the mean of the same days' highest in 2019 to 2025 (49,415 MW).
- **Its test, in plain words:** One event against seven other years, so no test against chance applies and no trend or cause is claimed. The test is of the figures: each day of each year is read two ways, and the mean of the other years' highest days is computed two ways.
- **Checked:** 89 of 89 figures agree two ways (this file: each year's highest row, summed and divided against this file: a pivot's column maxima averaged; this file: the day's one row read alone against this file: a pivot by day and year).
- **Table:** `eia930_daily_demand`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04. **Shortlist draft:** `events/cold-2026-tex`.
- **Repeats or differs:** Not the draft's own figure. The shortlist's draft gives the highest hour (75,599 MW) from the hourly table, which is not in this laptop's cache; this finding uses the daily table instead and gives the highest day's average. Its two ways are both this file's own.
- On a phone: [the tall frame](research-queue-2-stills/texas_january_2026_daily_demand_tall.png).
- **Yes or no:** no (default)

## Decisions made without you

- **Went on although window 2 already had a seven for these days.** The word was not to stop and ask; the overlap is said at the top.
- **New chart forms, not the fourteen again.** The word was to repeat no chart type where it can be avoided; window 2's seven reuse the fourteen parts. The price is that the page cannot draw these seven until a part is built for each.
- **Topics.** The shortlist's forty, less the first fourteen, window 2's seven, the battery draft, the held grids' drafts and the drafts whose tables are not in the cache, leaves few new subjects. Four of the seven touch a subject already in the queue (said under each as "Repeats or differs"); three are new (Europe's wind, one utility's sales, a cold spell's demand).
- **Titles break one step sooner than the first set's stills script allows.** At that script's measure a line of wide letters ran past the frame's edge in these pictures. `site/scripts/research-daily-stills.mjs` was not edited; window 2 may want to look at its own long titles.
- **Session 12610** was taken for this work (12600 to 12602 were in use).
- **Nothing was pulled into the cache.** The two pulls tried (the tariff and weather tables) failed: Redivis's draft has no table of either name.
