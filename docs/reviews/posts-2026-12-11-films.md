# The December holiday films: five built, each checked in square and Reels, with its readers' verdicts

For Samuel. Chain 865, window 2, sessions 16600 to 16603, 11 December 2026. The films are on branch `wip/c865-posts` (nothing landed, nothing posted). The readers' rounds are in `docs/reviews/kill-step-2026-12-11/` (rounds 3, 4 and 5), registered before each was asked.

## On one screen

| Film (planned day) | The film says | Check, square and Reels | Under R4 (proposed) | Under the step as written (R0) | Goes forward? |
|---|---|---|---|---|---|
| Diesel against gasoline (Fri 11 Dec) | Diesel costs $1.82 a gallon more than gasoline | pass, pass | 0 of 6 draws | 0 of 6 | **No** under R4 or R0: the outsider never stops ("I don't drive diesel"). Both professionals stop and would pass it on in 6 of 6 draws: a post for a trade audience |
| The drive home (Fri 18 Dec) | 15 gallons of regular: about $52, nearly $8 more than a year ago | pass, pass | 6 of 6 | 0 of 6 | **Yes under R4, once rebuilt** on the day with the newest week (a true fault: the week of 7 December is stale on 18 December) and asked again; the rebuilt film is not yet tested. The outsider's persona drives four hours this Christmas, which favours this film |
| Christmas keeps its evening peak (Tue 22 Dec) | Thanksgiving's busiest hour is before lunch; Christmas's is at dinner time | pass, pass | 2, 3, then 0 of 3 once mended | 0 of 9 | **No.** Told honestly (which year is which), nobody stops |
| The state map (Mon 28 Dec) | The price households pay for electricity rose in 48 of the 50 states | pass, pass | 3, 2, 3 of 3 | 3, 2, 3 of 3 | **Yes under both**, as mended in round 5 (9 of 9 readers stopped) |
| The household bill (Wed 30 Dec) | The average US home pays $160 a month for electricity, 32% more than five years ago | pass, pass | 6 of 6 | 3 of 6 | **Yes under R4**, mended; under R0 it passes 3 draws of 6 |

The rounds are valid by their own test: in each of rounds 4 and 5 Thanksgiving passed R4 in 3 draws, the queue in 2, and the gasoline and batteries posts of 10 December in none. Round 3 was not valid (the queue passed no draw), so its verdicts are reported here and not relied on alone.

## The films, one by one

Every figure below was read from the ERW's own tables by two routes that agree (the builder and a second reading by grep or awk, each script beside its film). None is adjusted for inflation; every caption says so.

### 1. Diesel against gasoline (built by chain 850, checked again)

- Files: `docs/research/motion/posts/2026-12-11/diesel_gap/diesel_gap_b_x.mp4` (square) and `diesel_gap_b_ig.mp4` (Reels). Check: square idle 0.5 s, final hold 1.5 s, empty 15%, front load 26%; Reels empty 24%: both pass `--strict`.
- The data is still the newest: the week of 7 December 2026, diesel $5.286, regular $3.464 (`eia_retail_fuel_prices`, retrieved 8 December 2026 14:53 UTC).
- Faults named and checked. "Usually about 20 cents" (12 of 12 professional answers in rounds 1 and 2 of the kill-step test, `ruling.md`): true that the 1994 to 2025 median is 20.3 cents, and misleading (about 0 cents in 1994 to 2004, 27 in 2005 to 2021, 60 in 2022 to 2025); the words were cut. "$5.29 minus $3.46 is $1.83" (5 readers, round 3): true of the rounded prices; the caption now prints EIA's prices to the tenth of a cent. "The record is nominal; after inflation 2022's $1.61 is about as wide" (11 answers in rounds 3 and 4): the ERW holds no price index, so this was not tested; the caption says "not adjusted for inflation".
- Caption as tested in round 4: "Diesel: $5.286 a gallon. Regular gasoline: $3.464. A gap of $1.82, against 73 cents a year ago. For 14 weeks this autumn the gap has been wider than in any week before 2026 (the old high: $1.61, November 2022). Not adjusted for inflation."

### 2. The drive home (new)

- Files: `docs/research/motion/posts/2026-12-18/tank/tank_x.mp4` and `tank_ig.mp4`; builder `scripts/build_tank.py`; data `data/tank_december.csv`. Check: idle 1.0 s, hold 1.5 s, empty 19% (square) and 22% (Reels): both pass.
- What it shows: what 15 gallons of US regular cost in the week of 4 to 10 December each year, 2016 to 2026: $51.96 in 2026 against $44.10 in 2025 (+$7.86). 15 gallons is a round tank, stated as an assumption.
- Faults named and checked. "Most since 2000" (round 3, 9 readers of 9): true in dollars of the day (2012 was $50.23, 2022 $50.85), not shown after inflation; the claim was cut. "The week of 7 December is stale on 18 December" (2 readers): true; rebuild on the day with the week of 14 December, one command (`build_tank.py` and the render).
- Caption as tested in round 4: "Filling up for the drive home: 15 gallons of regular now costs about $52, nearly $8 more than the same week last year. US average pump price, week of 7 December, not adjusted for inflation."

