# Y20 and Y21: the first-five-second readers, word for word (chain 920, session 25001, 16 December 2026)

Each reader was a fresh agent shown six frames (0, 1, 2, 3, 4 and 4.95 s) of one square film and nothing else, with the fixed prompt of Parts E to Z. The frames are in `runs/c920/first5/film<N>` (not in git); `runs/c920/first5/index_y20y21.txt` maps each number to its film. Every reader said rightly what the chart measures.

- Films 169 to 172 are the first renders of the four square films offered for Y20 (q684, Canada's winter trade) and Y21 (q688, a modelled 2-hour battery's January).
- One was mended on what its reader said, rendered again, and read again by a fresh reader (film 173):
  - `canwin_run` (170): the line climbed past the top labelled tick (15 TWh), and "winter" was not defined. The 20 TWh tick is back, and the words under the figure say "December to February of the winter" (173). The 173 reader read the "20 TWh" tick under the big figure as part of it at first: the trade-off of film 162 (a unit on the top tick, or a line past it); left for Samuel's eye.
- Every offered film passes `check_post_film.py --strict --grid` (`check_post_film_y20y21_x.txt`; the Reel of `canwin_run` with `--safe-bottom 0.13`, `check_post_film_y20y21_ig.txt`). The Reels of the other three were 32 to 40% empty and are not offered.
- Left, as before, for Samuel's eye: the big figure in bar films names a bar as it starts to grow (films 169, 171 and 172; each reader saw the number and the bar briefly disagree).

## film169 canwin_bars

measures: Canada's net electricity sales to the US (what it sold minus what it bought back) in each December-to-February winter from 2008-09 to 2025-26, in terawatt-hours (TWh).

point: Canada's winter net sales to the US mostly rose to a peak of 16.5 TWh in 2016-17 and have eased since to about 11 to 13 TWh, and the red 2025-26 label hints that the latest winter is the real story, which five seconds don't reach.

unclear: I couldn't tell why 2025-26 is marked in red or what happens there, and the big counter keeps showing a winter's full value while that winter's bar is still growing toward it (5.7 TWh beside a bar near 3.4 at 0 s), so for a moment the number and the bar disagree.

moving: Yes, from the very first frame the bars grow in one by one from the left while the big number and its winter label count up with them, and no stretch of the five seconds is still.

## film170 canwin_run

measures: Canada's electricity sold to the US and bought back from it each winter, 2008-09 to 2025-26, in terawatt-hours (TWh) per winter.

point: Canada sells the US several times more power than it buys back each winter, with winter sales rising to a peak of 18.5 TWh in 2016-17 and then easing to about 15 to 16 TWh, but by 4.95 s the chart has only reached 2020-21 and no takeaway has been stated.

unclear: The big red number changes every second (14.2, 11.7, 13.4, 18.5, 14.6, 15.9) and only follows whichever winter is being drawn, so I could not tell which figure matters; at 0 s it reads 14.2 TWh for 2009-10 while the dot sits near 13; the line climbs past the top "15 TWh" gridline with no scale above it; the "10" label sits on the line's start; and "winter" is never defined (which months).

moving: Yes, from the first frame the two lines and their shaded areas grow left to right one winter at a time, the dots and the big number update with them, and no stretch of the five seconds is still.

## film171 batjan_bars

measures: It shows what a 2-hour battery in Texas would have earned in each month of 2026, January to October, in dollars per MW of power on a day-ahead schedule.

point: January was by far the best month at $11,330 per MW, about 27% of the ten months' total and more than double any other month, and most of that came from reserves.

unclear: I couldn't tell what "day-ahead schedule" and "from reserves" mean, and the big number changes to each new month before its bar finishes growing (for example "$5,118 Apr 2026" while the April bar still stood near 1,500), so the number and the bars briefly disagree.

moving: Yes, from the very first frame the January bar is already growing and the bars then fill in one month at a time, about two months a second, with the big number and month label changing as they go, and no stretch of the five seconds is still.

## film172 batrev_bars

measures: How much money a 2-hour battery in Texas would have earned per MW of power over January to October of each year from 2022 to 2026, in US dollars, one bar per year.

point: Earnings rose from about $256,000 in 2022 to a peak of about $404,000 in 2023, then collapsed to about $98,000 in 2024 and about $47,000 in 2025, so this kind of battery now earns a small fraction of what it did.

unclear: The big headline number runs ahead of the bars (it says $255,778 while the 2022 bar is still near 150,000, and $46,887 while the 2025 bar is barely off zero), so for a moment the number and the bar don't match; the 2026 label is red but its bar was still empty at five seconds, so I couldn't tell whether 2026 is the low point or the recovery the chart is building toward.

moving: Something moves the whole time, with bars growing one after another and the headline number and year changing about every second; the closest thing to a pause is the last second, where the headline stays at $46,887 (2025) while only the 2025 bar grows and its label fades in.

## film173 canwin_run (mended)

measures: The total electricity Canada sold to the US and bought back from it each winter (December to February), from 2008-09 to 2025-26, in terawatt-hours (TWh).

point: Canada sells far more power to the US in winter than it buys back, with sales rising to a peak of about 18.5 TWh in 2016-17 and then easing to about 15 TWh, but five seconds don't reach the recent winters, so I can't tell where the story ends.

unclear: I couldn't tell what the takeaway was going to be, since the newest winters hadn't drawn yet; the small "20 TWh" axis label sits right under the big red number, so it reads at first like part of the headline; and the "10" and "Bought back" labels sit on the lines and shading.

moving: Yes, from the first frame both lines draw steadily to the right and the big number and its year change each second, with no still stretch in the five seconds.
