# Cost of power: method

Tables: `cost_of_power_hourly_profile`, `cost_of_power_carbon` Also: `cost_of_power_monthly` (session 2960).

> **MISO is paused (4 October 2026).** MISO's terms forbid automated access to its site, so every pull of MISO's own servers is paused pending a review; MISO's hub prices stop at the last day pulled, and so do the months built on them. What is held stays as it is. [`miso_pause.md`](miso_pause.md)

**The page's current method is another note** (session 12410). `/cost-of-power` opens on the view "Your load", whose method is [datacenter_cost](/data/methods/datacenter_cost): a load of the reader's size and way of running, priced hour by hour at its own region from the page's files, with its scarce hours, carbon and large-load figures. The passages below describe the three tables `cost_of_power_monthly`, `cost_of_power_hourly_profile` and `cost_of_power_carbon`, and an earlier form of the page: the calculator of a flat load against the cheapest 80 percent of hours, which since session 138 stands only in the view "Grid by grid" (`/cost-of-power?view=grids`), not in the view the page opens on.

Built in session 37 for the cost-of-power model v0, platform tool 16 (`/cost-of-power`). Three derived tables (tier derived, public), written by `warehouse/derived/cost_of_power.py`, from tables and files the warehouse already held. No pull was made to build them.

**v0 is market-based.** It measures what electricity costs to buy on the wholesale market at an ISO's main hub. It does not measure what power costs to build: a levelized cost (LCOE) needs capital, fuel and financing inputs the warehouse does not hold yet.

## The hubs and the demand

| ISO | Hub (the price board's main hub) | Balancing authority whose demand weights it | Local clock |
|---|---|---|---|
| ERCOT | HB_HUBAVG | ERCO | America/Chicago |
| CAISO | TH_SP15_GEN-APND | CISO | America/Los_Angeles |
| ISO-NE | .H.INTERNAL_HUB | ISNE | America/New_York |
| MISO | INDIANA.HUB | MISO | EST (all year) |
| NYISO | N.Y.C. (zone J) | NYIS | America/New_York |
| SPP | SPPNORTH_HUB | SWPP | America/Chicago |
| CAISO (session 49, for `/learn/bill` only) | TH_NP15_GEN-APND | CISO | America/Los_Angeles |

- **PJM is not here.** Its prices are internal (license), so no PJM price enters a public table.
- **Prices:**
  - ERCOT: `ercot_all_hub_prices_history` (2015 on), joined to the rolling `iso_rtm_hub_prices` and `iso_dam_hub_prices` from where the history ends.
  - The other ISOs: their rolling tables only, `iso_*_hub_prices`, `nyiso_*_zone_prices` and `isone_*_zone_prices(_hourly)`. These hold about the last 33 days.
  - **Session 49:** `iso_hub_prices_history` (from 2025-09-01, `warehouse/connectors/hub_history.py`) comes first for the five other ISOs, the rolling tables after it, so every ISO has about a year. ISO-NE's history holds its 15-minute real-time prices; where its live table is hourly, they are averaged to the hour first (an hour only when all four are present).
  - **NP15 (session 49):** CAISO's NP15 hub is built beside SP15 with the same demand weights (CAISO's whole BA), for `/learn/bill`, where PG&E's wholesale reference is NP15 (PG&E serves Northern California). It is not in the ISO comparison on `/cost-of-power`, which keeps one main hub per ISO.
- **An hour's price** is the mean of its intervals: four 15-minute prices, or the one hourly price. It is used only when every interval of the hour is present.
- **Demand and CO2** come from EIA's per-BA workbooks (sheet Published Hourly Data), from the emissions connector's extracts under `warehouse/raw/eia930_emissions/`. Demand is held from 2018-07-01. `eia930_all_demand` keeps 30 days only, so it cannot weight earlier months.
- **One hub's price, the whole BA's demand.** Each hub's price is weighted by the demand of the whole balancing authority. A buyer elsewhere in the ISO pays its own node's price, which can differ, above all in NYISO, where N.Y.C. is one zone of eleven.

## Formulas

For one hub, one market (real-time or day-ahead) and one local month:

