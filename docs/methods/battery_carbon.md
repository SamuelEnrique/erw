# The CO2 a modeled battery moves (chain 820, session 15001)

The battery tab (`/cost-of-power/battery`) shows, in the internal view, one row under "Is it worth building?": the metric tons of CO2 the modeled battery avoids (a positive figure) or adds (a negative one) over the page's last twelve months, for scenario A and scenario B, with B less A under B. This note is the method, its checks and its limits.

## 1. What is computed

For each hour of every day the battery model solves (warehouse/derived/battery_stack.py, `solve_day`, the dispatch that sets every dollar on the page):

    kg avoided in the hour = discharge (MWh) x intensity of that hour - charge (MWh) x intensity of that hour

summed over the last twelve months, per MW of rated power, and multiplied by the battery's MW on the page. Charge is energy drawn from the grid; discharge is energy delivered to it. Round-trip losses therefore add carbon, and shifting energy from clean hours to dirty ones avoids it.

- **The energy left at a day's end (session 15005, the laptop's row FW16).** Each day of the model starts empty and has no rule for its end, so energy can be left stored at midnight, and the next day charges again. The revenue note already says this energy is lost. A real battery would keep it, so counting the carbon of charging it afresh every day is the day boundary's, not the battery's. Each day, the charge still stored at its end is therefore left out of that day's charge: in grid MWh it is the state of charge at the day's end over the charging efficiency (`soc = cumsum(eta x charge - discharge / eta)`, `eta` the square root of the round trip), at the day's average intensity while charging. Which hours that energy came from is not known; the average is the neutral choice. The file gives the MWh and tons left out for each step (`mwh_left_per_mw`, `t_left_per_mw`).

  | ERCOT, 4 hours, perfect foresight | MWh per MW left at the days' ends | t per MW left out of the charge | t avoided per MW, then | t avoided per MW, now |
  |---|---:|---:|---:|---:|
  | 86 percent, 1 cycle (the default) | 7.93 | 2.18 | 45.0214 | 47.2056 |
  | 86 percent, 0.5 cycles | 158.86 | 36.45 | -11.08 | 25.3661 |
  | 89 percent, 0.5 cycles | 157.98 | 36.42 | -3.72 | 32.6959 |
  | 86 percent, 2 cycles | 3.16 | 1.02 | | 39.8654 |

  At half a cycle a day the cap binds on discharge, so the battery holds energy behind its reserves all day and leaves it at midnight; the sign of that step was the day boundary's.

  **What the energy left is (the laptop's row FW21).** Each solved day of worked record 1's twelve months was read again from the model's own solution (`warehouse/derived/battery_carbon_dayend.py`, 2-hour battery, perfect foresight, 86 percent, one cycle; stored MWh per MW, all 364 days solved). A day's leftover is "reserve" when it is no more than the energy that the upward reserves awarded in the day's last hour must hold, and "negative price" when it is no more than the charge bought that day in hours of negative price:

  | Priced at | MWh per MW left | backing the last hour's upward reserves | charge bought at a negative price | neither |
  |---|---:|---:|---:|---:|
  | HB_HUBAVG | 11.14 | 100 percent (18 days) | 0 | 0 |
  | HB_HOUSTON | 9.23 | 100 percent (16 days) | 0 | 0 |
  | HB_WEST | 72.78 | 67.8 percent (53 days) | 26.7 percent (10 days) | 5.5 percent (2 days) |

  Energy held to back a reserve at midnight would be kept by a real battery into the next day, whose first hours hold the same reserve; the rule fits it. West's charge bought at a negative price (1,055 negative hours in the twelve months, against 136 at Houston) is energy the battery is paid to take beyond what one cycle lets it sell; a real battery would keep it, and could not then take as much the next day. The dollars of the model keep that payment and the next day's charge, as its revenue note says. So worked record 1 gives its tons both ways: with the rule (West 2,473 t, Houston 791 t for 100 MW) and with the charge left at a day's end counted (680 t and 501 t, over the same 359 days). The dollars of the half-cycle step buy the same energy again each day (`battery_scenario_steps.py`); their cost in dollars is not estimated here.

- **Intensity.** `carbon_intensity_hourly`, variable `intensity_demand`: EIA's CO2 emissions consumed in the balancing authority (generated plus imported minus exported) over EIA's demand, kg CO2 per MWh, from the EIA-930 workbooks ([emissions method](emissions.md)). ERCOT's hub is in balancing authority ERCO, CAISO's SP15 hub in CISO. The consumed rate, not the generated one, because a battery charging from the grid draws the grid's consumed mix, imports included.
- **Average, not marginal.** This is the average rate of the grid in each hour. The generator that really answers a battery's charge or discharge (the marginal unit) can be much cleaner or dirtier than the average. The warehouse holds no marginal emission rates yet, and the page says so in the row's hover tip.
- **The dispatch.** The same days, hours and solution as the dollars: `warehouse/derived/battery_carbon.py` calls the model's own `solve_day` at each step of round-trip efficiency (86, 89, 92 percent) and cycles a day (0.5, 1, 1.5, 2) the page offers, through `battery_scenario_steps.solve`. It refuses to write unless the default step reproduces `battery_stack_monthly`, month by month, to half a cent per MW, with the same count of solved days.
- **Reserves.** Reserve awards move no energy in the model (they are paid and never called), so they move no carbon here either.

## 2. Days left out

EIA's workbooks leave some whole days incomplete, and `carbon_intensity_hourly` writes no hour of a day whose 24 hours are not all held. In the last twelve months as built on 10 December 2026, ERCO lacks 3 to 6 December 2025 and CISO lacks 16 days.

A day on which the battery charges or discharges in an hour with no intensity is left out of the carbon sums whole, charge and discharge together, so no day counts one without the other. The cell then reads "over N of M days" and names the days left out. Nothing is filled and nothing is scaled up for the days left out: the figure is the sum over the days kept. An hour in which the battery is idle needs no intensity.

The chain file asked for no figure at all for a year with a gap. Read strictly, that would have left every case empty, because every grid's year holds a day EIA left incomplete. Leaving the days out and naming them is a decision made without Samuel and written down as one; `STRICT = True` in the builder restores the strict rule, under which every cell reads "not held".

## 3. Files

- `site/data/battery_carbon.json`: every grid (ERCOT, CAISO), strategy and duration, every step, by month (charged and discharged MWh, kg each way, days kept and left out) and summed (`summary`), per MW. Built by `warehouse/derived/battery_carbon.py`.
- `site/public/battery/erw_2026_battery_carbon.csv`: the page's default case (ERCOT, 4 hours, perfect foresight, 86 percent, one cycle) hour by hour, with the intensity of each hour and a `day_left_out` flag.
- `site/public/battery/erw_2026_battery_carbon_replication.py` and `.do`: rebuild the default case's tons from that CSV.
- `site/lib/battery/carbon.ts`: the page's reader. A case is used only when its months are the page's own last twelve; a window of price years chosen on the page shows "computed for the last twelve months only".

## 4. Checks (10 December 2026)

**The replication.** The Python mirror, run on the CSV, prints 364 days solved, 359 kept, 5 left out; charged 1,528.6246 MWh per MW at 261.28 kg per MWh and discharged 1,307.7937 MWh per MW at 339.82 kg per MWh; 7.9343 MWh per MW still stored at the days' ends (2.1842 t left out of the charge); 47.2056 t CO2 avoided per MW, which is the JSON's figure and, for 100 MW, the page's 4,721 t. (Before session 15005's day-end rule: 45.0214 t per MW, 4,502 t.)

