# 16. Explorer: ERCOT peak premium (`/explore/ercot-peak-premium`): labels, buttons and messages

Part of [the new words for every page](../review-2026-12-25-words.md), chain 1007, 25 December 2026. Internal.

A visitor asks: How has the wholesale price of evening power in Texas changed since 2015?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 16.1 | **Title** | ERCOT peak premium | Wholesale evening power in Texas, year against year | |
| 16.2 | **Under the title** | The peak premium is how much higher and how much wider ERCOT's real-time price runs from 16:00 to 21:00 than at midday: the peak median minus the midday median, and the peak block's interquartile range (Q3 minus Q1), for each hub and each year or month since 2015. | In Texas in 2025, the median wholesale price of power was USD 14.52 higher per megawatt-hour from four to nine in the evening than from noon to four; in 2015, USD 0.16 lower, unadjusted for inflation. | |
| 16.3 | **Try first** | (nothing) | Under Time of year, pick August: see whether the evening cost more than the early afternoon in each of the two years. | |
| 16.4 | above the title | Explorer | Power prices | |
| 16.5 | the box of choices | Filters | Choose a place and two years | |
| 16.6 | the box of choices | Hub | Place | |
| 16.7 | the options of Place | HB_HUBAVG | Texas average | |
| 16.8 | the box of choices | Period | Time of year | |
| 16.9 | the options of both years | (partial) | so far | |
| 16.10 | the box of choices | Beside hub | Compare with | |
| 16.11 | the first option of Second place | None | No other place | |
| 16.12 | beside Reset | the whole year, the first year held against the newest complete one (the thesis's comparison) | the Texas average, whole years, 2015 against the newest full year | |
| 16.13 | the three large numbers, first: this one should lead | Peak median minus midday median | How much more the evening cost | |
| 16.14 | the three large numbers | Peak-block IQR | Range that holds the middle half of evening prices | |
| 16.15 | the three large numbers | Median, all intervals | Median price, whole day | |
| 16.16 | beside each large number | comes from | Where this figure comes from | |
| 16.17 | above the first chart | The thesis chart: | {place}, {year} against {year}, by time of day | |
| 16.18 | the first chart and the tables | Peak | Evening, 4 to 9 pm | |
| 16.19 | the first chart and the tables | Midday | Early afternoon, noon to 4 pm | |
| 16.20 | the first chart and the tables | Overnight | Night and morning, 9 pm to noon | |
| 16.21 | the first chart and the tables | All intervals | Whole day | |
| 16.22 | the first table | The five numbers of each block, USD/MWh | The same prices as a table, USD per megawatt-hour | |
| 16.23 | the first table | Q1 | Lowest; Lower quarter ends at; Median; Upper quarter starts at; Highest | |
| 16.24 | the second table | The thesis's figures, | More figures for {place} | |
| 16.25 | the second table | 99.9th percentile, all intervals | Only one quarter-hour in a thousand cost more than this | |
| 16.26 | the second table | Worst-interval multiple (99.9th percentile over the median) | The one-in-a-thousand price, as a multiple of the median | |
| 16.27 | the second table | Midday minimum | Lowest early afternoon price | |
| 16.28 | the second table | Intervals at or above 1,000 USD/MWh | Quarter-hours at USD 1,000 per MWh or more | |
| 16.29 | the second table | Intervals at or below 0 USD/MWh | Quarter-hours at a price of zero or below | |
| 16.30 | the second table | 15-minute intervals in the period | Quarter-hours counted | |
| 16.31 | the third table | Means and the traded block beside the medians, | Averages beside the medians | |
| 16.32 | the third table | Peak mean (16:00 to 21:00) | Average evening price | |
| 16.33 | the third table | Mean weighted by ERCOT's system load, all intervals | Average price, weighted by demand on the whole ERCOT grid | |
| 16.34 | the third table | Median, 06:00 to 22:00 on weekdays (the traded block) | Median price, weekdays from 6 am to 10 pm | |
| 16.35 | the table of two places | Two hubs side by side: | {place} and {second place}, side by side | |
| 16.36 | the table of two places | Peak Q1 | Evening, lower quarter ends at | |
| 16.37 | above the second chart | the peak premium | {place}, year by year: how much more the evening cost | |
| 16.38 | above the third chart | by month: the median of each block | {place}, median price month by month, by time of day | |
| 16.39 | the third chart's lines | Peak median | Evening | |
| 16.40 | near the foot | ERCOT tab of Prices | one place and one year at a time | |
| 16.41 | near the foot | every figure on this page step by step. | How these figures are worked out, step by step | |
| 16.42 | near the foot | The rows drawn here, as CSV with the table's header: | Download the figures drawn here (CSV) | |
| 16.43 | Message: the figures are more than three days old | Stale since | Overdue: these prices were last brought up to date on {date}, {n} days ago. Full years are not affected. | |
| 16.44 | Message: the figures are up to date | was last computed on | Prices up to {time} on {date}, US Central time. | |
| 16.45 | Message: always, under the date | The newest 15-minute interval the tables were computed from starts | Real-time prices of {the Texas average, the plain average of four of ERCOT's hubs}. The newest month and year are not over, and are marked 'so far'. | |
| 16.46 | Message: the age of the figures could not be read | How old these tables are could not be read: the catalogue did not answer. | We could not check how old these figures are. Reload the page in a minute; the figures themselves are shown as we last had them. | |
| 16.47 | Message: one table has no date | was last computed is not in the site's catalogue. | We have no date for some of these figures. | |
| 16.48 | Message: the link asked for a place or a year that is not there | The address asked for a | The link asked for a {place or year} we do not have, so the usual one is shown in its place. | |
| 16.49 | Message: one figure is missing | not held | we have no figure | |
| 16.50 | Message: no prices for the place and time chosen | no block summaries for | We have no prices for {place} in {period}. Choose another year or time of year. | |
| 16.51 | Message: the prices did not load | the table returned no rows | The Texas prices did not load. Reload the page in a minute. | |
| 16.52 | Message: always, under the first chart | Each box runs from Q1 to Q3 with the median marked in the accent, its whiskers to the minimum and the maximum, one box a block and a year. | Half of the prices in each row lie inside its box, and the line in it is that row's median. The thin lines run out to the lowest and the highest; one that would leave the chart stops at its edge. | |
| 16.53 | Message: always, beside the second table's heading | Each figure is one row of the table, as the method note defines it; the page computes none of them. | The method below says how each figure is worked out. | |
| 16.54 | Message: always, above the third table | The medians above beside averages of the same prices: plain means, a mean weighted by load, and the 06:00 to 22:00 weekday hours of the traded on-peak block. | A few very expensive hours can pull an average far above the median. Here are both, for the whole day, for the evening and for weekdays from 6 am to 10 pm. | |
| 16.55 | Message: always, above the table of two places | The page takes no difference between the two: | Each figure is the place's own. Take one from the other and you have the difference between two medians, as at the top of the page; it is not the usual difference hour by hour. | |

**Kept as they are:** Whole year; First year; Second year; Show.

**Defined on this page, on pointing at the word:**

- wholesale price: what power costs before a utility delivers it, not what most homes pay
- median: the middle value, with half of the others above it and half below
- middle half: the half of all prices nearest the middle, leaving a quarter on either side
- real-time price: the price set every few minutes as the power is used
- Texas average (ERCOT): the plain average of prices at Texas's four main trading hubs
- USD per megawatt-hour: the unit wholesale power is priced in; USD 10 is one cent a kilowatt-hour
- ERCOT: Electric Reliability Council of Texas, the grid operator for most of Texas
- hub: a set of points on the wires whose average price stands for an area
- demand: the power the grid has to supply, averaged over each hour
- overdue: a newer figure should have come by now and has not
- we have no figure: nobody has published one that we have found, or we have not collected it
- Texas average over single points: the plain average of every single point in Texas's four hubs
- megawatt-hour (MWh): one megawatt for one hour, about what a US home uses in five weeks

**Where the figure comes from:**

- 14.52, 2025, from `docs/reviews/explore-model-audit-2026-11-26/peak_default_view.html`. The page's own headline number 'Peak median minus midday median', as the page opens (the Texas average, 2015 against 2025): 37.04 from 4 to 9 pm minus 22.52 from noon to 4 pm, real-time prices. The page reads a database, so the figure is copied from the page as an audit saved it on 26 November 2026; both years are complete, and the reader of 22 December saw the same two figures. The numbers review does not name this page.
- 0.16, 2015, from `docs/reviews/explore-model-audit-2026-11-26/peak_default_view.html`. The same number for 2015, printed there as -0.16: 24.12 minus 24.28. The minus sign is said in words, 'lower'.

**To know:**

- The Texas tab of /prices draws the same tables one year at a time. One page would do; this is the one to keep, since the change over ten years is the story.
- The Texas tab of /prices gives the two prices behind 14.52, 37.04 and 22.52, for the same place, year and rule, so the two pages agree; if only one opens, nothing is lost.
- 'Stale' was printed on 22 December because the figures are made on one machine and reach the site late. New words do not mend that; the red box comes back whenever they are three days old.
- 'Overdue: full years are not affected' is true when neither year chosen is the current one. If the visitor picks the current year, leave the second sentence out.
- From 2015 to 2025 prices in general rose by about a third (the page's own note says 32.5 percent). The line says 'unadjusted for inflation'; the change of sign does not hang on it.
- The readers asked why the evening came to cost more. The page has no source for a reason, and gives none.
- From 2 January the page opens on 2015 against 2026 (C1003-136): the code must fill the line from its template, for the figures of 2025 in it are then of another year.
- Two rules changed inside the years shown: the highest price allowed fell from USD 9,000 to 5,000 per megawatt-hour in 2022, and a new real-time market began on 5 December 2025 (C1003-136). One sentence with both dates belongs under the chart by year, once ERCOT's notices are read.
- Today's first sentence says 'how much wider than at midday', which is not what is measured: midday's prices ranged wider in 7 of 12 years (C1003-135). No new word here says it.

**What its last readers took it for:**

- The venture partner, who would click: It lets me check whether wholesale power in Texas now costs more after about 4 pm than it does earlier in the afternoon, by putting one year next to another.
- The graduate student, who would click: You choose a place in Texas and two years, and it shows whether wholesale electricity cost more in the evening than in the early afternoon in each of them, and by how much.
- The grid engineer, who would click: To set two years of ERCOT spot prices next to each other and see how much more the 4 to 9 pm block costs than the early afternoon, for one location and for a month or a whole year.