- `load_weighted` = sum(price_h x demand_h) / sum(demand_h), over the hours where both the price and the BA's demand are held. This is what the BA's load, as a whole, paid per MWh.
- `load_hours` (`rt_load_hours`, `da_load_hours`) = those hours.
- `simple_mean` = mean(price_h), over every complete price hour of the month, whether or not its demand is held. This is what a flat load, the same MW in every hour, pays per MWh.
- `hours` (`rt_hours`, `da_hours`) = those hours.
- `shape_premium` = `load_weighted` less the simple mean of the hours with demand, each rounded to four decimals first. It is the extra per MWh the grid's load shape pays above a flat load over the same hours. It is positive when demand peaks in dear hours; negative when demand is high in cheap hours. It equals `load_weighted` - `simple_mean` whenever `load_hours` equals `hours`.
- `hours_in_month` = the local month's hours (743 or 745 in a month with a clock change).
- A month is written when it holds at least one hour of both a price and demand.

**Complete months.** The simple mean is complete when `rt_hours` equals `hours_in_month`; the load-weighted price and the shape premium when `rt_load_hours` does (and so `rt_hours` too, since an hour with demand counts only with its price). A partial month is written too, with its hours, and the page labels it partial. Nothing is filled.

**Why two counts (row D-A3 of the hostile read of 4 December 2026).** Until then every figure was over the hours with both a price and demand. EIA's demand extracts end a day or so before the build, so the newest month was cut to the demand's hours although the price tables held more: November 2026 read 691 of 721 hours at ERCOT's hub average, and its simple mean was 32.51 USD/MWh over those 691 hours against 32.20 over the 721 the price tables held (the read-only trial of 4 December 2026 on the data machine's tables and its extracts of 30 November). The same trial rebuilt every month of the six main hubs and the three extra ones: 102 of 984 month and market rows change, every one in `simple_mean` and `hours` only. The load-weighted prices and the shape premiums are unchanged, and so is every month in which demand covers every price hour. Besides the newest month, the rows that change are those where EIA's demand misses hours the prices hold: ERCOT's 2018-07 (demand from 2018-07-02), 2018-11 and 2025-12, and months of the other hubs in which the demand used misses from one hour to two days that the prices hold (CAISO's 2024-11, 674 against 721 hours, the most). A month carried over from a file built before then (`carry`) keeps its figures, and its `<market>_hours` is written as its `<market>_load_hours` too: those hours had both.

**`cost_of_power_hourly_profile`:**

- For the last 12 local months each hub holds with demand: the mean real-time price of each local hour of day (`rt_mean_h00` to `rt_mean_h23`).
- The number of hours averaged (`rt_days_h00` to `rt_days_h23`).
- Every complete price hour of those months counts, whether or not its demand is held.
- Session 2536: a month the rolling price tables no longer reach is carried over from the previous file, and the header says how many rows were (336 on 24 October 2026, the month 2025-10 from the run of 2 October). So the table can hold more than 12 months: 13 that day, 2025-10 to 2026-10.

**`cost_of_power_carbon`:** over the real-time hours of the monthly table's `rt_load_hours` (a price and demand):

- `rt_load_weighted`;
- `intensity_demand` = EIA's CO2 emissions consumed x 1000 / demand (kgCO2/MWh). This is the CO2 charged to the BA's load, imports included.
- `intensity_generation` = CO2 generated x 1000 / net generation.
- These are the `carbon_intensity_*` formulas, over the ISO's local month. A month missing any hour of CO2 has no intensity row; the header and run log name it.

## Which months each ISO has (session 49, as built on 2026-10-01)

| ISO | Real-time | Day-ahead | Complete real-time months |
|---|---|---|---|
| ERCOT | 2018-07 to 2026-09 | 2018-07 to 2026-09 | 11 of 13 since 2025-09: all but 2025-12, 2026-09 |
| CAISO SP15 | 2025-09 to 2026-09 | 2025-09 to 2026-09 | 8 of 13 since 2025-09: all but 2025-11, 2026-01, 2026-02, 2026-03, 2026-09 |
| CAISO NP15 | 2025-09 to 2026-09 | 2025-09 to 2026-09 | 8 of 13 since 2025-09: all but 2025-11, 2026-01, 2026-02, 2026-03, 2026-09 |
| ISO-NE | 2025-09 to 2026-09 | 2025-09 to 2026-09 | 2 of 13 since 2025-09: 2026-01, 2026-03 |
| MISO | 2025-09 to 2026-09 | 2025-09 to 2026-09 | 10 of 13 since 2025-09: all but 2026-01, 2026-06, 2026-09 |
| NYISO | 2025-09 to 2026-09 | 2025-09 to 2026-09 | 4 of 13 since 2025-09: 2026-01, 2026-04, 2026-05, 2026-08 |
| SPP | 2025-09 to 2026-09 | 2025-09 to 2026-09 | 11 of 13 since 2025-09: all but 2026-01, 2026-09 |

A month counts as complete when every hour has a price and the BA's demand. 2026-09 is in progress.

## Which months each ISO has (as built on 2026-09-30)

| ISO | Real-time | Day-ahead | Complete months |
|---|---|---|---|
| ERCOT | 2018-07 to 2026-09 | 2018-07 to 2026-09 | every month but 2018-07 (720 of 744 hours; EIA's ERCO demand starts on 2018-07-02), 2018-11 (673 of 721), 2025-12 (696 of 744) and 2026-09 (to the 27th) |
| CAISO, ISO-NE, NYISO | 2026-08-26 to 2026-09-27 | 2026-08-26 to 2026-09-28 | none |
| MISO | 2026-08-27 to 2026-09-27 | 2026-08-26 to 2026-09-28 | none |
| SPP | 2026-09-24 to 2026-09-27 (96 hours) | 2026-08-26 to 2026-09-28 | none |

- **The rolling tables drop their oldest days.** The builder therefore keeps, from its previous file, any month the inputs no longer reach (`carry`), and never recomputes a month from fewer hours.
- **The builder is not in the daily run.** The ERCOT history and the extracts are not on the runner. Rerun it by hand after the daily runs to complete September 2026 and add later months.

## The ranked month (session 49)

- **The ranked bar** and the calculator's defaults use one month for every ISO, chosen in this order:
  1. the latest month complete (`rt_load_hours` equal to `hours_in_month`; `rt_hours` in a table built before 4 December 2026) for every ISO's main hub;
  2. failing that, the latest month in which every hub holds at least 90 percent of its real-time hours with demand, labelled with the hours held;
  3. failing that, the latest month every ISO holds, labelled partial.
- **Why the second rule:** each ISO's real-time files miss a few days or intervals, and a day missing any interval is not written (session 13). From 2025-09 to 2026-08, ISO-NE's Internal Hub is complete only in January and March 2026, NYISO's N.Y.C. in four months, and MISO's Indiana Hub misses hours in January and June. So no month is complete at all six hubs, and the first rule alone would always fall back to the current, partial month.
- **Before session 49** the ranked month was the latest month every ISO held hours for, 2026-09, partial for five of the six, and the calculator priced each hub over the months it held (12 for ERCOT, one or two for the others).

## The calculator on `/cost-of-power`

The earlier form of the page (session 12410): this calculator is the page's view "Grid by grid" (`/cost-of-power?view=grids`) and is not the view the page opens on, whose method is [datacenter_cost](/data/methods/datacenter_cost).

**Inputs,** each labelled on the page as an assumption with its default:

- facility size in MW (default 100);
- load factor (default 0.9);
- period: a month (30 days), a year (365 days), or a training run of N days (default 90).

**Flat load:**

- Energy = MW x load factor x 24 x days.
- Price = the hub's real-time `simple_mean` over the last 12 months held, weighted by `rt_hours`. That is the mean price of every hour held.
- **Session 49:** the page passes one month, the ranked month (below), so every ISO is priced on the same complete month; the function still takes the last 12 months when given none.
- Cost = energy x price.

**Cheapest 80 percent of hours:**

- The facility draws MW x load factor only in the cheapest 80 percent of hours and nothing in the rest, so it uses 80 percent of the flat energy.
- The hours are chosen by the hourly profile (session 49: the ranked month's cells only). The (month, hour of day) cells of the last 12 months are ranked by `rt_mean_hNN`, and the cheapest are taken, weighted by `rt_days_hNN`, until they hold 80 percent of the hours. The last cell is taken in part.
- Price = the weighted mean of the chosen cells.
- This is a schedule set by hour of day and month, which a facility could plan in advance. It is not perfect foresight of each hour.

**The results are wholesale energy only.** The page computes the defaults on the server, and `site/scripts/check-values.mjs` recomputes them from Supabase (keys `cop|energy|...`, `cop|flat_price|...`, `cop|flat_cost|...`, `cop|cheap_price|...` and `cop|cheap_cost|...`; the note named them `cop|flat|...` and `cop|cheap80|...` until session 12410, which corrected them to the keys the page and the script use).

## What wholesale leaves out, and why it understates what an end user pays

The hub price is the energy component alone. An end user's bill adds:

- **Transmission and distribution:** the wires, charged by the utility or the transmission owner per MWh or per MW of peak.
- **Capacity:**
  - PJM, ISO-NE, NYISO and MISO hold capacity auctions whose cost reaches load. `pjm_rpm_capacity_prices` holds PJM's (internal).
  - ERCOT has no capacity market; its scarcity pricing is in the energy price.
- **Ancillary services, uplift and losses.**
- **Retail margin and hedging,** for a customer that buys through a retailer.
- **Taxes and fees.**

A large load's delivered cost is therefore above the hub price. EIA's retail prices by state (`eia_retail_electricity_prices`) show what customers paid in all. They are not compared here, because they cover a different mix of customers and months.

## Not in the tables

- PJM prices (internal).
- Node and zone prices other than the main hub.
- Bilateral and hedged contract prices.
- Any build cost (LCOE).

## The other side of the market

Its method is a page in review's, and is kept in its own note (session 12213: the owner's ruling of 4 December 2026 names no such page to a reviewer).

## The figures of the AI gigawatts draft and their keys

Each number `/reports/draft/ai-gigawatts` shows carries its key (`site/components/Num.tsx`), which `site/scripts/check-values.mjs` checks against the live set and `site/scripts/check-methods.mjs` against this note (session 409). The draft is internal (`site/app/reports/draft/ai-gigawatts/page.tsx`); every number is a row of `ai_power_regions` for one region (`iso:<region>`), or a ratio or difference of two such rows (`calc|ratio|...`, `calc|diff|...`); the measures are defined in `docs/reports/ai_gigawatts_methods.md`. The keys the sections above do not name:

- `flat_rt_price_usd_mwh`, `flat_da_price_usd_mwh`, `flat_1gw_cost_usd`: in "2. Cost", each region's real-time and day-ahead price for a flat load in USD per MWh, and what a flat 1 GW would pay for energy in a year in USD. The first finding sets the dearest region's `flat_1gw_cost_usd` against the cheapest's, as a ratio and as a difference.
- `carbon_intensity_kg_mwh`, `flat_1gw_co2_t`, `carbon_days`: in "3. Carbon", each region's consumption-based intensity in kg CO2 per MWh, the tonnes of CO2 a flat 1 GW would carry in a year, and the days held. The second finding sets the dirtiest region's tonnes against the cleanest's, as a ratio and a difference.
- `scarcity_hours_200`, `scarcity_hours_1000`, `max_rt_hour_usd_mwh`, `rt_hours_seen`, `event_largest_effect_pct`: in "4. Stress", each region's hours at or above USD 200 and USD 1,000 per MWh, its highest hour's price, the hours held, and the largest effect of a studied event in percent of normal demand.
- `emergency_days`: in "4. Stress", CAISO's days with an ISO-wide Flex Alert or emergency, the one region the table holds them for.
- `lbnl_active_mw`, `lbnl_active_requests`, `lbnl_median_years_to_cod`, `lbnl_cod_sample`, `lbnl_completion_pct`, `queue_active_mw`: in "5. Connection", each region's active requests in MW and in number at the end of 2025 (Berkeley Lab), the median years from request to operation and the requests behind that median, the percent of 2000 to 2019 requests completed, and the active MW in the ISO's own queue. The third finding sets the slowest region's median against the fastest's, as a difference.
- `net_import_share_pct`, `pair_import_share_pct`, `net_import_days_pct`, `peak_import_share_pct`, `interchange_days`, `screened_pair_days`, `demand_mwh`: in "6. Imports", each region's net imports in percent of demand by EIA's balance and by the pair sums, the percent of complete days it was a net importer, the percent imported on its ten peak days, the complete days, the pair-days screened out, and its demand in MWh.

Section 8 ("Reading the table three ways") shows the same rows again for the three regions first in each order.
