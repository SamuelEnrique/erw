# Round Y4: nine readers on Part F's candidates (chain 920, session 25001, 15 December 2026, 12:45 to 12:55 UTC)

**Setup.** The round was registered in `preregistered_y4.md` before any reader answered, and the batch is `batch4.md`. Every answer is kept word for word in `answers/y4_d<draw>_<persona>.md`. The persona prompts and their common tail are those of rounds Y1 to Y3, word for word. Every reader was a new subagent that saw nothing of the earlier rounds.

**The R4 count** gives the draws, of three, in which the outsider stopped and no reader wrote "cannot say". Whether each reader said correctly what a post means is the editor's judgment, written under "Faults" below.

## Stops, by post (I investor, E engineer, O outsider; draws 1, 2, 3)

| Post | Key | I | E | O | Pass on (of 9) | "Cannot say" | R4 draws | R0 (draw 1) |
|---|---|---|---|---|---:|---|---:|---|
| T1 | q70 the month bills peak | n n n | n n Y | Y Y Y | 0 | none | **3** | dies (I, E) |
| T2 | control: Thanksgiving | Y Y Y | n n Y | Y Y Y | 6 | none | 3 | dies (E) |
| T3 | q76 Texas, 28% of new capacity | Y Y Y | n n n | n n n | 1 | O d2 | 0 | dies |
| T4 | q61 New Year's Day | n n n | n n n | n n n | 0 | none | 0 | dies |
| T5 | negative control: eleven weeks | n Y n | Y n Y | Y Y Y | 3 | I and E, every draw | 0 | dies |
| T6 | q80 California's clean hours | Y Y Y | Y Y Y | n n n | 2 | none | 0 | dies (O) |
| T7 | q69 home gas, January against July | n n n | n n n | n n n | 0 | none | 0 | dies |
| T8 | q75 Texas, 43% of new batteries | Y Y Y | Y Y Y | n n n | 6 | O d2, d3 | 0 | dies (O) |
| T9 | control: the queue | n Y n | n n n | Y Y Y | 0 | O d1 | 2 | dies |
| T10 | q66 a home's use, by state | n n n | n n n | n n n | 0 | none | 0 | dies |
| T11 | q64 West Texas below zero | Y Y Y | Y Y Y | n n n | 6 | O, every draw | 0 | dies (O) |
| T12 | q68 the gas price homes paid | n n n | n n n | Y Y Y | 0 | none | **3** | dies (I, E) |

No post survived R0: in draw 1 no post was stopped by all three readers, not even Thanksgiving, which the engineer passed by in draws 1 and 2 ("every load forecaster already carries a holiday shape").

## Is the round valid?

Yes:
- Thanksgiving passed 3 of 3 draws.
- The negative control passed 0 of 3: in every draw the investor and the engineer wrote "cannot say".
- The queue passed 2 of 3 draws, the first time in four rounds: the outsider stopped for "the divorce line" in every draw and wrote "cannot say" only in draw 1. Reported, not required, as registered; it tells nothing about Part F's candidates.

## What goes forward

**The month bills peak (T1).** It passed R4 in 3 of 3 draws. The outsider stopped every time ("not in winter like I'd have guessed") and asked for Ohio every time. No reader would pass it on. Every reader of all nine named the same fault, which was true and is mended below.

**The gas price homes paid (T12).** It passed R4 in 3 of 3 draws. The outsider stopped every time ("makes me expect a bigger gas bill this winter"). No professional stopped and no reader would pass it on. It is the weakest post this chain has sent forward.

**Trade notes.** In each, both professionals stopped in every draw, six of six would pass it on, and the outsider never stopped:
- T8, Texas's new batteries: "California in third place is the surprise" (E d2, I d3, E d3). Passed to storage deal teams.
- T11, West Texas below zero: "a real flag on West Texas basis risk" (I d2). Passed to transmission planners, traders and West Texas underwriting teams.

**T6, California's clean hours,** stopped all six professionals, but only two would pass it on, and the outsider never stopped.

