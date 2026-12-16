# Parts S to Z: the first-five-second readers, word for word (chain 920, session 25001, 16 December 2026)

Each reader was a fresh agent shown six frames (0, 1, 2, 3, 4 and 4.95 s) of one square film and nothing else, with the fixed prompt of Parts E to R. The frames are in `runs/c920/first5/film<N>` (not in git); `runs/c920/first5/index_sz.txt` maps each number to its film. Films 105 to 127 are the 23 square films that passed `check_post_film.py --strict --grid` at 07:48 UTC. ppa_run and reserve_run passed later and were read as films 128 and 129. tprice_run, tprice_map and quake_run were mended on what their readers named and read again as films 130 to 132.

## film105 price_run

measures: The average price American homes paid for a kilowatt-hour of electricity over January to September of each year from 2001 to 2026, in US cents per kilowatt-hour.

point: Home electricity has become steadily more expensive, rising from about 8.5 cents in 2002 to about 13 cents by 2019, with only small pauses along the way.

unclear: The left-axis label reads "20 cents" but sits at the top line, above the plotted values and with no line drawn at 20, so for a moment it looks like part of the big number; and I could not tell why the big number begins at 2002 when the line starts at 2001.

moving: Something changes in every frame: the line and its shaded area draw from left to right, the big number and its year count up, and the "2006: 10.5 cents" and "2014: 12.6 cents" labels appear on the way, so no stretch of the five seconds is still.

## film106 price_map

measures: The percentage change in the average price American homes paid per kilowatt-hour of electricity, January to September 2026 against the same months of 2025, shown state by state on a tile map.

point: Home electricity got more expensive almost everywhere, by 5 to 16 percent, led by DC at +16.4%, with Connecticut (−9.2%, the only blue tile) the one place it fell.

unclear: I couldn't tell whether "49 states" counts DC as a state, why Colorado and New Mexico are grey ("not held"), or whether the blank tiles still to fill (AK, CA, FL and others) are smaller rises or missing data, so I can't judge whether "48 of 49" is right.

moving: Yes, from the first frame on the tiles fill in one state at a time from the largest rise down, the big headline number counts down from DC's +16.4% to Texas's +5.0%, and no stretch of the five seconds is still.

## film107 coopout_run

measures: Average hours a customer went without power on "ordinary days" each year from 2015 to 2025, for electric co-op customers against investor-owned utility customers.

point: In every year shown, a co-op customer was out about 2.4 to 2.6 hours against about 2.0 to 2.2 for an investor-owned utility customer, so co-op customers consistently lose power for roughly half an hour longer.

unclear: I couldn't tell what "ordinary days" means (I guessed it leaves out major storms) or whether the hours are a yearly total per customer, and the year beside the big number sometimes runs slightly ahead of where the line ends (2017 and 2021 show before the line reaches those ticks).

moving: Yes, from the first frame both lines and their shaded areas draw steadily from left to right while the big number and its year update, and no stretch of the five seconds is still.

## film108 coopout_map

measures: The difference in hours without power per customer on ordinary days in 2025 between co-op customers and investor-owned utility customers, state by state, with + meaning co-op customers went longer without power.

point: In most states that have both kinds of utility, co-op customers spent more time without power than investor-owned utility customers, and Maine is far ahead at +6.2 hours.

unclear: I couldn't tell why the big number keeps switching to other states (Kentucky, Utah, Idaho, North Carolina, Mississippi) instead of staying on Maine, the headline extreme, or what counts as an "ordinary day", or whether the hours are a yearly total per customer.

moving: Yes, from the first frame on, Maine's tile goes from pale to dark red, more state tiles fill with red or blue each second, and the big number and state name change every second, so no stretch of the five seconds is still.

## film109 ie_run

measures: The share of Ireland's electricity used by data centres, in percent, each year from 2020 to 2024.

point: Data centres' share of Ireland's electricity rose steeply, from 10.5% in 2020 to about 20% by 2023.

