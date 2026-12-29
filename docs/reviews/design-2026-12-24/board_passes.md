# The price board, pass by pass (chain 1001, sessions 43700 on)

The page: `site/app/design/board`, a preview route. Every price the live `/board` holds and may show: 1,114, from main's `site/data/board.json` built 25 December 2026, 16:05 UTC.
Held grids' prices (ISO-NE, MISO, NYISO, PJM: 78 rows) are dropped by the builder, not hidden by the page. Each pass: stills at 1440 and 390, three fresh readers, each alone, the worst things mended.

Pass 0 (the first draft, before any reader): `stills/board_p0_1440.jpg`, `stills/board_p0_390.jpg`.

## Pass 1

Before: `stills/board_p0_1440.jpg`, `stills/board_p0_390.jpg`. After: `stills/board_p1_1440.jpg`, `stills/board_p1_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | The power table contradicts itself and its headline: $27.88 less $17.41 is not minus $2.89; days are mixed | No |
| Trader | The same: the price is the 25th's, the margins the 24th's; "I could not quote it without rebuilding it" | No |
| Designer | The same; then the phone's eight labels stamped on all eleven hubs | (not asked) |

Mended:

1. **Every power row is of true days and subtracts.** The left half of the table is the last day every hub holds (24 December); the right half is each grid's last day with real-time prices, with that same day's day-ahead
   price beside it. A hub with a newer price prints it under its name. The builder works out the day's week and year changes from the price's own history and stops if they differ from the board's where the two share a day;
   the page stops if a difference does not subtract; the browser check reads every row and subtracts it again. The peak table and the hub spreads are dated the same way.
2. **The opening chart starts both lines at zero on 15 December,** so the headline's 12% and 18% can be read at its right edge; it used to say minus 19% beside "Oil rose".
3. **What is old stands apart.** Reserves held only to October (Texas, the Plains) have their own table, headed "Not updated since October"; the page says at the top that 238 of 1,114 prices have had no new figure for some time.
4. The states: one price, one colour, at round breaks; the headline changes with the choice. The colours run light to dark blue: red on this page is a fall and nothing else.
5. The phone shows a hub's price, week, year and real time; one box shows the rest. Prices carry a dotted line, as things that open. A minus never leaves its figure. The small lines say what stretch they cover.
6. Storage has its change in the week and its distance from the five-year average (worked out from the same series). Notes: gas is priced at Henry Hub everywhere, Japan's price is a contract average, there are no futures.

Not changed: local gas prices (SoCal, PG&E, Waha), TTF and JKM are not in the warehouse with a right to show them; Southern California's coal margin stays, because the page holds every price, with a note that it is only a sum.

## Pass 2

Before: `stills/board_p1_1440.jpg`, `stills/board_p1_390.jpg`. After: `stills/board_p2_1440.jpg`, `stills/board_p2_390.jpg`.

| Who | What they named first | Would they run it, or keep it open |
|---|---|---|
| Graphics editor | The phone set a day-ahead price beside a real-time price of another day, undated; "oil rose" over a picture of oil's long fall | No |
| Trader | Henry Hub's gas behind every hub's margin, with no carbon in California's; no local gas and no word that there is none | No |
| Designer | Percentages of gaps near zero (+636%); section headlines beside blank halves | (not asked) |

Mended:

1. **Every section opens with its evidence**: a chart beside each headline (the dearest and the cheapest hub; Brent and WTI for the year; gas in storage against the five-year mean of each week, computed from EIA's weekly record; diesel and regular; gas in
   Europe, Japan and the United States). The lead's chart now draws six weeks, not thirteen, so that the week is seen, and its text says how far Brent stands from a month before.
2. **Differences change in dollars, not percent**: spreads, margins and gaps. A line breaks where months are not held. The Texas scarcity figures stand apart from the plants' prices, each with its own date.
3. **What a day is, on every figure**: the phone dates the day-ahead and the real-time price; the hub table says "newest day that every hub holds" and "ahead less real"; on-peak hours are defined (note 4).
4. The power headline says "of three grids", and the four not shown are named under it. Gas says that the board holds no other American hub. The margin says that it leaves out California's charge for carbon.
5. States: even, round steps with one colour for all beyond them. Pump: city against city. Refined fuels: by fuel, then place. Reserves not updated since October are folded away. A labelled switch on the phone.

Not changed: carbon is not subtracted in California's margin, because the live board's figure does not subtract it either; the note says so. No local gas price is held in the warehouse's public set.

## Pass 3

Before: `stills/board_p2_1440.jpg`, `stills/board_p2_390.jpg`. After: `stills/board_p3_1440.jpg`, `stills/board_p3_390.jpg`.

| Who | What they named first | Would they run it, or keep it open |
|---|---|---|
| Graphics editor | "Oil rose 12%" is a rebound from a low, and the axis said only "Dec"; the phone still set two days side by side | No |
| Trader | The same two days on the phone; the Texas scarcity table is of 2025; California's margin without its carbon | Yes |
| Designer | Five sections of one shape; figures dropped into a template sentence; red on every minus | (not asked) |

Mended:

1. **The lead says what the rise was**: from oil's lowest since July, worked out from the year of prices. The chart's axis names the three days the story turns on. The text goes from price to price; January's gas spike, which nothing on the page explains, is out of it.
2. **On the phone each hub shows two whole days**: the newest day with its last seven days and the same seven a year before; then one day's ahead, real, and the difference. On the desktop the week and the year are prices too, seven-day means, since a percentage of a price that can go below zero misleads.
3. **Texas at its peaks** is a table of its own: the four monthly peaks of 2025, with their megawatts and prices, and a line that says none are held for 2026.
4. Note 3 gives the size of California's carbon charge: the last auction's price at seven million Btu, about $12 a megawatt-hour, not taken off.
5. Pump: the chart now draws the two cities of the headline and the country; every place has its year. Refiners' costs are of one month. Storage's week is in billion cubic feet. States: a darker first step, dashed squares for older figures, the month under the headline.
   Red is kept for the falls of the lead's list. "South over Houston", not "South hub less Houston hub". The finder gives units.

Checked, and left as published: Los Angeles diesel's jump on 22 December and propane's one-day drop of 29 October stand so in EIA's daily series; cobalt's fall is from the end of a year-long plateau.

## Pass 4

Before: `stills/board_p3_1440.jpg`, `stills/board_p3_390.jpg`. After: `stills/board_p4_1440.jpg`, `stills/board_p4_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | "Lowest since July" over a chart that starts in November; old prices are counted but not marked | No |
| Trader | The finder's own example, propane in Ohio, answers with a price of 19 October and no warning | Yes |
| Designer | The same day-ahead price twice in a row; the notes speak as a database would | (not asked) |

