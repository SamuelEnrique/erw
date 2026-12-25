# 11. Film: a datacenter (`/demos/datacenter`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: What would a large datacenter pay for its power?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 11.1 | **Title** | What a datacenter pays | A ten-second film of what a datacenter pays for power | |
| 11.2 | **Under the title** | Describe a load and what it pays changes: when it turns off, then its size; then the hubs of two grids side by side. | A hundred-megawatt Texas datacenter would have paid USD 29.85 million for wholesale power in the year to October 2026, or USD 27.54 million by switching off for a hundred hours that looked expensive the day before. | |
| 11.3 | **Try first** | (nothing) | Watch the cost on the right fall when the datacenter switches off for a hundred hours, about four days of the year. | |
| 11.4 | the browser's tab | What a datacenter pays | A ten-second film of what a datacenter pays for power | |
| 11.5 | under the film | Recorded from the page on {date}; its figures are that day's. | Filmed from this site as it stood on {30 November 2026} | |
| 11.6 | read aloud in place of the film | {title}: a ten-second recording of the page, no sound | {title}: a ten-second film, without sound | |
| 11.7 | under the film, once the tool is open to visitors | Open the tool | Try another size, or California | |
| 11.8 | under the film | All three demos | Two more films: what a battery could earn, who sends electricity to whom | |
| 11.9 | Message: always, right under the film | Describe a load and what it pays changes: when it turns off, then its size; then the hubs of two grids side by side. | A model, paying wholesale real-time prices. Always on: USD 34.07 a megawatt-hour. Off for a hundred hours picked the day before: 31.80, as only 38 were among the hundred most expensive. Off in the right hundred: 30.10. The "foreseen" saving is for 125 hours. | |
| 11.10 | Message: the film does not start by itself, as on a phone that saves data | (nothing) | Tap the picture to start the film. | |
| 11.11 | Message: the film has not been made | Not recorded yet. | This film is not ready yet. | |

**Defined on this page, on pointing at the word:**

- day-ahead price: the price an auction sets the day before for each hour's power
- real-time price: the price set every few minutes as the power is used
- wholesale price: what power costs before a utility delivers it, not what a home pays
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks
- megawatt (MW): one million watts; used around the clock, about what eight hundred US homes use

**Where the figure comes from:**

- 29.85, October 2026, from `docs/reviews/demos-2026-11-29.md`. The first result the film shows, from its own record: 100 MW in every hour of the year (876,000 MWh) at North Texas's real-time price, delivery left out.
- 27.54, October 2026, from `docs/reviews/demos-2026-11-29.md`. The second result: the same datacenter off for 100 hours (866,000 MWh). The film calls them 'the 100 most expensive hours'; they are not (row C1003-71): a rule on day-ahead prices picks them, and the sentence says so.

**To know:**

- Row C1003-71 of the numbers review (25 December 2026): the film says 'Turns off in the 100 most expensive hours of each year'; the rule caught 38 of them. The line under the film is needed until it is recorded again, and the tool's own sentence (site/lib/datacenter.ts:280) says the same wrong thing.
- Row C1003-74: the film's figures per GPU-hour rest on an older power per chip (1.3 kW; the tool uses 1.275 since 4 December). No word here uses them.
- The film ends on a table of two grids that nothing explains; the next recording could end on the cost.

**What its last readers took it for:**

- The venture partner, who would click: It is a short silent clip showing how much cheaper electricity would have been for a Texas datacenter that went dark when prices looked worst, and probably a teaser for a calculator that comes later.
- The graduate student, who would click: It uses a very short silent clip to show how much a big computer site in Texas could trim its electricity bill by going dark for a few days' worth of hours a year, and then points people who run such a site to a calculator.
- The grid engineer, who would click: To show, in a short silent film, how much a big steady load in Texas would save on energy by shutting down when the market expects high prices, and later to lead you to a calculator.
