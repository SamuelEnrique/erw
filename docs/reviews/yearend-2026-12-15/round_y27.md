# Round Y27: nine readers on Part AC's candidates (chain 920, session 25001, 16 December 2026, about 09:50 UTC)

**No figure of the batch was wrong, and no reader named one.** The words were checked as well as the figures (`runs/c920/check_batch27.py`, 9 checks). The faults readers were likely to name were checked before the batch was written (`runs/c920/precheck_y27.py`).

**No candidate survives R0.** In draw 1 no candidate stopped all three readers. No candidate stopped the outsider in more than one draw.

**Kept for the trade:**
- **Y8, salt caverns (T1).** Every investor and every engineer stopped in every draw. Four of the nine readers pass it on: two investors to midstream deal teams, two engineers to colleagues who model winter deliverability. Three readers faulted the comparison: a July 2026 share of what is stored, set beside a whole year's withdrawals, with July not salt's fullest month. It is true; the line below uses 2025 for both.
- **Y9, the cost of power from a solar farm (T10).** Every investor and every engineer stopped in every draw. Four pass it on: three investors to renewables deal teams and an investment committee, and an engineer to a planning colleague, each "to whoever still assumes solar only gets cheaper". The faults named are of words: a modelled cost is not a price paid, and financing moves it. The kept line says "cost estimate", and the careful text says what is not held.

**Setup.**
- The round was registered in `preregistered_y27.md` before any reader answered. The batch is `batch27.md`.
- Every answer is kept word for word in `answers/y27_d<draw>_<persona>.md`, copied from the session's own record by `runs/c920/save_y27.py`.
- The persona prompts are those of round Y26, with `batch26.md` changed to `batch27.md` (`runs/c920/y27_<persona>.txt`).
- The tally is `runs/c920/tally_y27.py`, and its output is `runs/c920/tally_y27.out`.
- Nine readers ran, and none was launched by mistake.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q523 salt caverns | Y Y Y | Y Y Y | n n n | 4 | none | 0 | dies (O) |
| T2 | control: Thanksgiving | n Y n | Y n n | Y Y Y | 4 | none | 3 | dies (I) |
| T3 | q529 Estonia | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T4 | q527 EU coal and Russia | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | Y Y Y | Y Y Y | Y Y Y | 1 | every investor, every engineer, the outsider of draw 2 | 0 | dies |
| T6 | q525 Switzerland's winter | n n n | n n n | n n n | 0 | none | 0 | dies |
| T7 | q522 homes' gas in January | n n n | n n n | n n Y | 0 | none | 1 | dies |
| T8 | q526 Ireland's wind in winter | n n n | n n n | n n n | 0 | none | 0 | dies |
| T9 | control: the queue | Y Y Y | n n Y | Y Y Y | 2 | every outsider | 0 | dies |
| T10 | q531 the solar farm's cost | Y Y Y | Y Y Y | n n n | 4 | none | 0 | dies (O) |
| T11 | q530 Canada's crude | n n n | n Y n | n n n | 0 | none | 0 | dies |
| T12 | q540 chemicals' fuel | n n n | n n n | n n n | 0 | none | 0 | dies |

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3: every reader stopped, and every professional and one outsider wrote "cannot say" ("is $1.01 the price or the fall?").
- The queue passed 0 of 3: every outsider wrote "cannot say", as in rounds Y25 and Y26. It is reported, not required.

## Faults named, each checked against the tables

The checks are `runs/c920/faults_y27.py` (csv module only) and its output `runs/c920/faults_y27.out`.

| Post | Fault (who) | Checked | Done |
|---|---|---|---|
| T1 | A July 2026 share of what is stored set beside 2025's withdrawals; July is not salt's fullest month (I d1, I d2, I d3, E d1, E d2, E d3) | True. At the twelve month ends of 2025 salt held 8.1% to 13.8% of working gas (10.3% on average); at its fullest, the end of November 2025, 9.8%. Its share of 2025's withdrawals was 23.6% | Kept for the trade; the line uses 2025 for both |
| T1 | "2.5 times the most they held" took two reads (I d1, I d2) | 972,014 MMcf drawn in 2025, against 382,098 at its fullest month end: 2.5 | Kept; said once, plainly, in the careful text |
| T10 | A modelled cost is not the price a buyer pays (I d1, E d1) | True. Of the 227 farms of 2024, 30 have a known contract price, median $32 a MWh, against the cost estimate's median of $60 before tax credits. Item 74's $53 is the median of contracts signed in 2024, a third measure | Kept; the line says "cost estimate", and the careful text keeps the three apart |
| T10 | The rise since 2021 partly reflects interest rates (E d2) | The table holds no financing column; Berkeley Lab's method is not in it | Kept; no cause named |
| T11 | The 2016 base is low: the Fort McMurray wildfire (I d1, I d2, I d3, E d1, E d2, E d3) | True. May 2016 13.5 and June 14.4 million m3, against 16.0 in April and 17.6 in July. On 2017, 2025 is +23% and January to July 2026 +28% | Dead (no professional passes it on) |
| T7 | May as the base flatters both ratios (E d1, E d3) | May is not the least of either: gas is least in August, electricity in April | Dead |
| T4 | Counting trade between members waters down Russia's share (E d1, E d3) | True. Of imports from outside the EU, Russia sent 52.5% in 2021 and 0.40% in 2024 | Dead |
| T6 | One winter may be weather or hydro (I d3, E d2) | BFE's table holds hydro and nuclear generation by month; not examined, as no reader stopped | Dead |
| T3 | No cause given (every professional) | The table holds no cause | Dead |
| T12 | Leaving out feedstock is what puts chemicals ahead (E d3) | Table 3.2 is fuel only; MECS's first-use table is not held | Dead |

## What is kept

- **Y8, for the trade: salt caverns (q523).** Line: "Salt caverns hold about a tenth of the natural gas America keeps in storage, but they give a quarter of what is drawn out. In 2025 they held 8% to 14% of the working gas in storage at each month's end, and gave 24% of all the gas taken out, up from 19% in 2016."
- **Y9, for the trade: the cost of power from a solar farm (q531).** Line: "By Berkeley Lab's estimate, power from a big American solar farm that began running in 2024 costs a median $60 a MWh before tax credits: less than half the $137 of farms that began in 2014, but up from $50 for farms of 2021. All in 2024 dollars."

**Dead:** T3, T4, T6, T7, T8, T11 and T12.

## For Samuel's eye

- **No Part AC candidate stopped the outsider in more than one draw.** The outsider read every candidate correctly; on five a word tripped them ("working gas", "TWh", "MWh", "bitumen", "trillion Btu") and scrolled on.
- **Homes' gas in January (T7)** stopped the outsider once, the only candidate to: "It explains my January gas bill". Every professional: "textbook". It may be a post for everyone in other words, with the price homes paid, as in item 18 of the review page.
- **The negative control** stopped all nine readers this round, eight of them to ask what $1.01 means. It still fails R4 in every draw.
