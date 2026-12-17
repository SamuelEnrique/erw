# Y25 and Y26: the first-five-second readers, word for word (chain 920, session 25001, 16 December 2026)

Each reader was a fresh agent shown six frames (0, 1, 2, 3, 4 and 4.95 s) of one square film and nothing else, with the fixed prompt of Parts E to Z. The frames are in `runs/c920/first5/film<N>` (not in git); `runs/c920/first5/index_y25y26.txt` maps each number to its film. Every reader said rightly what the chart measures.

- Films 185 to 188 are the first renders of the four square films of Y25 (q735, the wait to connect, batteries and gas plants) and Y26 (q738, EIA's 2026 outlook of electricity sales by region).
- Three were mended on what their readers said, rendered again, and read again by fresh readers (films 189 to 191):
  - `connwait_bars` (185): "(88)" read as unexplained. The figure's line says "88 projects" (189).
  - `connwait_run` (186): "(15)" and "(88)" unexplained, and the red line ran through its name. The names say "projects" and the red name moved (190); the line still crosses it (below).
  - `outlook_bars` (187): every bar began below the zero line, so the two regions whose sales fall drew as small gains; and the US note sat on the Texas label. The bars start at 0 and the two falls are said in a note; the US note stands under the Texas label (191).
- `outlook_run` (188) was not mended: its reader asked only why sales grow, which the table does not say.
- Offered films pass `check_post_film.py --strict --grid`, the Reels with `--safe-bottom 0.13` (`docs/state/c920/posts/check_post_film_y25y26_x.txt`, `_ig.txt`).
- Left for Samuel's eye:
  - the big figure in the bar films names a bar as it starts to grow (185, 187, 189, 191), as in every earlier batch;
  - in `connwait_bars` the axis repeats the two periods, and which pair is gas shows only when the "Gas plants" note fades in, near 5 s (185, 189);
  - in `outlook_bars` the figure walks through regions the bars do not name (187, 191);
  - in `connwait_run` the red line crosses its own name from about 3 s (186, 190): the film names a series beside a point, and on a falling curve every point tried put a line through the words.

## film185 connwait_bars

measures: How many months a typical (median) US project waited between applying to connect to the grid and starting to run. Batteries and gas plants are each split by the years they started running, 2016 to 2020 and 2021 to 2025.

point: The wait for batteries nearly doubled, from 26 months to 50, and recent batteries now wait longer than gas plants. The gas wait also grew, from 38 to 45 months, but less.

unclear: The numbers in brackets, (15), (88), (216) and (100), are not explained. I guess they are project counts, but I could not tell. The x-axis repeats "2016 to 2020" and "2021 to 2025" twice with no batteries or gas label under each pair, so you only learn which pair is which from the floating notes. The gas note does not appear until about 4.95 s. At the end, the big headline number says 45 for gas in 2021 to 2025, but that bar has not risen yet, so I could not see it next to the battery 50.

moving: The bars grow up from zero one after another, and the big number at the top switches to each bar in turn (26, 50, 38, 45). The bars building in sequence helped: the jump of the red battery bar to 50 is the clear moment. The big number distracted me, though. It always runs ahead of its bar. At 1 s it says 50 while the red bar is near 4, at 3 s it says 38 while the gas bar is barely visible, and at 0 s it says 26 while the first bar is around 15. So the number and the picture disagreed for most of the five seconds.

## film186 connwait_run

measures: For US battery projects, the share that waited longer than a given number of months to connect to the grid, from 0 to 120 months. It compares batteries that started running in 2016 to 2020 (grey, 15 of them) with those that started in 2021 to 2025 (red, 88 of them).

point: Batteries now wait much longer to connect than they used to. By about 54 months none of the 2016 to 2020 group were still waiting, but 44% of the 2021 to 2025 group had waited longer than that, and 16% still had at 84 months.

unclear: I took the (15) and (88) to mean numbers of batteries, but nothing says so. The big number gives only the red group's share, so I had to read the grey group's figures off the curve. In the first frame the "2016 to 2020" and "2021 to 2025" labels float near the bottom, away from their lines, so at first I could not tell what they belonged to. From 4 s the red line runs through its own "2021 to 2025 (88)" label and is hard to read there. I could not tell whether the grey shaded area under the red is the older group or just background. In the first second, a "100%" with a thin grey bar does not tell you what the chart is yet.

moving: Both curves were drawing from left to right across the months, each with a dot at its leading end. The big red percentage and the "longer than N months" line counted along with the dot (100%, 94%, 70%, 44%, 23%, 16%). The motion helped. The number ticking down while the red line stayed above the grey one made the gap easy to follow, and the grey line hitting zero at about 54 months while the red kept going was the strongest moment. The red line crossing its own label at the end was the one distracting part.

## film187 outlook_bars

measures: How much more electricity is expected to be sold in each US region in 2030 than in 2025, in terawatt-hours, from EIA's 2026 outlook. One bar stands for one region, and the bars are sorted from the largest gain down.

point: Texas, the red bar at +41 TWh, gains far more than any other region, about three times Florida's +14, which comes next. Every other region adds roughly 4 to 12 TWh. The note says the US as a whole goes from 4,069 to 4,290 TWh, up 5.4%.

unclear: The grey note "The US: 4,069 TWh in 2025..." is printed on top of the red "Texas Reliability Entity region" label, so both are hard to read from 2 s on. The big number at the top changes region every second (Midcontinent / South, PJM / West, California South, California North, Commonwealth Edison), but only Texas and Florida have names on the bars, so I could not tell which bar the big number meant. Every bar starts a little below the 0 line, so the bars do not sit on the baseline. A newly appearing bar also first shows as a stub under the zero line, so for a moment it looks like a fall. At 0 s the big number says +41 while the Texas bar has only reached about 22, so the number and the bar disagree. "Florida, the next" reads as unfinished.

moving: The bars grow in one at a time from left to right, Texas first. At the same time the big number and region name at the top tick down through each region. The bars building up helped: the Texas bar towering over the rest was clear by 1 s. The changing headline number distracted, because it kept naming regions I couldn't find on the chart. By 4.95 s my eye was split between the top number and the bars, and the clash of the US note with the Texas label pulled attention as well.

## film188 outlook_run

measures: How much electricity is sold to customers each year in Texas's grid region, in terawatt-hours, according to EIA's 2026 projection running from 2025 to 2050.

point: Texas power sales are expected to keep rising year after year: about 478 TWh in 2026, about 557 by 2040 and about 580 by 2043. That is roughly a quarter more, and the line looks headed past 600 before 2050.

unclear: I couldn't tell why sales grow, whether it's data centers, population or industry, since nothing says. "Texas Reliability Entity region" is jargon to a casual viewer, and I wasn't sure if it just means Texas or ERCOT. I also couldn't tell whether the first years are actual figures or all projection. Because the axis starts at 0 and the climb is gentle, the rise looks modest, so I didn't know whether I was meant to be struck by it. The "400" and "200" axis labels sit inside the shaded area and are a little hard to read.

moving: A red line with a dot at its tip draws from left to right across the years, and the shaded area under it fills in. At the same time the big headline number and the year beside it tick upward. The counter with the year helped: it made the growth concrete and gave me something to read. But the climb is slow and even, with no turn or surprise in the first five seconds, so the motion was easy to follow and not very gripping. I'd likely have scrolled before it reached 2050.

## film189 connwait_bars (mended)

measures: The median number of months between a US battery or gas plant asking to connect to the grid and starting to run. The projects are grouped by when they started running, 2016 to 2020 or 2021 to 2025.

point: The wait for batteries has about doubled, from 26 months to 50, and is now longer than the wait for gas plants. Gas plants also waited longer, but by less, from 38 months to 45.

unclear: The x-axis repeats "2016 to 2020, 2021 to 2025" twice. Nothing under the axis says the first pair is batteries and the second is gas. I only found out the right-hand pair was gas when the "Gas plants" note appeared just before 5 s. The big number at the top kept getting ahead of the bars. It showed 26 while the first bar was still around 15, and 50 when the red bar was barely off the floor. At the end it showed 45 while the last bar had not yet grown. So for most of each second the headline number and the chart disagreed. The note "Batteries: 26 months, then 50" also appeared before the 50 bar existed. Only one "2021 to 2025" label is red, and I could not tell at first whether that colour meant something beyond "this one".

moving: The bars grew one after another, the big headline number changed four times, and the notes and value labels faded in. The bars growing in sequence helped: they made the 26-to-50 jump feel like a real rise. The big number running ahead of the bars was distracting, because I kept reading a number that did not match anything I could see on the chart. Four headline changes in five seconds is also a lot to keep up with.

## film190 connwait_run (mended)

measures: For US battery projects, the share that waited longer than a given number of months to connect to the grid. The x-axis runs from 0 to 120 months of waiting. Two groups are compared: 88 projects that came online in 2021 to 2025 (red) and 15 that came online in 2016 to 2020 (grey).

point: Newer batteries are waiting much longer to connect. By about 54 months (roughly 4.5 years) none of the 2016 to 2020 projects were still waiting, but 44% of the 2021 to 2025 ones had waited longer than that. 23% had waited more than 6 years and 16% more than 7. The gap between the two lines keeps getting wider.

unclear: I couldn't tell when the wait starts: the request to connect, the start of construction, or something else. "Batteries running 2021 to 2025" probably means they came online in those years, but I wasn't sure. The older group is only 15 projects, so I don't know how much to trust its line. The big number only ever gives the newer group's share, so I had to read the grey group's value off the chart myself. I also didn't know where the red line would end, since at 5 seconds it had reached 84 of the 120 months.

moving: Both lines draw from left to right while the big red number counts down (100%, 94%, 70%, 44%, 23%, 16%) and its "longer than N months" line changes with it. This mostly helped: the gap opening up between the lines is the story, and watching it grow made that clear. It also distracted in three ways. The first second opens on "100%… longer than 6 months", which tells me nothing and gives no reason to keep watching. The headline number changes every second, so I couldn't hold on to any one figure. And from about 3 seconds the red line runs straight through its own label, "2021 to 2025, 88 projects", which made it hard to read. The strongest moment, when the grey line hits zero at 54 months while red is still at 44%, goes by without a pause.

## film191 outlook_bars (mended)

measures: How much more electricity each US region is expected to sell in 2030 than in 2025, in terawatt-hours, according to EIA's 2026 outlook. Each region is one bar, sorted from the largest increase down.

point: Texas (the Texas Reliability Entity region) stands far above everywhere else. It adds about 41 TWh, roughly three times Florida, which comes next with 14. Every other region is clustered around 3 to 12. The whole US grows only 5.4%, from 4,069 to 4,290 TWh, so Texas looks like it carries an outsized share of the growth.

unclear: I couldn't tell why Texas is so far ahead. Nothing in the first five seconds gives a cause such as data centres, industry or population. Many region names mean nothing to a general viewer, like "WECC / California South", "PJM / West", "PJM / Commonwealth Edison" and "Midcontinent / South", and the bars themselves carry no names except Texas and Florida. "Florida, the next" reads as a cut-off phrase. I also couldn't tell how many regions there are in total, or what share of the US's 221 TWh increase Texas makes up. At 0 s the big number already said +41 while the Texas bar was only at about 24, so for a moment the number and the bar disagreed.

moving: Bars grew in from left to right, one region after another, and the big number at the top changed every second to the latest region's value and name (+41, +12, +11, +8, +6, +4). The growing bars helped: the steady staircase falling away from the tall red Texas bar made the point clear. The changing big number distracted me. It pulled my eye to a string of small, unfamiliar regions while the real story, Texas at 41, stayed in a smaller red label. By 4 to 5 s the headline was showing "+4, PJM / Commonwealth Edison", which is the least important number on the screen.
