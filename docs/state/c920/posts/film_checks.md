# The films of chain 920, checked before they are kept (15 December 2026)

Six films, each 10 seconds at 30 fps. They cover the top three findings, each in two chart types:

| Finding | Chart type 1 | Chart type 2 |
|---|---|---|
| The map | `map_price`, a tile map | `map_price_lines`, two lines |
| Easter | `easter_run`, one line | `easter_bars`, ranked bars |
| Gasoline | `gas_run`, two lines | `gas_bars`, bars by year |

Each film comes in two shapes:

- `_x`: 2160 x 2160, the square for LinkedIn and X.
- `_ig`: 2160 x 3840, for Instagram Reels, with the bottom 13% left clear for the app's controls.

Each film has a thumbnail, `_thumb.png`, made from its last frame. The films are in `docs/research/motion/posts/c920/films/` and the specs in `motion/specs/posts/c920/`. Every film was rendered under `scripts/buildlock.py` (lock names `c920-stills` and `c920-films`). Nothing was posted anywhere.

## The four checks

1. **Something moves from the first frame, the motion is spread over the 10 seconds, and there is no idle stretch.**

   `scripts/check_post_film.py --strict --grid` passes all twelve films. Full output is in `check_post_film_x.txt` and `check_post_film_ig.txt`:
   - longest still stretch in the first 8 s: 1.0 s or less (the limit is 1.5 s);
   - final hold: 1.5 s (the limit is 2 s);
   - empty share of the last frame: 12% to 24% (the limit is 25%);
   - front load: 5% to 30% (the limit is 50% under `--strict`).

   Two films failed the first render, `easter_bars` in both shapes and `easter_run` Reels, by an empty band in the last frame (26%, 32%, 28%). The bars' top and the line's range were tightened and the Reels title set to three lines, and both were rendered again.

2. **The header and title stand from frame one.**

   Twelve frames of each square film were looked at, at 0, 0.9, 1.8 s and so on to 9.95 s (`docs/research/motion/posts/c920/frames/sheet_<film>.png`). "ERW Research" and the title are on screen in every frame from 0.00 s.

   What the twelve frames show:
   - **map_price:** DC fills first (+16.4%), the states fill in order of their rise, Connecticut turns blue at about 7 s, and the United States figure (+6.1%) settles at 7.2 s.
   - **map_price_lines:** the 2026 and 2025 lines draw month by month. The 2026 line is above in every month, and the gap closes by September.
   - **easter_run:** the year draws day by day, and Easter is named at about 2.7 s and Christmas at about 7 s.
   - **easter_bars:** the 25 quietest days rise from the 25th to the 1st. Christmas is third from the left, at 0.9 s, and Easter is last.
   - **gas_run:** the 2026 line rises above 2025 from March.
   - **gas_bars:** the 2026 bar rises first, reaching $3.85 by 2.7 s, then 2016 to 2025 fill in.

