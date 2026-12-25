# 11. Film: a datacenter (`/demos/datacenter`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What would a large datacenter pay for its power?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 11.1 | **Title** | What a datacenter pays | What a datacenter pays for power, in ten seconds | |
| 11.2 | **Under the title** | Describe a load and what it pays changes: when it turns off, then its size; then the hubs of two grids side by side. | A Texas datacenter that goes by the day-ahead price and switches off for a hundred hours would have paid 7.7 percent less for power than one that never stops, in the twelve months to October 2026. | |
| 11.3 | **Try first** | (nothing) | Watch the cost on the right fall when the datacenter switches off for its hundred hours. | |
| 11.4 | the browser's tab | What a datacenter pays | What a datacenter pays for power, in ten seconds | |
| 11.5 | under the film | Recorded from the page on {date}; its figures are that day's. | A film of the page on {30 November 2026}, with that day's figures | |
| 11.6 | read aloud in place of the film | {title}: a ten-second recording of the page, no sound | {title}: a ten-second film, without sound | |
| 11.7 | under the film, once the tool is open to visitors | Open the tool | Work it out for your own datacenter | |
| 11.8 | under the film | All three demos | The other two films | |
| 11.9 | Message, always, right under the film | Describe a load and what it pays changes: when it turns off, then its size; then the hubs of two grids side by side. | The datacenter goes by day-ahead prices, and was off in 38 of the 100 most expensive hours. Avoiding all 100 would give USD 30.10 per megawatt-hour. The "foreseen" figure switches off for 125 hours. | |
| 11.10 | Message, when the film does not start by itself, as on a phone that saves data | (nothing) | Tap the picture to start the film. | |
| 11.11 | Message, when the film has not been made | Not recorded yet. | This film is not ready yet. | |

**Defined on this page, on pointing at the word:**

- day-ahead price: the price set the day before for each hour's power
- wholesale price: what power costs before a utility delivers it, not what a home pays
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- megawatt (MW): one million watts of power, the average use of about eight hundred US homes

**Where the figure comes from:**

- 7.7, October 2026, from `docs/reviews/demos-2026-11-29.md`. The first two results the film shows, from its own record: USD 29.85 million for a datacenter of 100 MW running every hour, 27.54 million for the same one off for 100 hours (866,000 MWh against 876,000), North Texas, real-time price. The film calls them 'the 100 most expensive hours'; they are not (row C1003-71): a rule on day-ahead prices picks them, and the sentence says so.

**To know:**

- Row C1003-71 of the numbers review (25 December 2026): the film says 'Turns off in the 100 most expensive hours of each year'; the rule caught 38 of them. The line under the film is needed until it is recorded again, and the tool's own sentence (site/lib/datacenter.ts:280) says the same wrong thing.
- Row C1003-74: the film's figures per GPU-hour rest on an older power per chip (1.3 kW; the tool uses 1.275 since 4 December). No word here uses them.
- The film ends on a table of two grids that nothing explains; the next recording could end on the cost.

**What its last readers took it for:**

- The graduate student, who would click: It uses a very short silent clip to show how much a big computer site in Texas could trim its electricity bill by going dark for a few days' worth of hours a year, and then points people who run such a site to a calculator.
