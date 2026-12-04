# Research: the 21 daily findings, for your yes or no

Chain 810 (the laptop's chain, continued in desktop window 2), session 12602. One finding a day from 4 to 24 December. A finding is shown to a reviewer only after you say yes. **Default: no.** Until you rule, the page shows a reviewer "No finding has been approved yet" where today's finding goes, and the internal view shows all 21 marked "awaiting approval".

**To say yes:** write `yes` beside a finding's number below, or tell any window "approve 1 to 21". A window sets `approved: true` in `site/data/findings/daily/findings.json` and asks for the landing. The page picks the day's finding by date by itself; a day with none approved shows the newest approved one with its own date.

Every figure is from a warehouse table and computed a second way. All 21 were read from the data machine's own warehouse tables on 4 December 2026 (findings 1 to 14 were first read from Redivis's draft, which was behind; read again at 19:51 UTC, three moved, each noted below): 941 of 941 figures agree. None is about a battery. The first fourteen use fourteen chart types; no chart repeats within any seven days. The pictures are each finding's last frame, drawn without a browser in this machine's fonts (the page uses the site's own).

| # | Day | Finding | Chart | Yes or no |
|---|---|---|---|---|
| 1 | 2026-12-04 | U.S. private datacenter construction, USD billion, 2014-2025 | columns | no (default) |
| 2 | 2026-12-05 | U.S. LNG exports as a share of dry gas production, 2015-2025 | area over time | no (default) |
| 3 | 2026-12-06 | Commercial electricity sales in Virginia, 1990-2024 | steps over time | no (default) |
| 4 | 2026-12-07 | Midday power price in four ERCOT load zones, 2015-2025 | small multiples | no (default) |
| 5 | 2026-12-08 | U.S. nuclear reactor output by week of the year, 2020-2025 | heat map, week by year | no (default) |
| 6 | 2026-12-09 | Sources of U.S. electricity generation, 2001-2025 | stacked shares | no (default) |
| 7 | 2026-12-10 | U.S. share of world oil and liquids production, 1993-2025 | grid of 100 squares | no (default) |
| 8 | 2026-12-11 | CO2 emitted per MWh of U.S. electricity, 2001-2022 | line | no (default) |
| 9 | 2026-12-12 | Net electricity trade of U.S. grid regions, 2024 | diverging bars | no (default) |
| 10 | 2026-12-13 | Grid connection wait before operation, 2014-2025 | dots on a line | no (default) |
| 11 | 2026-12-14 | Gulf Coast gasoline and WTI crude, USD a barrel, 1987-2025 | two lines and the gap between | no (default) |
| 12 | 2026-12-15 | Natural gas share of power in ten states, 2001 and 2025 | slope chart | no (default) |
| 13 | 2026-12-16 | Commercial electricity sales by state, 2025 | blocks by area | no (default) |
| 14 | 2026-12-17 | Coal consumption by country in 2024, million short tons | ranked bars | no (default) |
| 15 | 2026-12-18 | Henry Hub gas price, median daily move, 1997-2025 | line | no (default) |
| 16 | 2026-12-19 | Solar share of Arizona and New Mexico power, 2001-2025 | grid of 100 squares | no (default) |
| 17 | 2026-12-20 | Uranium price paid by US reactors, USD a pound, 2003-2025 | columns | no (default) |
| 18 | 2026-12-21 | Solar share of EU27 electricity by month, 2017-2025 | heat map, month by year | no (default) |
| 19 | 2026-12-22 | U.S. dry natural gas exports, billion cubic feet, 1980-2024 | area over time | no (default) |
| 20 | 2026-12-23 | Fuel burned per MWh by the U.S. gas fleet, 2001-2024 | steps over time | no (default) |
| 21 | 2026-12-24 | Enrichment bought for US reactors, by origin, 2003-2025 | stacked shares | no (default) |

## 1. 2026-12-04: U.S. private datacenter construction, USD billion, 2014-2025

![U.S. private datacenter construction, USD billion, 2014-2025](research-queue-stills/datacenter_construction_wide.png)

- **The figure:** Private datacenter construction put in place in the United States was USD 49.7 billion in 2025, against USD 1.8 billion in 2014.
- **Table:** `census_c30_construction_monthly`. **Publisher:** U.S. Census Bureau. **Read:** 2026-12-04.
- **Checked:** 12 of 12 figures agree two ways. Sign-flip test of the 11 yearly changes (11 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/datacenter_construction_tall.png).

## 2. 2026-12-05: U.S. LNG exports as a share of dry gas production, 2015-2025

![U.S. LNG exports as a share of dry gas production, 2015-2025](research-queue-stills/lng_share_of_gas_wide.png)

- **The figure:** U.S. LNG exports were 14.0 percent of U.S. dry natural gas production in 2025, against 0.1 percent in 2015.
- **Table:** `gas_balance_weekly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 11 of 11 figures agree two ways. Sign-flip test of the 10 yearly changes (10 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/lng_share_of_gas_tall.png).

## 3. 2026-12-06: Commercial electricity sales in Virginia, 1990-2024

![Commercial electricity sales in Virginia, 1990-2024](research-queue-stills/virginia_commercial_electricity_wide.png)

- **The figure:** Electricity sold to commercial customers in Virginia was 78.7 TWh in 2024, against 28.1 TWh in 1990.
- **Table:** `eia_seds_state_energy`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 35 of 35 figures agree two ways. Sign-flip test of the 34 yearly changes (28 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/virginia_commercial_electricity_tall.png).

## 4. 2026-12-07: Midday power price in four ERCOT load zones, 2015-2025

![Midday power price in four ERCOT load zones, 2015-2025](research-queue-stills/ercot_midday_price_wide.png)

- **The figure:** The midday real-time price in ERCOT's West load zone was 49 percent of its all-hours mean in 2025, against 129 percent in 2015.
- **Table:** `ercot_zone_prices_history`. **Publisher:** Electric Reliability Council of Texas (ERCOT). **Read:** 2026-12-04.
- **Checked:** 44 of 44 figures agree two ways. Sign-flip test of the 10 yearly changes (3 up): p 0.25, the change could be chance, and the sentence claims no trend. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/ercot_midday_price_tall.png).

## 5. 2026-12-08: U.S. nuclear reactor output by week of the year, 2020-2025

![U.S. nuclear reactor output by week of the year, 2020-2025](research-queue-stills/reactor_output_by_week_wide.png)

- **The figure:** Across 2020 to 2025 the U.S. reactor fleet ran at 97.4 percent of full power on average in its fullest week of the year (the week of 2 Jul) and at 78.7 percent in its lowest (the week of 22 Oct).
- **Table:** `nrc_reactor_status`. **Publisher:** U.S. Nuclear Regulatory Commission (NRC). **Read:** 2026-12-04.
- **Checked:** 318 of 318 figures agree two ways. Not a series over time: no test against chance applies, and the sentence claims none.
- On a phone: [the tall frame](research-queue-stills/reactor_output_by_week_tall.png).

## 6. 2026-12-09: Sources of U.S. electricity generation, 2001-2025

![Sources of U.S. electricity generation, 2001-2025](research-queue-stills/us_generation_mix_wide.png)

- **The figure:** Coal generated 16.6 percent of U.S. electricity in 2025, against 51.0 percent in 2001; natural gas generated 40.9 percent in 2025.
- **Table:** `eia_state_generation_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 150 of 150 figures agree two ways. Sign-flip test of the 24 yearly changes (5 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- **Note:** Read again at 19:51 UTC from the data machine's table: gas 40.9 percent in 2025, not the draft's 40.8.
- On a phone: [the tall frame](research-queue-stills/us_generation_mix_tall.png).

## 7. 2026-12-10: U.S. share of world oil and liquids production, 1993-2025

![U.S. share of world oil and liquids production, 1993-2025](research-queue-stills/us_share_world_liquids_wide.png)

- **The figure:** The United States produced 22.3 percent of the world's petroleum and other liquids in 2025, against 14.5 percent in 1993.
- **Table:** `eia_world_oil_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 33 of 33 figures agree two ways. Sign-flip test of the 32 yearly changes (18 up): p 0.06, the change could be chance, and the sentence claims no trend. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/us_share_world_liquids_tall.png).

## 8. 2026-12-11: CO2 emitted per MWh of U.S. electricity, 2001-2022

![CO2 emitted per MWh of U.S. electricity, 2001-2022](research-queue-stills/power_co2_per_mwh_wide.png)

- **The figure:** The U.S. electric power sector emitted 362 kg of CO2 per MWh generated in 2022, against 604 kg in 2001.
- **Table:** `eia_co2_state_annual`, `eia_state_generation_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 22 of 22 figures agree two ways. Sign-flip test of the 21 yearly changes (6 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/power_co2_per_mwh_tall.png).

## 9. 2026-12-12: Net electricity trade of U.S. grid regions, 2024

![Net electricity trade of U.S. grid regions, 2024](research-queue-stills/regional_net_interchange_wide.png)

- **The figure:** In 2024 the Northwest sent out 4,419 MW on average, the most of EIA's thirteen grid regions, and California took in 4,274 MW, the most.
- **Table:** `eia930_daily_total_interchange`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 13 of 13 figures agree two ways. Not a series over time: no test against chance applies, and the sentence claims none.
- **Note:** New York and New England are EIA's region names, as EIA draws them, not the grid operators' areas.
- On a phone: [the tall frame](research-queue-stills/regional_net_interchange_tall.png).

## 10. 2026-12-13: Grid connection wait before operation, 2014-2025

![Grid connection wait before operation, 2014-2025](research-queue-stills/queue_wait_to_operation_wide.png)

- **The figure:** Power plants that began operating in 2025 had waited a median of 5.4 years since their interconnection request, against 3.9 years for those of 2014.
- **Table:** `interconnection_queue_summary`, `lbnl_interconnection_queue`. **Publisher:** Lawrence Berkeley National Laboratory. **Read:** 2026-12-04.
- **Checked:** 24 of 24 figures agree two ways. Sign-flip test of the 11 yearly changes (7 up): p 0.30, the change could be chance, and the sentence claims no trend. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/queue_wait_to_operation_tall.png).

## 11. 2026-12-14: Gulf Coast gasoline and WTI crude, USD a barrel, 1987-2025

![Gulf Coast gasoline and WTI crude, USD a barrel, 1987-2025](research-queue-stills/gasoline_over_crude_wide.png)

- **The figure:** Gulf Coast gasoline averaged USD 19.33 a barrel above WTI crude in 2025, against USD 2.04 in 1987, in nominal dollars.
- **Table:** `eia_product_spot_prices`, `eia_fuel_spot_prices`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 39 of 39 figures agree two ways. Sign-flip test of the 38 yearly changes (22 up): p 0.57, the change could be chance, and the sentence claims no trend. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/gasoline_over_crude_tall.png).