**One day by hand, from the two tables.** ERCOT, 20 August 2026 (local day; 05:00 UTC on the 20th to 04:00 UTC on the 21st), default case. The dispatch is the model's (the CSV); the intensity was read again, independently, from `carbon_intensity_hourly` (`runs/c820/handday.py`). The hours the battery moves energy:

| hour (UTC) | charge MWh | discharge MWh | intensity kg/MWh | kg avoided |
|---|---:|---:|---:|---:|
| 07:00 | 0.581395 | 0 | 343.8511 | -199.913 |
| 09:00 | 1 | 0 | 340.9622 | -340.962 |
| 13:00 | 1 | 0 | 310.9560 | -310.956 |
| 14:00 | 1 | 0 | 256.2332 | -256.233 |
| 15:00 | 0.231916 | 0 | 248.3075 | -57.586 |
| 22:00 | 0.5 | 0 | 288.9412 | -144.471 |
| 23:00 | 0 | 0.396947 | 315.9769 | 125.426 |
| 00:00 | 0 | 1 | 354.7518 | 354.752 |
| 01:00 | 0 | 0.5625 | 367.7119 | 206.838 |
| 02:00 | 0 | 0.75 | 381.9166 | 286.437 |
| 04:00 | 0 | 1 | 384.9867 | 384.987 |

