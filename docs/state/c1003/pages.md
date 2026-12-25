# Chain 1003: the queue and the result of each page

One line a page. "Waits" means no helper has read it. A fault is written here only after a second helper, who had not seen the first one's work, checked it.

## The queue

Pages first, by how soon a visitor meets them; then the Research findings and cards; then the sixteen findings proposed for 4 to 19 January.

curtailment, battery, seller, grid_ercot, storage, board, grid_us48, grid_caiso, grid_spp, grid_network, datacenters_pay, datacenters_allgrids, datacenter_tracker, demand, demand_country,
queues, supply, prices, prices_ercot, awards, battery_customer, curtailment_where_when, congestion, conditions, forecast, alerts, states, storage_places, queues_places, map, companies, policy,
industry, impact, severance, ai_energy, events_storms, events_heat, events_cold_covid, explore_demand, bill, problems, play_battery, play_ev, home_about_tour, data_faults, demos, ask, research_page

Findings: datacenter_construction, lng_share_of_gas, virginia_commercial_electricity, ercot_midday_price, reactor_output_by_week, us_generation_mix, us_share_world_liquids, power_co2_per_mwh,
regional_net_interchange, queue_wait_to_operation, gasoline_over_crude, gas_share_by_state, commercial_sales_by_state, coal_consumption_by_country

Cards: gas_sets_price, batteries_lunch, batteries_lunch_grids, queue_divorce, peak_hour_moved, peak_hour_grids, negative_prices_west, who_rescues_whom, batteries_curtailment, batteries_curtailment_hourly,
siting_battery_swing, siting_flexible, siting_gigawatt

Proposed (`docs/reviews/review-2026-12-22-findings.md`): 1 to 16

## Results

<!-- results start -->
| Page | Verdict | Faults | What was worked again | Checked against the publisher |
|---|---|---|---|---|
| `/curtailment` | right with a named mend | C1003-1, C1003-2, C1003-3, C1003-4, C1003-5, C1003-6 | about 9,100 figures worked again; every sum agrees; SPP's mended total is right wherever it shows. Not worked: Texas by zone (internal), the monthly fleet bars, most hours of Below the system | CAISO's 2026 MWh (5,599,140 against 5,599,122), EIA's SPP wind and solar for November (equal), SPP's file of 11 November (equal), CAISO's SP15 prices of 20 November (within USD 0.36) |
| `/storage` | right with a named mend | C1003-7, C1003-8, C1003-9, C1003-10 | Fleet 72 of 72, daily cycle 25 of 25, build-out 209 of 209 by the page's method, about 4,600 chart points; the owners agree with September's inventory, not with today's | EIA-860M November workbook (58,038.3 MW, 1,197 units, 158,179 MWh: equal), EIA-930 for 21 December (equal), CAISO's storage file of 23 December (equal), EIA's September inventory (equal) |
| `/board` | right with a named mend | C1003-11, C1003-12, C1003-13, C1003-14, C1003-15, C1003-16, C1003-17, C1003-18 | 1,114 of 1,114 rows with a value, 24,459 cells: 41 differ, all explained below. Units are right, no spread mixes days, no futures price is shown as spot | Equal: Henry Hub, WTI, Brent and nine products (EIA), SP15 of 25 December (CAISO), Treasury yields (Federal Reserve), US gasoline, Alabama retail power. Newer at the publisher: heating oil, propane, citygate gas, the World Bank's prices. ercot.com's robots file could not be read, so ERCOT was checked against the tables |
| `/cost-of-power/seller` | do not open | C1003-19, C1003-20, C1003-21, C1003-22, C1003-23 | 492 of 492 capture prices, 339 of 339 monthly revenues by the page's own method; the method's output per MW fails against EIA's plant survey | EIA's plant survey for 2025 (three routes, below), EIA-930 for 15 October 2026 (equal), CAISO's own solar for the same day (162,280 MWh against EIA-930's 142,111), Henry Hub on 11 days (equal), Lazard's defaults (equal). ERCOT's site could not be read |
| `/cost-of-power/battery` | right with a named mend | C1003-24, C1003-25, C1003-26, C1003-27, C1003-28, C1003-29, C1003-30 | 147 of 147 months solved again from the raw prices with another program, equal to USD 0.0001 per MW; 69 of 69 energy, reserve and total cells; headline, debt coverage, lifetime value. No stream is added twice. Not worked: the 2 and 8 hour cases, the internal rows | CAISO's reserve prices of 20 November 2026 and day-ahead prices of 7 July 2025 (equal), its real-time prices (94 of 96 quarter hours), its market monitor's 2025 figures (equal), Lazard's defaults (equal). ERCOT's site could not be read |
| `/grid?grid=ercot` | right with a named mend | C1003-31, C1003-32, C1003-33, C1003-34, C1003-35, C1003-36, C1003-37 | Mix 51 of 53, clean view 184 of 184, 752 monthly shares, 89 monthly carbon values, 21 chart lines, the sign of net imports; 99 records agree with their inputs, and five of them are false because the inputs are. Not worked: the Availability, Stress and Forecasts views | EIA's API on 25 December: newest demand 50,279 MW, peak 63,819, gas, coal, nuclear and batteries at 23:00 UTC on the 24th, net imports 253 MW, US gas output for October (all equal). ERCOT's site could not be read |
| `/grid (the Lower 48)` | right with a named mend | C1003-38, C1003-39, C1003-40 | 4,657 values, every point of the hourly and monthly charts among them: 0 differ from the tables. EIA's national total equals the sum of its 13 regions and of its authorities; nothing is counted twice | EIA's API: demand 508,740 MW and peak 521,616 (equal), eight fuel groups for October 2026 (equal), the Electric Power Monthly's gas and coal shares (equal); two hours EIA has since revised by 0.1 to 0.3 percent |
| `/grid?view=network` | do not open | C1003-41, C1003-42, C1003-43, C1003-44, C1003-45 | About 690,000 values: every tie, hour, story, price and ball agrees with its table. Each tie is counted once; signs, hour and zone are right. The fault is in which end of a tie is read | EIA's API for 24 December, 04:00 UTC: 157 of 158 ties equal, Texas and New England's nets equal, MISO and New York within 17 MW, SPP 509 against 618, California -4,892 against -5,693, PJM 3,577 against 1,124 |
| `/datacenters` | right with a named mend | C1003-46, C1003-47, C1003-48, C1003-49, C1003-50 | 89 of 89 figures of the view by grid: 47 of utilities, 22 prices, 5 of queues, 15 of grids. The list of facilities is held for a license and was not read | SEC filings of PPL, LG&E and KU, AEP, FirstEnergy, NIPSCO, ComEd, CenterPoint, Florida Power & Light and Montana-Dakota (all equal); EIA's 2025 peak hours for ERCOT and PJM (equal). ERCOT's site could not be read |
| `/grid?grid=caiso` | do not open | C1003-51, C1003-52, C1003-53, C1003-54, C1003-55, C1003-56 | About 680 figures and points agree with their tables; all 53 monthly CO2 rates of the live table are right. Not worked: the 24-hour CO2 charts, annual matching | EIA's API and CAISO's own files: batteries of 23 December (equal), the day-ahead forecast (equal), demand on 24 December at 9:00 (EIA 30,618 MW, CAISO's own 23,212) |
<!-- results end -->