## 12. 2026-12-15: Natural gas share of power in ten states, 2001 and 2025

![Natural gas share of power in ten states, 2001 and 2025](research-queue-stills/gas_share_by_state_wide.png)

- **The figure:** Natural gas generated 73 percent of Florida's electricity in 2025, against 23 percent in 2001, the highest share among the ten states that generate the most.
- **Table:** `eia_state_generation_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 22 of 22 figures agree two ways. Not a series over time: no test against chance applies, and the sentence claims none.
- **Note:** Read again at 19:51 UTC from the data machine's table: the same ten states, Ohio and Georgia now in each other's place; the 2025 shares moved by at most 1.0 point (New York 48.2 percent, not 47.2); the sentence is the same.
- On a phone: [the tall frame](research-queue-stills/gas_share_by_state_tall.png).

## 13. 2026-12-16: Commercial electricity sales by state, 2025

![Commercial electricity sales by state, 2025](research-queue-stills/commercial_sales_by_state_wide.png)

- **The figure:** Commercial customers in Virginia bought 87 TWh of electricity in 2025, number 4 among the states, of 1,503 TWh sold to commercial customers in the United States.
- **Table:** `eia_retail_sales_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 2 of 2 figures agree two ways. Not a series over time: no test against chance applies, and the sentence claims none.
- **Note:** Read first from Redivis's draft, which was behind: Virginia 84 TWh of 1,493. Read again from the data machine's table at 19:51 UTC: 87 of 1,503, the figures shown.
- On a phone: [the tall frame](research-queue-stills/commercial_sales_by_state_tall.png).

