# The decision record (/internal/decisions)

Chain 820, session 15003 (part B). Internal view only. The page answers 404 to anyone without the internal cookie, and it has no menu link: it is reached from `/internal/pages` and by its address.

## What a record holds

A decision record puts two options side by side for one question. For each option it gives:

- the place, the MW and every assumption, one line each;
- the dollars over a stated period, with what they are;
- the tons of CO2 over the same period, with what they are;
- B less A, for both the dollars and the tons;
- every table read, with its publisher, its license and when it was read.

The publisher comes from `warehouse/metadata/license_tables.csv`, the license from `coverage.csv`, and a "license needed" status from `license_status.csv`. The read time is the `Retrieved:` line of each table's own header.

One record fits one screen at 1280 px. A line under each record can be copied: it holds the question, both options' figures, the difference, the period, the tables and the time the record was made.

Every figure is modeled under the record's assumptions. The carbon is at the balancing authority's average rate in each hour (EIA-930, `carbon_intensity_hourly`, `intensity_demand`); where a record holds it, a second figure gives the tons at EPA AVERT's marginal rate, and the two can run in opposite directions. A difference is a difference: no record calls it a saving, and none says which option to take.

## Where records come from

- **The battery tab** (`/cost-of-power/battery`, internal view): "Record this comparison" keeps scenarios A and B as they are set. The dollars are each scenario's NPV to equity over the life, from the tab's own model. The tons are the CO2 avoided over the tab's last twelve months (`docs/methods/battery_carbon.md`). The record is kept in that browser's `localStorage` under `erw.decisions.v1` and is never sent anywhere. Removing it from the page removes it from the browser.
- **Three worked records**, built from real rows by `warehouse/derived/decision_records.py` (into `site/data/decisions/worked.json`) and by `site/lib/decisionworked.ts`. No figure is typed by hand. `node --import ./scripts/alias-register.mjs scripts/c820-decisions-print.mjs`, run from `site/`, prints them as the page computes them.

## The worked records

1. **A 100 MW, 2-hour battery at HB_WEST against HB_HOUSTON, after tax.**
   - Revenue: the battery model itself (`battery_stack.py`, `solve_day`: perfect foresight, round trip 86 percent, one cycle a day), run at each hub's real-time price with ERCOT's system-wide ancillary prices, over the battery tab's last twelve months. The same run at HB_HUBAVG reproduces `battery_stack_monthly` month by month, to USD 0.005 per MW, or the builder stops.
   - CO2: the rule of `battery_carbon.py`. Each hour's discharge less charge is taken at ERCO's average rate, and the charge still stored at a day's end is left out of that day's charge (the day-end rule, `docs/methods/battery_carbon.md` section 1). A day on which either hub's battery moves energy in an hour with no intensity is left out of both options, so the two tons are over the same days (session 15005, the laptop's row FW10); those days are named, and each option's figure over its own days is kept in the file beside it.
   - After tax: the tab's model (`lib/battery/aftertax.ts`) at stated inputs, the same at both hubs: the 30 percent credit of IRC 48E claimed by a tax-paying owner, construction begun 2026, federal rate 21 percent, a state income tax rate of 0 (Texas levies none; its margin tax is not modeled), and 5-year MACRS with a 100 percent bonus allowance. Capital cost and fixed O&M are the tab's 2-hour defaults (Lazard, June 2025).
   - The dollars are the after-tax NPV to equity over the life at the tab's hurdle rate. Year 1 alone carries the bonus allowance's deduction, so its after-tax cash (shown in a row beside year 2's) is larger than that year's revenue, and no single year stands for the life.
2. **A 300 MW flat load in Texas (ERCOT, LZ_NORTH) against the same load in California (CAISO, SP15).**
   - Cost: the datacenter page's own model (`lib/datacenter.ts`: `monthsOf`, `lastTwelve`, `span`, imported unchanged), bought in real time, over the last twelve consecutive months complete at both grids.
   - CO2: each balancing authority's hourly average rate, summed by month of local standard time (the months of the datacenter model's year files). Hours with no intensity are named. The tons are over the hours held at both grids (8,352 of 8,760 as built on 10 December 2026), so the two options count the same hours, and are not scaled up for the hours missing.
   - The wait: as `site/data/datacenter/how_soon.json` holds it. For ERCOT that is "not measured here" plus the figures it states as measured, each with its date. For CAISO the file holds nothing, and the record says so.