Mended:

1. **The lead's chart reaches the July it names**, with the last day Brent cost less marked and dated. The deck now says gas was lower on 7 December. The week's largest move among all the daily prices, diesel in Los Angeles, is under the list.
2. **An old price says "old"**, in red, wherever it stands: in the tables, in the finder and in the opened price. State heating prices say "the newest held"; the page says September is the newest month held of the world prices, and that the storage count after 11 December is not in.
3. **One day-ahead price a row**: the second is printed only where the last real-time day is another day (Texas). The trade's names stand under the plain ones: TB4, spark, DART. The heat rate has its own heading and its unit.
4. The gas section shows gas: this autumn against last. Storage has its own small chart below.
5. The state map stands beside its headline and is one colour, light to dark; its scale no longer stretches to Hawaii.
6. The pump tables lose 29 near-identical lines and gain each place's distance from the country's price. Energy abroad is three tables, each in its own unit. The four grids not shown are named once, under the power table, and in note 2.

Not changed: regional gas prices would make the California margin tradable; the warehouse holds none, and the page says so.

## Pass 5

Before: `stills/board_p4_1440.jpg`, `stills/board_p4_390.jpg`. After: `stills/board_p5_1440.jpg`, `stills/board_p5_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | The headline's week is a sliver of a six-month chart rebased to percent | No |
| Trader | "Largest move" leaves power out; peak and off-peak at three places only | Yes |
| Designer | Every section one mold; a column of blanks headed "if another day" | (not asked) |

Mended:

1. **The lead is two charts in dollars**, Brent and Henry Hub, five weeks each, the week shaded, both scales the same percent above and below the price the week began from. The July day Brent last cost less is in the text with its price.
2. **One hub, one row, on the phone too.** 25 December has a column of its own and says "not yet" where a grid has not published. The column "if another day" is gone: Texas's real time, of 23 December, is set against that day's own day-ahead, which the note prints. The page still stops if any hub's two prices do not subtract. Battery and gas plant margins have a table of their own, with Henry Hub's price and day and California's $12 for carbon under it.
3. **The state map**: Hawaii (49.7 cents) has a class to itself, older figures are grey and out of the scale, the key carries its unit, and the heating prices say their survey's later weeks are not in yet.
4. "8.6 times" is written so, not as "nearly nine"; metals carry their unit and month in columns; the short tables run in columns.

Not changed: peak and off-peak at every hub. The warehouse works them out for three hubs only, and the page says so. The IMF's lithium row does not name its grade in our files, so none is claimed.

## Pass 6

Before: `stills/board_p5_1440.jpg`, `stills/board_p5_390.jpg`. After: `stills/board_p6_1440.jpg`, `stills/board_p6_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | Texas's row shows $27.88 and $17.41 beside a difference of -$2.89 | No |
| Trader | The 25 December column says "not yet" of grids that have cleared: the site is late, not the market | No |
| Designer | Every section one mold; the page's own housekeeping written as prose | (not asked) |

