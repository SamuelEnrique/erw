# Y10 to Y19: the first-five-second readers, word for word (chain 920, session 25001, 16 December 2026)

Each reader was a fresh agent shown six frames (0, 1, 2, 3, 4 and 4.95 s) of one square film and nothing else, with the fixed prompt of Parts E to Z. The frames are in `runs/c920/first5/film<N>` (not in git); `runs/c920/first5/index_y10y19.txt` maps each number to its film. Every reader said rightly what the chart measures.

- Films 145 to 163 are the first renders of the 19 square films offered for Y10 to Y19.
- Five were mended on what their readers said, rendered again, and read again by fresh readers (films 164 to 168):
  - `curtail26_bars` (150): the title's fourth line ran over the big figure. The title loses "of each year" (the bars are the years), the film is set at scale 1.2 with four title lines allowed, and the note is cut to two lines, clear of the dashed line (164).
  - `sppq_gas_map` and `sppq_storage_map` (147, 148): the big figure carries no unit (tile films draw no suffix). The words under it now begin "GW of" (165, 166).
  - `batdur_bars` (157): the figure's grid names did not match the axis ("Central (SPP)" against "Plains"). The figure now names "Plains (SPP)" and "Others, outside the seven grids" (167).
  - `westprem_run` (162): the top tick "$75 a MWh" was read as a caption under the figure. The unit moves to the $50 tick (168).
- Every offered film passes `check_post_film.py --strict --grid` (`check_post_film_y10y19_x.txt`; the two Reels with `--safe-bottom 0.13`, `check_post_film_y10y19_ig.txt`).
- Left, as before, for Samuel's eye:
  - the big figure in bar films names a bar as it starts to grow (films 153, 155, 157, 159, 161 and 167);
  - in the tile maps, tiles not yet lit read as zero (films 147, 148, 165 and 166).

## film145 rrs_run

measures: The day-ahead price of two Texas grid reserves, regulation up and responsive reserve, averaged over 1 January to 30 October of each year from 2022 to 2026, in dollars per MW for each hour.

point: Reserve prices climbed from 2022 to a peak in 2023, with responsive reserve at $24.52 and regulation up just above $30, then fell steeply, so that responsive reserve was at $6.40 in 2024 and $2.79 in 2025, and the two lines nearly met.

unclear: I couldn't tell how the big number matches the line: it shows only responsive reserve, it often shows the previous year while the line is already past it ($24.52 "2023" while the line is falling toward 2024, $6.40 "2024" while it heads to 2025), regulation up never gets its own figure, and I couldn't tell what the grey fill under both lines and the pinkish band between them stand for, or whether "a MW for each hour" means an hourly average.

moving: Yes, the lines draw left to right from the first frame and never stop through all five seconds, though the big number changes in steps and holds the same value across frames 1 and 2 ($24.52) and frames 3 and 4 ($6.40), so in those stretches only the lines move.

## film146 sppq_bars

measures: The gigawatts of capacity from projects waiting to connect to the Southwest Power Pool's grid, split by kind (hybrids, wind, solar, batteries, gas and other fuels), as one snapshot on 7 December 2026, out of 134 GW waiting in all.

point: The bars climb from left to right (hybrids 19, wind 23, solar 27, batteries about 30 GW), and the red "Gas and other fuels" label, still without a bar, suggests the build is heading for gas as the largest or most notable group.

unclear: I could not tell what "hybrids" means or why "Gas and other fuels" is in red, and the big headline number changes every second, so it reads at first like a running total rather than the value of the bar being drawn.

moving: Yes, from the first frame a new bar grows about every second and the big number and its label change with it; no stretch is still, though wind holds at 23 from 1 s to 2 s while its bar finishes growing.

## film147 sppq_gas_map

measures: Gigawatts (GW) of gas and other fuel-burning power plants waiting to connect to SPP's grid, by state, as of 7 December 2026; the unit appears only in the small legend.

point: Oklahoma has by far the largest queue at 11.9 GW, roughly double the next state, Nebraska at 6.1, and the rest of SPP's states fall away to a few GW or less.

unclear: The big headline number has no unit beside it, so I had to find "GW" in the legend; Nebraska (6.1) and North Dakota (3.0) lit up without ever getting the big headline in the frames I saw, so the countdown seemed to skip them; and I could not tell what the empty white tiles (SD, IA, AR) mean next to the grey "none in the queue" tiles.