unclear: The 4.95 s frame shows 20.0% for 2023, but the line only reaches just before the 2023 tick, and the "2020: 10.5%" label sits far above its point near the 20% gridline, so for a moment it looks like it belongs to 20%.

moving: Yes, the line and its shaded area draw rightward from the first frame and the big number counts up year by year, though the big number stays on 13.4% (2021) from 1 to 2 s and on 17.3% (2022) from 3 to 4 s while the line keeps moving, so no stretch is fully still.

## film110 tprice_run

measures: The share of American homes on an electricity price that changes with the time of day, each year from 2015 to 2025, in percent of homes.

point: Time-of-day pricing for homes is growing faster and faster: from 3.4% of homes in 2015 to 8.3% by 2022, more than double, with the climb steepest after 2018.

unclear: The year labels ("2016: 3.5%", "2018: 4.2%", "2020: 6.1%") float well above the line, away from the points they name, and "2020: 6.1%" sits above the 10% gridline, so for a moment it looks like a value near 10% instead of a label for a point near 6%.

moving: Yes, from the first frame the line and its shaded area draw left to right while the big number counts up (3.4% to 3.8% to 4.2% to 5.3% to 7.8% to 8.3%), and no stretch of the five seconds is still.

## film111 tprice_map

measures: The share of each US state's homes on an electricity price that changes with the time of day, in percent, for 2025, shown on a tile map of the states.

point: Time-of-day pricing is common in only a few states, led by Colorado (58%), Missouri (53%), California (49%), Michigan (39%), Arizona (38%) and Oklahoma (33%), and most other states are at 10% or less.

unclear: I couldn't tell whether the states that stay blank (WA, AK, PA, MA and others) have no data or are at 0%, since NJ, WV and others show a filled "0%"; the large number also counts down to "0% West Virginia", which pulls the eye to the least important state, and the caption says "changes with the time" where the title says "time of day".

moving: Something changes from the first frame on: Colorado is filled at 0 s, then more states fill in each second from highest share to lowest while the large number and state name change, and no stretch of the five seconds is still.

## film112 quake_run

measures: The yearly number of earthquakes of magnitude 2.5 or more in Oklahoma and in Texas, from 2010 to 2025, counted in earthquakes.

point: Oklahoma's earthquakes rose from about 150 a year to nearly 3,000 around 2015 and then fell back almost as fast, while Texas stayed low and kept climbing slowly until it passed Oklahoma around 2020 (327 in 2021).

unclear: The big red counter follows only Texas (41, 49, 61, 57, 120, 327) while the drama is Oklahoma's spike, so for the first seconds I thought 41 was the headline number. The reddish fill under the Oklahoma line is the Texas colour, so I couldn't tell whose area it was. The "Oklahoma" and "Texas" labels sit far from their lines at first, and the dots cover the "0" on the axis.

moving: Yes, from the first frame on: the lines draw left to right, the counter and its year change every second, and notes fade in ("2011" by 1 s, "2018: Oklahoma 572" by 4 s, "2021: Texas 327" fading in at 4.95 s), so none of the five seconds is still, though the first second is almost empty with the lines barely started at 0.

## film113 tcred_run

measures: The yearly total, in billions of US dollars, of home energy tax credits claimed on Americans' tax returns, for each tax year from 2015 to 2023.

point: The credits stayed around $2.2 to $2.4 bn a year from 2015 to 2018, then rose to $3.4 bn in 2019, $3.6 bn in 2020 and $5.0 bn in 2021, so they more than doubled in a few years.

unclear: I couldn't tell where 2022 and 2023 end up or what caused the jump, and the big number says $3.4 bn for 2019 while the line's end point sits before the 2019 mark, so for a moment the counter and the line didn't seem to match.

moving: Yes, from the first frame the line draws itself left to right, with the big number and its year changing every second and labels fading in, and no part of the five seconds stands still.

## film114 tcred_map

