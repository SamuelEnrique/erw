# 7. The tour (`/tour`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: I know little about US energy: where do I start, and how long will it take?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 7.1 | **Title** | The tour | A ten-minute tour of US electricity | |
| 7.2 | **Under the title** | 16 stops through the Energy Research Warehouse for a first visit, about 10 minutes in all: the three tools, the grid, research, the price board and the daily digest, then the whole country: every region of the grid, a storm across the country, demand in every region. Each stop says what to look at and opens the page. | The tour runs from what makes US electricity, 41 percent of it natural gas in the twelve months to October 2026, to prices, demand and what is being built. | |
| 7.3 | **Try first** | (nothing) | Press Start the tour. Each stop names one thing to look for on another page: open it, look, then come back for the next. | |
| 7.4 | the browser's tab | The tour | A ten-minute tour of US electricity | |
| 7.5 | under the row of bars | {n} stops | {n} stops, about {minutes} minutes | |
| 7.6 | on each bar | Stop {i + 1}: {s.title} | Stop {n}: {title} | |
| 7.7 | under the list | After the tour: the home page shows the five groups of tools, and data and methods says how every number is built. | The home page leads to everything else. Data and methods lists every source. | |
| 7.8 | Message: the page of a stop is still shut | in review | we have not published its page yet | |

**Kept as they are:** Start the tour; {n}. {title}; about {n} seconds.

**Defined on this page, on pointing at the word:**

- natural gas: a gas, mostly methane, from underground wells; burned for heat and electricity

**Where the figure comes from:**

- 41, October 2026, from `site/data/states/us.json`. Stands in the file as it is (41.04): natural gas's share of what the country's power plants made over twelve months, the same figure the States page draws (EIA, Electric Power Monthly, net generation; panels on roofs are not in it). The tour has no data of its own; this is the figure a newcomer needs first. The most of any source: nuclear power is next with 17.49 in the same file.

**To know:**

- Four of six readers would leave a tour that sends them away and back at every stop. They want the stop's own chart drawn inside the tour, or a Next button on the page it opens. Code, and worth more than any word here.
- The title said 'US energy'; all three readers found only electricity in the sentence under it. Of the 16 stops, three show gas and oil too (the price board, the map of natural resources, industry), so 'electricity' is the true word.
- The Digest is a stop today (number 7) and stays shut. It must leave the list on the day; the count and the minutes then change by themselves (15 stops, still about ten minutes: 565 seconds).
- 'Ten-minute' in the title is worked out from the stops' seconds (MINUTES in site/lib/tour.ts) and must follow them.
- If the tour's first page may show one picture, the States page's chart of what makes US electricity is the one this sentence speaks of.

**What its last readers took it for:**

- The venture partner, who would click: It walks someone who does not follow the power business through this site's charts in a set order, so they come away knowing what American power is made from, what it costs, how much is needed and what is coming.
- The graduate student, who would click: It is a beginner's way into a bigger website about American electricity: a short, ordered list of stops, each sending me to a different part of the site and telling me what to notice there.
- The grid engineer, who would not click: It introduces the US power system to someone new to it, through a list of short stops that each send you to another page of the site to look at one thing.
