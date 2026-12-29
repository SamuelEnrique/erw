# Method note: the break in EIA-930's California generation series (16 December 2025)

Energy Research Warehouse (ERW), sessions 73, 78 and 82. Status: **ruled and live from session 82** (4 October 2026). Session 73 found the break and changed nothing. Samuel ruled on it; session 78 built the join below; session 82 put it into the daily run and the live tables, and found and corrected a second fault in the same series, the late hours (below). Code: `warehouse/derived/caiso_join.py` (the join, the late hours, and their constants), `warehouse/analysis/caiso_join_before_after.py` (every affected figure both ways), `warehouse/analysis/caiso_hour_offset.py` (the evidence for the late hours), `warehouse/analysis/eia930_break.py` (session 73's daily sums from the saved EIA-930 workbooks); CAISO's own figures: `caiso_fuel_supply` (`warehouse/connectors/caiso_fuel_supply.py`, pulled daily from session 82).

## The join (the ruling)

From the hour starting **2025-12-16T08:00:00Z** (midnight Pacific; the constant `JOIN` in `warehouse/derived/caiso_join.py`, and nowhere else), California's generation, its generation mix and the generation side of its carbon figures come from CAISO's own supply by fuel. EIA-930 stays the source before that hour, and for interchange and demand on both sides.

**What changes in the tables: California's carbon intensity of generation** (`intensity_generation` of `eia930:CISO` in `carbon_intensity_hourly`, `_daily` and `_monthly`).

| | Before 12 December 2023 | 12 December 2023 to the join | From the join |
|---|---|---|---|
| CO2 generated | EIA's estimate | **the ERW's own computation**: EIA's less its gas CO2, plus CAISO's own gas at EIA's factor ("The rebuild", below) | EIA's estimate |
| Net generation | EIA-930's | CAISO's own: every source of its supply but imports, storage net | CAISO's own, the same |
| The row's `source` | `erw:carbon_intensity` | `erw:carbon_intensity_caiso` | `erw:carbon_intensity_caiso` |

- **Why the CO2 stays EIA's.** CAISO's supply carries no emissions. And from the join EIA's California gas series is CAISO's own: EIA's gas CO2 over CAISO's gas MWh is 0.4049 tCO2/MWh over the 6,609 hours from the join to 2026-09-30, against EIA's own factor of 0.4051 (EIA's gas CO2 over EIA's gas generation, the 864 hours both tables held on 2026-10-03). What was wrong after the break is the denominator. The build repeats that check every run and stops if the ratio leaves the factor by more than 2 percent.
- **What was wrong with the denominator.** On the 888 hours both tables hold from the join (2026-08-26 to 2026-10-02), EIA's gas, geothermal, hydro, nuclear and coal equal CAISO's own to within 1 MW on average; EIA's solar is 944 MW lower (7,029 against 7,973), its wind 473 MW lower (2,719 against 3,192), and its total 1,740 MW lower (22,618 against 24,358).
- **What it does to the figure.** Over the 6,657 hours from the join that both hold, California's intensity of generation is 110.80 kgCO2/MWh on EIA's generation and 100.91 on CAISO's own. By month the change is 7 to 11 percent down.
- **Never mixed.** A period is written from one source or not at all. An hour from the join rests on CAISO's generation or is absent, never on EIA's. The UTC day 2025-12-16 and the month 2025-12 lie on both sides and are not written. A day needs its 24 hours and a month every day, so a day CAISO's supply does not hold completely costs that day and its month: CAISO's file was empty or short on 2026-08-21 and 2026-09-22, and the connector could not place the clock-change day 2026-03-08, so March, August and September 2026 have no monthly figure.
- **What the join itself does not change: the consumed intensity** (`intensity_demand`, CO2 consumed over demand). Its numerator is EIA's CO2 generated plus imported less exported, and its denominator EIA's demand; neither is a generation series, so the join keeps EIA's rows on both sides. Its fall across the date (201 to 115 kgCO2/MWh in session 73's periods) was partly the reporting change. Since session 30078 its CO2 in the days before the join is rebuilt too ("The rebuild", below).
- **In the daily run from session 82:** `caiso_fuel_supply` is pulled each day (the last three Pacific days, merged), `carbon_intensity.py` no longer writes California's `intensity_generation` from the join, and `caiso_join.py --apply` writes it. `cost_of_power.py` builds `cost_of_power_carbon`'s California figure the same way.
- **Not built yet: the mix pages.** `/mix`, `/grid` and the California grid page still read EIA-930's generation by fuel for California. Their sentence says that plainly. Switching them needs `caiso_fuel_supply` in the daily run and in the live set.

