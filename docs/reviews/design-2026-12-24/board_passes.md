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