Mended:

1. **Every hub's row subtracts.** The right half is one day, the last each grid has run: that day's own day-ahead, its real time and the difference. The trial now reads all nineteen rows, not only those whose days happened to match. The 25 December column is gone; the note gives the three prices held and says the page has only those.
2. **One color for the subject and grey for what it is set against**, on every chart. The lead's two charts fill their frames, with the price each week began from marked. The oil section tells the fall from October's peak, which came within a tenth of April's, and marks both.
3. **Small lines end in a dot**, and the page says each has a scale of its own. Battery and gas plant figures print the day of each column, and the note says Henry Hub is not the gas those plants burn. California's coal figure is out of the table. A gap is headed "Gap". Henry Hub and gas abroad share a table. The state map's headline carries its month and its classes are even.
4. On the phone the week's mean is back in the hub table.

Not changed: peak and off-peak at all hubs (the warehouse has three); reserves of October and last year's summer peaks stay, dated, and are for the review.

Corrected after the readers: the gas table had two rows named "Japan LNG"; the second is now "Japan LNG, over Europe". It still stands under "How much more it costs abroad".

## After pass 6: read, not mended

Three readers read pass 6. Work stopped here at Samuel's word (26 December, UTC), so nothing below is mended except the label above.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | Two rows named "Japan LNG", one of them Japan less Europe | No |
| Trader | 25 December's prices are in a footnote | No |
| Designer | Treasury yields headed "Price" | (not asked) |

To mend first, in this order:

1. **The phone's hub table** sets Texas's day-ahead of 24 December beside its real time of 23 December, and leaves out the matching $14.52. Show one day's pair.
2. **Charts against their headlines.** The lead says "lowest since July" over a chart that starts on 16 November. The pump chart gives the country and Cleveland one gray, and they cross. The power headline ranks three grids and the chart draws two. The oil section measures from October's peak, the lead from April's.
3. **Labels.** "Yield" for Treasuries; "a thousand cubic feet" for liquefied gas; "Day-ahead less real time" for "Difference"; heat rate and coal margin out from under "On and off the peak"; Japan over Europe out from under "abroad"; "Each small line has a scale of its own" moved to a table that has small lines; "September" in the heading of monthly prices.

Also named: California's gas margin after its carbon; Texas over the northern Plains uses 22 December's real time though both grids have the 23rd; pump differences that do not subtract as printed (3.33 less 3.32 is given as +0.00); blank areas below the short power tables; the phone's $83.33 over its dates.
To check in the data: Mont Belvieu propane near $0.97 in late October; Los Angeles diesel up 24% against 7% to 8% elsewhere; lithium's grade.