Sum: 48.318 kg per MW, 4.832 t for 100 MW. Charged 4.313 MWh at a mean of 304 kg per MWh (1,310.1 kg), discharged 3.709 MWh at a mean of 366 (1,358.4 kg): the evening's dirtier hours outweigh the 14 percent lost in the round trip. The day ends empty (stored at its end: 0.9274 x 4.313 less 3.709 / 0.9274, nil to the third decimal), so the day-end rule leaves nothing out. The day is one of the 359 days whose sum is the page's 4,721 t; the replication sums every one of them.

**Against a published study.** WattTime, "Measuring the Carbon Impact of Battery Energy Storage Systems", November 2025 (https://watttime.org/wp-content/uploads/2025/11/WattTime-Analysis-MeasuringTheCarbonImpactOfBatteryEnergyStorageSystems-202511-vFinal.pdf, read 10 December 2026). Its "BESS 3" is a 75 MW, 300 MWh battery at Victorville, California (CAISO), modeled over 2024 with perfect foresight to maximize energy-arbitrage revenue. It avoids 7,981 t CO2 at combined-margin (marginal) rates, about 106 t per MW a year, and adds 1,387 t at CAISO's hourly average rate (about 18 t per MW a year), its "Hourly Scope 2 (AOER)" measure.

The ERW's nearest case, CAISO at SP15, 4 hours, perfect foresight, December 2025 to November 2026, avoids 34.4 t per MW over 340 of 364 days at CISO's hourly average consumed rate (33.9 before the day-end rule). So it has the sign of WattTime's marginal figure, at a third of its size, and the opposite sign to its average-rate figure. The two lines of why:

1. Not the losses (the laptop's row FW28 corrected this line, which said they weighed more in the study). The two batteries move nearly the same energy with the same losses: the study's charges 125,373 MWh and discharges 107,228 (its page 17), 0.855 out for one in and 1.14 full charges a day; the ERW's, 1,383.0 MWh per MW charged and 1,183.2 discharged over the 340 days kept, 0.856 out for one in and 1.02 full charges a day (1.19 at the two-cycle step, where it still avoids 32.1 t per MW).
2. The sign is in the rates. With 0.856 out for one in, a battery avoids carbon at the average rate only if the rate in its discharge hours is more than 1.169 times the rate in its charge hours. In the ERW's case the ratio is 1.45 (148.4 kg per MWh at discharge, 102.4 at charge: EIA's consumed intensity of the CISO balancing authority, imports included, December 2025 to November 2026). The study's net at its average rate is an addition of carbon, so its ratio is under its own break-even of 1.169; it does not print its average rates for this run. Its rate is its own CAISO series for 2024. Whether the gap is the year or the series is not known: the live set holds CISO's intensity from October 2025 only, so 2024 cannot be computed on EIA's series here.

Marginal rates, which WattTime's headline uses, are the measure a decision should rest on. The ERW did not hold them when this section was written; since chain 840 it holds EPA AVERT's (section 7).

## 5. What the figure is not

- Not a marginal or consequential estimate (section 1). The study above shows that the choice of rate can change the sign; section 7 gives the marginal figure beside it.
- Not the battery's node: the intensity is the whole balancing authority's, as the dollars are the hub's.
- Not savings, and not a forecast. It is what this dispatch, against this grid's average hours, moved over twelve past months.

## 6. The generator tab (chain 820, session 15005)

The same row on `/cost-of-power/seller`, in the internal view only, for solar and wind (a battery's row is the battery tab's; a peaker's would need its fuel burn, not held here). Code `warehouse/derived/generator_carbon.py`, file `site/data/seller/carbon.json`, row in `site/app/cost-of-power/seller/SellerScenarios.tsx`.

- **What is computed.** The tab's model gives a MW of solar or wind its balancing authority's whole fleet output that hour over the fleet's nameplate that month (EIA-930 Adjusted SUN and WND generation, EIA-860M generators: `warehouse/derived/merchant_revenue.py`). For each hour of the page's last twelve months: output (MWh per MW) times the grid's intensity that hour (`carbon_intensity_hourly`, `intensity_demand`), summed, in metric tons per MW, times the plant's MW on the page.
- **What it is.** The CO2 the grid's average MWh carried in the hours the plant produced. It is not the CO2 the plant displaces, which would need a marginal rate the warehouse does not hold.
- **A and B.** The scenarios differ in money (financing, contract, credits, tax), never in output, so the tons are the same and B less A is 0 t.
- **Days left out.** A day with output in an hour with no intensity is left out whole and named, as in section 2: 4 days for ERCOT, 20 for CAISO.
- **The hours are the model's.** Before writing, the builder sums each month's output per MW and refuses unless it equals `merchant_snapshot.json`'s `energy_per_mw` for that month to the fourth decimal.

Built 10 December 2026 for November 2025 to October 2026:

| Grid, fuel | MWh per MW | t CO2 per MW | kg per MWh, output-weighted | The grid's plain mean, kg per MWh |
|---|---|---|---|---|
| ERCOT solar | 2,538.3 | 620.6 | 246.1 | 304.3 |
| ERCOT wind | 3,015.6 | 867.3 | 290.5 | 304.3 |
| CAISO solar | 2,046.3 | 164.5 | 84.0 | 138.4 |
| CAISO wind | 2,422.4 | 291.6 | 125.4 | 138.4 |

Check it. The output-weighted rate times the MWh counted (the days left out removed) over 1,000 is the tons: ERCOT solar 246.1118 times 2,521.6303 over 1,000 is 620.60 t per MW. Each fleet's rate lies below its grid's plain mean over the same months (the mean of every hour's intensity, 8,664 hours for ERCOT and 8,448 for CAISO), as hours with wind or sun carry less gas and coal in the mix.

## 7. The marginal rate (chain 840, sessions 15801 and 15802)

Sections 1 to 6 use the grid's average rate in each hour. Since 10 December 2026 each figure has a second one beside it at the marginal rate, in the internal view only. The average rows are unchanged; which row leads is Samuel's ruling.

**Which figure a decision should rest on, and why the two can differ in sign.** A decision to build a battery, place a load or build a plant asks what changes on the grid because of it. That is the marginal figure: the CO2 of the generators that run more or less because the battery charges, discharges or the load draws. The average figure answers another question: what share of the grid's emissions the energy moved or used carries. A battery's figure is the difference of two nearly equal sums, the CO2 of what it discharges less the CO2 of what it charges, so its sign rests on how far the rate in its discharge hours exceeds the rate in its charge hours. With 0.856 MWh out for each MWh in (the default case: 1,307.79 over 1,528.62 MWh per MW), a battery avoids CO2 only if that ratio is above 1.169. The grid's average rate swings widely between hours (sun at midday, gas in the evening), so the ratio is high: 1.30 in ERCOT's default case (339.82 against 261.28 kg/MWh). The marginal rate barely swings, because a gas unit answers a change in load in nearly every hour: 1.025 (565.87 against 551.91). The losses then decide the sign.

**The rate.** `epa_avert_marginal_co2_hourly` ([method](avert_marginal.md)): EPA AVERT's displacement on its 2023 regional data files, `avert:texas` for ERCOT and `avert:california` for CAISO, checked against EPA's published rate to within 0.2 percent. The pages use the mean of 2023's hours with the same month and local standard hour (288 rates a region, each the mean of 28 to 31 hours), given to every hour of the pages' months with that month and hour. This is coarser than the dispatch, and each page's hover says so. **The same days**: an hour with no average rate gets no marginal rate, so both figures run over the same days, and their difference is the rate's alone.

**Code and files.** `warehouse/derived/battery_carbon_marginal.py` runs `battery_carbon.py`'s own `build_case` with the marginal reader (it changes no line of that file) and writes `site/data/battery_carbon_marginal.json` and `site/public/battery/erw_2026_battery_carbon_marginal.csv`, the default case's hours with both rates; `erw_2026_battery_carbon_marginal_replication.py` and `.do` print both figures from it. It runs on the data machine each day after the average row (`dm_battery_carbon_marginal`). `warehouse/derived/generator_carbon_marginal.py` does the same for the generator tab (`site/data/seller/carbon_marginal.json`), and the worked records are built again with the marginal reader (`site/data/decisions/worked_marginal.json`; `decision_records.py`'s check against the tab's file passes at this rate too: -52.5781 t per MW over 360 days at the hub average).

**One day by hand** (`runs/c840/handday.py`, the rate recomputed from the table with the csv module): ERCOT, 20 August 2026, the default case, the hours of the table in section 4 above. Every hour's rate matches the file's to four decimals (for example 01:00 UTC: August, 19:00 standard time, 603.0496 kg/MWh). Charged 4.3133 MWh at 2,614.90 kg, discharged 3.7094 MWh at 2,171.80 kg, nothing left at the day's end: -443.10 kg per MW, 44,310 kg added for 100 MW, where the average rate gives 48.318 kg per MW avoided.

**The default case and the battery's other cases**, per MW over the same days (positive: avoided; negative: added):

| Case | Average rate | Marginal rate |
|---|---:|---:|
| ERCOT, 4 hours, foresight (the default), 359 of 364 days | 47.2056 t | -99.4235 t |
| ERCOT, 2 hours, foresight | 21.5344 t | -52.5781 t |
| ERCOT, 8 hours, foresight | 48.3897 t | -175.9816 t |
| CAISO, 4 hours, foresight | 34.3723 t (340 days) | -60.6700 t (339 days) |

The CAISO rows were built at different hours of 10 December from the intensity series of their day and differ by one day; the daily step builds both together.

**Against the published studies.**

- Hittinger and Azevedo, "Bulk energy storage increases United States electricity system emissions", *Environmental Science & Technology* 49(5), 2015, as reported by Rochester Institute of Technology on 6 March 2015 (https://www.rit.edu/news/researchers-release-findings-energy-storage, read 10 December 2026; the paper's full text was not read): at marginal rates estimated from EPA's hourly emissions data, at 20 US locations over two years, storage added on average 260 kg CO2 per MWh it delivered, at about 75 percent efficiency and with coal often charging at night. The paper's abstract (Europe PMC, https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1021/es505027p, read 11 December 2026) gives the range behind that average: "ranging from 104 to 407 kg/MWh of delivered energy depending on location, storage operation mode, and assumptions regarding carbon intensity", across 20 eGRID subregions; it does not state the efficiency. The ERW's default case at AVERT's rate adds 76.0 kg per MWh delivered (99.4235 t over 1,307.79 MWh per MW); CAISO's 4-hour case 51.5 kg. The same sign, at under a third of the reported average and below the bottom of the abstract's range: a round trip of 86 percent, not 75, and gas, not coal, at the margin in most hours of 2023.
- WattTime, November 2025 (section 4): its CAISO battery avoids 7,981 t at its marginal rates, 74.4 kg per MWh delivered. The opposite sign to the ERW's CAISO figure at AVERT's rate. WattTime's marginal rates see the hours in which curtailed solar or wind is on the margin, with rates near zero; AVERT models fossil units only and gives those hours a gas unit's rate. A battery that charges in curtailment hours therefore looks clean on WattTime's series and not on AVERT's. California curtailed at least 50 MWh in 3,180 hours of January to November 2026. The ERW's marginal figure for CAISO is thus the figure of a series that cannot see curtailment, and is said to be so on the page.

**The generator tab at the marginal rate**, per MW, November 2025 to October 2026, the same MWh and days as section 6, with EPA's own published 2023 rate for the resource's shape beside it:

| Grid, fuel | Average rate | Marginal rate (hour of day and month) | EPA's published rate, the same MWh |
|---|---:|---:|---:|
| ERCOT solar | 620.6 t (246.1 kg/MWh) | 1,430.7 t (567.4 kg/MWh) | 1,424.2 t (564.8, utility PV) |
| ERCOT wind | 867.3 t (290.5) | 1,659.0 t (555.7) | 1,657.6 t (555.2, onshore wind) |
| CAISO solar | 164.5 t (84.0) | 836.7 t (427.0) | 843.8 t (430.6, utility PV) |
| CAISO wind | 291.6 t (125.4) | 1,000.8 t (430.3) | 998.4 t (429.3, onshore wind) |

The average row is the CO2 the grid's average MWh carried in the plant's hours; the marginal row is the CO2 its output displaces, which section 6 said the warehouse could not give. The two marginal columns differ only in how 2023's hours are weighed (the model's output against AVERT's own profiles): within 0.8 percent.

**The worked records at the marginal rate** (`/internal/decisions`), over the same hours as their average figures:

| Record | Average rate | Marginal rate |
|---|---|---|
| 1. 100 MW, 2-hour battery: HB_WEST, HB_HOUSTON | 2,473 t and 791 t avoided | 5,392 t and 4,995 t added |
| 2. 300 MW flat load: ERCOT, CAISO | 759,364 t and 344,358 t; B less A -415,005 t | 1,398,897 t and 1,074,772 t; B less A -324,124 t |
| 3. 50 MW in curtailment hours against flat, CAISO | 11,732 t against 19,790 t; B less A +8,058 t | 65,865 t against 65,991 t; B less A +126 t |
| 4. 300 MW: ERCOT grid against an on-site aeroderivative | 790,891 t against 1,299,186 t; B less A +508,296 t | 1,448,710 t against 1,299,186 t; B less A -149,524 t |

Signs that turn: record 1 (both hubs) and record 4. Record 3 keeps its sign and loses 98 percent of its size, for the reason given under WattTime above: AVERT cannot see that curtailment hours are clean at the margin. Record 4 turns because the grid's marginal rate in Texas (557.4 kg/MWh over the hours counted) is above the aeroderivative's 499.8 (9,447 Btu/kWh at 52.91 kg/MMBtu), while the grid's average rate (304.3) is below it. All four are modeled under each record's stated assumptions; none is a saving.