measures: Home energy tax credits claimed in tax year 2023, in dollars for each home, state by state on a tile map of the US, with Hawaii the highest at $210.

point: Hawaii's homes claim by far the most in home energy tax credits, with the West (California $152, Nevada $144) and New England coming next, while much of the middle and South claims far less.

unclear: I could not tell whether "each home" means each household or each tax return, or whether the blank tiles were still to come or had no data, and each newly lit tile (NY, IA, OK) shows in a pale wash that I could mistake for a low value.

moving: Yes, from the first frame the big counter falls (from $210 Hawaii to $99 Florida, $76 Maine, $59 New York, $46 Iowa and $34 Oklahoma) as states fill in from highest to lowest, and no stretch of the five seconds is still.

## film115 nino_run

measures: How far each July-to-September average ran above or below normal in the Pacific's El Nino zone, year by year from 1950 to 2026, in degrees C (it is presumably sea-surface temperature, but the frames never say "sea surface" or "temperature").

point: In the first five seconds the zone swings back and forth around normal from year to year, and every few years it jumps above the dashed "El Nino" line, the biggest jump so far near 1997; no larger point or ending has appeared by 2005.

unclear: I could not tell what "normal" is measured against or what value the dashed "El Nino" line marks, and the "0" axis label is half hidden behind the zero line.

moving: The line is drawing from the first frame and the big figure and year change every second (1953, 1963, 1974, 1984, 1995, 2005), so no stretch of the five seconds is still.

## film116 nino_bars

measures: How far above normal the sea surface was in the Pacific's El Nino zone, averaged over July to September, in degrees C, for the eight warmest such seasons since 1950.

point: July to September 2026 was the warmest in the El Nino zone since 1950, at +2.16 C, well above the next highest, 1997 (+1.79 C) and 2015 (+1.73 C).

unclear: I could not tell what "normal" is measured against, and it says "the El Nino zone" without naming which region or which sea temperature measure.

moving: Yes, from the first frame on: a new bar rises about once a second (1997, 2015, 1987, 1965, 1972), the big number changes to each new bar's value, and labels and two notes fade in, so no stretch of the five seconds is still.

## film117 bigload_run

measures: For each monthly report from May 2025 to March 2026, it shows in GW how much new large-user load ERCOT had approved to switch on in the Texas grid (red line, rising from about 6.9 to 9.0 GW) and how much of it was drawn at one moment (grey area, about 3.5 to 4 GW).

point: Approvals of big new users kept climbing, with a jump around January 2026, while the power they actually drew stayed flat at well under half of what was approved, so the gap keeps widening.

unclear: I couldn't tell what "drawn at one moment" means (which moment, a peak or a snapshot?), who the "big new users" are (data centres?), what the small "10 GW" under the big number refers to (it seems to be the axis top but reads like a second figure), and the drawn number is never given as a figure, only the approved one.

moving: Yes, from the first frame on the chart draws itself from left to right and the big number and date change in every frame (6.9, 7.5, 7.5, 8.8, 8.9, 9.0 GW), so no stretch is fully still, though between 1 s and 2 s the headline figure stays at 7.5 GW while only the date and the line move.

## film118 curtail_run

measures: The total solar and wind power that California's grid curtailed (generated but not used) from 1 January to 12 December of each year, 2015 to 2026, in billions of kWh.

point: Curtailment has climbed steeply, from about 0.2 bn kWh in 2015 to 2.7 bn kWh by 2023, more than ten times as much, with only a small dip in 2021.

unclear: The moving dot often sits higher than the big number says (at 4 s it is near the 2 line while the number reads 1.5 and the label says 2021: 1.47), the "2017: 0.37 bn kWh" label floats far above the point it belongs to with nothing linking them, and 2024 to 2026 had not appeared by the five-second mark.

moving: Yes, from the first second the line and its shaded area keep growing left to right, and the big number and year keep updating (2015, 2017, 2018, 2020, 2021, 2023), with no still stretch in the five seconds.