3. **An agent shown only the first 5 seconds can say what the chart measures.**

   Six fresh agents each saw six frames of one square film (0, 1, 2, 3, 4 and 4.95 s) and nothing else. All six said correctly what the chart measures. The answers, shortened:

   | Film | "measures" (the agent's words, shortened) | Pass | What confused it |
   |---|---|---|---|
   | map_price | change in the average price households paid a kWh, Jan to Sep 2026 against 2025, by state | yes | which state fell was not yet shown at 5 s; what the grey Colorado and New Mexico tiles mean (the source line says so, but it appears at 8 s) |
   | map_price_lines | the average price US households paid, cents a kWh, each month of 2026 against 2025 | yes | the "2026" label sat on the axis unit (mended: the unit moved to the top line); the figure's month ran a little ahead of the line |
   | easter_run | electricity the Lower 48 drew each day of 2025, billion kWh | yes | the Easter label pointed at no particular dip (mended: a marker under the point) |
   | easter_bars | daily electricity drawn, billion kWh, the 25 lowest days of 2025 ranked | yes | the axis starts at 9.0, so small differences look large; "Christmas 23rd" could read as 23 December |
   | gas_run | weekly US average price of a gallon of regular, 2026 against 2025 | yes | the "2026" and "2025" names overlap at the start |
   | gas_bars | the average price of a gallon of regular, each year 2016 to 2026 | yes | the 2022 bar that the title names had not risen by 5 s |

   The two mends were rendered again and checked again under check 1.

4. **Every figure in words is a row's own value.**

   `build_specs.py` reads only the answer CSVs and checks each figure it says against `answers.json`: 30 checks, all equal (`specs_check.txt`).

## Faults left for the owner

- `easter_bars` starts its bars at 9.0 billion kWh, not at zero, so the differences look larger than they are. The line film `easter_run` does not have this fault. Drop the bars, or keep them with the axis as it is: the owner's choice.
- In `gas_bars`, the 2022 bar the title names rises at about 6 s, not in the first five seconds.

## Part E: diesel, the household bill, sun and wind (session 25001, 15 December 2026, 11:47 to 12:25 UTC)

The top three of Part E, each in two chart types, square (LinkedIn and X) and Reels, each with a thumbnail from its last frame: `diesel_run`, `diesel_bars`, `bill_run`, `bill_bars`, `sunwind_run`, `sunwind_bars` in `docs/research/motion/posts/c920/films/`. Specs by `build_specs20.py` (39 figure checks, all equal, `specs_check20.txt`). Rendered under `scripts/buildlock.py` (lock names `c920-stills2` and `c920-films2`). Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all twelve (`check_post_film20_x.txt`, `check_post_film20_ig.txt`, Reels with `--safe-bottom 0.13`). The first render failed four films on the empty band of the last frame (26% to 32%). Mends: the bars' top tightened; the Reels titles set to their true line count; the bill's line drawn from zero (the square and the Reels now share the zero base; a 7.8% rise looks as small as it is); a title for sun and wind that states the finding; larger type for the sun and wind bars in the square (scale 1.08). Each was rendered again and checked again.
2. **The header and title stand from frame one.** Twelve frames of each square film, 0 to 9.95 s (`frames/sheet_<film>.png`): "ERW Research" and the title are on screen from 0.00 s in all six. The lines draw month by month or week by week to about 7 s; the bars rise one after another to about 7 s; the source line arrives at about 8 s, as in Part D's films.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Eleven fresh agents, each shown six frames (0, 1, 2, 3, 4, 4.95 s) of one square film and nothing else: six on the first render, five on the mended films. All eleven said correctly what the chart measures.

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | diesel_run | the weekly US average price of a gallon of diesel, 2026 against the same weeks of 2025 | yes | the red line crosses the "2026" label at the start: left, minor |
   | diesel_bars | the average price of a gallon of diesel each year 1995 to 2026, in dollars of the day | yes | **true:** the top axis label "$4 a gallon" was cut at the left edge and read "a gallon". Mended to "$4" and checked again (film 13: no axis fault). Left: by 5 s the grey bars reach only about 2011, so 2022 is not yet seen |
   | bill_run | the average US household's monthly bill, dollars a month, 2026 against 2025 | yes | "this year" unclear: **mended**, the title now begins "From January to September". Film 14 then named the "2026" label sitting on the "$200 a month" axis label: **mended**, the unit moved to the $100 line |
   | bill_bars | the average household's monthly bill, January to September, US and Ohio, 2025 and 2026 | yes | **true:** $155 to $168 reads as 8.4%, not 7.8%, from rounding. Mended: the bars show cents ($155.47, $167.61, $150.24, $169.70); film 15 then read both percentages right |
   | sunwind_run | monthly US output of solar plants and wind farms, million MWh, January 2025 on | yes | **true:** "they take turns" overstated it, since the wind line is above the sun's in most months. Mended: the title now says only "solar plants make most in summer, wind farms in winter and spring", with the 47% figure; the sun's three best months and the wind's three best months are checked against the rows |
   | sunwind_bars | US solar and wind output, million MWh a month, June against December and summer against winter | yes | "nothing says which grid": **mended** ("In the US" in the title, "made in the US by" in the ticker). Left for the owner: the seasons compared come from different years (sun: June and December 2025; wind: winter 2025/26 against summer 2026) |

   **Left for the owner, of the film grammar, not of these films:** in the bar films the big figure shows a bar's value as that bar starts to grow, so for a moment the figure leads the bar (three agents named it); in the line films the month named runs a little ahead of the dot. Both come from `PostFilm.tsx` as on `wip/c880-research` and hold for Part D's films too.
4. **Every figure in words is a row's own value.** `build_specs20.py` reads only the answer CSVs and checks each figure it says against `answers20.json`: 39 checks, all equal.

## Part F: the month bills peak, the gas price homes paid, West Texas below zero (session 25001, 15 December 2026, 12:50 to 13:25 UTC)

Two findings passed round Y4 (the month bills peak, the gas price homes paid). The third film is a trade note, West Texas below zero: in Y4 both professionals stopped for it in every draw and six of six would pass it on, but the outsider never stopped. It was filmed for LinkedIn and X. Each finding has two chart types, square and Reels, each with a thumbnail from its last frame: `peak_map`, `peak_run`, `gasprice_run`, `gasprice_bars`, `west_run`, `west_bars` in `docs/research/motion/posts/c920/films/`. The specs are built by `build_specs_f.py`, with 99 figure checks, all equal (`specs_check_f.txt`). Films and stills were rendered under `scripts/buildlock.py` (lock names `c920-stills-f` and `c920-films-f`). Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes eleven films (`check_post_film_f_x.txt`, `check_post_film_f_ig.txt`, Reels with `--safe-bottom 0.13`).
   - **West Texas bars, Reels, is not offered.** After three mends it was still 27% empty: tighter top, larger type, title on four lines. The bare space above the two short hub-average bars is the finding's own shape, and only the outsider's channel needs Reels. The failed render is kept out of the films folder.
   - **Stills mended before the films:**
     - The gas source ran to a fourth line and was cut.
     - The gas bars' title ran to four lines, into the figure, and the "$13.68" label marked 2008 as if it were the earlier high (2006 was higher). The label was dropped.
     - The series names in the bill run crossed their own lines: Washington State was swapped for Montana, whose January starts clear of the US line.
     - The West run's names sat at the lines' starting values, near zero.
2. **The header and title stand from frame one.** In twelve frames of each square film, 0 to 9.95 s (`frames/sheet_<film>.png`), "ERW Research" and the title are on screen from 0.00 s in all six films. The map's tiles light up one at a time to about 7 s, lines draw to about 7 s, and bars rise one after another to about 7 s. The source arrives at about 8 s.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Fifteen fresh agents (films 18 to 32), each shown six frames of one square film and nothing else: six on the first render, then nine on mended films. All fifteen said correctly what the chart measures.

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | peak_map | each state's average home bill, dearest summer month against dearest winter month, 2025, in % | yes | **true:** "35 plus 14 is 49 of 50" (film 18): the title now names Maine ("and in Maine in March"). The longer title then sat under the figure (film 24): **mended**, title on four lines and the figure's words on one. **True:** no winter state lit up within five seconds (films 18, 24, 28): **mended**, tiles light up by size of the difference, either sign (film 32: Montana turns blue within five seconds). Left for the owner: Maine's tile is blue (its dearest summer month 12% below its dearest winter month) while the title says its bill peaked in March; the source says so, and a reader of five seconds could not tell how March was counted |
   | peak_run | the average US home's monthly bill, dollars a month, 2025, with Montana | yes | "$100 a month" sat on the lines (film 19): **mended**, the unit moved to $200. Then "no $150, uneven gaps" (film 25): **mended**, ticks at $100 steps. Left: the big figure follows only the US line (film 29) |
   | gasprice_run | what US homes paid for natural gas each month, January to July, 2026 against 2025, dollars per thousand cubic feet | yes | the dot runs ahead of its month (film 20): film grammar, left for the owner as in Part E |
   | gasprice_bars | the price homes paid for gas, January to July of each year 2001 to 2026, dollars per thousand cubic feet, not adjusted for inflation | yes | the figure leads its bar (film 21): film grammar, left. "Whether each bar is also January to July": the figure's words say "January to July of" before each year |
   | west_run | cumulative hours the real-time price at ERCOT's West hub was below zero, 2026 against 2025 | yes | **true:** the names floated over the lines' path (film 22), then the lines crossed the 2025 name (film 26): **mended**, the names stand as a legend at top left, above where either line reaches (film 30). "Power below zero" did not say price: **mended**, "the real-time price" |
   | west_bars | hours the real-time price was below zero, 1 January to 13 December, hub average and West hub, 2025 and 2026 | yes | **true:** the figure covered the "1,000" tick (film 23), then 619 rose past the top tick (film 27): **mended**, no ticks but zero, since every bar carries its value. The figure leads its bar: film grammar, left. The near-black bar is the comparison year, as in Part E's bars |

4. **Every figure in words is a row's own value.** `build_specs_f.py` reads only the answer CSVs and checks each figure it says against `answersF.json`: 99 checks, all equal, among them all 26 years of the gas price, all 50 states' summer-against-winter bill, and the 35, 14 and Maine counts.

## Part G: the household price since 2020, California's batteries at 7 pm, Texas above 80 GW (session 25001, 15 December 2026, 13:48 to 14:30 UTC)

**What was filmed.** One finding passed round Y5 with readers who would pass it on: the household price since 2020. Two trade notes were filmed for LinkedIn and X: California's batteries at 7 pm and Texas above 80 GW. In each, six of six professionals stopped and would pass it on, and the outsider never stopped. Heating oil passed R4 but has stills only, since its data end in October.

**The files.**
- Each finding has two chart types, square and Reels, each with a thumbnail from its last frame. They are in `docs/research/motion/posts/c920/films/`: `since20_map`, `since20_bars`, `cabatt_run`, `cabatt_bars`, `tx80_run`, `tx80_bars`.
- The specs are built by `build_specs_g.py`, with 67 figure checks, all equal (`specs_check_g.txt`).
- Films and stills were rendered under `scripts/buildlock.py`, lock names `c920-stills-g` and `c920-films-g`. From 14:22 UTC every render goes through `runs/c920/render_locked.sh`, which deletes the Temp folders that render made (chain 900's request, after drive C filled at 14:12).
- Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all twelve films (`check_post_film_g_x.txt`, `check_post_film_g_ig.txt`, Reels with `--safe-bottom 0.13`). Mended to get there:
   - **The price bars.** Bars of seven places' % rise left an empty wedge over the short bars (37% empty in Reels). They became cents a kWh in 2020 and 2025 for Iowa, the US and DC, which also shows that all three started near 12.5 to 13 cents.
   - **The Texas run.** It ran flat from January to June for half the film. It is now drawn from 1 June, since no 2026 hour above 80 GW falls outside June to October (checked). 2025's one February hour starts its line at 1.
   - **The two runs in Reels.** Each carries a table figure in its empty corner: batteries 7.7 GW against gas 7.2, and Texas's busiest hour, 91.1 GW on 22 July. Each figure is checked.
   - **Three renders failed when drive C filled** at 14:12 UTC. They were rendered again at 14:15 and checked whole.
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_<film>_<shape>.png`. "ERW Research" and the title are on screen from 0.00 s in all twelve.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Twelve fresh agents (films 33 to 44), each shown six frames of one square film and nothing else: six on the first render, then six on mended films. All twelve said correctly what the chart measures.

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | since20_map | each state's % rise in the household price a kWh, 2025 against 2020, before inflation | yes | **"Before inflation" made me stop** (film 33). It stays: it is the true condition. Tiles still blank at 5 s: they light up by size of rise, to about 7 s |
   | since20_bars | cents a kWh households paid, Iowa, the US and DC, 2020 and 2025 | yes | **True:** the 74% could not be checked in 5 s (film 34). **Mended:** both DC bars rise first (film 39). Left: Iowa 2025 is black and DC 2025 red, which marks the point, not a category |
   | cabatt_run | running count of days batteries gave more power than gas from 7 to 8 pm, 2026 against 2025 | yes | **True:** the year names floated away from their lines, and "beat" was unclear (film 35). **Mended:** each year is named beside its own line, and the words are "gave more power than" (film 40) |
   | cabatt_bars | average GW from 7 to 8 pm, gas and batteries, 2025 and 2026 | yes | **True:** the 2026 battery bar, then the 2026 gas bar, were not up within 5 s (films 36 and 41). **Mended:** both 2026 bars rise first (film 44: both read by 2 s). Left: the figure leads its bar (film grammar, as in Parts E and F) |
   | tx80_run | running count of hours ERCOT's demand was above 80 GW, June to October, 2026 against 2025 | yes | **True:** the year names floated (film 37). **Mended:** each named beside its line (film 42). Left: 2025's name stands before its grey line is drawn |
   | tx80_bars | ERCOT's demand in its busiest hour of each year, 2019 to 2026, GW | yes | **True:** "demand" was not said (film 38). **Mended:** "ERCOT's demand in the busiest hour of the year" (film 43). Left: the earlier record (2024, 85.5 GW) rises after 5 s |

4. **Every figure in words is a row's own value.** `build_specs_g.py` reads only the answer CSVs and checks each figure it says against `answersG.json`: 67 checks, all equal. They include every state's rise, each October's heating oil and propane price from 2012, each year's busiest Texas hour, and the days and means of the battery hour.

## Part H: hours without power, the US share of the world's oil, energy jobs (session 25001, 15 December 2026, 19:19 to 19:45 UTC)

**What was filmed.** Three findings passed round Y6 by R4: hours without power (3 of 3, 8 of 9 stops), the US share of the world's oil (3 of 3) and energy jobs (2 of 3). EIA's 2027 price also passed but is stale, so it is for Samuel's ruling and has no film.

**The files.**
- Each finding has two chart types, square and Reels, each with a thumbnail from its last frame. They are in `docs/research/motion/posts/c920/films/`: `outage_map`, `outage_run`, `oil_run`, `oil_bars`, `jobs_bars`, `jobs_map`. `outage_wo_map` is a still only.
- The specs are built by `build_specs_h.py`, with 137 figure checks, all equal (`specs_check_h.txt`).
- Every render ran through `runs/c920/render_locked.sh`: the build lock, then the render's own Temp folders deleted.
- One change to `motion/src/PostFilm.tsx`: a tile map's blue "fell" square is not drawn when its words are empty. Hours without power cannot fall below zero.
- Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all twelve films (`check_post_film_h_x.txt`, `check_post_film_h_ig.txt`, Reels with `--safe-bottom 0.13`). Mended to get there:
   - **The oil bars.** Six bars, crude and all liquids for three producers, crowded their labels and left 27 to 33% empty. They became crude oil alone for the three, with the figure inside the plot. All liquids are in the run.
   - **The jobs bars.** 32 to 39% empty above coal and wind. The figure moved inside the plot (square 20%). In Reels it took a larger scale and a note above coal and wind: "solar alone: 2.9 times as many jobs as coal", a checked figure (22%).
   - **The outage run in Reels.** 26% empty. It took a larger scale and end words naming the worst year held, "2024, 11.0 hours", a checked figure (22%).
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_<film>_<shape>.png`. "ERW Research" and the title are on screen from 0.00 s in all twelve.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Ten fresh agents (films 45 to 54), each shown six frames of one square film and nothing else: six on the first render, then four on mended films. All ten said correctly what the chart measures.

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | outage_map | hours without power for the average customer in each state, 2025, storms included | yes | **True:** the title said 17 and the tile 16.9 (film 45). **Mended:** the title says 16.9 (film 51). Left: tiles still blank at 5 s, since they light up from the most hours down |
   | outage_run | average hours without power a year from 2015, storms included and left out | yes | The figure leads the head by part of a year (film 46): the film grammar, as in Parts E to G. Left: 2024's 11.0 comes after 5 s |
   | oil_run | yearly oil and other liquids, the US, Saudi Arabia and Russia, from 2005, million barrels a day | yes | **True:** Saudi Arabia's and Russia's names stood before their lines were drawn (films 47, 52). **Mended:** each is named by a note as the line passes 2009 and 2014 (film 54). Left: "Russia" sits low in the grey fill; the doubling is reached after 5 s |
   | oil_bars | crude oil alone, January to June 2026, Saudi Arabia, Russia, the US, million barrels a day | yes | Russia's bar is not up by 5 s (film 48). Left: the US and Saudi Arabia, the point, are up by 4 s |
   | jobs_bars | US jobs in 2025, thousands, coal, wind, solar, gas and oil | yes | **True:** the gas caption ran into its bar's label (film 49). **Mended:** short row names (film 53). Left: the figure leads its bar (film grammar) |
   | jobs_map | solar jobs for each coal job, each state and DC, 2025 | yes | The blue coal-led states come last, after 5 s (film 50). Left: the tiles light up from the largest ratio down, and the legend names blue from frame one |

4. **Every figure in words is a row's own value.** `build_specs_h.py` reads only the answer CSVs and checks each figure it says against `answersH.json`: 137 checks, all equal. They include every state's hours with and without major storms, each year's US hours from 2015, each producer's yearly oil from 2005, the five sources' jobs and four states' solar per coal job.

## Part I: home energy as a share of income, Christmas the quietest day, gasoline at Christmas (session 25001, 15 December 2026, 20:07 to 20:31 UTC)

**What was filmed.** Three findings passed round Y7 by R4: home energy as a share of income (3 of 3, 6 of 9 stops, 2 pass-ons), Christmas the quietest day of last winter (3 of 3) and gasoline at Christmas against the summer (3 of 3). Wind's share by state also passed, and is a still only: three candidates take the films.

**The files.**
- Each finding has two chart types, square and Reels, each with a thumbnail from its last frame. They are in `docs/research/motion/posts/c920/films/`: `burden_bars`, `burden_map`, `xmas_run`, `xmas_bars`, `gas_xmas_run`, `gas_xmas_bars`. Stills only: `burden_cost_map`, `wind_map`, `wind_bars`.
- The specs are built by `build_specs_i.py`, with 161 figure checks, all equal (`specs_check_i.txt`).
- Every render ran through `runs/c920/render_locked.sh`: the build lock, then the render's own Temp folders deleted.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all twelve films (`check_post_film_i_x.txt`, `check_post_film_i_ig.txt`, Reels with `--safe-bottom 0.13`). On the first render seven passed. Mended to get the rest there:
   - **The gasoline run, both shapes.** 30% and 29% empty above the lines. The plot's top came down to the dearest summer plus 20 cents, "cheaper at Christmas in 25 of the 35 years" stands as end words at the top right, and Reels took a larger scale (24% and 22%).
   - **The three bar films in Reels.** Burden 36%, Christmas 28%, gasoline 27% empty, all in the tall plot above short bars. The ticker moved inside the plot, the scale went up, the burden film's row names were shortened ("30-60%", and "of area median" in the figure's line, which had run into the tall bar), and its dollar note now stands to the left of the tall bar (25%, 24%, 22%).
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_<film>_<shape>.png`. "ERW Research" and the title are on screen from 0.00 s in all twelve.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Seven fresh agents (films 55 to 61), each shown six frames of one square film and nothing else: six on the first render, then one on the mended gasoline run. All seven said correctly what the chart measures.

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | burden_bars | share of household income spent on home energy, 2022, six income groups, percent | yes | Two middle bars not up by 5 s (film 55). Left: the poorest and the top group, the point, are up by 4 s; the groups are named in words under the figure |
   | burden_map | share of income the poorest spend on home energy, each state, 2022 | yes | The figure counts down the states, and the reader took a moment to see it (film 56); Washington, named in the title, lights last. Left: the film grammar, as in Parts E to H |
   | xmas_run | electricity used each day in the lower 48, million MWh, last winter, against the median day | yes | The figure follows the head and never shows Christmas's own 10.0 by 5 s (film 57). Left: the "quietest" note names the day as the head passes it; the bars film shows 10.0 first |
   | xmas_bars | electricity used on three days of last winter, million MWh | yes | The figure switches with each bar (film 58): the film grammar. Left |
   | gas_xmas_run | gasoline at Christmas each year from 1991, against the summer before, dollars a gallon | yes | **True:** the grey line had no name within 5 s; "in summer" stood at 2022 (film 59). **Mended:** "in summer" moved to 2006, reached near 3 s (film 61, which named both lines) |
   | gas_xmas_bars | gasoline in summer and at Christmas, 2024 and 2025, dollars a gallon | yes | The figure switches with each bar; "Christmas" defined only in the grey date line (film 60). Left: the source line defines it too |

4. **Every figure in words is a row's own value.** `build_specs_i.py` reads only the answer CSVs and checks each figure it says against `answersI.json`: 161 checks, all equal. They include every income group's share and dollars, each state's poorest share and dollars, the 90 winter days, every year's Christmas and summer price from 1991, the 29 cents of 2025, and each state's wind share with the count of states at a quarter or more.

## Part J: the emergency oil reserve (session 25001, 15 December 2026, 20:46 to 20:58 UTC)

**What was filmed.** One finding passed round Y8: the emergency oil reserve at its lowest since EIA's weekly count began. It passed R0 and R4 in 3 of 3 draws, with nine stops of nine and eight pass-ons. No other candidate passed R4, so Part J has one finding filmed, not three: nothing was padded.

**The files.**
- Two chart types, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`: `spr_run` and `spr_bars`. The stills, square and 4:5, are in `stills/`.
- The specs are built by `build_specs_j.py`, with 18 figure checks, all equal (`specs_check_j.txt`).
- Every render ran through `runs/c920/render_locked.sh`.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all four films (`check_post_film_j_x.txt`, `check_post_film_j_ig.txt`, Reels with `--safe-bottom 0.13`). On the first render three passed. Mended:
   - **The square bars film.** 26% empty, in the space above the two short bars on the right.
     - Mend: "148 million barrels drawn out since March" now stands there, the readers' "why?" answered with the when (22%).
     - It stood first over the last bar and never finished fading in: a bar's note fades in as the film passes i + 0.6 to i + 1.6, beyond the last bar.
     - It now stands on the March bar, reaching right.
   - **The square still of the run, first draft.**
     - The title ran to four lines into the figure. It was shortened to "America's emergency oil reserve is at its lowest since 1982".
     - The dashed line's label sat on the 1982 start of the line, and a note at the last week never showed: a run note fades in after the head passes it.
     - The dashed line is now named in a note above it, "dashed: today's level, lower than every week since August 1982", reached at 1995.
   - **The Reels bars film, found on its contact sheet, not by the check.**
     - With the figure inside the plot (as Part I's Reels bars), the tall 2010 and 2020 bars ran through the figure's words and the value labels, from 1 s to the end.
     - The check had passed it (20% empty): it measures space, not overlap.
     - The figure now stands above the plot, as in the square film (25% empty, a pass at the limit).
     - Part I's three Reels bar films also put the figure inside the plot:
       - `gas_xmas_bars_ig`'s sheet was read again and is clean: its top of $5.00 keeps the bars under the figure.
       - In `burden_bars_ig` and `xmas_bars_ig` the tallest bar stands on the right, away from the figure at the left. Their sheets were not reread here.
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_spr_*`. "ERW Research" and the title are on screen from 0.00 s in all four.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Two fresh agents (films 62 and 63), each shown six frames of one square film and nothing else. Both said correctly what the chart measures (`first5_j.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | spr_run | million barrels of crude in the emergency reserve, week by week from 1982 | yes | By 5 s the line has reached 2014, so the fall comes after (film 62). Left: the title, the figure's 267 and the dashed line say it from frame one, and the fall fills the second half |
   | spr_bars | million barrels in the reserve at four dates | yes | The big figure shows a bar's value as that bar starts to grow, so 267 stands over an empty bar for a moment (film 63). Left: the film grammar, already under Samuel's rulings |

4. **Every figure in words is a row's own value.** `build_specs_j.py` reads only `answers/q141.csv` and checks each figure it says against `answersJ.json`: 18 checks, all equal. They include:
   - the 2,306 weeks, from the first week to the last;
   - the lowest week being the last, and no other week at or under it;
   - the first week's 270.5 million;
   - the fullest week, and the end of 2020;
   - the most of 2026 in March (415 million);
   - the 148 million barrels and 36% since then.

## Part K: wind and solar farms against nuclear plants (session 25001, 15 December 2026, 21:16 to 22:00 UTC)

**What was filmed.** No Part K finding passed round Y9 for the public except T3, which goes forward as J1's second line with no films of its own. K1 (q176, wind and solar farms out-made nuclear plants) is offered for the trade: every professional stopped in every draw. It is filmed so that Samuel has it ready, as Part I's and Part J's trade items were not. That is a choice: one trade item filmed when no public finding needed films. Nothing was padded.

**The files.**
- Two chart types, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`: `windsun_run` and `windsun_bars`. The stills, square and 4:5, are in `stills/`.
- The specs are built by `build_specs_k.py`, with 65 figure checks, all equal (`specs_check_k.txt`).
- Every render ran through `runs/c920/render_locked.sh`.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all four films (`check_post_film_k_x.txt`, `check_post_film_k_ig.txt`, Reels with `--safe-bottom 0.13`): the run 15% and 16% empty, the bars 24% and 19%. Mended on the way:
   - **The stills, first draft.**
     - Both titles wrapped to four lines over the figure: the run's title was shortened.
     - The bars' labels crowded: a 2021 bar was dropped and the labels shortened.
     - The "wind and solar farms" note touched its line: raised (dy -75).
   - **The square bars film.** 28% empty above the short 2016 bar. "In 2016, about a third of nuclear's" now stands there (checked: 32%), and the top was brought to 700 (24%).
   - **The Reels bars film: seventeen renders.**
     - With three bars and the figure above the plot, it stayed 26 to 28% empty.
     - Mends that passed the check made overlaps, found on the contact sheets, not by the check:
       - a larger scale ran the title to five or six lines into the figure;
       - the figure inside the plot, over the tall nuclear bar, ran its words through the bar.
     - Bars for every year (2001 to 2026), or every five years, with nuclear dashed, were emptier (26 to 33%): a rising series leaves its upper left bare.
     - What passes and reads clean (19%): the figure inside the plot, narrow ("billion kWh / made Jan. / to Sept. by" and the short names "wind, sun" and "nuclear"), over the short 2016 bar moved to the first slot. On the fifteenth render "September by" and "wind, solar" touched the nuclear bar; on the sixteenth, the full stop of "made in Jan.".
   - **The run, after film 64's reader.** The "600 billion kWh" tick label sat on the nuclear line, which stands near 600 in every year. The unit moved to the 400 tick and the 600 tick was dropped; stills and films were rendered again and the sheet read clean.
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_windsun_*`. "ERW Research" and the title are on screen from 0.00 s in all four.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Two fresh agents (films 64 and 65), each shown six frames of one square film and nothing else. Both said correctly what the chart measures (`first5_k.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | windsun_run | US electricity from wind and solar farms and from nuclear plants, January to September of each year from 2001, billion kWh | yes | By 5 s the line has reached 2019, so the crossing comes after; the "600 billion kWh" tick sat on the nuclear line (film 64). The tick was mended; the crossing is left: the title says it from frame one, and the crossing fills the second half, as in Part J's film 62 |
   | windsun_bars | nuclear 2026 against wind and solar farms 2016 and 2026, January to September, billion kWh | yes | The big figure shows a bar's value as that bar starts to grow, so 655 stands over a short red bar at 4.95 s (film 65). Left: the film grammar, already under Samuel's rulings (Part J's film 63) |

4. **Every figure in words is a row's own value.** `build_specs_k.py` reads only `answers/q176.csv` and checks each figure it says against `answersK.json`: 65 checks, all equal. They include:
   - each year's wind and solar and nuclear figure, 2001 to 2026;
   - 2026 the only year above nuclear, from the first year held;
   - the 10% (655 against 596);
   - 2016's third (32%), and 2021 still below nuclear.

## Part L: homes' electricity bill (session 25001, 15 December 2026, 22:12 to 22:35 UTC)

**What was filmed.** Round Y10 kept T8 (q183) for the public, mended: the bill's level and climb, not its race with gasoline, which turns on the start year (see `round_y10.md`). It is L1, and it takes Part L's films. T10 (businesses' electricity by state) and T1 (Texas's batteries by hour) go to the trade with no films.

**The files.**
- Two chart types, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`: `homebill_run` (every year 2001 to 2026) and `homebill_bars` (2001, 2017 and 2026). The stills, square and 4:5, are in `stills/`.
- The specs are built by `build_specs_l.py`, with 29 figure checks, all equal (`specs_check_l.txt`).
- Every render ran through `runs/c920/render_locked.sh`.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all four films (`check_post_film_l_x.txt`, `check_post_film_l_ig.txt`, Reels with `--safe-bottom 0.13`): the run 21% and 25% empty (Reels at the limit), the bars 24% and 19%. Mended on the way:
   - **The stills, first draft.** A four-line title ran into the big figure, and " billion" as the figure's suffix wrapped it onto two lines. "billion" moved into the figure's words; the titles were shortened to three lines. The $50 tick sat on the line's start and was dropped.
   - **The films, first render.** All four failed on empty space (28 to 35%). The spare title line went, the top came to $170 billion, and the empty areas took checked figures: on the run, 2001 ($60 billion) and 2017 ($102 billion); over the short 2001 bar, "it rose in 22 of the 25 years after 2001"; over the 2017 bar (square only), "since 2017: use +12%, average price +42%", the split round Y10's professionals asked for.
   - **The run's notes, three renders, read on the sheets.** Centred on the first point, the 2001 note was cut at the left edge; raised, it sat under the "$100 billion" tick; lower, the rising line crossed it. Both notes now stand under the line, in the fill, where nothing crosses them.
   - **The Reels bars.** The figure's words ran onto the tall 2026 bar: narrowed to four short lines, as in Part K. The narrow words then reached the note over 2001: Reels has no note, as in Part K.
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_homebill_*`. "ERW Research" and the title are on screen from 0.00 s in all four.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Two fresh agents (films 66 and 67), each shown six frames of one square film and nothing else. Both said correctly what the chart measures (`first5_l.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | homebill_run | what US households paid in total for electricity, January to July of each year from 2001, billions of dollars | yes | By 5 s the line has reached 2019; the record year comes after. Left: the title says it from frame one, as in Part K's film 64 |
   | homebill_bars | dollars paid by US homes for electricity, January to July, billions, in 2001, 2017 and 2026 | yes | "22 of the 25 years since" did not say since when: **mended** to "years after 2001", rendered again, sheets read clean. The 2026 bar still growing under "$162" at 4.95 s: the film grammar, under Samuel's rulings (Part J's film 63) |

4. **Every figure in words is a row's own value.** `build_specs_l.py` reads only `answers/q183.csv` and checks each figure it says against `answersL.json`: 29 checks, all equal. They include each year's bill from 2017 to 2026 against route 1, 2026 the most of the 26 years held, the 22 rises in 25 years, the 59% on 2017, 2001's $60 billion, and use (+12%) against the average price (+42%) since 2017. q183's file now holds every input: residential sales and prices for each month from 2001, and the weekly gasoline prices of every year from 2017 (route 2 recounts 137 figures, 0 differ).

## Part M: household price rises against business growth, and homes' gas price (session 25001, 15 December 2026, 23:00 to 23:45 UTC)

**What was filmed.** Round Y11 kept T12 (q219) for the public, mended to three groups and the starting prices: it is M1. T3 (q205), which passed R4 in every draw on the outsider alone, mended to weighted prices and the city gate: it is M2. T4 (propane) and T10 (batteries against pumped storage) go to the trade with no films.

**The files.**
- Four films, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`: `bizprice_bars` (the three groups) and `bizprice_map` (each state's household price rise) for M1; `homegas_bars` (power plants, city gate, homes) and `homegas_run` (each month, January to July 2026) for M2. The stills, square and 4:5, are in `stills/`.
- The specs are built by `build_specs_m.py`, with 53 figure checks, all equal (`specs_check_m.txt`).
- Every render ran through `runs/c920/render_locked.sh`.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all eight films (`check_post_film_m_x.txt`, `check_post_film_m_ig.txt`, Reels with `--safe-bottom 0.13`): empty 17% to 23%, idle at most 1.0 s, front load 16% to 20%. Mended on the way:
   - **The stills, first draft.** Every title ran to four lines and into the big figure: four lines were set. On the business-price bars the note over the tall bar touched the figure's words; on the gas line the power plants' line began on the $10 label, which was dropped.
   - **The bars, first render.** Both bar films failed on empty space (26% to 28%). The bars were raised; the note "2021 price: 18.5 cents a kWh" moved beside the tall bar, then (read on the sheets) off the +30% label and off the 11.8 note in the square film.
   - **The gas bars, Reels.** With the tall homes bar on the left, the figure inside the plot lay on the title and the bar; outside it, a quarter of the frame stood empty beside two bars. **The city-gate price became the third bar**, weighted like homes' purchases ($5.87; the plain mean, $5.37, would have set an unweighted figure beside weighted ones). The bars run low to high, so the figure stands in the free top-left corner and ends on homes' $16.27, the title's number. The figure's words were narrowed in Reels, where "of gas," ran into the homes bar; the city-gate note was set lower in the square film, where it met the figure's words at 3.6 s.
   - **The gas line.** Film 71's reader took homes' summer price for a trend ("homes paid more and more"). A checked note was added at July: "in July homes bought 4% of their gas of January to July". Set first across the rising line, it now stands in the fill under it.
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_bizprice_*` and `frames/sheet_homegas_*`. "ERW Research" and the title are on screen from 0.00 s in all eight.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Four fresh agents (films 68 to 71), each shown six frames of one square film and nothing else. All four said correctly what the chart measures (`first5_m.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | bizprice_bars | the rise in household electricity prices 2021 to 2026, January to September, %, in three groups of states by business growth | yes | The red bar still growing under "49%" at 4.95 s: the film grammar, under Samuel's rulings (Part J's film 63) |
   | bizprice_map | each state's % rise in the household price, 2021 to 2026, January to September, a tile map | yes | The newest tile pale while it fades in, and the fill order not obvious at first: the grammar of the tile films (Parts H and I). Left |
   | homegas_bars | what homes, the city gate and power plants paid for gas, January to July 2026, dollars per thousand cubic feet | yes | The homes bar still growing at 4.95 s: the grammar. "City gate" is jargon: the note says "the gas itself, delivered to the town's pipes" |
   | homegas_run | each month's gas price for homes and power plants, January to July 2026, dollars per thousand cubic feet | yes | Read the summer price as a trend: **mended** with the July note (after 9 s, so the five seconds read are unchanged). The axis stops at $20: the counter gives each month's price |

4. **Every figure in words is a row's own value.** `build_specs_m.py` reads only `answers/q219.csv` and `answers/q205.csv` and checks each figure it says against `answersM.json`: 53 checks, all equal. They include the order of the 51 by business growth, each group's mean rise and 2021 price against route 1, DC among the ten slowest growers, each state's rise for the map, the weighted prices of homes and power plants, the city-gate price both ways, and January's and July's shares of homes' gas. q205's file holds every input: each month's prices and volumes for both buyers and the city-gate price (route 2 recounts 211 figures, 0 differ).

## Part N: a year's electricity bill, Christmas Eve, and imported crude (session 25001, 16 December 2026, 00:02 to 00:25 UTC)

**What was filmed.** Round Y12 kept T4 (q221) for the public, mended with all home energy (2024): it is N1. T6 (q226, Christmas Eve) and T8 (q232, imported crude), which passed R4 in every draw on the outsider alone, are N2 and N3. T3 (LNG), T7 (coal on the coldest day) and T12 (the Texas wholesale share) go to the trade with no films.

**The files.**
- Six films, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`: `rbill_bars` (the US, the South and New England) and `rbill_map` (each state's bill) for N1; `xeve_run` (each day from 14 December 2025) and `xeve_bars` (an ordinary day, Christmas Eve, Christmas Day) for N2; `crude_run` (Canada against the Persian Gulf, 2001 to 2026) and `crude_bars` (the two in 2001 and 2026) for N3. The stills, square and 4:5, are in `stills/`, with `rbill_price_map` (each state's price a kWh), the map's second measure.
- The specs are built by `build_specs_n.py`, with 114 figure checks, all equal (`specs_check_n.txt`).
- Every render ran through `runs/c920/render_locked.sh`.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.
- **A fault of this part, mended.** The first build gave three specs the ids `homebill_bars`, `xmas_bars` and `xmas_run`, which Parts L and M (and the December gas films) already use. Their spec files and stills were overwritten in the working tree (never committed) and restored from git; Part N's ids became `rbill_*` and `xeve_*`. `build_specs_n.py` now refuses an id that another `build_specs*.py` makes.

**The map: three measures proposed, two drawn.** (1) A year's bill per home (drawn, `rbill_map`, film and stills); (2) the price a kWh (drawn, `rbill_price_map`, stills); (3) the electricity a home used, MWh a year (not drawn: it is the quotient of the other two, and the bars' labels carry the regions' prices).

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all twelve films (`check_post_film_n_x.txt`, `check_post_film_n_ig.txt`, Reels with `--safe-bottom 0.13`): empty 15% to 25%, idle 1.0 s, final hold 1.5 s. Mended on the way:
   - **The stills, first draft.** The bill bars' title ran to five lines over the figure; the figure inside the plot lay on the US bar and the notes. The figure moved above the plot, the title was cut to three lines. The note over New England, the last bar, never reaches full strength in the film grammar, so each region's price a kWh went into its bar's label ("New England: 28.8¢ a kWh"). The Christmas bars' and the crude stills' titles ran to four lines into the figure and were cut. On the crude line the two series' names lay on each other at 2003; they now stand beside their lines at 2020. The price map named North Dakota alone, though Idaho shows the same 11.8: both are named (checked to a tenth).
   - **The Christmas line.** From 0 the dip looked flat; the axis runs from 8 (a line, not bars) with ticks at 8 and 10.
   - **The crude films, first render.** The line film failed on empty space (28%, Reels 40%): the band between the lines, as in Parts H to M, and the top at 66%. The bars of 2026's shares failed (26%, Reels 36%; with end words 33% and 43%) and put Canada's 63% at 6 s: **redrawn as the Gulf and Canada in 2001 and in 2026**, Canada's 2026 bar first (lead), the figure in the free upper left. The Christmas bars' Reels failed at 28%: the top lowered to 13.6.
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_rbill_*`, `frames/sheet_xeve_*` and `frames/sheet_crude_*`. "ERW Research" and the title are on screen from 0.00 s in all twelve. The sheets were read by eye for overlaps: none after the mends above.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Eight fresh agents (films 72 to 79), each shown six frames of one square film and nothing else. All eight said correctly what the chart measures (`first5_n.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | rbill_bars (72) | a home's electricity bill in 2025, dollars, the US, the South, New England, with each price a kWh | yes | New England's bar began only at 4.95 s: **remade** with the South and New England rising first (lead 2), read again as film 78 |
   | rbill_map (73) | a home's bill for 2025 in each state, dollars, a tile map | yes | Hawaii, the title's dearest, not yet filled at 4.95 s: the grammar of the tile films (Parts H to M). Left |
   | xeve_run (74) | each day's electricity use in the lower 48, December 2025, million MWh | yes | The line had not reached Christmas Eve by 5 s: **remade** from 14 December (the Eve at about 4.1 s), read again as film 79 |
   | xeve_bars (75) | one day's use, the lower 48, an ordinary December 2025 day against Christmas Eve and Day, million MWh | yes | "Ordinary day" undefined (the source line says: the median of 1 to 23 December); the note over the Eve shows before the Day's bar. Left |
   | crude_run (76) | the shares of US crude imports from Canada and the Persian Gulf, January to September, 2001 to 2026, % | yes | Only Canada has a counter; "January to September" read as perhaps only 2026. Left: the source line says "of each year" |
   | crude_bars (77) | the Gulf's and Canada's shares of US crude imports, 2001 and January to September 2026, % | yes | The Gulf's 2026 bar not yet up at 4.95 s: the grammar (the newest first, the rest from the left). Left |
   | rbill_bars (78) | a home's bill for 2025, dollars, the South, New England and the US, with each price a kWh | yes | Bars in dollars, labels in cents: both named on screen. Left |
   | xeve_run (79) | each day's use in the lower 48, 14 to 31 December 2025, million MWh | yes | Use was already falling from the 15th, so how much is the holiday? A fair question: `xeve_bars` sets both days against the median of 1 to 23 December (12.1 million MWh) |

4. **Every figure in words is a row's own value.** `build_specs_n.py` reads only `answers/q221.csv`, `answers/q226.csv` and `answers/q232.csv` and checks each figure it says against `answersN.json`: 114 checks, all equal. They include each state's bill and price against route 1, the South's and New England's bills, prices and use a home, the US bill, "only 9% more a year", Alabama above Massachusetts, the two regions' all-energy spending of 2024 (SEDS), every day of December 2025 and the median ordinary day, Christmas Eve above Christmas Day in 6 of 7 years, and every year's Canadian and Gulf shares since 2001. Route 2 recounts q221, q226 and q232 with the csv module alone (140 figures in Part N, 0 differ).

## Part O: the years the household price went down, and Hawaii's oil (session 25001, 16 December 2026, 00:50 to 01:30 UTC)

**What was filmed.** Round Y13 kept T7 (q245) for the public, mended as the price on the bill, same months against the same months: it is O1. T4 (q251), which stopped all six professionals and one outsider, was mended on one base (rooftop panels counted throughout) and filmed as O2, for the trade and, if Samuel chooses, for everyone. T3 (capacity since 2021) and T11 (the dearest and cheapest utilities) go to the trade with no films.

**The files.**
- Eight films, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`: `pfall_run` (the US price each year, 2001 to 2025, ending on January to September 2026) and `pfall_map` (years in a row each state's price went up, to 2025) for O1; `hioil_run` (oil, the sun and coal, 2014 to 2026) and `hioil_bars` (2016 against 2026) for O2.
- Stills, square and 4:5, of all four and of `pfall_count_map` (years from 2002 to 2025 each state's price went down), in `stills/`.
- The specs are built by `build_specs_o.py`, with 175 figure checks, 174 equal and one note (the states with the most falls, Florida and Maine, 10 each) (`specs_check_o.txt`).
- Every render ran through `runs/c920/render_locked.sh`. One Reels render of `hioil_run` failed at the stitch: ffmpeg could not open its output in Remotion's Temp folder, which was no longer there (the cause is not known). It was rendered again.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.

**The map: three measures proposed, two drawn.** (1) Years in a row each state's price went up, to 2025 (drawn, `pfall_map`, film and stills; the four that went down in 2025 in blue, Alaska grey: a month not reported); (2) the number of years from 2002 to 2025 each state's price went down (drawn, `pfall_count_map`, stills: 2 to 10, the US 3); (3) the rise since each state's last fall, in percent (not drawn: its start year differs by state, so the states would not compare). O2 has no map: it is one state.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all eight films (`check_post_film_o_x.txt`, `check_post_film_o_ig.txt`, Reels with `--safe-bottom 0.13`): empty 17% to 24%, idle 0.5 to 1.0 s, final hold 1.5 s. Mended on the way:
   - **The stills, first draft.** Both map titles ran to four lines over the Alaska tile and the figure: cut to three. The Hawaii bars' title ran to four lines over the figure: cut, "rooftop panels counted" kept in the source line. On the Hawaii line, "coal" and the note on coal's last year lay on the sun's line: moved.
   - **The empty rule, first render.** Five of eight films failed (26% to 43%). On the Hawaii line the grey area under oil is the frame's most common colour, so the check reads it as background, and the band between oil (about 64%) and the rest (25% at most) is empty. It now carries the shares of 2016 and 2026 and, on the Reels, oil's 67% in 2023, the power made from oil (+6.5%) and the rooftops' share (7% to 16%), each checked. The price line carries "the price on the bill, not adjusted for inflation" (the readers' fault of round Y13) and "it went up in 21 of 24 years" (checked: 21 rises, no year unchanged). The bars take the figure inside the plot's free corner (`tickerIn`), and notes on coal's end and the sun's growth. The Reels shape of the bars drew its labels into each other at scale 1.3: 1.15.
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_pfall_*` and `frames/sheet_hioil_*`. "ERW Research" and the title are on screen from 0.00 s in all eight. The sheets were read by eye for overlaps: none after the mends.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Seven fresh agents (films 80 to 86), each shown six frames of one square film and nothing else. All seven said correctly what the chart measures (`first5_o.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | pfall_run (80) | the price on US homes' bills each year 2001 to 2025, cents a kWh, not adjusted for inflation | yes | "the last" in "down in 2016 and 2018, the last" unclear: **remade** as "and in 2018, the last fall", read again as film 84 |
   | pfall_map (81) | years in a row up to 2025 each state's home price went up, a tile map | yes | Alaska's grey tile (the source line says why) and the blue states not yet filled at 5 s: the grammar of the tile films. Left |
   | hioil_run (82) | the shares of Hawaii's electricity from oil, coal and the sun, rooftops counted, January to September 2014 to 2026, % | yes | "coal" and "sun" named far from their lines from frame 0: **remade**, coal named above its line where it begins and the sun by a note that comes with its line, read again as film 85 |
   | hioil_bars (83) | the shares of Hawaii's electricity from coal, the sun and oil, January to September, 2016 against 2026, % | yes | Oil's 2026 bar, the point, not up by 5 s; "none since 2023" read against "ended in 2022": **remade** with the oil bars first (`lead` 2) and "no coal in 2026", read again as film 86 |
   | pfall_run (84) | the price on US homes' bills each year 2001 to 2025, cents a kWh, not adjusted for inflation | yes | The figure steps by year while the line moves smoothly; 2019 to 2025 come after 5 s. Left: the grammar of the line films |
   | hioil_run (85) | the shares of Hawaii's electricity from oil, coal and the sun, rooftops included, % | yes | The sun named at 1 s, not 0; the 2016 note stays while the years move on (it is a fixed reference). Left |
   | hioil_bars (86) | the shares of Hawaii's electricity from coal, the sun and oil, 2016 against 2026, % | yes | Said the point: "more from oil in 2026 (64%) than in 2016 (62%), because coal power ended in 2022 and oil took its place". The sun's bars come after 5 s. Left |

4. **Every figure in words is a row's own value.** `build_specs_o.py` reads only `answers/q245.csv` and `answers/q251.csv` and checks each figure it says against `answersO.json`: 175 checks, 174 equal and one note. They include every year's US price from 2001 and the falls of 2002, 2016 and 2018, January to September 2026 against 2025, 21 rises in 24 years, each state's falls against route 1 and its run of rises, the four states that went down in 2025, Alaska the one missing, every year's share of oil, the sun and coal in Hawaii against route 1, coal's last year (2022), oil's 67.0% in 2023, the power made from oil (+6.5%) and the rooftops' share. Route 2 recounts q245 and q251 with the csv module alone (180 figures in Part O, 0 differ).

## Part P: what the average American home paid for electricity each month, and the states that run on gas (session 25001, 16 December 2026, 01:55 to 02:10 UTC)

**What was filmed.** Round Y14 kept T1 (q267) for the public, mended on the same months (January to September against January to September), with the July rise said as the price, not the use: it is P1. T8 (q276), which the outsider stopped for in every draw, was mended on share against volume and drawn as P2, stills only: both its charts carry the gas burned beside the share. T11 (batteries), T7, T3 and T10 go to the trade with no films.

**The files.**
- Four films, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`: `mbill_run` (the US average home's bill each month, January 2025 to September 2026) and `mbill_map` (the months of 2025 each state's average bill passed $200), for P1.
- Stills, square and 4:5, in `stills/`: the two above and `mbill_top_map` (each state's dearest month of 2025) for P1; `ngshare_bars` (the US, Texas 15th, and the first three), `ngshare_map` (gas's share of the electricity made in each state) and `ngburn_map` (the gas burned by each state's power plants) for P2.
- The specs are built by `build_specs_p.py`, with 1,175 figure checks, 1,171 equal and four notes (`specs_check_p.txt`).
- Every render ran through `runs/c920/render_locked.sh`. No render failed.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.

**The maps: three measures proposed, two drawn, for each.**
- P1: (1) the months of 2025 each state's average bill passed $200 (drawn, `mbill_map`, film and stills: none to 8, Hawaii; the US once, July); (2) each state's dearest month of 2025 (drawn, `mbill_top_map`, stills: New Jersey's July, $288, the highest); (3) the states whose average month of 2025 passed $200 (not drawn: two states, Connecticut and Hawaii, too few to carry a map).
- P2: (1) gas's share of the electricity made in each state, 2025 (drawn, `ngshare_map`: Rhode Island 88%, Texas 48%, the US 41%); (2) the gas burned by each state's power plants, 2025, billion cubic feet (drawn, `ngburn_map`: Texas 2,077, 30 times Rhode Island's 69; Alaska, DC, Hawaii, Nebraska, South Dakota and Vermont grey, a month of 2010 or 2025 not reported); (3) the change in gas's share since 2010 (not drawn: the two drawn answer the readers' fault, share against volume).

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.** `scripts/check_post_film.py --strict --grid` passes all four films on their first render (`check_post_film_p_x.txt`, `check_post_film_p_ig.txt`, Reels with `--safe-bottom 0.13`): empty 19% to 22%, idle 0.5 to 1.0 s, final hold 1.5 s. Mended on the stills before any film:
   - **The bill line.** The note "summer air conditioning drives the peaks" is a cause the tables do not give, and it lay over the July 2025 note: taken out. July 2025's note was moved to the right of its peak, on one line. The closing words ("January to September, the average month: $155 in 2025, $168 in 2026") lay on the month labels: raised into the plot.
   - **The gas bars.** Eight bars drew their labels into each other, and the figure lay over the first two bars. Now five, rising from the US (41%) and Texas (15th, 48%) to Massachusetts, Delaware and Rhode Island (79%, 86%, 88%), and the figure's words cut to "of its electricity was made from gas". The note on Texas's volume was taken off the bars: the volume has its own map.
   - **Titles.** The gas titles name what is measured ("the electricity made in each state", "burned by each state's power plants"); the volume map's title says "30 times as much as Rhode Island" instead of two numbers in different units.
2. **The header and title stand from frame one.** Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_mbill_*`. "ERW Research" and the title are on screen from 0.00 s in all four. The sheets were read by eye for overlaps: none.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Two fresh agents (films 87 and 88), each shown six frames of one square film and nothing else. Both said correctly what the chart measures (`first5_p.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | mbill_run (87) | the average American home's monthly electricity bill, US dollars, each month from January 2025 to September 2026 | yes | February's dot below January's start: February's bill was lower. Left |
   | mbill_map (88) | for each state in 2025, the months the average home's bill was over $200, months (0 to 8) | yes | Why the counter names those states (it walks them from the most months to none), and pale squares for none (the legend's "lightest none"): the grammar of the tile films. Left |

4. **Every figure in words is a row's own value.** `build_specs_p.py` reads only `answers/q267.csv`, `answers/q275.csv` and `answers/q276.csv` and checks each figure it says against `answersP.json`: 1,175 checks, 1,171 equal and four notes. They include every state's bill in every month (sales over accounts, times the price) against route 1, the US July 2025 ($202), July 2026 ($212) and August 2026 ($209), the average month of 2025 ($151) and of January to September ($155, $168), the 25 states of 2025 and the 34 and DC of 2026 on the same months, Hawaii's 8 months and Connecticut's 7, New Jersey's $288, every state's gas share against route 1, Rhode Island first (88%), Texas 15th (48%), the US 41%, and Texas's gas (2.08 trillion cubic feet, 16% of the country's, 30 times Rhode Island's). Route 2 recounts q267, q275 and q276 with the csv module alone (162 figures in Part P, 0 differ).

## Part Q: the January gas bill, and homes against businesses (session 25001, 16 December 2026, 02:28 to 02:50 UTC)

**What was filmed.**
- No candidate of round Y15 survived R0.
- Two passed R4 in every draw on the outsider alone and are filmed, as Part N's crude imports were:
  - Q1, T4 (q290), the January gas bill, mended on its base: the gas bill of a home with gas, the electricity bill of the average home, each named; Ohio drawn because every outsider asked for it.
  - Q2, T7 (q297), homes pay more for a kilowatt-hour than businesses in every state, with a business account's use beside it (7.3 times a home's).
- T10, T1, T3 and T12 go to the trade with no films. T8 is dead.

**The files.**
- Four films, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`:
  - `gbill_bars` (the US, Ohio and Massachusetts, gas and electricity) and `gbill_gap_map` (gas minus electricity, by state), for Q1;
  - `hvb_bars` (the US, Ohio and Massachusetts, business and home) and `hvb_gap_map` (home minus business, cents, by state), for Q2.
- Stills, square and 4:5, in `stills/`: the four above, and `gbill_map` (each state's January gas bill) and `hvb_pct_map` (home over business, percent).
- The specs are built by `build_specs_q.py`, with 231 figure checks, 227 equal and four notes (`specs_check_q.txt`).
- Every render ran through `runs/c920/render_locked.sh`. No render failed.
- No change to `motion/src/PostFilm.tsx`.
- Nothing was posted anywhere.

**The maps: three measures proposed, two drawn, for each.**
- Q1:
  1. drawn: a home's gas bill minus the average home's electricity bill, dollars (`gbill_gap_map`, film and stills): Massachusetts +$179, Hawaii -$117, the US +$9. Florida, Louisiana and New Mexico are grey: no January gas price.
  2. drawn: the January gas bill alone (`gbill_map`, stills): Massachusetts $402, the US $184.
  3. not drawn: gas as a share of the two bills together. It gives the same sign as measure 1, and the two drawn give the dollars.
- Q2:
  1. drawn: home minus business, cents a kWh (`hvb_gap_map`, film and stills): every state above zero, Tennessee +0.3, Massachusetts +7.3, the US +3.9.
  2. drawn: home over business, percent (`hvb_pct_map`, stills): Texas +80%, Tennessee +3%, the US +29%.
  3. not drawn: the home price alone, which does not show the comparison.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.**
   - `scripts/check_post_film.py --strict --grid` passes all eight films (`check_post_film_q_x.txt`, `check_post_film_q_ig.txt`, Reels with `--safe-bottom 0.13`): empty 15% to 24%, idle 1.0 s, final hold 1.5 s.
   - The first Reels render of `gbill_bars` was 26% empty (limit 25%). Its type was raised to scale 1.2, as `mbill_run`'s was.
   - Mended on the stills before any film:
     - The sources ran off the foot; they were shortened to the table names and one line on each bill.
     - The gap map's title ran to four lines and over the tiles; it was cut to three.
     - US electricity was grey beside black electricity bars; all electricity and business bars are now one colour.
2. **The header and title stand from frame one.**
   - Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_gbill_*` and `frames/sheet_hvb_*`. "ERW Research" and the title are on screen from 0.00 s in all eight.
   - **A fault the film check did not catch.** The first mend of `gbill_bars`'s title ("for its gas") made it four lines, and its last line lay under the big number. The film93 reader named it. Since then each mended film's frame is looked at before a reader sees it.
   - The Reels bar labels ran into each other at scale 1.2 ("Electricity, OhioGas, Ohio"). They were shortened to eleven characters at most ("US electric", "OH gas", "MA business"), the same in both shapes.
3. **An agent shown only the first 5 seconds can say what the chart measures.** Nine fresh agents (films 89 to 97), each shown six frames of one square film and nothing else. Every one said correctly what the chart measures (`first5_q.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | gbill_bars (89, 93, 95) | household bills in January 2026, US dollars, electricity and gas, the US, Ohio and Massachusetts | yes | "for it": mended to "for its gas"; the four-line title under the number (93): cut to three lines; whether a gas home also pays electricity (95): two bills, left for Samuel's words |
   | gbill_gap_map (90, 94, 96) | each state, January 2026, a home's gas bill above or below the state's average electricity bill, dollars | yes | whether the gas bill is of homes with gas: the words under the number name both bills; the grey tiles: the source line. Left after the mend |
   | hvb_bars (91, 97) | 2025 prices, cents a kWh, businesses and homes, the US, Ohio and Massachusetts | yes | the number named before its bar has grown: the films' grammar. Left |
   | hvb_gap_map (92) | each state in 2025, cents a kWh more for a home than a business | yes | the number steps quickly; pale tiles fading in: the films' grammar. Left |

4. **Every figure in words is a row's own value.**
   - `build_specs_q.py` reads only `answers/q290.csv` and `answers/q297.csv`, and checks each figure it says against `answersQ.json`: 231 checks, 227 equal and four notes.
   - The checks include:
     - every state's January gas bill and electricity bill, and every state's home and business price, each against route 1;
     - the US $184 and $175, Ohio $201 and $195, Massachusetts $402 and $223, Texas $144 and $170;
     - the 24 states and DC whose gas bill was the bigger, against route 1's list;
     - 74 million homes with gas, 51% of accounts;
     - the US 17.2 and 13.4 cents, Ohio 16.9 and 11.6, Massachusetts 30.4 and 23.1;
     - business dearer in no state, and the use ratio 7.3 (77 MWh against 10.5).
   - Route 2 recounted the headline figures with the csv module (`count_check_q.txt`: 166 figures, 0 differ).

## Part R: each home's electricity, and the co-op bill (session 25001, 16 December 2026, 03:13 to 03:33 UTC)

**What was filmed.**
- One candidate of round Y16 survived R0: T4 (q318), each home's electricity. It is R1, mended on what every professional faulted, the start year 2010 (the highest year held): every year 2008 to 2025 is drawn, and the map starts from 2015. The bill is given beside the use, because every outsider set the post against a bill that went up.
- T12 (q309), the co-op bill, passed R4 in every draw and is R2.
- T7 and T8 go to the trade with no films; T10 is for everyone if Samuel wants it. T6, T11, T1 and T3 are dead.

**The files.**
- Four films, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`:
  - `huse_run` (the average home's kWh each year, 2008 to 2025, the bill in the end words) and `huse_map` (each state's change, 2025 against 2015), for R1;
  - `coop_bars` (the monthly bill: the US, Indiana and Minnesota, co-op and investor-owned) and `coop_gap_map` (co-op minus investor-owned, dollars, by state), for R2.
- Stills, square and 4:5, in `stills/`: the four above, and `huse_level_map` (each state's kWh a home, 2025) and `coop_price_map` (co-op minus investor-owned, cents a kWh).
- The specs are built by `build_specs_r.py`, with 511 figure checks, 503 equal and eight notes (`specs_check_r.txt`).
- Indiana and Minnesota are drawn in the bars because neither has retail choice for homes, so every home there is on full service; Ohio and Texas are given in the notes only.
- Every render ran through `runs/c920/render_locked.sh`. No render failed. Drive C stood at 0.5 to 1.1 GB free during the stills; this window removed 127 MB of its own first-5 frames (films 1 to 88, whose answers are kept word for word) and told chain 900.
- One change to `motion/src/PostFilm.tsx`: the optional `fallScale` (below). No earlier spec sets it, so no earlier film or still changes.
- Nothing was posted anywhere.

**The maps: three measures proposed, two drawn, for each.**
- R1:
  1. drawn: each home's use, 2025 against 2015, percent (`huse_map`, film and stills): less in 39 of 51, DC -24.0%, Vermont +6.0%, the US -3.0%.
  2. drawn: each home's use in 2025, kWh (`huse_level_map`, stills): Louisiana 14,698 the most, California 5,922 the least, the US 10,491.
  3. not drawn: 2025 against 2010, percent. Its start is the hot year the readers faulted.
- R2:
  1. drawn: the co-op home's monthly bill minus the investor-owned utility home's, dollars (`coop_gap_map`, film and stills): bigger in 30 of 43, Illinois +$65, Maine -$47, the US +$14. Seven states and DC are grey: no co-op or no investor-owned utility with homes.
  2. drawn: the same for the price of a kWh, cents (`coop_price_map`, stills): cheaper in 29 of 43, the US -3.7.
  3. not drawn: the co-op home's use over the other's. It is the reason, and it is given in the bars' source line (13.5 MWh against 9.8).

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.**
   - `scripts/check_post_film.py --strict --grid` passes all eight films (`check_post_film_r_x.txt`, `check_post_film_r_ig.txt`, Reels with `--safe-bottom 0.13`): empty 11% to 25%, idle 0.5 to 1.0 s, final hold 1.5 s.
   - The first render of `coop_bars` was 27% empty square and 34% Reels (limit 25%): its axis had been raised to twice the tallest bar to keep the big number clear of the bars. The number was moved above the plot and the axis set to 1.15 times the tallest bar: 19% and 25%.
   - Mended on the stills before any film:
     - The sources ran off the foot; they were shortened.
     - The co-op bars' title ran to four lines, and the big number lay on the first bars; the title was cut to three lines.
     - The co-op map's title ran to four lines and over the tiles; it was cut to three.
     - Tiles read "-0%" and "-$0"; the change map now gives one decimal, and a figure that rounds to zero carries no sign.
2. **The header and title stand from frame one.**
   - Twelve frames of each film, 0 to 9.95 s, are in `frames/sheet_huse_*` and `frames/sheet_coop_*`. "ERW Research" and the title are on screen from 0.00 s in all eight.
   - The editor looked at frames 0, 2 and 4.95 s of each film before a reader saw it (Part Q's lesson).
3. **An agent shown only the first 5 seconds can say what the chart measures.** Seven fresh agents (films 98 to 104), each shown six frames of one square film and nothing else. Every one said correctly what the chart measures (`first5_r.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | huse_run (98) | kWh the average American home bought each year, 2008 to 2025 | yes | the line nearly flat on an axis from zero: kept, as a cut axis would make a 9% fall look like a collapse. Left |
   | huse_map (99, 102) | each state, the percent change in the electricity the average home bought, 2025 against 2015 | yes | every fall one shade of blue: `fallScale` added, falls shaded by size; the order states are named in: the films' grammar. Left |
   | coop_bars (100, 103) | a home's monthly electricity bill in 2025, dollars, co-op and investor-owned, the US, Indiana and Minnesota | yes | "a Indiana": mended; the cents in the title not drawn: left for Samuel's words |
   | coop_gap_map (101, 104) | each state in 2025, dollars a month more or less for a co-op home than an investor-owned utility's home | yes | the grey tiles: named in the legend; the order and pace of the states: the films' grammar. Left |

4. **Every figure in words is a row's own value.**
   - `build_specs_r.py` reads only `answers/q318.csv` and `answers/q309.csv`, and checks each figure it says against `answersR.json`: 511 checks, 503 equal and eight notes.
   - The checks include:
     - each home's use, the bill and the price in every year 2008 to 2025, against route 1;
     - every state's change against 2015 and against 2010, against route 1; less in 39 and in 47;
     - 2010 the most, 2023 the least; $1,327 and $1,808; 11.5 and 17.2 cents;
     - every state's co-op and investor-owned price and bill, against route 1; the US 14.1 and 17.8 cents, 13.5 and 9.8 MWh, $159 and $146;
     - bigger bill in 30, cheaper kWh in 29, both in the 17 states route 1 lists.
   - Route 2 recounted the headline figures with the csv module (`count_check_r.txt`: 120 figures, 0 differ).

## Parts S to Z: fifteen findings, 30 films (session 25001, 16 December 2026, 05:40 to 08:20 UTC)

**What was filmed.**
- Every finding kept from Parts S to Z with a film in its plan: the public S1 (price), S2 (co-op outages), T1 (Ireland's data centres), T2 (time-of-day prices), T3 (earthquakes), U1 (home energy tax credits) and Y1 (Blue Mesa), and the trade's U2 (El Nino), V2 (ERCOT's big new users), W1 (solar contract prices), X1 (California's curtailment), X2 (the 2026 outlook), Y2 (ERCOT's responsive reserve), Y3 (the utilities' peak forecasts) and Y4 (gas generators that can switch to oil).
- V1 (oil reserves) waits for Samuel's ruling: stills only, no film.
- Two films per finding, square and Reels, each with a thumbnail from its last frame, in `docs/research/motion/posts/c920/films/`. Stills, square and 4:5, in `stills/`, rendered again at 08:04 UTC from the mended specs, so each still matches its film.
- The specs are built by `build_specs_s.py` to `build_specs_z.py` (`specs_check_s.txt` to `specs_check_z.txt`). After them `mend_layout_s_to_y.py` changes only layout and notes. It asserts that nothing else in a spec changes and that every number in a note is one the spec already holds.
- Every render ran through `runs/c920/render_locked.sh`, one at a time under the build lock. One render failed once (`tcred_run`: FFmpeg lost its temp folder) and passed again. The wrapper now also removes the Chrome profiles its own renders leave in Temp (614 MB of this window's were removed by hand; older ones of other sessions were left).
- Nothing was posted anywhere.

**The films offered, and those not offered.**
- Square, offered (25): `price_run`, `price_map`, `coopout_run`, `coopout_map`, `ie_run`, `tprice_run`, `tprice_map`, `quake_run`, `tcred_run`, `tcred_map`, `nino_run`, `nino_bars`, `bigload_run`, `ppa_run`, `curtail_run`, `curtail_bars`, `aeo_bars`, `aeo_scale`, `bluemesa_run`, `bluemesa_bars`, `reserve_run`, `forecast_run`, `forecast_bars`, `dualfuel_bars`, `dualfuel_map`.
- Square, not offered (5). Each is a bar chart whose finding is one bar far above the rest, so most of the last frame stays empty however the notes are set. Its still stands.
  - `ie_bars`: 41% empty, front load 51%. Ireland's 21.2% against seven countries from 1.1% to 4.7%.
  - `quake_bars`: 35%. Oklahoma's 2,764 in 2015 against the rest.
  - `bigload_bars`: 32%. 140 GW requested against 8.9 approved and 3.7 drawn.
  - `reserve_bars`: 31%, front load 62%. 2023's $24.50 against $2.79 and $1.61.
  - `ppa_bars`: 29%. 2012's $96 against the three later years.
- Reels, offered (12): `price_run`, `price_map`, `coopout_run`, `coopout_map`, `ie_run`, `tprice_run`, `tprice_map`, `tcred_map`, `nino_run`, `bigload_run`, `bluemesa_run`, `dualfuel_map`. Every public finding but T3 has a Reels film. T3 (earthquakes) is offered square only: in the tall frame Oklahoma's spike leaves the right half empty (39%).
- The other 18 Reels films fail the empty rule (26% to 50%) and are not offered. The trade findings need squares only, as in earlier parts.

1. **Motion from the first frame, spread over the 10 seconds, no idle stretch.**
   - `scripts/check_post_film.py --strict --grid` on all 30 (`check_post_film_sz6_x.txt`, `check_post_film_sz6_ig.txt`, Reels with `--safe-bottom 0.13`). Every offered film has idle 0.5 to 1.0 s, final hold 1.5 s, empty at most 25%, and front load at most 41%.
   - The first renders passed 10 of 30 square: titles ran over the ticker, units wrapped, y-ticks were cut, bar labels overlapped, closing words lay on the x ticks, and a quarter or more of the last frame was empty.
   - Seven rounds of mends followed (`check_post_film_sz_*.txt` to `sz6_*`; `mend_layout_s_to_y.py` names each round):
     - titles given the lines they use;
     - tickers and tick labels shortened;
     - bar labels shortened, with the full name kept in the spec;
     - closing words moved off the axis;
     - notes added, each from figures the spec already held, none on a last bar (its note never fully appears).
   - A commit message at 07:58 UTC said "square 25 of 30". The check run then gave 23; the two more passed at 08:02 UTC, after `ppa_run` and `reserve_run` were mended.
2. **The header and title stand from frame one.** In every frame read (0 to 4.95 s, all 28 reader sets) "ERW Research" and the title are on screen from 0.00 s. The editor looked at the last frame of every film after each round, and at every still on contact sheets (`runs/c920/last/`, not in git), before a reader saw it.
3. **An agent shown only the first 5 seconds can say what the chart measures.** 28 fresh agents (films 105 to 132), each shown six frames of one square film and nothing else. Every one said correctly what the chart measures (`first5_sz.md`, word for word).

   | Film | "measures" (shortened) | Pass | Fault named, and what was done |
   |---|---|---|---|
   | price_run (105) | the average US home price a kWh, January to September, 2001 to 2026, cents | yes | the top tick "20 cents" read as part of the big number: the films' grammar (the unit sits on the top tick). Left |
   | price_map (106) | each state's change in that price, 2026 against 2025, percent | yes | grey and still-blank tiles: grey is named in the source line ("not held"); blank tiles are still to fill. Left |
   | coopout_run (107) | hours without power on ordinary days, co-op and investor-owned, 2015 to 2025 | yes | "ordinary days": defined in the source line. Left |
   | coopout_map (108) | co-op minus investor-owned hours by state, 2025 | yes | the big number walks the states instead of staying on Maine: the maps' grammar. Left |
   | ie_run (109) | Ireland's share of electricity used by data centres, 2020 to 2024, percent | yes | "2020: 10.5%" sits near the 20% line: the note fills the space the empty rule needs. For Samuel's eye |
   | tprice_run (110, 130) | share of US homes on a time-of-day price, 2015 to 2025, percent | yes | the ticker's "changes with the time": mended to "on a time-of-day price"; notes far above their points: as ie_run |
   | tprice_map (111, 131) | each state's share on such a price, 2025, percent | yes | the same words, mended; whether a blank tile is 0% or missing (blank tiles fill later, grey is "not held"). Left |
   | quake_run (112, 132) | earthquakes of 2.5 or more a year, Oklahoma and Texas, 2010 to 2025 | yes | Oklahoma's area wore the Texas colour: mended (`noBand`, each line its own area, Oklahoma grey). The counter follows Texas, the finding: left. The series names stand at their places from frame one: the films' grammar |
   | tcred_run (113) | home energy tax credits, billions of dollars, tax years 2015 to 2023 | yes | none of weight. Left |
   | tcred_map (114) | those credits, dollars a home, by state, 2023 | yes | "each home": home accounts, named in the source line. Left |
   | nino_run (115) | how far July to September ran above or below normal, El Nino zone, 1950 to 2026, C | yes | "sea surface" is in the source line, not the title. Left |
   | nino_bars (116) | the eight warmest such seasons since 1950, C | yes | what "normal" is: the source line. Left |
   | bigload_run (117) | ERCOT's approved big new users and their draw at one moment, GW, each monthly report | yes | the drawn figure gets no number in the ticker: the closing words give +7%. Left |
   | curtail_run (118) | California's curtailed solar and wind, 1 January to 12 December, 2015 to 2026, bn kWh | yes | the moving dot ahead of the counter, and the 2017 note far from its point. Left |
   | curtail_bars (119) | the same in April and May, 2025 against 2026 | yes | the counter one bar ahead of the bars: the bars' grammar. "Most of 2026's rise" needs the run beside it: for Samuel's words |
   | aeo_bars (120) | the rise in US electricity use 2025 to 2050, each of the 11 outlook cases, percent | yes | the counter one bar ahead: as above; EIA named only in the source line. Left |
   | aeo_scale (121) | US use in 2025, 2050 lowest and highest case, against double, trillion kWh | yes | as above. Left |
   | bluemesa_run (122) | water in Blue Mesa on 22 October each year, 1969 to 2026, thousand acre-feet | yes | the top tick under the big number, as price_run. Left |
   | bluemesa_bars (123) | the same, 1970 against 2025 and 2026 | yes | notes far above the 2026 bar; the 2026 bar has barely begun at 4.95 s. Left |
   | forecast_run (124) | utilities' summer peak forecasts filed 2020 and 2025, first year = 100 | yes | no MW given: the index is the measure; the red line crosses its own name. Left |
   | forecast_bars (125) | four-year forecast growth, all 82 areas and without three grids, percent | yes | the median note points at no bar: it describes all areas. Left |
   | dualfuel_bars (126) | GW of dual-fuel gas generators, by switch and reported limits | yes | no year in the title: data year 2025 is in the source line. Left |
   | dualfuel_map (127) | those that can switch to oil, GW, by state | yes | as above; the counter walking down read as a total going down at first: the maps' grammar. Left |
   | ppa_run (128) | solar contract prices, 2024 dollars a MWh, by year signed, 2012 to 2024 | yes | whose contracts: Berkeley Lab's sample, in the source line. Left |
   | reserve_run (129) | ERCOT's day-ahead responsive reserve price, dollars a MW an hour, January to October, 2022 to 2026 | yes | "$30 a MW an hour" under the number read as a cap: as price_run. Left |

4. **Every figure in words is a row's own value.**
   - The builders check each figure they say against the answers: `specs_check_s.txt` to `specs_check_z.txt`.
   - The notes added by `mend_layout_s_to_y.py` carry only numbers the spec already held: the script asserts it for every note.
   - Route 2 recounted the headline figures with the csv module for each part (`answers/count_check_s.txt` to `answers/count_check_z.txt`).

**For Samuel's eye.**
- Notes set high to keep the last frame under a quarter empty sometimes sit near a gridline of another value. Three readers named it (ie_run, tprice_run, curtail_run); each still read the chart rightly.
- In bar films the big number names a bar a moment before the bar has grown (five readers). It is how every bar film of this chain moves.

## Parts AA and AB: Y5, Y6 and Y7 (session 25001, 16 December 2026, 09:08 to 09:39 UTC)

Rendered under the build lock, one at a time, once drive C had 4.0 GB free (the daily run still held the data lock; chain 900's rule allows renders above 3 GB). Specs from `build_specs_aa.py` (81 checks equal) and `build_specs_ab.py` (147 checks equal), each run again with `--remake` after every mend; a mend changes layout or words only, and the checks were run again each time.

1. **Stills, 16 (square and 4:5).** The first stills had four-line titles running into the figure, closing words on the x ticks, the maps' words under the first row of tiles, and the bars ending on Ireland's 0.5 TWh. Mended: titles cut to three lines (the same facts), closing words moved, the maps' names shortened ("US with offshore", "Every state") and their words on one line, the bars in rising order so the figure ends on France.
2. **Films, 5 offered, square and Reels.** `check_post_film.py --strict --grid` (square) and with `--safe-bottom 0.13` (Reels): after the mends below, 5 of 5 pass in each shape (`runs/c920/check_y5y7_x_final.out`, `check_y5y7_ig_final.out`, `check_fr_*.out`, `check_pr_*.out`).
   - `permian_run`: yMax 60 to 50 (the most is 49%); Reels 27% empty before.
   - `permits_run`: the series name set above the 2007 peak; notes of the series' own values; the 2016 note dropped (two readers took it for wells).
   - `france_run`: **PostFilm.tsx changed**: a run's tint now runs to zero, not to an axis set below zero (the reader of film 137 took the tint under zero for values). nino_run is the only other spec with a negative axis; its committed films are unchanged until rendered again. Notes at 2008 and 2014; Reels type at 1.3 with four title lines.
   - `permian_map`, `permits_map`: tiles run by the size of the change, either way (two readers named the headline sitting on +0 states); the legend names the palest shade as +0.
   - `uklinks_bars`: not offered as a film, stills only: one bar far above the rest, 36% to 38% of the last frame empty.
3. **First five seconds.** Nine readers (films 133 to 141, `posts/first5_y5y7.md`): each said rightly what the chart measures.

   | Film | Says it measures | Right | Left or mended |
   |---|---|---|---|
   | permian_run (133) | the Permian's share of US crude, percent, January to July, 2015 to 2026 | yes | the counter skips years between frames: the frames' spacing. Left |
   | permian_map (134, 139) | each state's change in crude, thousand barrels a day, 2026 against 2016 | yes | the headline on small states: tiles reordered by size (139 still names the late small ones: the maps' grammar). Left |
   | permits_run (135, 138) | federal drilling permits approved and wells started, each fiscal year 2001 to 2025 | yes | the 2016 note read as wells, twice: dropped. The name on its own line: moved |
   | permits_map (136, 140) | each state's change in federal permits, fiscal 2024 to 2025 | yes | +0 tiles look like rises: the legend names the palest; tiles not yet lit read as no change: the maps' grammar. Left |
   | france_run (137, 141) | France's net electricity to Britain, TWh, 1998 to 2025 | yes | the tint below zero: mended in PostFilm. The axis to -10 before 2022 is drawn: it is where the line goes. Left |

4. **Every figure in words is a row's own value.** The builders check each figure they say against the answers (`specs_check_aa.txt`, `specs_check_ab.txt`); every note is a value of the series it sits on.

**For Samuel's eye.**
- The tint change in `PostFilm.tsx` alters any run film with a negative axis when it is rendered again (france_run now; nino_run's committed films are the old ones).
- In the maps, the headline walks down to small states in the last seconds (two readers). It is how every tile film of this chain moves.

## Parts AE to AJ: Y10 to Y19 (session 25001, 16 December 2026, the last renders 13:38 to 14:12 UTC)

Rendered under the build lock, one at a time, with erw-land3 absent and at least 3 GB free on drive C. Specs from `build_specs_ae.py`, `build_specs_ah.py`, `build_specs_ai.py` and `build_specs_aj.py`, each checking every figure it states against the answers.

1. **Stills: 40** (20 charts, square and 4:5), all looked at. The mends before the films:
   - titles kept to three lines;
   - series names and notes moved off lines and bars;
   - batdur's axis words shortened, with their meaning in the source line;
   - ppratio's 2015 figure dropped from under the reference words.
2. **Films offered: 19 square and 2 Reels.** All pass `check_post_film.py --strict --grid` (`check_post_film_y10y19_x.txt`, `check_post_film_y10y19_ig.txt`).
   - Square: `rrs_run`, `sppq_bars`, `sppq_gas_map`, `sppq_storage_map`, `curtail26_run`, `curtail26_bars`, `curtailhr_share`, `curtailhr_bars`, `ercotia_bars`, `ercotia_grids`, `ppratio_bars`, `ppratio_run`, `batdur_bars`, `batdur_run`, `febmid_bars`, `febmid_run`, `westprem_bars`, `westprem_run` and `caalert_run`.
   - Reels: `curtailhr_share` and `curtailhr_bars` (Y13 survives R0, so it is the one offered for everyone's feed).
   - The Reels of `curtailhr_share` draw 5 am to 9 pm only; neither year holds any turned-away solar outside those hours (checked in the builder, and said in the source line).
3. **Not offered as films:**
   - `rrs_bars` and `caalert_bars`: stills only. rrs_bars has one dominant bar; caalert_bars was 34% empty and 73% front-loaded, because three of its five years hold no alert.
   - Reels of Y10 to Y12 and Y14 to Y19: none, as for the trade findings of earlier parts. Those of Y15 to Y19 were tried at scale 1.3 and 1.1 and stayed 25% to 32% empty.
4. **First five seconds: 24 readers** (films 145 to 168, `posts/first5_y10y19.md`). Each said rightly what the chart measures; five films were mended and read again:

   | Film | Reader said | Mended |
   |---|---|---|
   | curtail26_bars (150, 164) | the title's last word over the figure | three-line title, scale 1.2, two-line note |
   | sppq_gas_map, sppq_storage_map (147, 148; 165, 166) | the figure has no unit | words begin "GW of" |
   | batdur_bars (157, 167) | "Central (SPP)" against the axis's "Plains" | the figure's names match the axis |
   | westprem_run (162, 168) | "$75 a MWh" read as a caption | the unit on the $50 tick |

**For Samuel's eye.**
- Bar films: the big figure names a bar as it starts to grow (six readers). It is how every bar film of this chain moves.
- Tile maps: tiles not yet lit read as zero (four readers).
- rrs_run (145): the figure holds one year while the line runs on to the next (the frames' spacing). Left.

## Part AK: Y20 and Y21 (session 25001, 16 December 2026, 14:34 to 14:47 UTC)

Rendered under the build lock, one at a time, with erw-land3 absent and at least 3 GB free on drive C (the first stills waited from 14:27 to 14:34: drive C was at 1.2 GB, another session's files). Specs from `build_specs_ak.py`, 37 checks against the answers, 0 differ.

1. **Stills: 8** (4 charts, square and 4:5), all looked at. The mends before the films:
   - `canwin_bars`: the dashed average line crossed the bars and its words sat on them; the line is gone and the average is in the note, lifted clear of the bars in each shape;
   - `batjan_bars` and `batrev_bars`: "$12,000 a MW" and "$400,000 a MW" ran off the left edge (the unit is in the words under the figure); batrev's source ran off the foot of the square and is shorter;
   - `batjan_bars`: the figure ended on October; it now returns to January, the point, once the sweep ends (`holdRow`).
2. **Films offered: 4 square and 1 Reel.** All pass `check_post_film.py --strict --grid` (`check_post_film_y20y21_x.txt`, `check_post_film_y20y21_ig.txt`).
   - Square: `canwin_bars`, `canwin_run`, `batjan_bars` (scale 1.15, the note moved to the low months), `batrev_bars` (scale 1.15, the note says 90% below 2023).
   - Reel: `canwin_run`. The Reels of the other three were 32%, 40% and 37% empty and are not offered (deleted).
3. **First five seconds: 5 readers** (films 169 to 173, `posts/first5_y20y21.md`). Each said rightly what the chart measures; one film was mended and read again:

   | Film | Reader said | Mended |
   |---|---|---|
   | canwin_run (170, 173) | the line climbed past the top labelled tick; "winter" not defined | the 20 TWh tick back; "December to February of the winter" |

**For Samuel's eye.**
- Bar films: the big figure names a bar as it starts to grow (films 169, 171 and 172), as in every bar film of this chain.
- canwin_run (173): the "20 TWh" tick under the big figure was read at first as part of it, the trade-off of film 162.

## Part AL: Y22, Y23 and Y24 (session 25001, 16 December 2026, 15:35 to 16:36 UTC)

Rendered under the build lock, one at a time, with erw-land3 absent and at least 3 GB free on drive C. The renders waited from 15:11 to 15:35 (erw-land3 there, drive C at 1.1 GB) and paused twice when drive C fell under 3 GB again (575 MB at 15:59, 879 MB at 16:27; another session's files). One Reel (`offers_bars`, 15:59) was rendered after the gate had stopped the loop and before I read it: a single command with no gate of its own. Since then every render command carries the gate. Specs from `build_specs_al.py`, 45 checks against the answers, 0 differ.

1. **Stills: 14** (7 charts, square and 4:5), all looked at. The mends:
   - the end words of `offers_run` and `elliott_run` were anchored at their right edge at 2% of the plot and ran off the left;
   - `elliott_bars`: the Christmas Eve note sat on the bar's own label; `elliott_run`'s title ran to four lines and met the figure;
   - `pipe_bars`: the stage names under the bars were cut (two-line names, one line shown); the short names stand and the source defines them;
   - at 4:5, `offers_bars`' "Day ahead" sat on the $25 bar, and `elliott_run`'s end words on the 20,000 tick;
   - `offers_run`: the end words met the "Real time" name, which now stands at the $250 point.
2. **Films: 14** (7 square, 7 Reels), all passing `check_post_film.py --strict --grid` (Reels with `--safe-bottom 0.13`; `runs/c920/check_<id>_<x|ig>.out`). The empty rule took the most work:
   - `elliott_bars` was first the storm's eleven days: one spike and nine days under $1,000, 31% and 43% empty. It is now Christmas Eve 2022 against each month of 2026 (q688, the same model): the ten months first, the one day last.
   - The Reels of `offers_bars`, `elliott_bars` and `pipe_bars` hold the figure inside the plot (`tickerIn`); their tick labels went under the figure, and where every bar is labelled they are blank.
   - Faint grid lines do not count as drawn (the check's own rule), so more of them changed nothing; notes with figures from the answers fill the gaps: "In all: batteries 64.7 GW, gas 71.1 GW", "Offered above $1,000 a MWh: 48% real time, 87% day ahead", "One day: more than any whole month of 2026", and January 2026's dashed line.
3. **First five seconds: 11 readers** (films 174 to 184, `posts/first5_y22y24.md`). Each said rightly what the chart measures; four films were mended and read again:

   | Film | Reader said | Mended |
   |---|---|---|
   | offers_bars (174, 181) | the "Real time" note on the figure's words from 4 s | the note left of the $50 bar; axis to 70% in the square; "real time, up to $100" |
   | pipe_bars (178, 182) | the big figure wrapped into the title from 4 s (long stage names) | short stage names; the source defines them |
   | pipe_battery_map (179, 183) | "built or built, waiting" reads like a typo | "being built or ready to start" |
   | pipe_gas_map (180, 184) | the same words | the same |

**For Samuel's eye.**
- Bar and run films: the big figure names a step as it starts to grow (films 174 to 177, 181), as in every film of this chain.
- Tile maps: tiles not yet lit read as zero or as grey "none" (films 179, 180, 183, 184).
- `offers_bars` Reel: "Offered above $1,000 a MWh" is on screen from the first second, before the bars it speaks of.

## Part AM: Y25 and Y26 (session 25001, 16 December 2026, 16:41 to 17:12 UTC)

Specs from `build_specs_am.py` (98 checks, 0 differ; every figure said is checked against `answersAM.json` and recounted from the answer CSVs). Every render ran one at a time under the build lock, with `erw-land3` absent and at least 3,072 MB free on drive C, checked before each render; renders waited from 16:59 to 17:04, when drive C was at 1.5 to 3.0 GB.

**Stills (square and 4:5), looked at, and mended:**
- `outlook_run`: the axis began at 400 TWh under a filled area, which tripled the rise to the eye; it begins at 0. The 2025 reference line's label sat on the line; the end words carry both years instead.
- `connwait_bars`: the figure's unit wrapped it into the title; "months" moved into its words.
- `outlook_bars`: the notes are measured for each shape (square, 4:5 and the square film), so the growth note and the falls note stand clear of the bars.

**Films:**

| Film | Square | Reel |
|---|---|---|
| `connwait_bars` | pass, 22% empty | pass, 25% (the figure inside the plot, no axis words) |
| `connwait_run` | pass, 24% | not offered: 27% to 33% in five renders |
| `outlook_bars` | pass, 25% | not offered: 34% to 45% in four renders (one tall bar and 24 short ones) |
| `outlook_run` | pass, 17% | pass, 18% |

**Mends on the empty rule** (each a figure checked in `specs_check_am.txt`): notes over the short bars ("Batteries: 26 months, then 50"); the Reel's end words spread with the 72-month share (23% against none); in `outlook_bars` the US note (4,069 to 4,290 TWh, up 5.4%) and a growth note (the Texas region 9.2%; the fastest, the Southwest region, 10.3%). The ticker of `outlook_bars` names regions in short forms (WECC, SERC, NPCC, SPP; "Northwest", "New York City"), each distinct and under 33 characters, because the longest full name ran past the frame's edge while the bars rose.

**A fault found by a reader, mended:** `outlook_bars` set `barYMin` -2, so every bar began below the zero line and the two regions whose sales fall (by 0.2 and 0.4 TWh) drew as small gains (film 187). The bars begin at 0; the falls are in a note.

**First-five readers:** films 185 to 191, each right on what the chart measures (`first5_y25y26.md`).

**For Samuel's eye:** see `first5_y25y26.md` (the figure names a bar as it starts to grow; which pair is gas shows near 5 s; the red line crosses its name in `connwait_run`).