## 14. 2026-12-17: Coal consumption by country in 2024, million short tons

![Coal consumption by country in 2024, million short tons](research-queue-stills/coal_consumption_by_country_wide.png)

- **The figure:** India consumed 1,371 million short tons of coal in 2024, the second most of any country, of 9,718 million consumed in the world.
- **Table:** `eia_world_coal_annual`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 9 of 9 figures agree two ways. Not a series over time: no test against chance applies, and the sentence claims none.
- On a phone: [the tall frame](research-queue-stills/coal_consumption_by_country_tall.png).

# Part D: seven more, 18 to 24 December

Built by `docs/reviews/scv-2026-12-04/research-queue/build_more.py` by the same rules: the shortlisted draft's own script as one way, the builder's own computation as the other. A chart over years must hold every year between its first and last, or the builder stops.

## 15. 2026-12-18: Henry Hub gas price, median daily move, 1997-2025

![Henry Hub gas price, median daily move, 1997-2025](research-queue-stills/henry_hub_daily_move_wide.png)

- **The figure:** Henry Hub's spot gas price moved a median 3.19 percent a day in 2025, against 2.01 percent a day in 1997.
- **Table:** `eia_fuel_spot_prices`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 58 of 58 figures agree two ways. Sign-flip test of the 28 yearly changes (13 up): p 0.79, the change could be chance, and the sentence claims no trend. The words state the two figures only.
- **Note:** The daily move is the size of each day's change, up or down; the year now running is left out as not full.
- On a phone: [the tall frame](research-queue-stills/henry_hub_daily_move_tall.png).

