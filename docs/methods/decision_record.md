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

Every figure is modeled under the record's assumptions. The carbon is at the balancing authority's average rate in each hour (EIA-930, `carbon_intensity_hourly`, `intensity_demand`), not its marginal rate. A difference is a difference: no record calls it a saving, and none says which option to take.

## Where records come from

- **The battery tab** (`/cost-of-power/battery`, internal view): "Record this comparison" keeps scenarios A and B as they are set. The dollars are each scenario's NPV to equity over the life, from the tab's own model. The tons are the CO2 avoided over the tab's last twelve months (`docs/methods/battery_carbon.md`). The record is kept in that browser's `localStorage` under `erw.decisions.v1` and is never sent anywhere. Removing it from the page removes it from the browser.
- **Three worked records**, built from real rows by `warehouse/derived/decision_records.py` (into `site/data/decisions/worked.json`) and by `site/lib/decisionworked.ts`. No figure is typed by hand. `node --import ./scripts/alias-register.mjs scripts/c820-decisions-print.mjs`, run from `site/`, prints them as the page computes them.

## The three worked records

1. **A 100 MW, 2-hour battery at HB_WEST against HB_HOUSTON, after tax.**
   - Revenue: the battery model itself (`battery_stack.py`, `solve_day`: perfect foresight, round trip 86 percent, one cycle a day), run at each hub's real-time price with ERCOT's system-wide ancillary prices, over the battery tab's last twelve months. The same run at HB_HUBAVG reproduces `battery_stack_monthly` month by month, to USD 0.005 per MW, or the builder stops.
   - CO2: the rule of `battery_carbon.py`. Each hour's discharge less charge is taken at ERCO's average rate, and the charge still stored at a day's end is left out of that day's charge (the day-end rule, [battery_carbon.md](battery_carbon.md) section 1). A day on which either hub's battery moves energy in an hour with no intensity is left out of both options, so the two tons are over the same days (session 15005, the laptop's row FW10); those days are named, and each option's figure over its own days is kept in the file beside it.
   - After tax: the tab's model (`lib/battery/aftertax.ts`) at stated inputs, the same at both hubs: the 30 percent credit of IRC 48E claimed by a tax-paying owner, construction begun 2026, federal rate 21 percent, a state income tax rate of 0 (Texas levies none; its margin tax is not modeled), and 5-year MACRS with a 100 percent bonus allowance. Capital cost and fixed O&M are the tab's 2-hour defaults (Lazard, June 2025).
   - The dollars are the after-tax NPV to equity over the life at the tab's hurdle rate. Year 1 alone carries the bonus allowance's deduction, so its after-tax cash (shown in a row beside year 2's) is larger than that year's revenue, and no single year stands for the life.
2. **A 300 MW flat load in Texas (ERCOT, LZ_NORTH) against the same load in California (CAISO, SP15).**
   - Cost: the datacenter page's own model (`lib/datacenter.ts`: `monthsOf`, `lastTwelve`, `span`, imported unchanged), bought in real time, over the last twelve consecutive months complete at both grids.
   - CO2: each balancing authority's hourly average rate, summed by month of local standard time (the months of the datacenter model's year files). Hours with no intensity are named. The tons are over the hours held at both grids (8,352 of 8,760 as built on 10 December 2026), so the two options count the same hours, and are not scaled up for the hours missing.
   - The wait: as `site/data/datacenter/how_soon.json` holds it. For ERCOT that is "not measured here" plus the figures it states as measured, each with its date. For CAISO the file holds nothing, and the record says so.
3. **A 50 MW load in California run only in curtailment hours, against the same energy taken flat.**
   - Option A runs at 50 MW in each hour in which CAISO curtailed at least 50 MWh of wind and solar in all (`caiso_curtailment_intervals`, every hourly variable summed: both fuels, every reason, local and system) and both a price and an intensity are held.
   - Option B takes the same MWh evenly over every hour of the window, at the mean price and mean intensity of the hours both are held.
   - Price: SP15 real time. CO2: CISO's average rate. Window: January to November 2026, the months the table holds by the hour.
   - Why at least 50 MWh: counting any curtailment at all would take 6,527 of the window's hours, most of them a few MWh of local curtailment that a 50 MW load elsewhere could not take up. At least 50 MWh is an hour in which the load could have used curtailed energy in full. This is a choice and can be changed in the builder (`FLEX_MW`).

## The count

The page counts:

- the records shown: the worked records plus those kept in this browser;
- the MW of option A of every record (session 15005, the laptop's row FW11: adding both options counted a site twice);
- the tons between the options, record by record, each with its sign. They are never added across records: the records ask different questions, so a sum of their differences means nothing. A record whose two options share one dispatch (the battery tab's scenarios at the same efficiency and cycles) is counted as "the same CO2", not as zero tons.

The count is labeled as modeled, at average rates, and never as savings. Each figure on a record carries its span: the after-tax NPV over the life, the tons over the twelve months.

## Limits

- Average rates, not marginal: the warehouse holds no marginal rates yet.
- The worked records are a dated snapshot. `worked.json` is not in the daily run. Record 2 reads the 2025 and 2026 year files, which are imported by name so they travel with the route (`next.config.ts` is frozen until 20 December 2026). After a year turns, it still reads the last twelve complete months in those files and says which months they are.
- Record 1's after-tax inputs are one case. The tab's after-tax panel computes any other case.
- A record kept in a browser stays in that browser. Clearing the browser's storage removes it.
