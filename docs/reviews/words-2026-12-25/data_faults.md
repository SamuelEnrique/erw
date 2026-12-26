# 81. Known data faults (`/data/faults`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: Can I trust the published figures, and what is wrong with them?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 81.1 | **Title** | Known data faults | Errors and gaps in US energy data | |
| 81.2 | **Under the title** | What the ERW's sources publish is not always right. This page lists every fault an ERW session has found in a publisher's data: values that are wrong, missing, shifted in time or impossible. | For two years every hourly figure for California's electricity stood under the wrong hour in the federal record: one of the 30 errors we had found by 24 December 2026. | |
| 81.3 | **Try first** | (nothing) | Press an entry in the list to see the proof, the days it covers, and what we do about it. | |
| 81.4 | `/data/faults#eia930_ciso_generation_break`, title | EIA's California generation changed in one hour on 16 December 2025 | California's electricity by source changed in one night | |
| 81.5 | `/data/faults#eia930_ciso_generation_break`, line | EIA-930's generation for California (CISO) steps in one hour, the hour starting 2025-12-16 08:00 UTC. Natural gas falls from a daily mean of 251.7 GWh (2025-06-02 to | At midnight on 16 December 2025 California's electricity in the federal record (EIA's) fell by almost a fifth, gas by more than half. Since then we use the grid operator's own figures (CAISO's). | |
| 81.6 | `/data/faults#caiso_renewable_report_clock_change`, title | CAISO's Daily Renewable Report has 24 hours on the day the clocks went forward | A day of twenty-three hours reported with twenty-four | |
| 81.7 | `/data/faults#caiso_renewable_report_clock_change`, line | On 8 March 2026 the report still has 24 hourly values, by the clock, with zero in the hour that does not exist. A first reading that wanted 23 hours left the day out: it | On 8 March 2026, when the clocks went forward, California's daily report of renewable power (CAISO's) still listed twenty-four hours, the missing one as zero. We keep the day as it is. | |
| 81.8 | `/data/faults#caiso_curtailment_workbooks_overlap`, title | CAISO's two curtailment workbooks of 2025 repeat January to May | California's curtailed wind and solar power, listed twice | |
| 81.9 | `/data/faults#caiso_curtailment_workbooks_overlap`, line | The second 2025 workbook is "a one time bulk upload" that repeats January to May; 25,848 rows are in both. | California's grid operator (CAISO) published two files of curtailed wind and solar power for 2025, and the second repeats January to May of the first. We count those months once. | |
| 81.10 | `/data/faults#eia930_ciso_hours_one_hour_late`, title | EIA's California hours sit one hour late from 1 November 2023 to 2 December 2025 | Two years of California's electricity under the wrong hour | |
| 81.11 | `/data/faults#eia930_ciso_hours_one_hour_late`, line | In EIA's CISO workbook every hourly value from the row stamped 2023-11-01T00:00 UTC to the row stamped 2025-12-02T23:00 UTC belongs to the hour before; before and after, | From November 2023 to early December 2025 every hourly figure in the federal record of California's electricity stood under the wrong hour. Wherever the hour matters, we move each figure back to its own. | |
| 81.12 | `/data/faults#eia930_ercot_other_repeats_batteries`, title | EIA's "other" for ERCOT repeats the batteries' output, 6 to 14 December 2025 | Texas batteries counted twice for nine days | |
| 81.13 | `/data/faults#eia930_ercot_other_repeats_batteries`, line | From 6 to 14 December 2025 EIA's "other" for ERCOT repeats the batteries' output (other at 3,281 MW in an hour with storage at 3,172), and the sources stand 5 to 8 | From 6 to 14 December 2025 the federal record for Texas (ERCOT) showed what the batteries gave under two headings. We leave those hours out. | |
| 81.14 | `/data/faults#eia930_spp_impossible_demand_hours`, title | SPP's demand holds two impossible hours | Two impossible hours of demand on the central plains (SPP) | |
| 81.15 | `/data/faults#eia930_spp_impossible_demand_hours`, line | 1,505 MW at 2025-06-21T09:00Z (04:00 Central), the hours around it 34,479; and 24,991 MW at 2024-07-19T04:00Z, the hours around it 35,083. 48 more hours are blank. | At 4 a.m. on 21 June 2025 the federal record gives the central plains (SPP) a demand of 1,505 MW, between hours near 34,500. We leave out that hour and one of July 2024. | |
| 81.16 | `/data/faults#eia930_pjm_impossible_demand_hours`, title | PJM's demand holds hours that did not happen | Seven impossible hours of demand, Mid-Atlantic to Illinois (PJM) | |
| 81.17 | `/data/faults#eia930_pjm_impossible_demand_hours`, line | Seven hours stand more than a quarter away from the four hours around them: 155,276 MW at 2019-12-12T21:00Z (the hours around it 103,637), which would have been 2019's | In seven hours from 2019 to 2024 the federal record has PJM's demand more than a quarter off the hours around it, such as 224,345 MW on 13 July 2020. We leave them out. | |
| 81.18 | `/data/faults#eia930_unadjusted_values_in_the_billions`, title | EIA's unadjusted demand and net generation hold values in the millions and billions of MW | An hour of two billion megawatts (PJM) | |
| 81.19 | `/data/faults#eia930_unadjusted_values_in_the_billions`, line | The workbook's column Demand, which the ERW's emissions extract reads, holds for PJM 1,527,760,000 MW at 2021-10-19T02:00Z, 2,147,480,000 MW at T03:00Z (the largest | Late on 18 October 2021 the federal record gives the Mid-Atlantic to Illinois (PJM) a demand of two billion megawatts, for an hour. We leave out that hour and nine others that are also impossible. | |
| 81.20 | `/data/faults#eia930_ciso_no_hydro`, title | EIA's file holds no hydro for California from 1 October 2019 to 24 August 2020 | California's hydropower, missing from the record for almost eleven months | |
| 81.21 | `/data/faults#eia930_ciso_no_hydro`, line | Hydro is blank in every one of the 7,869 hours from the hour starting 2019-10-01T21:00Z to the hour starting 2020-08-24T17:00Z; the hour before holds 1,278 MW of hydro | From 1 October 2019 to 24 August 2020 the federal record leaves out all of California's hydropower. We leave those months out where the missing part would matter. | |
| 81.22 | `/data/faults#eia930_nyiso_zero_demand_hours`, title | New York's demand holds hours of zero | Twelve hours in which New York's demand reads zero | |
| 81.23 | `/data/faults#eia930_nyiso_zero_demand_hours`, line | Twelve hours of exactly zero between hours of 14,000 to 23,000 MW: 2019-04-18T03:00Z; 2024-01-17T23:00Z; 2024-10-09T20:00Z and T21:00Z; 2025-01-15T22:00Z and T23:00Z; | The federal record gives New York (NYISO) a demand of exactly zero in twelve hours, six of them on the evening of 9 February 2026. A zero there is a missing figure; we leave it out. | |
| 81.24 | `/data/faults#eia930_ciso_impossible_demand_hours`, title | California's demand holds runs of hours near half its level | California's demand, cut in half for some hours | |
| 81.25 | `/data/faults#eia930_ciso_impossible_demand_hours`, line | Hours of 12,000 to 14,000 MW between hours of 23,000 to 25,000, February to May 2019 (12,193 MW at 2019-04-10T22:00Z, the hours around it 21,843). Three hours of 14, 91 | In some hours, most of them from February to May 2019, the federal record gives California (CAISO) about half the demand of the hours beside them. We leave thirty-eight hours out. | |
| 81.26 | `/data/faults#eia930_interchange_impossible_pair_days`, title | EIA's daily interchange holds days no tie can carry | More power between neighbors than their lines could carry | |
| 81.27 | `/data/faults#eia930_interchange_impossible_pair_days`, line | SPP to MISO (SWPP-MISO) is reported at 2,159,056 MWh on 2026-07-21, more than SPP's whole daily demand. By the rule below, 2,732 of 945,130 pair-days are left out of the | On 21 July 2026 the federal record has more power crossing from the central plains (SPP) to its neighbor MISO than SPP used all day. We leave out such days. | |
| 81.28 | `/data/faults#eia930_net_generation_impossible_hours`, title | Net generation holds impossible hours in California, New York, New England, PJM and SPP | Sixty-three hours of generation that cannot be right | |
| 81.29 | `/data/faults#eia930_net_generation_impossible_hours`, line | California: 29 hours stand more than a quarter from the four hours around them (629 MW at 2018-07-20T18:00Z between hours near 25,740; 1,932 MW at 2019-08-25T20:00Z; | In these hours, from 2018 to 2026, the power made in California, New York, New England, PJM or SPP reads as next to nothing, or far from the hours beside it. We leave them out. | |
| 81.30 | `/data/faults#lbnl_queue_file_gaps`, title | Berkeley Lab's queue file: missing years, statuses and operation dates | Projects waiting to connect, with years or dates missing | |
| 81.31 | `/data/faults#lbnl_queue_file_gaps`, line | Of 38,201 requests, 665 have no year entered, 10 have an unknown status, 16 have no positive capacity, and 48 operating requests are dated as operating before their | The national list of power plants and batteries asking to connect to the grid has some with no year, no size, or a start before the request. We leave those out of the waiting times. | |
| 81.32 | `/data/faults#ercot_large_load_months_written_with_the_wrong_year`, title | ERCOT's large-load reports of early 2026 name their months as 2025, and March 2026 is stated twice | Texas reports that name the wrong year | |
| 81.33 | `/data/faults#ercot_large_load_months_written_with_the_wrong_year`, line | The reports dated 21 January, 25 February and 13 March 2026 state their observed peaks as of "January 2025", "February 2025" and "March 2025". The report dated 26 March | Three ERCOT reports on Texas's largest power users, dated January to March 2026, print 2025 for months of 2026. We go by the date on each report's first page. | |
| 81.34 | `/data/faults#caiso_supply_short_days`, title | CAISO's supply by fuel is empty or short on four days | Four days missing from California's electricity by source | |
| 81.35 | `/data/faults#caiso_supply_short_days`, line | Four days were skipped: 2025-11-02 and 2026-03-08 (clock changes the conversion could not place), 2026-08-21 (CAISO's file empty) and 2026-09-22 (287 of 288 intervals). | Two of the days, in August and September 2026, are empty or short in the grid operator's file (CAISO's). The other two, when the clocks changed, we lost ourselves and have yet to mend. | |
| 81.36 | `/data/faults#ercot_large_load_simultaneous_above_nonsimultaneous`, title | ERCOT's large-load report of August 2025 states a simultaneous peak above the non-simultaneous one | A Texas total larger than the sum of its parts | |
| 81.37 | `/data/faults#ercot_large_load_simultaneous_above_nonsimultaneous`, line | The report states a non-simultaneous monthly peak of 3,694 MW and a simultaneous monthly peak of 3,733 MW for August 2025. By the report's own definitions the first is | In ERCOT's report of August 2025 Texas's largest power users draw more at their busiest hour together, 3,733 MW, than their own busiest hours add up to, 3,694. That cannot be; we show both. | |
| 81.38 | `/data/faults#caiso_oasis_autumn_clock_day`, title | CAISO's OASIS leaves out the last hour of the autumn clock-change day | An hour missing from California's prices when clocks go back | |
| 81.39 | `/data/faults#caiso_oasis_autumn_clock_day`, line | On 2024-11-03 and on 2025-11-02, the autumn clock change, OASIS left out the day's last hour. | The price files of California's grid operator (CAISO) lack the last hour of 3 November 2024 and 2 November 2025, when the clocks went back. The days are not whole, so we show neither. | |
| 81.40 | `/data/faults#eia930_erco_battery_column_changes_meaning`, title | EIA's ERCOT battery column holds discharge only until 14 December 2025, and output net of charging from the 15th | A Texas battery figure that changed its meaning | |
| 81.41 | `/data/faults#eia930_erco_battery_column_changes_meaning`, line | In EIA's ERCO workbook of 9 November 2026 (Adjusted BAT Gen), the 10,008 hours stamped from 2024-10-23T06:00 to 2025-12-15T06:00 UTC hold no value below zero; of the | The federal record of Texas batteries showed only what they gave back until 14 December 2025; since then it takes off what they stored. We keep it as published and say which is which. | |
| 81.42 | `/data/faults#eia930_ercot_solar_above_nameplate`, title | ERCOT's solar output stands above the installed capacity on two days | Texas solar farms making more than they can | |
| 81.43 | `/data/faults#eia930_ercot_solar_above_nameplate`, line | EIA-930 solar output over EIA-860M operating MW peaks at 1.0429 of nameplate on 2023-08-10 and 1.0318 on 2026-08-29. | On 10 August 2023 and 29 August 2026 the federal record has Texas solar farms making 3 to 4 percent more than all of them can together. The list of farms may lag behind the newest. | |
| 81.44 | `/data/faults#caiso_curtailment_reason_blank`, title | CAISO's curtailment file gives no reason for 9,241 rows of 2022 | California's curtailed wind and solar, with no reason given | |
| 81.45 | `/data/faults#caiso_curtailment_reason_blank`, line | The 2022 workbook has the Reason column with 9,241 of its rows blank; 2023's has it on every row. | California's grid operator (CAISO) gives a reason each time it curtails wind or solar power, but left 9,241 of them blank in 2022. We leave them blank. | |
| 81.46 | `/data/faults#eia930_uri_demand_blank`, title | 24 hours of demand in the Winter Storm Uri window have no number at the source | Twenty-four hours missing from Winter Storm Uri | |
| 81.47 | `/data/faults#eia930_uri_demand_blank`, line | 24 hours of demand in the Uri window had no number at the source and were not written (session 68). | In the federal record of the Texas freeze, 7 to 24 February 2021, twenty-four hourly figures of demand are blank among all the country's grids. We leave them blank. | |
| 81.48 | `/data/faults#eia930_us48_demand_sum_holds_faulty_hours`, title | The Lower 48's demand is a sum with the faulty hours inside it | A national total with wrong hours inside it | |
| 81.49 | `/data/faults#eia930_us48_demand_sum_holds_faulty_hours`, line | 525,129 MW at 2020-04-10T03:00Z, the hours around it 380,115: the rule leaves that hour out. PJM's 224,345 MW of 2020-07-13T22:00Z is inside the Lower 48's 776,575 MW of | A few wrong hours are inside the federal total for the Lower 48, not the one of two billion megawatts. They are too small to move a year's average, but we give no highest hour. | |
| 81.50 | `/data/faults#eia930_pjm_sources_and_total_part`, title | PJM's sources and its total part by 5 to 15 percent in 2,689 hours | Parts that do not add up to the total (PJM) | |
| 81.51 | `/data/faults#eia930_pjm_sources_and_total_part`, line | PJM itemizes no storage, and in 2,689 of its hours its sources and its total part by 5 to 15 percent, above about as often as below, with no source blank. At the 5 | In 2,689 hours from 2020 to 2024 the sources of PJM's electricity add up to 5 to 15 percent more or less than its total. We accept up to 15 percent there, 5 elsewhere. | |
| 81.52 | `/data/faults#eia930_ciso_demand_low_early_2019`, title | EIA's California demand stands about 3,000 MW under CAISO's own load from 26 February to 31 March 2019 | Five weeks of California's demand, too low | |
| 81.53 | `/data/faults#eia930_ciso_demand_low_early_2019`, line | EIA's CISO workbook of 16 November 2026 (Adjusted demand, screened as the table screens it) against CAISO's Historical EMS Hourly Load for 2019 (CAISO Total; | From 26 February to 31 March 2019, California's demand in the federal record is about an eighth below CAISO's own count. We keep it as published, so growth since 2019 comes out one point too high. | |
| 81.54 | `/data/faults#eia930_ciso_solar_below_caiso`, title | EIA's California solar runs about 13 percent below CAISO's own | Two counts of California's solar power, an eighth apart | |
| 81.55 | `/data/faults#eia930_ciso_solar_below_caiso`, line | Solar runs about 22 GWh a day below CAISO's own on both sides of the break, a standing difference of 13 percent, not the break. | The federal record of California's solar power runs about an eighth below CAISO's own, before and after December 2025. We do not know why, and say beside each figure which of the two it uses. | |
| 81.56 | `/data/faults#eia930_ciso_ties_disagree`, title | Four of California's ties are reported differently by the two sides | Neighbors who disagree on what crossed their lines | |
| 81.57 | `/data/faults#eia930_ciso_ties_disagree`, line | The Arizona ties (AZPS, SRP), TIDC and BANC report different flows from CAISO's on the same days; the largest mean daily gap is SRP, about 8,400 MWh. The two sides agree | California's grid operator (CAISO) and four neighbors, two of them in Arizona, report different amounts for the same power on the same days. We use CAISO's figure and show the neighbor's beside it. | |
| 81.58 | `/data/faults#eia930_daily_interchange_missing_days`, title | EIA's daily interchange is missing for weeks of the year, most in SPP | Weeks missing from the record of power between regions | |
| 81.59 | `/data/faults#eia930_daily_interchange_missing_days`, line | EIA's daily interchange is missing for 47 to 53 days of the year in six regions, and 156 in SPP (session 62). In the supply table PJM and SPP leave out the most days | Over one year the federal record of power crossing between regions lacks some seven weeks in six regions, and five months on the central plains (SPP). We say how many days each month rests on. | |
| 81.60 | `/data/faults#ferc_eqr_rate_as_filed`, title | A contract rate in FERC's quarterly reports that cannot be a monthly price | A contract price that cannot be right | |
| 81.61 | `/data/faults#ferc_eqr_rate_as_filed`, line | One storage contract row gives a rate of 132000 in $/MW-MO for 1.056 MW. It is what the filer wrote. | One power storage contract, as filed with the federal regulator (FERC) for the second quarter of 2026, states a price far too high for one month. We keep it as filed and use it for nothing. | |
| 81.62 | `/data/faults#iso_realtime_price_gaps`, title | ISO-NE's and NYISO's real-time price files miss intervals on some days | Days missing from New England and New York prices | |
| 81.63 | `/data/faults#iso_realtime_price_gaps`, line | ISO-NE real-time: 31 days on which the final 5-minute files miss an interval or a day. NYISO real-time: 11 days with a missing time stamp (session 49). ISO-NE's | On 31 days New England's price files (ISO-NE), and on 11 New York's (NYISO), lack at least one five-minute price. We leave such days out, and give no yearly average that rests on too few. | |
| 81.64 | the browser's tab | Known data faults | Errors and gaps in US energy data | |
| 81.65 | above the list | The faults | What we found, and where | |
| 81.66 | beside that heading | {n} recorded | {n} so far | |
| 81.67 | the list | Fault, Publisher, Dates | What is wrong, Published by, When | |
| 81.68 | the list | Status, Work, Tables | What we do, Settled, Our tables that hold it | |
| 81.69 | the list, under What we do | Screened | left out | |
| 81.70 | the list, under What we do | Worked around | another source used | |
| 81.71 | the list, under What we do | Held as published | kept as published | |
| 81.72 | the list, under Settled | Fixed | yes | |
| 81.73 | the list, under Settled | Open | not yet | |
| 81.74 | the list, under Settled | Held for approval | waiting for our review | |
| 81.75 | the list, under When | from {day}, continuing | since {day} | |
| 81.76 | the list, under When | to {day} | until {day} | |
| 81.77 | the list, under When | no day recorded | no set dates | |
| 81.78 | inside an entry | Evidence | The proof | |
| 81.79 | inside an entry | Tables it touches | Our tables that hold it | |
| 81.80 | inside an entry, where no table is touched | No table of the warehouse holds it. | None of our tables | |
| 81.81 | inside an entry | What the ERW does | What we do about it | |
| 81.82 | inside an entry | Still open | What is not known | |
| 81.83 | inside an entry | Fixed: why; Open: why | Why it is settled; Why it is not settled yet | |
| 81.84 | inside an entry, in small print | Recorded in: {...}. Source report: | How we found it: {method}. The publisher's report: {report} | |
| 81.85 | under the list | What each status means | What we do with a wrong figure | |
| 81.86 | under the list | Where the work stands | What settled means | |
| 81.87 | under the list | The rule for impossible values | How we tell that a figure is impossible | |
| 81.88 | under that rule | the method | the full rule | |
| 81.89 | Message: always, over the list | {n} faults are recorded, touching {n} tables: {n} worked around, {n} corrected, {n} screened, {n} held as published. {n} carry a note of something not settled. | Of the {30} we corrected {3} and use another source for {1}. In {10} we leave wrong figures out; in {16} we keep what was published, with a note, and leave out only days that are not whole. | |
| 81.90 | Message: always, over the list | Where the ERW's own work stands: {n} open, {n} fixed. Each entry gives the reason. | {19} are settled: the wrong figure is corrected or left out, or is shown with a note and nothing is worked out from it. {11} are not: something is left to do or decide, or only the publisher can mend it. Each entry says which. | |
| 81.91 | Message: always, under What we do with a wrong figure | A fault that is held as published is in the tables as the publisher gave it. The ERW does not fill, smooth or replace a value; where a rule leaves a value out, the value becomes a blank, and each table's own rule for completeness decides what a blank costs it. | We never fill a gap or smooth a figure. Where a wrong figure is left out, its place stays blank, and a month with too many blanks is not given at all. | |
| 81.92 | Message: always, under What settled means | A fix that would change a number on a page open to visitors is first built beside the table as it stands, and a person reads the numbers before and after. | Settled means that no figure on this site is wrong because of the error. Before a correction changes a figure, we compare the new one with the old. | |
| 81.93 | Message: always, under How we tell that a figure is impossible | One rule, in three parts. An hour of demand or of net generation is used when it is held, above zero, within 25 percent of the median of the four hours around it (the two before and the two after), and within the grid's own range | An hour of demand is used only if it is above zero, within a quarter of the hours around it, and between a third and three times the grid's usual hour. Every hour of the Texas blackouts of 2021 passes. | |
| 81.94 | Message: always, at the foot | The register as of {date}; a fault is added when a session finds one | The list as of {date}. An entry is added when we find one. | |

**Kept as they are:** corrected.

**Defined on this page, on pointing at the word:**

- EIA: U.S. Energy Information Administration, the federal government's energy statistics office
- Form EIA-930: the federal report of each hour's demand, generation, imports and exports, grid by grid
- grid operator: whoever runs the high-voltage lines of an area; seven also run its market
- demand: the power the grid has to supply, averaged over each hour
- generation: the electricity that power plants, wind farms and solar farms make
- Lower 48: the United States without Alaska and Hawaii
- UTC: the world's standard clock, in winter six hours ahead of Texas, eight of California
- curtailment: wind or solar power that was available and not taken
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- CAISO: California Independent System Operator, the grid operator for most of California
- SPP: Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle
- MISO: Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana
- PJM: PJM Interconnection, the grid operator from New Jersey to Illinois
- NYISO: New York Independent System Operator, the grid operator for New York State
- ISO-NE: ISO New England, the grid operator for the six New England states
- FERC: Federal Energy Regulatory Commission: oversees interstate gas pipelines and wholesale power, except ERCOT's

**Where the figure comes from:**

- 30, 24 December 2026, from `site/data/data_faults.json`. The number of entries in the list, on the day the file was made. The two years are those of its entry eia930_ciso_hours_one_hour_late: 1 November 2023 to 2 December 2025, twenty-five months, in EIA's hourly workbook for California's grid operator.

**To know:**

- Two readers saw a contradiction: an hour of two billion megawatts, and a national total said to hold wrong hours yet to be safe. It is one of words, not of data. Since July 2018 one hour alone of the Lower 48's total fails our rule (10 April 2020, 525,129 MW), and three hours in the billions would have failed it too: they are not in the total (docs/methods/impossible_hours.md, 'What it leaves out'). The averages stand; the line of that entry now says so.
- The text inside each entry (site/data/data_faults.json, written from warehouse/faults/faults.yaml) speaks of sessions, builds, table names and of Samuel's approvals: 'since Samuel approved it on 30 November 2026' stands in nine of them. It must be rewritten there, or folded away under 'How we found it', before a visitor reads it.
- The new title and line of each entry are in the part 'each'. They need a new column in faults.yaml; the old title can stay as the technical one.
- One entry (four days missing from California's supply) is in part our own doing: two of the days were lost by us. The new line says so, and the count of 30 includes it.
- The section of the rule says that no table waits for approval and that some may still hold such values until they are built again. A person should confirm on the day which it is, and the sentence should go.
- On a phone the last columns are off the screen. What we do should stand under What is wrong, not beside it.

**What its last readers took it for:**

- The venture partner, who would not click: It is a public list of the mistakes one site has found in official US electricity numbers, saying whether it fixed, dropped or kept each one, so people who use those numbers know what to trust.
- The graduate student, who would click: It is a public list of mistakes and holes somebody has found in official American electricity numbers, so readers know which ones not to trust and whether the site's own numbers still suffer from them.
- The grid engineer, who would click: It is an errata log: the mistakes and holes this site has found in public US power data, mostly the hourly numbers EIA publishes, and how it handles each one in its own tables.
