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
