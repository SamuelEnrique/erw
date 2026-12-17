# Y22 to Y24: the first-five-second readers, word for word (chain 920, session 25001, 16 December 2026)

Each reader was a fresh agent shown six frames (0, 1, 2, 3, 4 and 4.95 s) of one square film and nothing else, with the fixed prompt of Parts E to Z. The frames are in `runs/c920/first5/film<N>` (not in git); `runs/c920/first5/index_y22y24.txt` maps each number to its film. Every reader said rightly what the chart measures.

- Films 174 to 180 are the first renders of the seven square films offered for Y22 (q710, batteries' offers in real time against a day ahead), Y23 (q708 with q688, a modelled 2-hour battery in Winter Storm Elliott) and Y24 (q714, batteries against gas waiting to be built).
- Four were mended on what their readers said, rendered again, and read again by fresh readers (films 181 to 184):
  - `offers_bars` (174): the "Real time" note sat on the figure's words from 4 s. The note stands left of the $50 bar, the square film's axis runs to 70%, and the rows are named "real time, up to $100" (181).
  - `pipe_bars` (178): the long stage names wrapped the big figure into the title from 4 s. Each stage has its short name, and the source line defines the four (182).
  - `pipe_battery_map` (179) and `pipe_gas_map` (180): "being built or built, waiting" read as a typo. The words are "being built or ready to start" (183, 184).
- Every offered film passes `check_post_film.py --strict --grid`, the Reels with `--safe-bottom 0.13` (`runs/c920/check_<id>_<x|ig>.out`).
- Left, as before, for Samuel's eye: the big figure in bar and run films names a step as it starts to grow (films 174 to 177 and 181); a tile not yet filled (light) can be read as the grey "none" in the first five seconds of the maps (179, 180, 183, 184); the readers of 181 and 182 asked what "not applied" means (the source line says it).

## film174 offers_bars

measures: The share of the energy that Texas batteries offered at or below each price level ($0, $25, $50, $100, $250, $1,000) in February 2026, in percent, with separate bars for the day-ahead and real-time markets.

point: Texas batteries offer very little energy at cheap prices and most of it only at around $100 to $250, and they hold back more energy in real time (red bars, up to 41% to 48%) than day ahead (dark bars, under 10%).

unclear: "At or below" should mean the shares only grow as the price rises, but the real-time bar falls from 41% at $100 to about 33% at $250, the big counter shows 48% next to that roughly 33% bar, the counter seems to lag the bars by a step, and at 4 s the "Real time" label overlaps the "or below the price:" line, so I could not tell which number goes with which bar or whether the counter and the bars measure the same thing.

moving: Yes, from the first frame the bars grow left to right and the big counter changes every second (0%, 8%, 4%, 7%, 9%, 48%), switching between red and black and between real time and day ahead, with no still stretch in the five seconds.

## film175 offers_run

measures: For February 2026, the share of Texas batteries' energy (in percent) offered at or below each price, in dollars per MWh from $0 to $1,000, drawn as two cumulative curves, one for real-time offers and one for day-ahead offers.

point: Batteries offer much more of their energy cheaply in real time than in the day-ahead market: about 41% at or below $100 in real time against roughly 9% day ahead, and the gap keeps widening as the price rises.

unclear: The big number and its "at or below $X" label run ahead of the line (at 2 s it reads 27% at $50 while the line has only reached about $38 and 19%, and at 4.95 s it reads 48% at $250 while the line stops near $170 and 45%), the price axis has uneven steps ($25, $50, $100, $250, $1,000) that I noticed only on a second look, the "Real time" label floats high above its line, the big number never gives the day-ahead figure, and I could not tell why the two markets differ so much.

moving: From the first frame the two curves draw steadily from left to right and the big number counts up, and no stretch of the five seconds is fully still; the closest is 2 s to 3 s, when the number stays at 27% while the lines keep moving.

## film176 elliott_bars

measures: What a 2-hour Texas battery earned, in US dollars per MW of power, in each month of 2026 from January to August so far, set against one day, Christmas Eve 2022.

point: Monthly earnings in 2026 peaked at $11,330 in January and then fell to about $2,000 to $5,000 a month; the empty red "24 Dec" slot and the $20,000 axis hint that the single day of Christmas Eve 2022 will beat any whole month, but that bar never appears in the five seconds.

unclear: The big headline number runs a month ahead of the bars (at 1 s it says "$2,800, all of March" while the March bar has barely started), and by 4.95 s I still could not tell what Christmas Eve 2022 earned, which is what the title promises.

moving: Yes, something changes from the first frame on: the bars grow one month at a time from January to August, and the headline number and month change about once a second, so no stretch of the five seconds is still.

## film177 elliott_run

measures: The running total, in US dollars per MW, that a 2-hour battery in Texas would have earned during Winter Storm Elliott, day by day from 19 to 29 December 2022.

point: Almost all of the battery's storm earnings came in about two days around 23 and 24 December, when the total jumped from about $1,000 to about $27,000, more than twice what it earned in all of January 2026 ($11,330).

unclear: At 3 s the big number says $6,237 for 23 December while the line's dot already sits near $16,000, the "10,000" axis label is crossed out by the dashed January line, and I could not tell why January 2026 is the yardstick or what "a MW of power" means here.

moving: Yes, the line, the dot, the dollar figure and the date change from the first second on, and no stretch is still, though from 4 to 4.95 s the line only edges up from $27,756 to $28,387.

## film178 pipe_bars

measures: The planned capacity of US batteries and gas plants in September 2026, in gigawatts, split by how far along each project is: being built, approved, in review or not applied.

point: More batteries than gas plants are under construction (23.3 GW against 13.1 GW) and more are in review, even though gas has more planned overall (71.1 GW against 64.7 GW for batteries).

unclear: From 4 s on, the big number (15.8 GW, then 12.7 GW) breaks onto two lines and runs into the last title line, "are, September 2026", and the "In all" note sits on the 40 GW gridline; I also couldn't tell what "planned: batteries, building or built" covers, since "built" sounds finished, not planned.

moving: It moves from the very first frame, with a bar growing and the big number changing about once a second as each new bar comes in and its label fades up, and no stretch of the five seconds is still, but by 4.95 s the "Not applied" column is still empty.

## film179 pipe_battery_map

measures: Gigawatts (GW) of battery storage in each US state that was under construction, or built and waiting to start, as of September 2026.

point: Texas is far ahead with 8.3 GW, followed by California (4.3) and Arizona (3.4), while most other states have under 1 GW or none.

unclear: The large headline number keeps switching to small states (0.8 Minnesota, then 0.3 Massachusetts, down to 0.1 New Jersey), so Texas's lead stops being the headline; I also couldn't tell whether the plain white tiles (IL, NE, CT, HI) are zero, missing data or not filled in yet, since grey already means "none"; and the label "built or built, waiting" reads like a typo.

moving: Yes, things change from the first frame (Texas is already half-coloured and deepens by 1 s); states then fill in a few at a time and the headline number changes every second, so none of the five seconds is still.

## film180 pipe_gas_map

measures: For each US state, how many gigawatts of gas-fired power plants were under construction, or built and waiting to start, as of September 2026.

point: Texas has far more gas plants being built or waiting than any other state, at 5.4 GW. Next is Mississippi at 1.7 GW, and every other state shown has under 1 GW.

unclear: I couldn't tell the difference between a pale square and a grey dashed square ("none") at a glance. Pale squares like PA, NY, MN, UT and NE have no number, so I don't know whether they mean zero or no data. I also couldn't tell why the big number counts down through small states instead of staying on the leader.

moving: Yes, it changes from the very first second and doesn't stop. At 0 s only Texas is shaded, and each second more states take their colour and number while the big headline figure switches to a new state (5.4 Texas, 0.8 Kentucky, 0.6 Missouri, 0.4 Nevada, 0.1 New Mexico, &lt;0.1 Illinois). No stretch of the five seconds is still.

## film181 offers_bars (mended)

measures: For February 2026, the share (in %) of Texas batteries' offered energy priced at or below each price threshold ($0, $25, $50, $100, $250, $1,000), shown separately for real-time and day-ahead offers.

point: Batteries offer far more of their energy cheaply in real time than day ahead: by $100, 41% of real-time energy is offered against about 9% day ahead, so most day-ahead energy appears to be held back at high prices.

unclear: The day-ahead bars sit between the price ticks, so I could not tell which price each belongs to; the big counter runs ahead of the bars (it said 7% and 9% while those dark bars were still short, and 48% at $250 while that bar stood near 33% with no label), and I never saw the $1,000 bars or whether the dark bars are cumulative like the red ones.

moving: Yes, from the very first frame the big percentage and its caption change every second and the bars grow pair by pair from left to right, with no still stretch in the five seconds.

## film182 pipe_bars (mended)

measures: The chart measures the capacity, in gigawatts, of US batteries and gas plants in the planning pipeline in September 2026, split by stage: being built, approved, in review and not applied.

point: More battery capacity than gas is being built, approved and in review at each stage so far (23.3 vs 13.1, 5.4 vs 5.5, which is about even, and 15.8 vs 12.7), yet the note says gas has more planned in all (71.1 GW against 64.7 GW), so the gas lead must sit in the "Not applied" stage, which had not appeared by 5 seconds.

unclear: I could not tell what "Not applied" means (not yet applied for a permit or grid connection?), why projects already "being built" count as "planned," or whether battery GW means power or storage; also the big number shows its full value (23.3 at 0 s, 13.1 at 1 s) before its bar has reached that height, and the "In all" note sits on top of the 40 GW gridline.

moving: Yes, something moves from the first frame on: the bars rise one after another, about one a second, and the big headline number and its label switch with each bar, so no stretch of the five seconds is still.

## film183 pipe_battery_map (mended)

measures: Battery capacity in GW, by US state, that was under construction or built and waiting to start in September 2026.

point: Texas has far more batteries in the pipeline than anywhere else (8.3 GW), ahead of California (4.3) and Arizona (3.4), while most other states have under 1 GW or none.

unclear: After the first frame the big headline number moves to ever smaller states (Minnesota 0.8, then down to New Jersey 0.1), which takes my eye off Texas, and I could not tell whether the plain white tiles (IL, NE, MO, TN, SC, GA, HI and others) mean zero, a state not yet shown, or something different from the grey "none" tiles.

moving: Yes, it changes from the first frame on, since by 1 s the West has filled in and every second after that more states colour in and the big number and state name change, so no stretch of the five seconds is still.

## film184 pipe_gas_map (mended)

measures: The chart measures the gigawatts of gas-fired power capacity under construction, or built and waiting to start, in each US state as of September 2026.

point: Texas stands far above every other state with 5.4 GW, Mississippi comes next with 1.7 GW, and every other state shown has under 1 GW.

unclear: I could not tell how the plain light tiles that never filled in (MN, NY, PA, UT, NE, DC and others) differ from the grey dashed "none" tiles, so I don't know whether they mean zero or simply had not been revealed yet, and the big counter jumping from state to state made it hard to tell whether it was ranking the states or just naming the latest one to fill in.

moving: Yes: Texas is already fading in at 0 s, and then state tiles keep filling in with colour while the big number and state name change every second, so no stretch of the five seconds is still.