3. **A 50 MW load in California run only in curtailment hours, against the same energy taken flat.**
   - Option A runs at 50 MW in each hour in which CAISO curtailed at least 50 MWh of wind and solar in all (`caiso_curtailment_intervals`, every hourly variable summed: both fuels, every reason, local and system) and both a price and an intensity are held.
   - Option B takes the same MWh evenly over every hour of the window, at the mean price and mean intensity of the hours both are held.
   - Price: SP15 real time. CO2: CISO's average rate. Window: January 2026 to the last whole month the table holds by the hour, read from its own header line "Window:" (chain 840, the laptop's row FW33; before, the end was typed). The record of 10 December 2026 was built from the table retrieved on 4 December, whose window runs to 3 December: January to November 2026, 3,180 hours with at least 50 MWh curtailed, 588 hours of November with a curtailment row. An hour with no row is an hour without curtailment, so the window never runs past the day the table names. (The register's line for this table, newest hour 2 November, was older than the table on the data machine; the daily run's coverage step rewrites it.)
   - Why at least 50 MWh: counting any curtailment at all would take 6,527 of the window's hours, most of them a few MWh of local curtailment that a 50 MW load elsewhere could not take up. At least 50 MWh is an hour in which the load could have used curtailed energy in full. This is a choice and can be changed in the builder (`FLEX_MW`).