Two readers disagree: this trader wants a 25 December column back, and pass 5's trader, editor and designer objected to the one it had.

## Pass 7

Session 43707, 29 December. Before: `stills/board_p6_1440.jpg`, `stills/board_p6_390.jpg`. After: `stills/board_p7_1440.jpg`, `stills/board_p7_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | Two rows named "Japan LNG", one of them Japan less Europe | No |
| Trader | 25 December's prices are in a footnote | No |
| Designer | Treasury yields headed "Price" | (not asked) |

Mended, in the readers' order:

1. **The phone's hub table shows one day's pair.** Under "The last day run" each hub has that day's own day-ahead price beside its real time: Texas's hub average is $14.52 and $17.41, both of 23 December, where pass 6 set $27.88 of the 24th beside $17.41 of the 23rd. The newest day and its seven-day mean keep their two columns. A new trial fails the page if any hub's pair on the phone is of two days.
2. **Charts against their headlines.** (a) The lead says "lowest since July", and a strip under its two charts now draws Brent since June, marks 16 July at $81.23 and shades the five weeks the charts above show. (b) The country's pump price is a dashed line, so it is told from Cleveland's where they cross; Japan's gas is dashed the same way. (c) The power chart draws all three grids: Texas, the third, is the dashed line, and the text gives its $27.88. (d) One yardstick for oil: the lead now measures from the peak of 2 October ($135.51, 31% below), as the oil section does, not from April's.
3. **Labels.** Treasuries are headed "Yield". Liquefied gas is "Dollars a thousand cubic feet". The hubs' last column is "Day-ahead less real time". Heat rate and coal margin have a table of their own, "What the price implies for a plant". "Japan LNG, over Europe" stands under "One market abroad over another". "Each small line has a scale of its own" is under the hub table and the oil tables, which have small lines, and no longer under the lead, which has none. The monthly world tables carry their month in the heading ("Crude oil, September").
4. With three names at a chart's right edge the names no longer print over each other (seen by eye on the power chart, and mended in the chart itself).

Not changed: a column for 25 December. Pass 6's trader wants it back; pass 5's three readers objected to the one it had. The three prices held for that day stay in the note under the table.

## After pass 7: the readers

Three fresh readers read pass 7 on 29 December.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | The page is stale and does not say so: a masthead of 29 December over "The week to 22 December", the read date in a note | No |
| Trader | The same: the read date belongs beside the masthead, and gas storage is of 11 December | No to keeping it open; yes to sending it on weekly |
| Designer | Six section openers of one mould: kicker, a headline of two figures, a standfirst, a chart at the right | (not asked) |

To mend first, in this order:

1. **Dates.** Print the day the board was read by the title, or read it again. Give each hub its newest day: the table stopped at 24 December though three hubs held the 25th.
2. **Gas at home and abroad.** "September average" stood over Henry Hub's $2.70 of 22 December, and "Europe $22.47" under "Price" is a gap, taken over September's $2.95, which the table did not print.
3. **The lead's "peak of 2 October, $135.51"** against the oil chart's "$138.21, 7 April".
4. **The power table repeats a day-ahead price** ($53.85 twice for California and the Plains).
5. **The power chart**: three tangled lines, two of one taupe; its key typed as "- -".
6. **Which figures open**: a dotted underline under every figure and one grey sentence. Say it once by the title; underline on pointing.
7. **Six identical section openers**: one story at the top, plain labels for sections.
8. **The phone**: seventeen choices stacked above the state map; the world chart's "2024May Sep 2025May"; nine nav links in three rows; "The country" touching the edge.
9. **Type and words**: "kilowatt-" broken from "hour" in a headline; "+9.0%" beside "+21%"; "+0.00"; "238 of the 1,114 are marked old: no newer figure is held", "permission is not yet recorded", "2026's are not held here yet"; unstyled disclosure triangles.
10. **The red "1 Issue" badge** over the source line in the panel pictures.

Also named: on and off the peak, Texas's day-ahead on-peak under its off-peak while real time is level (which hours count as peak, local or UTC); the battery spread of NP15 ($11.81) beside ZP26's ($46.46); "From one hub to another" sets day-ahead and real time of different days in one row; the heat rate labelled one day and using power of another; California's margins before its carbon; small lines near identical on scales of their own; holes (beside "Brent since June", right of "Texas at its peaks", under "What refiners paid", below "By region"); the history panel covers its row; nothing shows that the charts can be read by pointing; old figures (Texas's peaks of 2025, reserves of October, gas at home of July).

Must not change, by the readers: headlines that state a figure; the shaded week; "The week's moves" with its bars; lines named at their ends; date and unit under a table's title; the state grid; the panel's date, CSV and source; plain admissions.

## Pass 8

Session 43708, 29 December. Before: `stills/board_p7_1440.jpg`, `stills/board_p7_390.jpg`. After: `stills/board_p8_1440.jpg`, `stills/board_p8_390.jpg`. The readers' table is under "After pass 7" above.

Mended, in the readers' order:

1. **Dates.** The board was read again: the page is now built from main's `site/data/board.json` of 28 December (commit 40f3cdc72a; passes 1 to 7 used the file of 25 December, kept beside it). The line under the title says "read on 28 December". Each hub's first figure is its own newest day-ahead price: 25 December for most, and 28 December, printed under the price, for three (Northern and Southern California, the northern Plains). Gas storage is of 18 December.
2. **Gas at home and abroad** is two tables. "Natural gas in the United States" has Henry Hub's daily price. "How much more gas costs abroad" is headed by month, its column is "Gap", and its first group names the price the gaps are taken over ("Over the United States' $2.95").
3. **The lead** says "its high of October, $135.51 on 2 October; the year's high was $138.21 on 7 April", so it agrees with the oil chart's two marks.
4. **A day-ahead price that only repeats the one at its left is grey**, and the note under the table says so.
5. **The power chart is three small charts on one scale**, one a grid, the other two grids faint behind it. No key is needed, so none is typed.
6. **Which figures open** is said once, under the title: "Press any price for its history, its date and its source". A price is underlined when it is pointed at or reached with the keys, and no longer at rest. Under the lead's charts: "Point at a chart, or use the arrow keys on it, to read a day."
7. **One story at the top.** A section now opens with its plain name ("Power", "Oil") and one paragraph whose first sentence is its finding, where each had a kicker, a headline of two figures and a standfirst. The strip of Brent since June runs the page's width under the lead and the week's moves, which closes the hole beside it.
8. **The phone.** The state map's seventeen prices are one list to choose from. A chart of two years and more is marked by years alone. The section links are one row that slides.
9. **Type and words.** A non-breaking hyphen in "kilowatt-hour"; every percent has one decimal; a pump difference is taken from the two prices as printed, and "0.00" has no sign; "their publishers ask for a permission this site does not yet have"; "2026's are not in yet"; the count of old prices is in note 1. What opens and shuts has a drawn mark.
10. **The dev server's badge** is kept out of the trial pictures (`check.mjs`); it was never the page's.

Also mended, from "Also named": the heat rate's title names both its days; California's gas margins have a second figure with the state's carbon taken off; the small lines of one grid share a scale; "From one hub to another" says that real time is of the last day held for the pair.

Found in the newer file, and mended:

- **25 December has no on-peak price** (a holiday), so "On and off the peak" gave six prices no place and the page stopped. Each hub's column is now of its last day with on-peak hours (24 December for Texas, 28 December for the other two), the day printed.
- **Two hubs hold a real-time price and a difference for days their day-ahead rows do not reach.** In main's file of 28 December, California's ZP26 and the Plains' South hub end day-ahead at 25 December, while their real time and "day-ahead less real time" run to 27 December. The page shows each hub's last day with both prices (25 December for these two, printed under the figure), so a row still subtracts. The fault is main's and is named in the review page.

Trials: 0 faults (see 0, check 0, lint 0, types 0). Two looks before this one failed: the first on the two findings above and on percents printed over each other on the phone (the week's columns are wider now); the second because the browser did not start (memory was at 0.7 GB), and it ran when started again.

Not mended, for pass 9: the dates under a price are 11 px; holes right of "Texas at its peaks", under "What refiners paid" and below "By region"; the history panel covers its row; which hours count as peak (Texas's off-peak is dearer than its on-peak on 24 December in real time too, $30.27 against $19.99, so the day-ahead figure is not alone); NP15's battery spread beside ZP26's; old figures (Texas's peaks of 2025, reserves of October).

## Pass 9

Session 43709, 29 December. Before: `stills/board_p8_1440.jpg`, `stills/board_p8_390.jpg`. After: `stills/board_p9_1440.jpg`, `stills/board_p9_390.jpg`.

Three fresh readers read pass 8.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | The power story's "$44.93" and "$48.20" are in no row of the table, which gives each hub a day of its own | Yes, after fixes |
| Trader | The same: the lead is of 25 December and the table's first hub is of 28 December | Keeps the fuels half open; would not send it to a power desk yet |
| Designer | One table template stamped about twenty times at one size and weight | (not asked) |

Mended, in the readers' order:

1. **One day a table.** The hub table's first figure is again of the day every hub holds (25 December), so the story's $44.93, $5.63 and $48.20 are in its rows; the three later prices held for 28 December are named in the line under the table. Real time is of the last day all of a grid's hubs hold (24 December for Texas, 25 December for California and the Plains), so no row carries a date of its own, an "n/a" or a second day. "On and off the peak" is of one day for all three hubs, day-ahead and real time: 24 December, the last on which all three had on-peak hours. Pass 8 had given each hub its newest day; both of its readers who check figures found that worse.
2. **The lead's dates.** The kicker reads "The week to 22 December, the newest day EIA has given". The deck says "That $83.33 was its lowest since 16 July, when it cost $81.23", where "the last day it cost less" read as less than today's $93.05.
3. **Old tables say so.** A table whose own date is old has ", old: nothing newer has been given" after the date in its caption, as its rows already had. The count of old prices stands once, in note 8.
4. **A finger has something to see.** Where there is no pointer (a phone), a price keeps a quiet dotted line under it; with a pointer it is underlined when pointed at, as in pass 8.
5. **The phone's history** takes at most 58% of the window, with a lower chart and two lines of source, and the price pressed is brought up under the page's bar, where it stays in sight (seen in `try/phone_panel.png`). On the desk the chart's last dot is no longer cut at the window's edge.
6. **Units where the figures are.** Treasury yields' Week and Year are headed "points". The margin table's caption says the gas plant burns seven million Btu for each megawatt-hour. Gas storage is "7.5% more than a year before", as its table has it, where the text said 7%.
7. **Differences.** The line under the hub table says a difference is taken before rounding, so it can stand a cent from the two prices printed ($27.88, $23.42 and $4.47). The differences are prices of their own, each with a history, and the history must show the same figure as the table.
8. **The week's bars** are wider (7% is seen to be shorter than 12%). Every fold has the same drawn mark, "Tables and fine print" included. The lead's marked low is named at its left, clear of the dates under the chart; the oil chart's marks stand clear of its title on the phone. Dates under a figure are gone, so no 11 px type is left there.

Trials: 0 faults (see 0, check 0, lint 0, types 0), on the first look.

Not mended, for pass 10 or after: holes under "What refining adds" and "What refiners paid for crude"; the hub's name far from its price in the wide table; one table mould for twenty tables, and every section opening in one mould; the small lines of neighbouring rows near alike; "How much more gas costs abroad" and the world section's "Natural gas" both name Europe and Japan (one gives gaps, the other prices); pump figures without a dollar sign under "Dollars a gallon"; a tie left out of "Highest" (Louisiana's 13.5 cents with Missouri's); the masthead's nine links in three rows on the phone (the head is the front page's own); the state map wider than the phone's margins; the search list's "19 Oct old" and a cut option in the phone's list of state prices.

For the review page, not for a pass (the warehouse, not the page): Treasury yields and EIA's spot prices stop at 22 December; world prices at September; state gas at July; heating at 19 October; Texas's peaks are of 2025; a day-ahead lead of Christmas Day, because that is the newest day every hub holds.

## Pass 10

Session 43710, 29 December. The board's last pass. Before: `stills/board_p9_1440.jpg`, `stills/board_p9_390.jpg`. After: `stills/board_p10_1440.jpg`, `stills/board_p10_390.jpg`.

Three fresh readers read pass 9.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | The freshest power prices (28 December) stand in the fine print while the table leads with 25 December | Yes, once its first three faults are fixed |
| Trader | The same, and that the day leading is Christmas Day | Would send it on as a dated, sourced reference and open it weekly; would not keep it open on a desk |
| Designer | Columns of near-identical small lines; one mould for five sections | (not asked) |

The editor and the trader both checked the sums and found them to agree but for the cent in the differences. Both asked for each hub's newest day in the table, which is what pass 8 did and what its readers asked to be undone: that is left for Samuel's ruling (the review page's ruling 5) and not changed again.

Mended, in the readers' order:

1. **The holiday is named.** The power story reads "Day-ahead for 25 December, Christmas Day". The three later prices stay in the line under the table.
2. **"same day" where a price only repeated.** A grid whose last day run is the newest day no longer prints its day-ahead price twice in grey: the second cell says "same day", and the sentence that explained the grey is gone. The phone's trial reads the pair from the price that is printed.
3. **The count of old prices is at the top.** The line under the title reads "1,114 prices, spreads and volumes, read on 28 December; 238 are old for their kind and say so."
4. **Differences are the printed prices, subtracted.** Day-ahead less real time ($27.88, $23.42, now $4.46), on-peak less off-peak, one hub over another (where the page holds both hubs' prices of that day, and only if the result is within a cent of the series) and the margin after carbon ($26.03 less $12.21 is $13.82). The history a difference opens is the series, taken before rounding, and can stand a cent from it; the line under the hub table says so. This reverses pass 9's choice: two passes of readers who checked the sums named the cent.
5. **The small power charts draw the mean of the seven days to each day**, where daily lines tangled in small frames. Each chart's figure is its last mean ($48.20, $18.01, $8.06), the same as the table's "Past 7 days" and the story's second sentence (checked against the file: `runs/c1001/mean7.py`, five hubs, each equal to four decimals). The faint lines are a shade darker.
6. **The heat rate is headed "indicative"**: a holiday's power over gas of three days before.
7. **The phone keeps "day-ahead less real time"**, headed "Less": its hub table has five columns of figures at 12.5 px and fits 390.
8. **The phone's history gives its source whole**; the panel may take 66% of the window and scrolls inside.
9. **Pump prices carry their dollar sign**, and a chart's axis keeps its cents on every tick or on none ("$3.50" above "$3.00").
10. **Small things.** The dashed key of "The country" and "Japan" is longer on the desk, so it reads as a line and not as two hyphens. The phone's list of state prices is drawn (no browser arrow). "old" in the find list is a boxed tag beside the date.

Trials: 0 faults (see 0, check 0, lint 0, types 0). The first look had one (the longer dashed key pushed "The country" 3 px off the phone: the key is longer on the desk only), and the pictures showed two lost spaces ("Christmas Day:$44.93", "price of25 December"), mended before the last look.

Changed outside the page's own files: `docs/state/c1001/tools/board_trials.mjs` (the phone's same-day trial reads the newest day's price where the cell says "same day").

Not mended; the board has its ten passes:

- Each hub's newest day in the table, or one day a table (ruling 5). Real time for California and the Plains is of 25 December though two differences of 27 December are held (ruling 7: the day-ahead rows of two hubs stop at 25 December).
- A dotted line under every price on the phone and none on the desk (ruling 6): the editor asked for it at both widths, the designer for none.
- The age in days beside the kicker (the editor asked that the kicker not change).
- Old blocks at full weight: "Texas at its peaks, 2025", the world's September, home gas of July, heating of 19 October. They are dated and marked old; none is folded away.
- "Average of three $102.30" beside Brent $116.80, Dubai $93.30 and WTI $96.90, whose mean is $102.33: the figure is the publisher's own.
- Holes under "The week's moves", "What refining adds" and "Texas at its peaks"; the one-row table of the country's electricity price; one mould for five sections and twenty tables; small lines near alike in a column.
- The masthead's nine links in three rows on the phone (the head is the front page's); Brent's and WTI's end dots touching on the phone.

## After pass 10: read, not mended

Three fresh readers read pass 10 (`runs/c1001/board10/`, pictures only). The board has its ten passes, so nothing below is mended.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | "least on the southern Plains", $5.63, while the table under it prints Texas's West hub at $4.21 | Yes, once the Power section is corrected |
| Trader | The slowest hub holds the power table four days back, and the lead describes Christmas Day | Would send it on, not keep it open: "a sound dated record", "not a live board" |
| Designer | One template stamped five times | (not asked) |

The trader: "Every difference I checked subtracts and every headline figure matches its table and chart."

What a next pass would mend first, in the readers' order:

1. **The power story's claim is of one hub a grid, and does not say so.** "Of three grids, power cost most in Northern California and least on the southern Plains" compares NP15, Texas's hub average and the Plains' South hub; Texas's West hub was cheaper that day ($4.21 against $5.63). Two readers named it. The sentence should say it compares one hub a grid, or name West Texas.
2. **The newest power prices are in small print** ($49.98, $44.07 and $22.45 for 28 December). All three readers who check figures, in passes 9 and 10, asked for each hub's newest day, dated, in the table; pass 8's asked for one day a table. It is the review page's ruling 5.
3. **Two days of real time on one page.** California's and the Plains' "last day that has run" is 25 December, while "From one hub to another" prints their real-time differences of 27 December ($12.72, $3.68). The cause is in main's file (ruling 7): two hubs' day-ahead rows stop at 25 December.
4. **Two "Day-ahead" columns in the hub table**, told apart only by the day at the far right of a grid's line (Texas: $9.37 and $27.88 on one line). Put the day in each column's head. On the phone the heads "Less" and "The last day run" are unclear, and "Day-" breaks from "ahead".
5. **"238 are old for their kind and say so"**: a row says so, and the find list, but tables of an old month ("October average", "Texas at its peaks, 2025", "Gas shipped as liquid, September", home gas of July) do not carry the tag in their heads, and the world's monthly Brent ($116.80, September) stands on a page whose Brent is $93.05.
6. **A price shows that it can be pressed on the phone only** (ruling 6).
7. **Signs and sums.** Pump differences print "+1.12" where oil's print "+$0.81"; storage prints "+0"; "Carbon in California, 7 December" stands over rows of November. Sums of rounded figures stand one off their printed total and no line says so (storage regions add to minus 100 against "-101"; terminals to 532.6 against "532.5"; "Average of three $102.30" against a mean of $102.33).
8. **Layout.** Holes under "The week's moves", "What refiners paid for crude" and "By region"; a column for one row ("United States 18.6 cents"); the phone's state map starts left of the text; the history panel has no shadow or scrim and prints its price and date twice; the week's bars repeat the percentages beside them; small lines near alike in a column; sentences that read as rules ("old for their kind and say so").

To check in the warehouse, not the page: Mont Belvieu propane's one-day fall from about $1.27 to about $0.97 and back near 1 November (read by eye off the chart; an earlier reader named the same dip); heating prices by state since 19 October; Treasury yields and EIA's spot prices since 22 December.

Must not change, by these readers: the bold one-sentence lead of each section; a dated, unit-bearing line under every table; labels at line ends, "Neither scale starts at zero" and "One scale for the three"; the panel (price, unit, day, the week's, month's and year's changes, the ranges, "Save as CSV", the source); the tile map with older squares grey and marked; phone tables that fit without scrolling sideways; the exact arithmetic (hub spreads, Brent less WTI $6.41, gas margins at seven times $2.70, the three-two-one $28.45); the plain statement about ISO-NE, MISO, NYISO and PJM.