**Dead.** T3 (Texas, 28% of new capacity) stopped only the investor: the engineer and the investor both called the population yardstick unfair. T4 (New Year's Day), T7 (January gas) and T10 (a home's use by state) stopped no reader in any draw. Nobody thought T7 news ("everyone knows heating season exists").

## Faults named, each checked against the tables

**T1, the month bills peak.**
- "34 plus 14 makes 48, not 49" (all nine readers). **True, and worse than they saw.**
  - The 49 places were 48 states plus DC.
  - Maine peaked in March, which is neither summer nor winter, so the post's two counts could never sum to its total.
  - Colorado and New Mexico were missing because q70 reused q66's filter, which keeps only states with all nine months of 2026. Colorado lacks a month of 2026 sales, and New Mexico four. Q70 is a 2025 question, and both states' 2025 is whole.
  - Mended in `build_f.py` and in route 2: q70 now takes every state with all twelve months of 2025. Of the 50 states, 35 peaked in summer (Colorado and New Mexico both in July) and 14 in winter, and Maine peaked in March. DC peaked in July. Route 2 recounts 106 figures, 0 differ.
  - The post's words become: "In 35 of the 50 states the bill peaked in summer; in 14 it peaked in winter; Maine's in March."
- "$202 seems high for a national average bill" (E d1). Checked: July 2025 is EIA's US residential price times the electricity homes bought, over household accounts, as in q48. The figure is the table's. Not a fault; the post can say how the bill is formed.
- "It doesn't say where Ohio falls" (O d1, d2, d3). Added from the same rows: Ohio's average home bill was highest in July 2025 (USD 211) and lowest in April (USD 107). Route 2 recounts both.
- q66's note claimed "the 50 states and DC". It now names the two states left out, CO and NM, and says why.

**T12, the gas price homes paid.**
- "Not said whether the average is weighted by volume" (I d3, E d2, E d3). It is weighted by what homes burned each month (q68's note), and the post did not say so. Mend: the post says "weighted by how much gas homes burned each month", which also answers "a simple average overweights summer" (I d3, E d3).
- "January to July, posted in January, is stale" (I d1, O d1, O d3, E d2). **True.** The warehouse's copy of EIA's gas price table was retrieved on 21 October 2026 and ends in July 2026. This chain runs no connector. Mends: the post goes out in December, not January, and says "the latest month in the data". A fresh pull of the table, which only the data machine makes, would add months.
- "Per thousand cubic feet means nothing to me" (O d2, O d3). True for this reader. No conversion to therms is made: the heat content of a cubic foot is not a figure the tables give. Mend: the 11% leads, and the unit follows.
- "Residential prices are mostly delivery charges" (I d2). True, and not a fault of the post, which is about what homes pay. The note says "the price includes delivery".

**T11, West Texas below zero (a trade note).**
- "Day-ahead or real-time is not said" (E d1, E d2, E d3). **True.** The counts are real-time hours (`rt_hours_below_zero`). Mend: "real-time" goes in the first sentence.
- "How 15-minute intervals were rolled up into hours" (E d2): the table's own count of hours below zero, as ERCOT's daily summary gives it.

**T8, Texas's new batteries (a trade note).**
- "Ten months only, Q4 commissions could change the ranking" (E d1, I d1, E d2, I d3, E d3). True of the window, which the post states. Kept as a limitation.
- "Gigawatts without hours" (I d1): true. The tables used give power, not energy. Kept as a limitation.

**T6, California's clean hours.**
- "'Covered all use' hides that gas still ran" (I d1, E d1, I d2, E d2, I d3, E d3). True of the video's line, which said "covered all use". The post's own words, "made at least as much ... as its customers used", are exact. Dead in any case.
- "California's grid probably means CAISO, not the whole state" (E d3). True: CAISO does not serve all of California.

**T3, T4 and T10** were named only for limitations of their windows or comparisons, all of which the posts state ("batteries included", "other Thursdays", "January to September"). They are dead.