## film119 curtail_bars

measures: How much solar and wind power California's grid curtailed (threw away), in billion kWh, for April and May of 2025 compared with April and May of 2026.

point: Curtailment roughly doubled from 2025 to 2026: April went from 0.74 to 1.46 billion kWh and May from 0.45 to about 1.45.

unclear: The big number at the top was always one step ahead of the bars, so 1.45 for May 2026 appeared while that bar was still flat at zero, and the note "Most of 2026's rise came in April and May" confused me because the chart shows only April and May, so I could not tell what the rise was measured against.

moving: Something changes in every frame, with bars growing one after another and the big number and its color switching from the first second on, though the frames at 3 and 4 seconds look nearly the same apart from the May 2025 bar growing, so that stretch feels almost still.

## film120 aeo_bars

measures: The chart shows the percentage increase in total US electricity use from 2025 to 2050 in each of the 11 cases of the government's 2026 outlook, with one bar per case, sorted from the lowest case to the highest.

point: Every case so far lands between about +27% and +40%, well short of the dashed +100% "double 2025" line, and a note says "No case comes near double."

unclear: The large number and case name at the top describe the bar that is still growing, before that bar has its own label, so it takes effort to match each name to a bar; with the names changing every second I could not keep track of which case was which, and the film never says which government agency's outlook this is.

moving: Something changes in every frame from the first on: a new bar grows each second, and the large number and case name update. The "Lowest case: +27%" note fades in between 1 s and 2 s, and the "No case comes near double" note appears around 4 s, so no stretch of the five seconds is still.

## film121 aeo_scale

measures: The chart shows US electricity use in trillion kWh: the actual 2025 figure of 4.3, then the 2050 figure in the lowest (5.4) and highest (6.5) of the government's 11 outlook cases, with a fourth bar for double 2025 (8.6).

point: Even the government's highest outlook case for 2050 stays well short of double today's electricity use ("None of the 11 cases reaches double").

unclear: The big number at the top changes before its bar has grown, so 6.5 shows while the red bar is still near zero and 8.6 shows over an empty "Double 2025" slot, and it took me a moment to see that "Alternative Transportation" and "High Electricity Demand" are the names of the cases behind the lowest and highest bars.

moving: Something is moving from the first frame on, since the 2025 bar is already growing at 0 s and the other bars grow one after another, so no stretch of the five seconds is still, though the "Double 2025" bar has only just begun to appear at 4.95 s.

## film122 bluemesa_run

measures: The volume of water held in Colorado's Blue Mesa reservoir on 22 October of each year, from 1969 to 2026, in thousand acre-feet.

point: The reservoir's October level swings a lot from year to year: it usually sits around 600 to 750 thousand acre-feet, with sharp drops to about 220 in the late 1970s and about 263 in 2002, and in five seconds the line has only reached 2010, so I can't see where 2026 ends up.

unclear: The "900 thousand acre-feet" axis label sits right under the big number and its year, so at first it reads as part of that readout, and I couldn't tell why 22 October is the date chosen.

moving: Yes, the line draws itself from the first frame on (at 0 s it already runs to 1971) and moves steadily to 2010, with the big number and year changing every second, so no stretch of the five seconds is still.

## film123 bluemesa_bars

measures: The chart measures how much water Colorado's Blue Mesa reservoir held on 22 October, in thousand acre-feet, comparing the most of 58 years (785, in 1970) with 2025 (396) and 2026 (140).

point: The reservoir held far less this October than last year, which already held about half the record, and 2026 is the lowest of 58 years.

unclear: The title "the most of 58 years, 2025, and 2026" reads awkwardly; the "2026: 140" and "The least of 58 years held" notes float at the 600 to 900 level, far from the 2026 bar; and at 4.95 s that red bar is still only about 40 high while the big number already says 140.

moving: Something moves from the first frame to the last with no still stretch: the 1970 bar grows (0 to 2 s), then the 2025 bar grows while its notes fade in (2 to 4 s), and the big number switches from 785 to 396 to a red 140 as the 2026 bar starts to rise at the very end.