## 16. 2026-12-19: Solar share of Arizona and New Mexico power, 2001-2025

![Solar share of Arizona and New Mexico power, 2001-2025](research-queue-stills/solar_share_arizona_new_mexico_wide.png)

- **The figure:** Utility-scale solar made 14.0 percent of the net generation of Arizona and New Mexico in 2025, against 0.0 percent in 2001.
- **Table:** `eia_state_generation_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 25 of 25 figures agree two ways. Sign-flip test of the 24 yearly changes (18 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- **Note:** New Mexico reports no utility-scale solar before 2011; those years count its solar as none, as the draft does.
- On a phone: [the tall frame](research-queue-stills/solar_share_arizona_new_mexico_tall.png).

## 17. 2026-12-20: Uranium price paid by US reactors, USD a pound, 2003-2025

![Uranium price paid by US reactors, USD a pound, 2003-2025](research-queue-stills/uranium_price_us_reactors_wide.png)

- **The figure:** Owners and operators of US reactors paid USD 58.46 a pound for uranium in 2025, against USD 10.81 in 2003.
- **Table:** `eia_uranium_marketing_annual`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 23 of 23 figures agree two ways. Sign-flip test of the 22 yearly changes (13 up): p 0.07, the change could be chance, and the sentence claims no trend. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/uranium_price_us_reactors_tall.png).

## 18. 2026-12-21: Solar share of EU27 electricity by month, 2017-2025

![Solar share of EU27 electricity by month, 2017-2025](research-queue-stills/eu_solar_share_by_month_wide.png)

- **The figure:** Solar made 13.0 percent of the European Union's net electricity production in 2025, against 3.8 percent in 2017; its highest month was Jun 2025, at 22.2 percent.
- **Table:** `eurostat_electricity_monthly`. **Publisher:** Eurostat (Statistical Office of the European Union). **Read:** 2026-12-04.
- **Checked:** 9 of 9 figures agree two ways. Sign-flip test of the 8 yearly changes (8 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- On a phone: [the tall frame](research-queue-stills/eu_solar_share_by_month_tall.png).

## 19. 2026-12-22: U.S. dry natural gas exports, billion cubic feet, 1980-2024

![U.S. dry natural gas exports, billion cubic feet, 1980-2024](research-queue-stills/us_dry_gas_exports_wide.png)

- **The figure:** The United States exported 7,707 billion cubic feet of dry natural gas in 2024, against 49 billion in 1980.
- **Table:** `eia_world_oil_gas_annual`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 45 of 45 figures agree two ways. Sign-flip test of the 44 yearly changes (34 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- **Note:** EIA's international series ends in 2024 in the table; pipeline and LNG exports together.
- On a phone: [the tall frame](research-queue-stills/us_dry_gas_exports_tall.png).

## 20. 2026-12-23: Fuel burned per MWh by the U.S. gas fleet, 2001-2024

![Fuel burned per MWh by the U.S. gas fleet, 2001-2024](research-queue-stills/gas_fleet_fuel_per_mwh_wide.png)

- **The figure:** The US gas-fired fleet burned 8.30 MMBtu of fuel for each MWh it generated in 2024, against 10.84 MMBtu in 2001.
- **Table:** `eia923_plant_fuel_annual`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 24 of 24 figures agree two ways. Sign-flip test of the 23 yearly changes (3 up): p under 0.01, the rise or fall is unlikely by chance. The words state the two figures only.
- **Note:** EIA-923's latest full year in the table is 2024.
- On a phone: [the tall frame](research-queue-stills/gas_fleet_fuel_per_mwh_tall.png).

## 21. 2026-12-24: Enrichment bought for US reactors, by origin, 2003-2025

![Enrichment bought for US reactors, by origin, 2003-2025](research-queue-stills/enrichment_bought_by_origin_wide.png)

- **The figure:** Enrichment done in the United States was 22.8 percent of the enrichment bought for US reactors in 2025, against 13.9 percent in 2003.
- **Table:** `eia_uranium_marketing_annual`. **Publisher:** U.S. Energy Information Administration (EIA). **Read:** 2026-12-04.
- **Checked:** 23 of 23 figures agree two ways. Sign-flip test of the 22 yearly changes (13 up): p 0.78, the change could be chance, and the sentence claims no trend. The words state the two figures only.
- **Note:** First written on the uranium bought, by origin. EIA's report withholds that split for 2019, 2020 and 2022, and the chart drew 2018 and 2023 side by side, so the enrichment bought, given every year, took its place.
- On a phone: [the tall frame](research-queue-stills/enrichment_bought_by_origin_tall.png).
