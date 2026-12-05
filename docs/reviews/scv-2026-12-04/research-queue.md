# Research: the fourteen daily findings, for your yes or no

Chain 810 (the laptop's chain, continued in desktop window 2), session 12602, mended in session 12603. One finding a day from 4 to 17 December. A finding is shown to a reviewer only after you say yes. **Default: no.** Until you rule, a reviewer's page opens on the findings library, with no daily finding and no word about one (session 13503), and the internal view shows all 14 marked "awaiting approval".

**To say yes:** write `yes` beside a finding's number below, or tell any window "approve 1 to 14". A window sets `approved: true` in `site/data/findings/daily/findings.json` and asks for the landing. The page picks the day's finding by date by itself; a day with none approved shows the newest approved one with its own date.

Every figure is from a warehouse table, and the arithmetic of all 734 figures was checked two ways. The fourteen were first read from Redivis's draft, which was behind; they were read again at 19:51 UTC on 4 December 2026 from the data machine's own warehouse tables, and three moved, each noted below. Five findings' words were mended after window 3's hostile read (session 12603), each noted below; no figure moved. Every sentence below is the page's own, written from the findings file. None is about a battery. No two share a chart type. The findings for 18 to 24 December are the laptop's (`research-queue-2.md`, Samuel's word of 12:00 PST). The pictures are each finding's last frame, drawn without a browser in this machine's fonts (the page uses the site's own); the five mended findings' pictures still show their earlier titles until they are drawn again.

| # | Day | Finding | Chart | Yes or no |
|---|---|---|---|---|
| 1 | 2026-12-04 | U.S. private datacenter construction, USD billion, 2014-2025 | columns | no (default) |
| 2 | 2026-12-05 | U.S. LNG exports as a share of dry gas production, 2015-2025 | area over time | no (default) |
| 3 | 2026-12-06 | Commercial electricity sales in Virginia, 1990-2024 | steps over time | no (default) |
| 4 | 2026-12-07 | Midday real-time price as a percent of the all-hours mean | small multiples | no (default) |
| 5 | 2026-12-08 | U.S. reactor power level by week of the year, 2020-2025 | heat map, week by year | no (default) |
| 6 | 2026-12-09 | Sources of U.S. electricity generation, 2001-2025 | stacked shares | no (default) |
| 7 | 2026-12-10 | U.S. share of world oil and liquids production, 1993-2025 | grid of 100 squares | no (default) |
| 8 | 2026-12-11 | Power-sector CO2 per MWh of all U.S. generation, 2001-2022 | line | no (default) |
| 9 | 2026-12-12 | Net electricity trade of U.S. grid regions, 2024 | diverging bars | no (default) |
| 10 | 2026-12-13 | Grid connection wait before operation, 2014-2025 | dots on a line | no (default) |
| 11 | 2026-12-14 | Gulf Coast gasoline and WTI crude, USD a barrel, 1987-2025 | two lines and the gap between | no (default) |
| 12 | 2026-12-15 | Natural gas share of power in ten states, 2001 and 2025 | slope chart | no (default) |
| 13 | 2026-12-16 | Commercial electricity sales by state, 2025 | blocks by area | no (default) |
| 14 | 2026-12-17 | Coal consumption by country in 2024, million short tons | ranked bars | no (default) |

## 1. 2026-12-04: U.S. private datacenter construction, USD billion, 2014-2025

![U.S. private datacenter construction, USD billion, 2014-2025](research-queue-stills/datacenter_construction_wide.png)

- **The figure:** Private datacenter construction put in place in the United States was USD 49.7 billion in 2025, against USD 1.8 billion in 2014, in nominal dollars.
- **Table:** `census_c30_construction_monthly`. **Publisher:** U.S. Census Bureau. **Taken from the publisher:** 24 October 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 12 figures checked two ways. The words state the figures only.
- **Note:** Words mended after window 3's hostile read (R5): the sentence says the dollars are nominal. No figure moved.
- On a phone: [the tall frame](research-queue-stills/datacenter_construction_tall.png).

## 2. 2026-12-05: U.S. LNG exports as a share of dry gas production, 2015-2025

![U.S. LNG exports as a share of dry gas production, 2015-2025](research-queue-stills/lng_share_of_gas_wide.png)

- **The figure:** U.S. LNG exports were 14.0 percent of U.S. dry natural gas production in 2025, against 0.1 percent in 2015.
- **Table:** `gas_balance_weekly`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 6 November 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 11 figures checked two ways. The words state the figures only.
- On a phone: [the tall frame](research-queue-stills/lng_share_of_gas_tall.png).

## 3. 2026-12-06: Commercial electricity sales in Virginia, 1990-2024

![Commercial electricity sales in Virginia, 1990-2024](research-queue-stills/virginia_commercial_electricity_wide.png)

- **The figure:** Electricity sold to commercial customers in Virginia was 78.7 TWh in 2024, against 28.1 TWh in 1990.
- **Table:** `eia_seds_state_energy`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 21 October 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 35 figures checked two ways. The words state the figures only.
- On a phone: [the tall frame](research-queue-stills/virginia_commercial_electricity_tall.png).

## 4. 2026-12-07: Midday real-time price as a percent of the all-hours mean

![Midday real-time price as a percent of the all-hours mean](research-queue-stills/ercot_midday_price_wide.png)

- **The figure:** The midday real-time price in ERCOT's West load zone was 49 percent of its all-hours mean in 2025, against 129 percent in 2015.
- **Table:** `ercot_zone_prices_history`. **Publisher:** Electric Reliability Council of Texas (ERCOT). **Taken from the publisher:** 30 November 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 44 figures checked two ways. The words state the figures only.
- **Note:** Words mended after window 3's hostile read (R7): the title says the chart is a percent of the all-hours mean, not a price. No figure moved.
- On a phone: [the tall frame](research-queue-stills/ercot_midday_price_tall.png).

## 5. 2026-12-08: U.S. reactor power level by week of the year, 2020-2025

![U.S. reactor power level by week of the year, 2020-2025](research-queue-stills/reactor_output_by_week_wide.png)

- **The figure:** Across 2020 to 2025 the average reported U.S. reactor ran at 97.4 percent of full power in the fullest week of the year (the week of 2 Jul) and at 78.7 percent in the lowest (the week of 22 Oct), reactors reported at 0 percent included.
- **Table:** `nrc_reactor_status`. **Publisher:** U.S. Nuclear Regulatory Commission (NRC). **Taken from the publisher:** 4 December 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 318 figures checked two ways. The words state the figures only.
- **Note:** Words mended after window 3's hostile read (R6): the figure is the mean over the reactors reported, each counted the same and a reactor reported at 0 percent included, so the sentence says the average reported reactor, not the fleet. No figure moved.
- On a phone: [the tall frame](research-queue-stills/reactor_output_by_week_tall.png).

## 6. 2026-12-09: Sources of U.S. electricity generation, 2001-2025

![Sources of U.S. electricity generation, 2001-2025](research-queue-stills/us_generation_mix_wide.png)

- **The figure:** Coal generated 16.6 percent of U.S. electricity in 2025, against 51.0 percent in 2001; natural gas generated 40.9 percent in 2025.
- **Table:** `eia_state_generation_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 28 November 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 150 figures checked two ways. The words state the figures only.
- **Note:** Read again at 19:51 UTC from the data machine's table: gas 40.9 percent in 2025, not the draft's 40.8.
- On a phone: [the tall frame](research-queue-stills/us_generation_mix_tall.png).

## 7. 2026-12-10: U.S. share of world oil and liquids production, 1993-2025

![U.S. share of world oil and liquids production, 1993-2025](research-queue-stills/us_share_world_liquids_wide.png)

- **The figure:** The United States produced 22.3 percent of the world's petroleum and other liquids in 2025, against 14.5 percent in 1993.
- **Table:** `eia_world_oil_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 23 October 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 33 figures checked two ways. The words state the figures only.
- On a phone: [the tall frame](research-queue-stills/us_share_world_liquids_tall.png).

## 8. 2026-12-11: Power-sector CO2 per MWh of all U.S. generation, 2001-2022

![Power-sector CO2 per MWh of all U.S. generation, 2001-2022](research-queue-stills/power_co2_per_mwh_wide.png)

- **The figure:** The U.S. electric power sector emitted 362 kg of CO2 per MWh of all U.S. net generation in 2022, against 604 kg in 2001.
- **Table:** `eia_co2_state_annual`, `eia_state_generation_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 21 October 2026 (the earliest of its tables). **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 22 figures checked two ways. The words state the figures only.
- **Note:** Words mended after window 3's hostile read (R4): the emissions are the electric power sector's and the generation is every sector's (the generation table holds no power-sector series), and the title and sentence now say both. No figure moved.
- On a phone: [the tall frame](research-queue-stills/power_co2_per_mwh_tall.png).

## 9. 2026-12-12: Net electricity trade of U.S. grid regions, 2024

![Net electricity trade of U.S. grid regions, 2024](research-queue-stills/regional_net_interchange_wide.png)

- **The figure:** In 2024 the Northwest sent out 4,419 MW on average, the most of EIA's thirteen grid regions, and California took in 4,274 MW, the most.
- **Table:** `eia930_daily_total_interchange`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 4 December 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 13 figures checked two ways. The words state the figures only.
- **Note:** New York and New England are EIA's region names, as EIA draws them, not the grid operators' areas.
- On a phone: [the tall frame](research-queue-stills/regional_net_interchange_tall.png).

## 10. 2026-12-13: Grid connection wait before operation, 2014-2025

![Grid connection wait before operation, 2014-2025](research-queue-stills/queue_wait_to_operation_wide.png)

- **The figure:** Power plants that began operating in 2025 had waited a median of 5.4 years since their interconnection request, against 3.9 years for those of 2014, a high year: the median was lower in every year from 2015 to 2020.
- **Table:** `interconnection_queue_summary`, `lbnl_interconnection_queue`. **Publisher:** Lawrence Berkeley National Laboratory. **Taken from the publisher:** 2 October 2026 (the earliest of its tables). **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 24 figures checked two ways. The words state the figures only.
- **Note:** Words mended after window 3's hostile read (R10): 2014 was a high year, and the sentence now says so from the table's own medians. No figure moved.
- On a phone: [the tall frame](research-queue-stills/queue_wait_to_operation_tall.png).

## 11. 2026-12-14: Gulf Coast gasoline and WTI crude, USD a barrel, 1987-2025

![Gulf Coast gasoline and WTI crude, USD a barrel, 1987-2025](research-queue-stills/gasoline_over_crude_wide.png)

- **The figure:** Gulf Coast gasoline averaged USD 19.33 a barrel above WTI crude in 2025, against USD 2.04 in 1987, in nominal dollars.
- **Table:** `eia_product_spot_prices`, `eia_fuel_spot_prices`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 3 December 2026 (the earliest of its tables). **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 39 figures checked two ways. The words state the figures only.
- On a phone: [the tall frame](research-queue-stills/gasoline_over_crude_tall.png).

## 12. 2026-12-15: Natural gas share of power in ten states, 2001 and 2025

![Natural gas share of power in ten states, 2001 and 2025](research-queue-stills/gas_share_by_state_wide.png)

- **The figure:** Natural gas generated 73 percent of Florida's electricity in 2025, against 23 percent in 2001, the highest share among the ten states that generate the most.
- **Table:** `eia_state_generation_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 28 November 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 22 figures checked two ways. The words state the figures only.
- **Note:** Read again at 19:51 UTC from the data machine's table: the same ten states, Ohio and Georgia now in each other's place; the 2025 shares moved by at most 1.0 point (New York 48.2 percent, not 47.2); the sentence is the same.
- On a phone: [the tall frame](research-queue-stills/gas_share_by_state_tall.png).

## 13. 2026-12-16: Commercial electricity sales by state, 2025

![Commercial electricity sales by state, 2025](research-queue-stills/commercial_sales_by_state_wide.png)

- **The figure:** Commercial customers in Virginia bought 87 TWh of electricity in 2025, number 4 among the states, of 1,503 TWh sold to commercial customers in the United States.
- **Table:** `eia_retail_sales_monthly`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 28 November 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 2 figures checked two ways. The words state the figures only.
- **Note:** Read first from Redivis's draft, which was behind: Virginia 84 TWh of 1,493. Read again from the data machine's table at 19:51 UTC: 87 of 1,503, the figures shown.
- On a phone: [the tall frame](research-queue-stills/commercial_sales_by_state_tall.png).

## 14. 2026-12-17: Coal consumption by country in 2024, million short tons

![Coal consumption by country in 2024, million short tons](research-queue-stills/coal_consumption_by_country_wide.png)

- **The figure:** India consumed 1,371 million short tons of coal in 2024, the second most of any country, of 9,718 million consumed in the world.
- **Table:** `eia_world_coal_annual`. **Publisher:** U.S. Energy Information Administration (EIA). **Taken from the publisher:** 23 October 2026. **Read by the ERW:** 4 December 2026.
- **Checked:** the arithmetic of its 9 figures checked two ways. The words state the figures only.
- On a phone: [the tall frame](research-queue-stills/coal_consumption_by_country_tall.png).