## film124 forecast_run

measures: Summer peak electricity demand as forecast by US utilities, in two sets of filings, one made in 2020 (covering 2021 to 2025) and one made in 2025 (covering 2026 to 2030), shown as an index where each forecast's first year equals 100, across forecast years 1 to 5.

point: Utilities now expect their summer peaks to grow much faster than they did five years ago: the 2025 filing reaches about 113 by year 4, while the 2020 filing stays only a little above 100.

unclear: The chart gives no absolute level such as MW or GW, the big counter runs slightly ahead of the line (it reads "Year 2" and "Year 4" before the line reaches those ticks), the red line runs straight through its own "Filed in 2025: 2026 to 2030" label, and the 2020 line has no number of its own.

moving: Yes, from the very first frame both lines and their shaded areas draw steadily rightward while the counter climbs from 100.0 to 103.5, 108.9 and 113.2, and none of the five seconds is still.

## film125 forecast_bars

measures: It measures how much utilities forecast their summer peak demand to grow over four years, in percent, comparing forecasts filed in 2020 with those filed in 2025, for all 82 areas and again without ERCOT, PJM and MISO.

point: Forecast peak growth jumped from +3.0% in the 2020 filings to +17.8% in the 2025 filings, and even without Texas's grid, PJM and MISO the 2025 figure is +13.1% against +3.3% in 2020, so the jump is not only about those three grids.

unclear: The floating notes in the upper left ("Filed 2020: +3.0%" and "The median area: +2.3%, then +4.9%") point at no bar, and the second one sits on the "10" gridline, so I could not tell which bar the median belongs to; the big number also changes before its bar has finished growing (+17.8% shows at 1 s when the red bar is barely up, +3.3% at 3 s when the third bar is still a sliver, +13.1% at 4.95 s when the last bar has not yet appeared).

moving: Something changes in every second: the bars grow one after another, the big number and its caption change, and the notes fade in, so no stretch is fully still, though from 3 s to 4 s the only change is the third bar rising.

## film126 dualfuel_bars

measures: The capacity, in gigawatts, of gas generators that can burn two fuels, split by whether they can switch to oil and which limits they report (air permit, oil storage, both, or neither); no year, period or place is shown.

point: Most of this capacity can switch to oil but reports limits: about 55 GW report both limits, 45 GW air permit limits only, 14 GW oil storage limits only and 15 GW cannot switch at all, while the red "Neither limit" bar, which looks like the payoff, has not appeared after five seconds.

unclear: The big headline number runs ahead of the bars (at 1 s it says 55 GW while that bar is only about 12 GW high, and at 4.95 s it says 14 GW while the 14 GW label is still a faint ghost), the title's "can burn two fuels" sits oddly beside a "cannot switch to oil" group, and I could not tell what year or region this covers or what the faint "How long their oil lasts is not reported" note refers to.

moving: Something changes from the first frame on, with a bar growing and the big number changing every second, and no stretch of the five seconds is still.

## film127 dualfuel_map

measures: Gas generators that report they can switch to oil, by state, in GW of capacity (147 GW across the US), with no time period given.

point: Florida has by far the most of this capacity (33.3 GW), well ahead of New York (14.6) and North Carolina (11.8), with most other states at a few GW or less.

unclear: I couldn't tell what period or date the figures cover, and the big counter dropping from 33.3 to 0.5 looked at first like a total going down, when it is really naming one state at a time.

moving: Things change from the very first second, with states filling in on the map and the big number and state name switching each second, and no stretch of the five seconds is still.

## film128 ppa_run

measures: What buyers agreed to pay for solar power on long contracts, in 2024 dollars per megawatt-hour, by the year the contract was signed, from 2012 to 2024.

point: Solar contract prices fell steeply, from about $96 a MWh in 2012 to about $23 by 2021, which is roughly a quarter of where they started.