4. **The same 300 MW flat load in Texas, on the grid (ERCOT, LZ_NORTH) against a simple-cycle gas turbine on site** (chain 820, session 15005, part D; row FW23 of the laptop's Friday walk mended the same day).
   - Both sides over ERCOT's own last twelve complete months (November 2025 to October 2026 as built on 10 December 2026). The tons of both are over the hours ERCO's intensity is held (8,664 of 8,760), so they count the same hours; the plant's tons over every hour are given in a row.
   - The grid: record 2's option A, the datacenter page's model at the real-time price; CO2 at ERCO's hourly average rate, not marginal.
   - The plant: EIA's "Combustion turbine--aeroderivative" (211 MW a unit), from EIA, *Assumptions to the Annual Energy Outlook 2026: Electricity Market Module*, April 2026, Table 3, page 6 (https://www.eia.gov/outlooks/aeo/assumptions/pdf/EMM_Assumptions.pdf, read 10 December 2026): heat rate 9,447 Btu per kWh, variable O&M USD 5.97 per MWh, fixed O&M USD 9.99 per kW a year, overnight capital USD 2,275 per kW nationally, all in 2025 dollars; in Texas USD 2,058 per kW (Table 4, region 1, TRE, page 7, page 13 of the PDF), which the record uses. The table has no engine row. Its single-shaft combined cycle (627 MW a unit, 6,226 Btu per kWh, variable O&M USD 3.49 per MWh, fixed USD 16.23 per kW a year, overnight USD 980 per kW in Texas and USD 1,086 nationally) is worked the same way in a row of option B, with its own dollars, tons and difference from A, because the sign of the dollars turns on which plant: as built, the turbine is USD 18.0 million and 508,296 t above the grid, the combined cycle USD 16.9 million below it and 65,332 t above. Which plant is a choice, set in the builder (`GAS_PLANT`), and the record's question names the one worked.
   - The heat rate is the reader's choice (Samuel's instruction of 11 December 2026). The record opens at the US gas-turbine fleet's average tested heat rate, natural gas, 2025: **10,975 Btu per kWh**, at full load and weighted by net summer capacity, from Form EIA-860 (EIA, *Electric Power Annual*, Table 8.2, row Gas Turbine, column Natural Gas, https://www.eia.gov/electricity/annual/xls/epa_08_02.xlsx, read 11 December 2026). The other choice is the new unit's 9,447 Btu per kWh above. At 52.91 kg per MMBtu the two burn 580.7 and 499.8 kg CO2 per MWh. Only the heat rate changes with the choice: the fuel and the CO2 move with it; the O&M and the capital stay the new unit's, and the grid's figures do not move. As built on 10 December 2026, the turbine is USD 32.4 million and 718,431 t above the grid at the fleet's rate, and USD 18.0 million and 508,295 t above it at the new unit's (each the difference of the two figures as the page prints them); at the marginal rate (EPA AVERT, 557 kg per MWh for Texas over the same hours) the turbine emits 60,612 t more than the grid at the fleet's rate and 149,524 t less at the new unit's. The sign at the marginal rate turns between the two: near 10,530 Btu per kWh.
   - Gas: the Henry Hub spot price, the mean of each month's trading days (`eia_fuel_spot_prices`, EIA). A Texas plant buys at its own hub and pays for delivery; neither is here.
   - CO2: 52.91 kg per MMBtu of gas burned (116.65 lb), EIA, *Carbon Dioxide Emissions Coefficients*, release date 18 September 2024 (https://www.eia.gov/environment/emissions/co2_vol_mass.php, read 10 December 2026). That is CO2 from burning the gas, as EIA-930's intensity counts it; the methane lost before the plant is in neither side.
   - The dollars of each side are a year's energy: the grid's wholesale price (no delivery or demand charges), the plant's fuel and O&M. The plant's capital (USD 617.4 million for 300 MW at Texas's figure, overnight, before interest during construction) is not in its figure and is shown in a row; nothing is annualized, because a rate and a life would be choices no source fixes. The plant runs at 300 MW in every hour with no spare unit and no outage counted, though a site would need both.
   - Hand check, as built: fuel 2,628,000 MWh x 9.447 MMBtu per MWh x USD 3.58 per MMBtu (the months' mean) = USD 88.9 million; variable O&M 5.97 x 2,628,000 = USD 15,689,160; fixed O&M 9.99 x 300,000 kW = USD 2,997,000; plant CO2 300 MW x 8,664 hours x 9.447 x 52.91 / 1,000 = 1,299,186 t, 499.8 kg per MWh, against the grid's 790,891 t, 304.3 kg per MWh, over the same hours.
   - Record 2 holds the same load and counts its tons over the 8,352 hours California's intensity is also held (759,364 t); this record counts them over ERCO's own 8,664 hours (790,891 t). A row of option A says so.
   - Not the wait to connect a plant: no published figure for an on-site turbine's lead time to this site is held (EIA's table states a lead time of 2 years for the unit type, not for a site).

## The count

The page counts:

- the records shown: the worked records plus those kept in this browser;
- the MW of option A of every record (session 15005, the laptop's row FW11: adding both options counted a site twice), a project that two records share (the same place and MW as option A, as worked records 2 and 4 share one 300 MW load) counted once (row FW23), and the number of records that repeat one said beside it;
- the tons between the options, record by record, each with its sign. They are never added across records: the records ask different questions, so a sum of their differences means nothing. A record whose two options share one dispatch (the battery tab's scenarios at the same efficiency and cycles) is counted as "the same CO2", not as zero tons.

The count is labeled as modeled, at average rates, and never as savings. Each figure on a record carries its span: the after-tax NPV over the life, the tons over the twelve months.

## Limits

- The list of differences is at average rates. Where a record holds it, a second figure gives its tons at EPA AVERT's marginal rate (2023 fleet), and the two can run in opposite directions (the method note on AVERT's marginal rates). AVERT models fossil units only.
- The worked records are a dated snapshot. `worked.json` is not in the daily run. Record 2 reads the 2025 and 2026 year files, which are imported by name so they travel with the route (`next.config.ts` is frozen until 20 December 2026). After a year turns, it still reads the last twelve complete months in those files and says which months they are.
- Record 1's after-tax inputs are one case. The tab's after-tax panel computes any other case.
- A record kept in a browser stays in that browser. Clearing the browser's storage removes it.
