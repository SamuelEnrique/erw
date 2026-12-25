# 7. The tour (`/tour`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: I know little about US energy: where do I start, and how long will it take?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 7.1 | **Title** | The tour | A ten-minute tour of US energy | |
| 7.2 | **Under the title** | 16 stops through the Energy Research Warehouse for a first visit, about 10 minutes in all: the three tools, the grid, research, the price board and the daily digest, then the whole country: every region of the grid, a storm across the country, demand in every region. Each stop says what to look at and opens the page. | Natural gas made 41.0 percent of US electricity in the twelve months to October 2026; the stops show what electricity costs, who uses it, where it runs short and what is being built. | |
| 7.3 | **Try first** | (nothing) | Press Start the tour: each stop names one thing to look for, then opens the page where it is. | |
| 7.4 | the browser's tab | The tour | A ten-minute tour of US energy | |
| 7.5 | under the row of bars | {n} stops | {n} stops, about {minutes} minutes | |
| 7.6 | on each bar | Stop {i + 1}: {s.title} | Stop {n}: {title} | |
| 7.7 | under the list | After the tour: the home page shows the five groups of tools, and data and methods says how every number is built. | Afterwards: the home page has every tool, Data and methods every source. | |
| 7.8 | Message, when the page of a stop is still shut | in review | not open yet | |

**Kept as they are:** Start the tour; {n}. {title}; about {n} seconds.

**Defined on this page, on pointing at the word:**

- natural gas: a fuel from underground, burned for heat and to make electricity

**Where the figure comes from:**

- 41.0, October 2026, from `site/data/states/us.json`. Stands in the file as it is: the share of natural gas in the electricity made in the United States over twelve months, the same figure the States page draws (EIA, Electric Power Monthly). The tour has no data of its own; this is the figure a newcomer needs first.

**To know:**

- The Digest is a stop today (number 7) and stays shut. It must leave the list on the day; the count and the minutes then change by themselves (15 stops, still about ten minutes: 565 seconds).
- 'Ten-minute' in the title is worked out from the stops' seconds (MINUTES in site/lib/tour.ts) and must follow them.
- The definition of natural gas is this file's own: no other page has needed one.
- If the tour's first page may show one picture, the States page's chart of what makes US electricity is the one this sentence speaks of.

**What its last readers took it for:**

- The venture partner, who would click: It walks a newcomer through this site one page at a time, so they come away with the basics of the American power business: prices, customers and what is under construction.
- The graduate student, who would click: It is the beginner's way into a big website of energy figures: a short guided walk that takes you from page to page and tells you what to notice on each, so you leave with a rough picture of where American power comes from.
- The grid engineer, who would not click: It is the starting point of a guided walk through this site for people new to the subject: a button and a list of short stops, each sending you to another of its pages with one thing to look at.