unclear: I couldn't tell whether "long contracts" means power purchase agreements, how long they run, or whose contracts these are (US only? which buyers?), and the five seconds end at 2021, so I don't know whether the price kept falling or levelled off up to 2024.

moving: Yes, the line and its shaded area draw from left to right from the first frame on, the big number counts down year by year and year labels appear as it goes (2015: $51, 2018: $30, and 2021: $23 fading in at the end), with no still stretch anywhere in the five seconds.

## film129 reserve_run

measures: What Texas's grid paid a day ahead to hold power in reserve (responsive reserve), in dollars per MW per hour, shown as one figure for each year from 2022 to 2026, each apparently covering January to October.

point: The price of holding reserve rose from $19.85 in 2022 to $24.50 in 2023, then fell to $6.40 in 2024 and $2.79 in 2025, so it has collapsed since 2023.

unclear: I could not tell what the small "$30 a MW an hour" under the big number means (a cap, a benchmark or a scale?), and while the line was drawing, the moving dot sat at values like about $20 and about $3 that did not match the big number beside it, so I could not tell which figure belonged to which point.

moving: Yes, from the first frame the line and its shaded area draw left to right with a dot leading them and the big number changing year by year, with no still stretch, though the big number stays the same between 1 s and 2 s ($24.50) and between 3 s and 4 s ($6.40) while the line keeps moving.

## film130 tprice_run, final

measures: The share of American homes on an electricity price that changes with the time of day, each year from 2015 to 2025, in percent of homes.

point: Time-of-day electricity pricing is spreading: the share of homes on it went from 3.4% in 2015 to 8.3% by 2022, and the climb gets steeper after 2018.

unclear: The year labels float far from the line ("2020: 6.1%" sits above the 10% gridline, well above where the line is at 6.1%), so they are hard to match to their points, and in five seconds I never saw where 2025 ends up.

moving: Yes, it moves from the first frame on: the line and its shading grow left to right, and the big number and its year count up (3.4% in 2015, 3.8% in 2017, 4.2% in 2018, 5.3% in 2019, 7.8% in 2021, 8.3% in 2022) with labels appearing along the way, and no stretch of the five seconds is still.

## film131 tprice_map, final

measures: The share of homes in each US state on an electricity price that changes with the time of day, in 2025, in percent, shown on a tile map of the states.

point: Time-of-day electricity pricing is uncommon in most states (about 0 to 10%), but a few states have far more: Colorado has the most at 58%, followed by Missouri at 53%, California at 49%, Michigan at 39%, Arizona at 38% and Oklahoma at 33%.

unclear: The big number counts down from Colorado's 58% to Illinois, Connecticut, New York, New Mexico and West Virginia without saying it is a countdown, so the jump from "58% Colorado" to "10% Illinois" made me wonder at first whether Illinois was the next highest, while darker states like Missouri and California never got the big number; it also does not say whether a blank tile (WA, PA, MD) means 0% or no data.

moving: Yes, there is change throughout: by 1 s the six darkest states have filled in, more fill each second after that, and the big number and state name change every second, so no stretch is still (only the title and legend stay fixed).

## film132 quake_run, final

measures: The number of earthquakes of magnitude 2.5 or more in Oklahoma and in Texas each year from 2010 to 2025, as a count of quakes per year.

point: Oklahoma's earthquakes jumped from about 150 a year to nearly 2,800 around 2015 and then fell back below 200 by 2020, while Texas rose slowly from about 41 to 327 in 2021 and passed Oklahoma.

unclear: The big red counter follows only Texas while Oklahoma's peak, the dominant shape on the chart, never gets a number, and on the first frame the "Oklahoma" label floats by the 3,000 line, the "Texas" label sits far to the right of its line, and the starting dots cover the "0" axis label, so at first I couldn't tell which line was which or what the 41 belonged to.

moving: Yes, both lines draw from left to right and the counter and year tick up from the first frame, and no stretch of the five seconds is still.