moving: Yes, it moves from the first frame (Oklahoma's tile is already fading in at 0 s), and every second a new state lights up and the big number counts down (11.9, 4.0, 3.7, 2.4, 1.4, 0.7), so no stretch of the five seconds is still.

## film148 sppq_storage_map

measures: Gigawatts of battery and hybrid projects waiting to connect to SPP's grid, by state, as of one day (7 December 2026).

point: Most of the capacity waiting to join SPP's grid is in Oklahoma (14.3 GW) and Kansas (9.5 GW), with smaller amounts in Texas, Colorado, Missouri, New Mexico, Nebraska and the rest.

unclear: The big number has no unit next to it (GW appears only in the small legend), "hybrids" is not explained, and I could not tell how the plain white tiles (MT, SD, AR) differ from the "lightest 0" colour and from the grey "none in the queue" tiles.

moving: Yes, from the first frame Oklahoma's tile is already fading in, then a new state lights up about every second while the big number counts down from 14.3 to 0.5; no stretch is fully still, though the title and grid stay fixed, and Kansas lit up between frames without ever getting a turn in the big number.

## film149 curtail26_run

measures: The cumulative amount of solar and wind power curtailed in California, added up day by day from 1 January, for 2025 and 2026, in millions of MWh.

point: Curtailment in 2026 trailed 2025 until about April, then pulled well ahead, reaching 4.9 million MWh by 31 August against roughly 3.3 million for the other line.

unclear: The grey line never gets a label, so I am only guessing it is 2025; the "2026" label is faint at first and shows up only around second 3; and the red line rises above the top gridline (4 million MWh) without the axis rescaling, so its height is hard to read.

moving: Yes, from the first frame the lines draw left to right and the large counter climbs (0.0 on 13 Jan, 0.3, 1.7, 4.0, 4.7, then 4.9 on 31 Aug), with no still stretch, although frame 0 is nearly empty apart from the 0.0 and a dot at the origin.

## film150 curtail26_bars

measures: Solar and wind power curtailed in California, in million MWh, counted from 1 January to 3 December of each year from 2019 to 2026, one bar per year.

point: Curtailment has mostly risen year after year, from 0.9 million MWh in 2019 to 3.4 in 2024, and the red note says 2026 so far is 1.5 times the same days of 2025, heading past the 3.8 dashed line for all of 2025.

unclear: The last word of the title, "2026", runs into the large figure (it reads "2026" over "0.9"); the red note about 2026 appears by the second second, before any 2025 or 2026 bar is drawn, and it sits above the 2020 and 2021 bars, so at first it looks like it labels them; and by 4.95 s I had not seen the 2025 or 2026 bar, so I could not tell what 1.5 times works out to.

moving: Yes, from the first frame one new bar grows about every second, while the large figure and its year count up with it (0.9, 1.5, 1.4, 2.4, 2.6, 3.4) and the red note fades in by 2 s, so no stretch of the five seconds is still.

## film151 curtailhr_share

measures: The chart shows what share of California's turned-away (curtailed) solar fell in each hour of the day, in percent, with all of 2019 compared against 2026.

point: Solar turned away in 2026 peaks later in the afternoon than in 2019 and stays high until about 5 pm, so 2 pm to 4 pm alone holds 24% of 2026's total, while 2019's peaked around noon and then fell away.

unclear: I couldn't tell whether 2026 is a full year or only part of one, or what time zone the hours are in; the "2026" label appears only at the very end, and until then the red and grey lines sit almost on top of each other, so I had to guess which line was which year.

moving: Something changes from the first frame on, as the lines draw from midnight rightward and the large figure and its hour update each second, but the first two seconds show only a flat line along zero and "0.0%", so little seems to happen before about 2 s.

## film152 curtailhr_bars

measures: The chart shows how much solar power California turned away (curtailed) in each hour of the day, added up over January to November 2026, in GWh.

point: Curtailment builds through the morning and peaks in the early afternoon, at 633 GWh from 2 pm to 3 pm, which is later than in 2019, when the peak was from noon to 1 pm.

unclear: The big counter runs ahead of the bars: at 4 s it already reads 633 GWh in red while the red 2 pm bar is only about 250 tall, and at 4.95 s it reads 498 GWh for 4 pm to 5 pm while that bar is still short. The 2019 note gives no 2019 figure and no 2019 bars to compare with, and "turned away" is never explained.

moving: Bars grow one by one from left to right from the first second, and the counter and its hour label change every second, so no stretch of the five seconds is still; the opening frame shows an empty chart reading "0 GWh".

## film153 ercotia_bars

measures: The gigawatts of new power plants and batteries that signed to connect to Texas's grid each year, 2015 to 2025, with one bar per year.

point: Sign-ups stayed tiny until about 2019 (under 2 GW a year), jumped to 7.4 GW in 2020 and 10.0 GW in 2022, and 2024 reached 29.0 GW, with 2025 at nearly twice that.

unclear: The big number runs ahead of the bars (at 3 s it says 7.4 GW for 2020 before that bar is drawn), and the red note about 2025 being nearly twice 2024 shows up before any bar past 2022, so I never saw 2025's figure or knew whether 2025 is a full year.

moving: The big number and its year change every second from the first frame and bars are added from left to right, so no stretch is fully still; but the first two seconds' bars are almost invisible against the 40 GW axis, so for about 2 s only the number seems to move.

## film154 ercotia_grids

measures: The total capacity, in gigawatts, of new power plants and batteries that signed agreements to connect to four American grids (New England, Midwest MISO, California and Texas) during 2025.

point: Texas signed the most by far in 2025, 54.6 GW against 31.0 for California, 24.3 for the Midwest and 1.8 for New England, and it nearly doubled its own 2024 figure of 29.0 GW.

unclear: The "Texas in 2024: 29.0 GW" note hangs over the middle of the chart with no line or bar tied to it, and each big headline number appears before its bar has grown, so at 4.95 s the red 54.6 GW for Texas sits above a bar that is still flat.

moving: Something changes every second: a bar grows and the headline number changes at each step, and the "Not drawn" and "Texas in 2024" notes fade in; frames 1 and 2 share the same 24.3 GW headline while the Midwest bar grows, so no stretch is fully still.

## film155 ppratio_bars

measures: The chart shows, for each year from 2015 to 2026, how much power in Texas costs from 4 to 9 pm for each $1 it costs from noon to 4 pm, in dollars, with a dashed line at $1.00 marking "the same as midday".

point: For years evening power cost about the same as midday power, about $1.00, but from about 2021 it pulled ahead, reaching $1.30 in 2022, so the evening hours are becoming the expensive part of the day.

unclear: The large figure does not match the bar being drawn (it says "$0.99 in 2015" while the 2015 bar is only about halfway up, and "$1.30 in 2022" while the 2022 bar is still a stub), 2016 and 2019 go by without the counter showing them, and I could not tell why 2026 is in red.

moving: Yes, something changes from the first frame on: one bar grows in each frame, the large figure and its year change every second, and $1.03 and $1.30 labels appear above the bars, so no stretch of the five seconds is still.

## film156 ppratio_run

measures: Texas's typical wholesale power price each year from 2015 to 2026, in dollars a MWh, shown as two lines for the 4 to 9 pm evening hours and the noon to 4 pm midday hours, with a large counter giving the evening price for the year being drawn.

point: Texas power prices stayed flat at about $20 to $27 until 2020, then jumped to a peak near $60 around 2022 and fell back below $30 by 2023, and since 2021 the evening has cost more than midday.

unclear: I could not tell what the point was meant to be (the title only describes the chart), and the counter did not match the line, for example "$32.18 in 2021" while the leading dot sat near $44, and it skipped years (2015, 2017, 2018, 2020, 2021, 2023); the midday price is never given as a number, the "Noon to 4 pm" label sits inside the grey area far from its line, and I did not know what "typical" means.

moving: Yes, from the first frame the line draws from left to right and the counter and year change every second, and no stretch of the five seconds is still, but the first three seconds show only a nearly flat line and the spike appears only after about 4 seconds.

## film157 batdur_bars

measures: Average battery duration on each US grid, meaning how many hours the batteries can run at full power before they are empty, as of October 2026, in hours.

point: Texas (ERCOT) has the shortest batteries at 1.7 hours, and the other grids get longer one by one: New England 2.1, Mid-Atlantic 2.3, New York 2.8, Midwest 2.9 and the Plains or Central grid at 3.3. California is marked in red too but has not appeared yet, so it looks like the comparison that is coming.

unclear: The big headline number names each grid before its bar finishes growing, so it does not match the bar beside it (1.7 over a bar still at 1, 3.3 over a bar still at 2.8, with a faint label floating above it), and the axis label "Plains" does not match the headline's "Central (SPP)".

moving: Yes, from the first frame on a new bar grows about every second while the big number and grid name change with it, and no part of the five seconds is still.

## film158 batdur_run

measures: The cumulative battery power capacity running in Texas's grid (ERCOT) and in California's grid (CAISO), counted by the year each battery started, from 2019 toward 2026, in gigawatts (GW), with a large counter showing only Texas's total.

point: Texas's battery fleet has grown very fast, from 0.1 GW in 2019 to 8.3 GW by 2024, and it is closing in on California, which started earlier and is still ahead at about 11 GW.

unclear: I could not tell whether the grey California line shows California alone or is stacked on top of Texas, because the band between the lines is shaded. The labels "California (CAISO)" and "Texas (ERCOT)" sit far from their lines during the first seconds. California never gets a number of its own, even though the title names both grids.

moving: From the very first frame the counter and its year change every second (0.1, 0.2, 0.8, 2.1, 4.2, 8.3 GW for 2019 to 2024) while both lines and the shading grow to the right, so no stretch of the five seconds is still. The title, axes and labels stay fixed.

## film159 febmid_bars

measures: The typical (I assume median or average) wholesale power price in Texas between noon and 4 pm in each February from 2015 to 2026, in dollars per MWh, one bar per year.

point: Midday February power in Texas has mostly cost about $15 to $23 a MWh, with 2022 the highest so far at $23.12, and 2026 is highlighted in red, so the real point seems to lie at the end, which five seconds do not reach (by 4.95 s the bars only go to 2023, which is falling toward $10.63).

unclear: "Typical" is never defined, the axis label "$20 a MWh" is cut off at the left edge, and the big number runs ahead of the bars: it shows a year's final value (for example $23.12 for 2022) while that year's bar is still near zero, so for a moment the headline number and the chart seem to disagree.

moving: Yes, it moves from the very first frame: bars rise one year after another and the big number and year change every second, and no stretch of the five seconds is still.

## film160 febmid_run

measures: The typical (probably median) February wholesale power price in Texas, in dollars per MWh, for each year from 2015 to 2026, shown as two lines: the 4 to 9 pm evening hours (grey) and the noon to 4 pm midday hours (red).

point: For most years the midday and evening prices ran close together, somewhere around $15 to $20, but from about 2021 they split apart, and by 2023 the midday price had fallen to $10.63 while the evening price stayed near $17.

unclear: The big number follows only the midday price, so I never got an evening figure to compare with; the pink band between the lines has no label; "typical" is not defined; and by 4.95 s the chart has only reached 2023, so I could not tell whether the gap is the story or where it ends in 2026.

moving: Yes, the lines draw from left to right and the big number and year change from the first frame on (2015, 2017, 2018, 2020, 2021, 2023), and no stretch of the five seconds is still.

## film161 westprem_bars

measures: The yearly ratio of West Texas real-time power prices to Houston's, given as dollars paid in West Texas for each $1 paid in Houston, for 2015 to 2026.

point: West Texas power used to cost about the same as Houston's or a little less, rose well above it to a peak of $1.37 in 2020, then fell back below $1, so the gap swings from year to year.

unclear: The big number is always for the bar that is still growing, so it never matches any finished bar on screen (at 4.95 s it reads $1.19 for 2023 while the 2023 bar stands near $0.82), and I could not tell why only $0.89 and $1.37 get labels or whether the ratio is an average of prices.

moving: Yes, from the first frame on the bars grow in one at a time, left to right, about one year every half second, and the big number and its year change with them, so no stretch of the five seconds is still.

## film162 westprem_run

measures: The yearly real-time wholesale power price in West Texas and in Houston, in US dollars per MWh, for each year from 2022 to 2026, with the West Texas figure shown as a large number for each year as the line reaches it.

point: Both prices fell from 2022 to 2024 and rose a little in 2025, but West Texas, which was slightly cheaper than Houston in 2022, has cost more than Houston every year since, by a gap that holds at roughly $5 to $10.

unclear: I could not tell whether "price each year" means an average or some other figure, Houston gets no number of its own, the "$75 a MWh" under the big number looks like a caption but is really the top of the axis, and the big number jumps to the next year (2023 at 1 s, 2024 at 3 s) before the line has reached that year.

moving: Yes, the two lines and their shaded areas draw steadily from left to right from the first frame to the last, so no stretch is still, though the big number holds the same value for about a second at a time (2023 from 1 to 2 s, 2024 from 3 to 4 s).

## film163 caalert_run

measures: The highest hourly electricity demand on California's grid each day from 1 July to 30 September, in gigawatts (GW), with 2026 as a red line and 2022 as a grey line drawn on top of each other.

point: California's daily peaks in summer 2026 were about as high as in 2022, often higher, yet 2026 had no alerts while 2022 had 11, and just as the five seconds end, 2022 shoots up to about 46 GW in early September while 2026 falls to 32 GW.

unclear: I could not tell what an "alert" is (who issues it, and for what), and I had to guess from the label colours that grey is 2022 and red is 2026, and also what the pink and grey shading between and under the lines means.

moving: Yes, from the very first frame both lines draw steadily from left to right and the big red number and its date change every second (30.7 GW on 4 Jul, then 37.3, 39.6, 40.4, 41.9, then 32.4 GW on 4 Sep), so no stretch of the five seconds is still, though the title and the two alert labels stay fixed throughout.

## film164 curtail26_bars (mended)

measures: The bars show how much California solar and wind power was curtailed from 1 January to 3 December of each year from 2019 to 2026, in million MWh.

point: Curtailment has risen nearly every year, from 0.9 in 2019 to 3.4 in 2024, and 2026 is on course to set a record at 1.5 times the same days of 2025, above the 3.8 that all of 2025 reached.

unclear: The red note about 2026 ("1.5 times the same days of 2025") fades in at about 1 s, while only 2019 and 2020 are drawn, so for the whole five seconds it describes bars I never see; I also had to work out that the dashed 3.8 line is a full year while the bars stop at 3 December.

moving: The chart changes from the first frame and never stops: a new year's bar grows each second, the large figure counts up with it (0.9, 1.5, 1.4, 2.4, 2.6, 3.4) and the red note fades in, so no stretch is still, though the 2025 and 2026 bars had not appeared by 4.95 s.

## film165 sppq_gas_map (mended)

measures: The gigawatts of gas and other fuel-burning power plants waiting in SPP's queue to connect to its grid, by state, as of one day (7 December 2026), not over a period.

point: Oklahoma has by far the most waiting, 11.9 GW, about twice the next state, Nebraska (6.1 GW); the others hold 4 GW or less, down to Colorado's 0.7 GW.

unclear: I could not tell what the plain white tiles that never get a number mean (SD, IA, AR, and at first CO, NM and LA). The legend calls grey tiles "none in the queue" and its lightest shade 0, so I couldn't tell whether those states are zero, not shown yet, or simply in SPP with nothing waiting; I also didn't know what the "other fuels" are.

moving: Yes. From the very first frame Oklahoma's tile is already filling in, and after that the big figure and state name change every second while a new tile darkens with its number (Kansas, Texas, Missouri with North Dakota, Louisiana with New Mexico, Colorado), so no stretch of the five seconds is still.

## film166 sppq_storage_map (mended)

measures: The gigawatts (GW) of battery and hybrid projects waiting to connect to SPP's grid in each state, as of one day, 7 December 2026, with no period covered.

point: Oklahoma has by far the most waiting at 14.3 GW, then Kansas (9.5), Texas (6.1) and Colorado (5.4), with smaller amounts in other Plains states, so the SPP backlog is concentrated in the southern Plains.

unclear: I could not tell what "hybrids" means (paired with solar or wind?), or whether the plain cream tiles with no number (MT, SD, AR, and LA until the end) mean zero or a value not yet shown, since the legend's lightest shade is 0 and grey means none.

moving: Yes, from the very first frame (Oklahoma is already lit) a new state fills in roughly every second, from largest to smallest, and the large number at the top changes with each one, so no stretch of the five seconds is still.

## film167 batdur_bars (mended)

measures: How many hours America's batteries can run at full power before they are empty, by grid (Texas, New England, Mid-Atlantic, New York, Midwest, Plains, Others, California), for October 2026, in hours.

point: Texas's batteries last the shortest, 1.7 hours, while the other grids so far run longer, rising to about 3.3 hours in the Plains (SPP).

unclear: The large number always names the grid whose bar is still growing, so it reads higher than that bar and faint labels float above empty space, and I could not tell why California is red like Texas, since its bar had not appeared by 4.95 s.

moving: From the first frame on, bars grow left to right, one grid per second, and the large number and grid name change each second, so no stretch of the five seconds is still.

## film168 westprem_run (mended)

measures: The yearly real-time wholesale power price in West Texas and in Houston, from 2022 to 2026, in dollars per MWh (West Texas was $62.35 in 2022, $59.42 in 2023, $35.71 in 2024 and $42.18 in 2025).

point: Prices in both places fell from 2022 to 2024 and rose a little in 2025, and from 2023 on West Texas costs more than Houston.

unclear: Houston gets no dollar figure of its own, and its label sits low in the grey area away from its line; Houston also starts above West Texas in 2022 and then drops below, but nothing says so; and the title does not say whether each year's figure is an average.

moving: Yes, the two lines and their shaded areas draw left to right from the first frame on, and the large figure changes year by year, so nothing on the chart is still; only the large figure pauses, for about a second each time (at $59.42 between 1 and 2 s, and at $35.71 between 3 and 4 s) while the lines keep moving.
