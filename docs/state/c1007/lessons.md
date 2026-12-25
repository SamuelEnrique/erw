# What thirty readers taught, and what is settled since (chain 1007, 25 December 2026, 22:50 UTC)

Read after `brief_helpers.md`. Where the two differ, this file is right.

## Settled since the brief

| Say | Not | Why |
|---|---|---|
| we need a license | license needed | Six readers asked: whose license, mine or yours? |
| not shown while we review MISO's terms | paused while terms are reviewed | What is paused, and whose terms? |
| we have no figure (in a cell); "We have no figure for ..." (in a sentence) | not in ERW, not held | It read as a database code. |
| not published | not held (where the publisher left the cell blank) | |
| imports and exports; "interchange" once, for the trade | power exchange | To the trade a power exchange is a marketplace. All three readers said so. |
| daily price spread | price spread | A spread is the gap between any two prices. |
| Midwest to Louisiana (MISO); Mid-Atlantic to Illinois (PJM) | Midwest (MISO); Mid-Atlantic (PJM) | Louisiana is not in the Midwest, nor Illinois on the Atlantic. |
| more expensive, most expensive, highest | dearer, dearest | Reads as foreign in the United States. |
| our calculation, this calculation | our sums, this sum | A sum is a total to a banker and school work to a student. |
| could have earned, had every price been known in advance | at most, the most, earned | The method note says it is no upper bound. |

I put the changed words and the settled definitions (`terms.csv`) into every page at the end (`sync.py`). You need not go back for them; write the new ones from here on, and mend a whole sentence where the swap would break its grammar.

## What every page's readers stumbled on

1. **Percent of what, ranked by what, where?** "Had less than four percent" (of megawatts? of sites?), "the typical plant" (in the United States?), "the biggest". Say it in the line.
2. **The first thing to try must exist, word for word.** "Pick a topic such as fuel prices" failed three readers: no such topic stands in the list. Name an option as the list spells it, and one that shows the very figure of the line above.
3. **The line must not repeat the title.** "Each with its chart and data" twice reads as a machine filling space. End the line on the figure or on what it means.
4. **Finish the thought.** "Less than a tenth of its cost" left them asking: good or bad? Say what it means: "too little to repay its owners".
5. **Every figure of the line with its unit and its thing**, and no half with a decimal beside a half with none ("oil cost 48.9 percent more; natural gas cost less").
6. **What a stranger knows.** Not New York Harbor gasoline but the price at the pump; not 58,038 MW alone but what it could do.
7. **Two rows of one name.** "Payments for being ready" beside "Reserves: paid to stand by": if a reader cannot tell two labels apart, one of them is wrong.
8. **A plus sign must mean one thing.** Day-ahead less real-time on every table, or say which way.
9. **A noun left hanging.** "How often each price", "One small chart each", "not split by day": finish it.
10. **Times.** "Midnight UTC, this afternoon or evening" is false for whoever reads it at 9 p.m.: "in {hours} hours".
11. **Company names on a federal list are names, not owners.** Say "listed under", and that one owner may stand behind many names.
12. **"When" in a message** is read by the readers: plain words, never a row number of a review.
13. **No proverbs, no lectures.** "Gas in Louisiana is not gas everywhere", "read the result with care": say the fact ("gas elsewhere can cost far more or less").

## Reading your readers

`<venv python> docs/state/c1007/answers.py show <round> <page>`: who, whether they would click, what they expect, `?` not understood, `X` wrong, `~` does not sound like a person, and the one change each would make. Mend whatever words can mend. What needs code, data or a new column goes into `doubts` as one line. Do not chase a remark that asks for more than a first screen can hold.

## What rounds 3 and 4 taught (25 December, 23:00 UTC)

46 more readers, 42 would click. The same faults came back on page after page:

1. **"Wholesale" belongs in the title or the line of every page about prices.** Nine readers took a wholesale price for a home's bill. "Power in Texas cost ..." is wrong; "wholesale power in Texas cost ..." is right.
2. **Give the prices in dollars, not a ratio.** "4.8 times as much" was called wrong by all three: which price, over which hours, from what to what? One figure in dollars, or the two behind the ratio.
3. **Say which price**: day-ahead or real-time, and over what (the day's average, the middle of all prices).
4. **A list of what is missing is read as complete.** If the Southeast and most of the West have no market price, say so: "Most of the Southeast and West have no such market."
5. **A title may not promise the country when three regions are shown.** "Where wholesale power is cheapest" needs "in Texas, California and the central plains" in the title or the line.
6. **The first thing to try must work for everyone.** "Press the place nearest you" fails in New York, Boston and Chicago. Name one that works.
7. **Clock:** say "Texas time" or "California time"; if the page shows UTC today, write the words for the place's own time and put in doubts that code must turn the hour.
8. **Nominal prices over years:** "not adjusted for inflation" goes in the sentence, not in the hover.
9. **"Every other hour"** means every second hour. **"Middle"** needs "of all prices". **"Midday, noon to 4 pm"** is an afternoon: give the hours in the line.
10. **An average day's gap is not a day's gap:** "on the average day".
11. **A joke that needs a second reading comes out.** Three were stopped on.
12. **Whoever answers a question box is named:** "an AI model answers from our data and shows its source".

Settled since (terms.csv has the wording; I put it into every page at the end, so do not spend time on it):
"we need a license" is now **"not shown without its publisher's permission"**, the sister of "not shown while we review MISO's terms" (one investor read "we need a license" as a legal fault of ours); USD per megawatt-hour is a unit, "the unit wholesale power is priced in; USD 10 is one cent a kilowatt-hour";
hub, zone, demand, grid operator, interconnection queue, megawatt, real-time price, day-ahead price, peaker, UTC, capacity market and natural gas are defined anew.