### 3. Christmas keeps its evening peak (new; does not go forward)

- Files: `docs/research/motion/posts/2026-12-22/christmas_peak/christmas_peak_x.mp4` and `_ig.mp4`; builder `scripts/build_christmas_peak.py` (route 1 pandas, route 2 awk, asserted to agree within 0.01%). Check: idle 1.0 s, hold 1.5 s, empty 12% and 21%: both pass.
- What it shows: Lower 48 electricity use hour by hour (Eastern), each day as a share of its own busiest hour: Thanksgiving 2025 peaked at 11 am (466,640 MW, hour beginning), Christmas Day 2025 at 7 pm (444,355 MW). Thanksgiving 2026 (26 November) also peaked at 11 am (498,129 MW). In 2024 Thanksgiving peaked at noon and Christmas Day at 7 pm.
- Why it does not go forward: worded "Last Thanksgiving ... 11 am. On Christmas Day it was 7 pm", it passed R4 in 3 of 3 draws of round 4, but four readers named a true fault (posted in December 2026, "last Thanksgiving" means 2026, and the film is 2025). Mended to say which year is which, it passed 0 of 3 draws in round 5: nobody stopped. Engineers said in five answers that a 7 pm Christmas peak is "just a normal winter evening", which is the film's point and also its weakness.

### 4. The state map, now against a year ago (built by chain 850, mended here)

- Files: `docs/research/motion/posts/2026-12-28/state_prices/state_prices_x.mp4` and `_ig.mp4`. Check (after the title mend below): idle 0.5 s, hold 1.5 s, empty 15% and 24%: both pass. The newest month held is September 2026 (`eia_retail_electricity_prices`, retrieved 25 November 2026); the film compares the twelve months to September 2026 with the twelve before.
- What it shows: the average residential price rose in 48 of the 50 states and in Washington DC; US +6.0%; Connecticut -9.0% and Nevada -0.6% fell; DC rose most, +18.4%.
- Faults named and checked. "48 of 50 states, then DC named" (6 readers, round 3): true; now "48 of the 50 states, and Washington DC". "Price per unit, or the bill?" (5 answers in rounds 3 and 4): true; now "the price households pay ... for each unit of electricity used". "Connecticut's fall is unexplained" (8 answers in rounds 3 and 4): not a fault in what is said; the film does not say why, and neither do the ERW's tables.
- Caption as tested in round 5: "The price households pay for electricity rose in 48 of the 50 states, and in Washington DC: the twelve months to September against the twelve before. US average: up 6.0%. Only Connecticut (down 9.0%) and Nevada (down 0.6%) fell. Washington DC rose most, up 18.4%. The average price for each unit of electricity used, not adjusted for inflation."
- The film's title, which read "Household electricity costs more than a year ago in 48 of 50 states" (the words readers faulted), now reads "The price households pay for electricity rose in 48 of the 50 states, and in Washington DC"; both shapes rendered again and pass (square empty 15%, Reels 24%).

### 5. The household bill, the year in review (new)

- Files: `docs/research/motion/posts/2026-12-30/bill/bill_x.mp4` and `bill_ig.mp4`; builder `scripts/build_bill.py`, second route `scripts/bill_awk.sh` (agree to the cent each year). Check: idle 1.0 s, hold 1.5 s, empty 15% and 22%: both pass.
- What it shows: a month's bill is the residential price times residential sales over residential customers (EIA Form 861M, US), averaged over October to September: $159.76 a month in the twelve months to September 2026, $148.53 a year before, $120.87 five years before (1.32 times); about $1,917 a year.
- Faults named and checked. "Utilities bill accounts, not households" (round 3): true; the film and caption now say "home" and "homes with an account". "2021" against "the twelve months to September" (round 3): true; now "five years before", and the film's first title said "four years", a slip of mine caught before round 4. "Not adjusted for inflation" (most readers): stated. "Usage and weather move it, not only the rate" (2 readers): true and the point: it is the bill, not the rate.
- Caption as tested in round 4: "The average US home paid $160 a month for electricity in the twelve months to September: $149 in the twelve months before, $121 five years before. About $1,917 a year. What utilities billed homes, divided by the number of homes with an account; not adjusted for inflation."

## What the readers say about the step itself

Rounds 3 to 5 add two things to the ruling on the kill step (`kill-step-2026-12-11/ruling.md`):

- **The queue control is fragile under R4.** Over five rounds it passed 3, 3, 0, 2 and 2 draws: 10 of 15. The outsider stops for the divorce line and then cannot say what "capacity that asked to connect to the grid" means. Thanksgiving passed 15 of 15. The two posts of 10 December carried through every round (the gasoline and the batteries) passed none of 15.
- **The step as written (R0) passes the map in every round and the bill in one round of two.** R4 passes three (the map, the drive home, the bill) and stops two (diesel, Christmas told honestly).

## What this does not show

The readers are subagents reading words and a one-line description of each film, not watching it. Their verdicts were steady between rounds, and still prove little about reach. Mending a post and asking again until it passes is a path to a post that passes; each mend here answered a fault a reader named and that the source confirmed, and Christmas, once mended, was not mended again.
