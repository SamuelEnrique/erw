# 7. The tour (`/tour`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: I know little about US energy: where do I start, and how long will it take?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 7.1 | **Title** | The tour | A ten-minute tour of US electricity | |
| 7.2 | **Under the title** | 16 stops through the Energy Research Warehouse for a first visit, about 10 minutes in all: the three tools, the grid, research, the price board and the daily digest, then the whole country: every region of the grid, a storm across the country, demand in every region. Each stop says what to look at and opens the page. | US power plants made 41 percent of their electricity from natural gas in the year to October 2026. The stops show what power costs, who uses it and where new plants are going up. | |
| 7.3 | **Try first** | (nothing) | Press Start the tour. Each stop names one thing to look for; open its page, look, then come back and press Next. | |
| 7.4 | the browser's tab | The tour | A ten-minute tour of US electricity | |
| 7.5 | under the row of bars | {n} stops | {n} stops, about {minutes} minutes | |
| 7.6 | on each bar | Stop {i + 1}: {s.title} | Stop {n}: {title} | |
| 7.7 | the list of stops | about {n} seconds | allow about {n} seconds | |
| 7.8 | under the list | After the tour: the home page shows the five groups of tools, and data and methods says how every number is built. | The home page leads to everything else. Data and methods lists every source. | |
| 7.9 | Message: the page of a stop is still shut | in review | its page is not open yet | |

**Kept as they are:** Start the tour; {n}. {title}.

**Defined on this page, on pointing at the word:**

- natural gas: a gas, mostly methane, from underground wells; burned for heat and electricity

**Where the figure comes from:**

- 41, October 2026, from `site/data/states/us.json`. Stands in the file as it is (41.04): natural gas's share of what the country's power plants made over twelve months, the same figure the States page draws (EIA, Electric Power Monthly, net generation; panels on roofs are not in it). The tour has no data of its own; this is the figure a newcomer needs first.

**To know:**

- The title said 'US energy'; all three readers found only electricity in the sentence under it. Of the 16 stops, three show gas and oil too (the price board, the map of natural resources, industry), so 'electricity' is the true word.
- The Digest is a stop today (number 7) and stays shut. It must leave the list on the day; the count and the minutes then change by themselves (15 stops, still about ten minutes: 565 seconds).
- 'Ten-minute' in the title is worked out from the stops' seconds (MINUTES in site/lib/tour.ts) and must follow them.
- If the tour's first page may show one picture, the States page's chart of what makes US electricity is the one this sentence speaks of.

**What its last readers took it for:**

- The venture partner, who would click: It is a guided route through the rest of this site, so an outsider like me can pick up the basics of the American power market in one short sitting.
- The graduate student, who would click: It is a beginner's route through the rest of the site: it sends you to a handful of its pages in a set order and tells you what to notice on each, so you leave with a rough picture of the country's electricity.
- The grid engineer, who would not click: It is a starting point for people new to the subject: it walks you through a handful of the site's other pages in a set order and tells you what to notice on each one.