## What changed

EIA-930 is the hourly report each balancing authority sends the US Energy Information Administration. For the California ISO (`CISO`), from the hour starting 2025-12-16 08:00 UTC (midnight Pacific, the start of CAISO's operating day):

- **A geothermal series appears** (`GEO`), about 17.5 GWh a day. EIA's CISO data had none before.
- **Natural gas falls by more than the geothermal amount.** Daily means: 251.7 GWh before (2025-06-02 to 2025-12-15), 118.3 GWh after (2025-12-16 to 2026-09-29).
- **Total net generation falls**, and stays the sum of the fuels: 554.1 GWh a day before, 454.3 after.
- **Demand and interchange do not step** with it. So EIA's own balance for California (demand less net generation less net imports) was within about 1 percent of demand before (4.7 GWh a day) and is about 12 percent after (80.7 GWh a day). EIA defines a BA's demand as its metered net generation less its net interchange, so after the break California's reported figures no longer satisfy that identity.

## CAISO's own figures

CAISO publishes its supply by fuel source every five minutes (Today's Outlook). The ERW pulled it hourly from 2025-06-01 (`caiso_fuel_supply`, 151,320 rows) to set beside EIA's. Daily means, GWh (UTC days):

| | EIA, before | CAISO, before | EIA, after | CAISO, after |
|---|---|---|---|---|
| Natural gas | 251.7 | 178.3 | 118.3 | 119.1 |
| Geothermal | (none) | 17.8 | 17.4 | 17.6 |
| Large and small hydro | 56.6 | 56.7 | 59.1 | 59.4 |
| Nuclear | 49.0 | 49.1 | 53.5 | 53.8 |
| Solar | 149.4 | 172.2 | 150.6 | 172.7 |
| Wind | 51.7 | 56.7 | 60.5 | 76.6 |
| Generation, all sources (CAISO: imports excluded) | 554.1 | 534.2 | 454.3 | 501.3 |
| Net imports | 97.2 | 84.2 | 111.0 | 97.6 |

Read across the break: **after 2025-12-16, EIA's gas and geothermal equal CAISO's own to within 1 percent; before it, EIA's "natural gas" was about 73 GWh a day above CAISO's**, of which about 18 is the geothermal that was then not separated. Solar runs about 22 GWh a day below CAISO's own on both sides of the break: a standing difference, not this break.

## When it began, and what the extra gas was (added 22 December 2026)

The step of 16 December 2025 is the end of a fault, not its start. EIA's half-year files, set hour by hour beside CAISO's own supply by fuel, show three periods:

| Period | EIA's gas less CAISO's gas, mean MW |
|---|---|
| July to November 2023 | within 20 MW in July to October, 238 MW below in November |
| 2024 | 2,235 MW above |
| 2025, to 15 December | about 2,900 MW above |
| January to June 2026 | within 53 MW in every month |

- **It began on 12 December 2023** (10 December is high as well, 11 December is not), and ended in the hour starting 2025-12-16 08:00 UTC.
- **What the extra gas was.** Two things that burn no gas account for nearly all of it, on average: CAISO's geothermal, biomass and biogas (1,200 MW in 2024, 1,119 in 2025) and the power its batteries took in to charge (1,078 MW in 2024, 1,629 in 2025). Together they are 2,278 of 2,235 MW in 2024 and 2,748 of 2,913 in 2025. In hours when the batteries were not charging, the extra gas was 1,025 and 1,060 MW, close to the geothermal and biomass alone.
- **By the hour the match is looser:** the sum misses the extra gas by 540 MW on average in 2024 and 614 in 2025, more in sunny hours. EIA's solar, wind and water series also run an hour late in that period, as said below.
- **What it does to the CO2.** EIA estimates CO2 as generation times a factor (0.4051 tCO2 per MWh of gas), so it counted CO2 for power that came from geothermal plants and for charging. That is about 7.8 million tons too much in 2024 (30 percent over CAISO's gas) and 9.8 million in 2025 to the break (46 percent).
- **This is read from the numbers.** EIA has not said it, in the files read.
- **Before 12 December 2023 the rate is not mended (chain 1010, 29 December 2026).** The rate of generation before 12 December 2023 is not mended: it reads too high, so the fall at that date is not real. Every page that says the rate was rebuilt says this after it.
  - **Why it reads too high.** To 11 December 2023 the rate is EIA's CO2 over EIA's own generation; from 12 December it is over CAISO's own supply. EIA's generation for California stood about 2,000 MW under CAISO's own before that day (1,971 MW on average from January 2021, 2,121 from June 2022, 2,222 over the last year), and about 530 MW under it in the 20 days after.
  - **By how much.** Set over CAISO's own generation, the rate before that day would be lower. EIA's is higher by 10.4 percent over the year to 11 December 2023, by 9.8 percent over June 2022 to 11 December 2023 and by 10.1 percent over January 2021 to 11 December 2023; from 6.0 to 13.7 percent by the month.
  - **At the date.** 244.3 kg CO2 per MWh on 1 to 11 December 2023 as held, 221.5 over CAISO's own generation, and 222.7 on 12 to 31 December 2023 as rebuilt. The held series steps down by about 22 kg at the date; on one footing it does not move.
  - **The gas is not the cause before that day.** EIA's gas is CAISO's own to within half a percent over each of those spans, and to within 1 percent in every month from January 2021 at least. The rate of demand has no such step: it is over EIA's demand on both sides.
  - **Not reproduced, and so not on the pages.** The review that asked for this sentence put the same fault in EIA's file from about June 2022, and the size at about 12 percent. Neither was reproduced: EIA's gas matches CAISO's to 11 December 2023 and the gap in generation is no wider from June 2022 than before, and the size is as given above. The pages print no percent.

## The rebuild (session 30078, 22 December 2026)

Samuel's ruling of 22 December 2026: California's CO2 rate is rebuilt for 12 December 2023 to 15 December 2025, and the pages say that the figure is the ERW's own computation. It covers the 17,640 hours from **2023-12-12T08:00:00Z** (midnight Pacific; `REBUILT_FROM` in `warehouse/derived/caiso_join.py`) to the join. No figure of it is one EIA printed.

For each hour, with EIA's hours set right first ("The late hours", below):

| Quantity | How it is made |
|---|---|
| CO2 generated | EIA's CO2 generated, less EIA's CO2 for natural gas, plus CAISO's own gas MWh x 0.4051 tCO2 per MWh (EIA's own factor for gas) |
| CO2 consumed | that, plus EIA's CO2 imported, less EIA's CO2 exported, scaled as the pool it is drawn from (generated plus imported) changed |
| `intensity_generation` | CO2 generated over CAISO's own net generation |
| `intensity_demand` | CO2 consumed over EIA's demand |

- **EIA's identity holds.** CO2 consumed is generated plus imported less exported, exactly, in each of the 72,360 hours of EIA's file for California. So the rebuilt consumed figure keeps EIA's own arithmetic and changes one input.
- **CAISO's hours** are in `warehouse/metadata/caiso_gas_window.csv`, from CAISO's supply by fuel (`caiso_fuel_supply_history`): 17,424 of the 17,640. An hour CAISO's file does not hold whole is left out, never EIA's and never filled, so a day short of an hour and its month have no figure. The monthly table's "over held hours" rows still give a month with at least 90 percent of its hours.
- **What it does**, kg CO2 per MWh, as held on 22 December 2026 and as rebuilt:

| Month | Of generation, before | Of generation, rebuilt | Of demand, before | Of demand, rebuilt |
|---|---|---|---|---|
| February 2024 | 198.1 | 160.4 | 215.0 | 186.8 |
| July 2024 | 202.8 | 170.1 | 210.1 | 180.4 |
| December 2024 | 221.0 | 177.3 | 236.8 | 201.4 |
| May 2025 | 138.1 | 79.6 | 152.3 | 100.7 |
| August 2025 | 195.2 | 152.2 | 205.4 | 164.1 |

- **Outside those hours nothing moved.** The builder before and after the change, on the same files, gives the same rows for California in every period outside the window: 86,627 hourly, 3,588 daily and 321 monthly.
- **Which rows.** The rebuilt rows carry the source `erw:carbon_intensity_caiso`. The UTC day 2023-12-12 and the month 2023-12 of `intensity_generation` divide by two generation series and are not written; `intensity_demand` has one denominator throughout and keeps them, marked.
- **What stays wrong in EIA's own tables.** `eia930_all_emissions` and the tables of California's generation by fuel are EIA's rows as EIA prints them: their natural gas and its CO2 still read too high in those days.
- **How good it is.** The factor is EIA's average for California's gas, so which plant ran does not enter, as in EIA's own estimate. EIA's CO2 for imports is EIA's estimate and was not checked here.

## What the evidence supports, and no more

- **A reporting change on 2025-12-16, not a change in the grid.** The step is in one hour, in the fuel categories, with demand and interchange unmoved.
- **The same day, EIA's fuel categories changed elsewhere too.** ERCOT's "unknown energy storage" (`UES`) series ends on 2025-12-15. That suggests a change in EIA-930's categories, not one California made alone; EIA states none in the workbook's notes. EIA's known-issues page answered HTTP 403 to a plain request on 2026-10-03 and was not read.
- **From the break, EIA's California generation by fuel matches CAISO's own; its total no longer balances EIA's demand.** About 55 to 80 GWh a day that EIA's demand still counts is in no fuel. Before the break it was in EIA's "natural gas", above CAISO's own figure.
- **Not settled in October by these data** (answered above, from CAISO's own batteries, geothermal and biomass): what that generation is. It could be resources CAISO's own fuel mix does not show, or a definition of demand that changed less than generation did.

## Other grids

The same checks on the other six ISOs, October 2024 to September 2026: no break of this kind. Monthly balance residual as a share of demand:

- ERCOT, ISO-NE and NYISO: 0.
- MISO: a steady -1.7 to -2.9 percent throughout.
- SPP: within 1 percent.
- **PJM: -1 to -5.4 percent since May 2025**, varying month to month rather than one step. Smaller, and flagged here.

## Figures affected

See `archive/sessions/SESSION_73_REPORT.md`, "The audit", for the list of tables and pages and the size of each effect. In short:

- California's carbon intensity of generation (EIA's CO2 over EIA's generation) was 188 kg/MWh before the break against 139 on CAISO's own generation (EIA's own gas emission factor applied to CAISO's gas), and 110 against 101 after. EIA's figure ran about 49 kg/MWh high before and about 9 high after. A comparison across 2025-12-16 overstates the fall, and EIA's consumed intensity (201 to 115 kg/MWh) moves with it.
- The import share measured as demand less net generation reads about 12 points high from the break.

## The late hours: 1 November 2023 to 2 December 2025 (session 82)

Session 80 saw that California's average day from EIA-930 sat one hour later than CAISO's own. Session 82 found where and corrected it.

**What is wrong.** In EIA's CISO workbook, every hourly value from the row whose "UTC time" (the hour's end) is 2023-11-01T00:00 to the row whose UTC time is 2025-12-02T23:00 belongs to the hour before the one it is stamped with. Before and after, the stamps are right.

**The evidence** (`warehouse/analysis/caiso_hour_offset.py`; the workbook as EIA serves it and `caiso_fuel_supply`):

- **Against CAISO's own 5-minute data, day by day.** EIA's solar matches CAISO's best at a shift of one hour on each of the 182 days from 2025-06-02 to 2025-12-02 (correlation about 0.9997 by month at one hour, 0.93 to 0.95 at none), and at no shift on each of the 298 days from 2025-12-03 to 2026-10-02. Wind agrees. Before June 2025 CAISO's data is not held.
- **Against the sun.** The clock time of solar's centre of mass, day by day through the whole workbook, in Pacific standard time: about 11.9 when the stamps are right (2026: 11.65 to 12.07 by month). It steps one hour later between 30 October and 1 November 2023 (11.56, then 12.58), sits between 12.5 and 13.0 in every month from November 2023 to November 2025, and steps back on 3 December 2025. Texas's stays where it was throughout.
- **The afternoon of 31 October 2023** shows the start: the morning ramp is the day before's, the evening tail runs an hour past sunset.
- **It is in EIA's values, not in the ERW's reading.** The workbook's "Local time" and "UTC time" columns differ by Pacific time's own offset in every month (7 hours in summer, 8 in winter), on both sides of both dates. The same reading is right for Texas and for California after 2 December 2025.

**What is not known:** why. Both changes fall on a UTC day boundary of EIA's stamps, which suggests how the hours were labelled when they were submitted or loaded, not a change in the grid. EIA's workbook states none.

**Also seen, and not corrected:** from July 2018 to mid-June 2022 the same measure sits about half an hour early (11.0 to 11.45), with a step of about 0.7 hours on 15 June 2022. That is not a whole hour and there is no second source to check it against, so nothing is done about it.

**The correction** (`caiso_join.true_hours`, the bounds `LATE_FROM` and `LATE_TO`): a California hour in that period is read one hour earlier. The first late row would land on an hour that already holds its own value and is dropped; the hour 2025-12-02T22:00Z is then empty and is not filled. It is applied where California's EIA hours are set against a clock or a price:

| Reader | Table | What changes |
|---|---|---|
| `warehouse/derived/cost_of_power.py` | `cost_of_power_monthly`, `cost_of_power_carbon` | California's load weights, November 2023 to December 2025 |

**Not corrected, and why:** `eia930_all_emissions` keeps EIA's stamps for those months (the carbon tables, which kept them too at first, now read California's hours of that period one hour earlier). They are EIA's rows as EIA dates them, and each intensity is a ratio within one EIA row, so its value does not change; only its hour is one late. Daily and monthly sums by Eastern or UTC day (`ba_supply_monthly`, `ai_power_regions`, `event_window_daily`) move by one hour at a day's edge and were left.

### The late hours by column (chain 1010, 29 December 2026)

Session 82 measured generation, and the section above speaks of "every hourly value". The columns do not move together. EIA's demand for California sits one hour late on 14 June 2022 and from 16 June 2022 to 2 December 2025. Generation sits one hour late from 1 November 2023 to 2 December 2025. The demand forecast and total interchange are on time throughout.

Measured on EIA's six-month files as the warehouse holds them, Pacific day by Pacific day: the shift, of two hours either way, at which a day of EIA's column correlates best with CAISO's own figure for the same hours.

| EIA's column | Against | Days | Result |
|---|---|---|---|
| Demand | CAISO's own hourly load (held from 17 September 2021) | 17 September 2021 to 13 June 2022 | on time on 269 of 270 days (23 March 2022 one hour late) |
| | | 14 and 15 June 2022 | one hour late on the 14th, on time on the 15th |
| | | 16 June 2022 to 2 December 2025 | one hour late on 1,262 of 1,265 days (the other three are 1 November 2024, 8 March 2025 and 1 November 2025) |
| | | 3 December 2025 to 20 December 2026 | on time on 380 of 382 days |
| Solar | CAISO's own solar | 16 June 2022 to 31 October 2023 | on time on 497 of 497 days |
| | | 1 November 2023 to 1 December 2025 | one hour late on 733 of 733 days |
| | | 3 December 2025 to 20 December 2026 | on time on 370 of 370 days |
| Total interchange | CAISO's imports, sign turned | July 2018 to 13 June 2022 | on time on 1,344 of 1,344 days |
| | | 14 June 2022 to 31 October 2023 | on time on 498 of 499 days |
| | | 1 November 2023 to 2 December 2025 | on time on 641 of 644 days |
| | | 3 December 2025 to 20 December 2026 | on time on 362 of 368 days |

In percent: EIA's demand stamped an hour misses CAISO's load of the hour before by 1.06 percent on average from 16 June 2022 to 31 October 2023 and by 0.45 percent from 1 November 2023 to 2 December 2025, and CAISO's load of the same hour by 4.17 and 3.48 percent; before June 2022 and after 2 December 2025 it is the same hour that fits (1.13 and 0.21 percent). The demand forecast is not a measurement, so a day's best match is loose; over each of the four periods it misses CAISO's own load least at the same hour (2.73, 3.77, 6.32 and 9.31 percent, against 3.91 to 10.69 percent an hour either side), so it does not step when the demand does.

Two things follow. The correction above moves the hours of November 2023 to December 2025 for whatever it is given, so the demand of 14 June 2022 to 31 October 2023 is not set back in any table, and the tables behind the regions' files, the forecast error, the conditions page and the ERW forecast read California's demand as EIA stamps it. The mend is by column (demand from the hour starting 2022-06-16T07:00Z and the day 14 June 2022; generation and its CO2 from the bound above; the forecast and interchange never) and waits for a rebuild. And the earlier years: by the same measure EIA's solar sits one hour early on 1,335 of the 1,344 days from July 2018 to 13 June 2022, where session 82's centre of mass read about half an hour. That is seen and not corrected, and whether it is a fault of the stamps is not settled. The register's entry says all of this.

## The ruling

For California from 2025-12-16, CAISO's own supply by fuel source (`caiso_fuel_supply`) is the source for generation, generation mix and the generation side of the carbon figures, with EIA-930 kept for interchange. EIA-930 stays before the break, and the join is stated on every page that crosses it. Session 73 recommended this; Samuel ruled for it; "The join" above is how session 78 built it.
