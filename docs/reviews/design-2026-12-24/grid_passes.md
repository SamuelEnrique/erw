# The Grid, pass by pass (chain 1001, sessions 43500 on, 25 December 2026)

The page is `site/app/design/grid`: who makes power, who uses it and who sends it to whom, hour by hour, for every region and for one at a time.
Each pass: stills at 1440 and 390; three fresh readers, each alone and given only the pictures (the graphics editor of a national newspaper; a
person who trades or buys power for a living; a designer asked only "what here looks machine-made and what looks unfinished"); then at least the
three worst things are mended. The readers are Claude agents in those roles, not people. "Before" is the page the readers saw; "after" is the page
once mended, and is the next pass's "before". Every pass ends with the page's checks at exit 0 (`docs/state/c1001/tools/look.sh`: words over words
and sideways scroll at 1440, 1280, 820 and 390, console errors, the page's answers by mouse, key and finger, lint, types) and with `held_public`
over `docs/` and the page's data before the push.

## Pass 1

Before: `stills/grid_p0_1440.jpg`, `stills/grid_p0_390.jpg`. After: `stills/grid_p1_1440.jpg`, `stills/grid_p1_390.jpg`.

| Who | What they named first | Would they run it, or keep it open |
|---|---|---|
| Graphics editor | "Sent away 22%" is net, the next line gives 4.8 GW (31%), the phone a third figure (28%); "uses 20% more than in 2019" has no chart behind it | No |
| Trader | The Southwest's nuclear is more than its one plant can make; makes, uses and sends do not balance and the page does not say so | No |
| Designer | Eighteen border charts from one template, most of them empty; an axis number stamped on the data of every small chart | (not asked) |

Mended:

1. **A figure that could not be true.** The trader was right. EIA rates Palo Verde, the only nuclear plant in Arizona, New Mexico and Nevada, at 4,003 MW
   in winter (EIA-860M, October 2026). The operators' reports to EIA give the region 4,120 to 8,000 MW in every month of 2019 (60.4 TWh in the year, against about
   31 in each full year since) and up to 4,723 MW in 98 hours of this week. The page's builder now tests for it: a year that fails is compared with
   nothing (the Southwest is set against 2020), and notes 1 and 5 say so. **The live `/grid` page draws the same 2019 figures**: see the review.
2. **One base for the lead.** The headline now says what the table shows, that the Southwest makes more than it uses and California takes the rest, with made, used, sent
   and taken in the next line. The phone's note gives a share of use only for a region that takes power in.
3. **Borders.** Canada, which the headline is about, has a chart of its own, all borders together, every year labelled; the six borders that moved most follow; every
   border and year is in a table. Nine border-years in which the two sides' reports are more than half apart carry a dagger in place of a
   figure (one said the Midwest sent the Mid-Atlantic 4 GW in 2019, the other that it took 2.6).
4. The gap between made, used and sent is stated under the table and in each region's own; a region's net flow is drawn for every hour under its week; use less wind and sun is given.
5. Small charts carry their scale in the margin and their days below; the Carolinas' row says 96 of 168 hours are held; California's batteries are named in the key; each region says who runs it.
6. Average use by year is drawn beside the highest hour. The two dot charts have scales and headed columns, and the regions with only three or four months held stand apart.
7. Found on the way: the Lower 48's use had been cut at 327.67 GW by the packing of the data file (it is 501.3), and a heading that would not wrap made the phone's page 473
   px wide, so every tap below it missed. The builder now stops on the first, and the check measures the second.

Not changed: the week shown is the home page's, 13 to 19 December, so the two agree; the trader would rather have the latest hours. On the live site it would be the last whole week.

## Pass 2

Before: `stills/grid_p1_1440.jpg`, `stills/grid_p1_390.jpg`. After: `stills/grid_p2_1440.jpg`, `stills/grid_p2_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | "California takes the rest" does not add up: a surplus of 3.4 GW, 4.8 taken, 1.4 come in from the Northwest | No |
| Trader | "The six borders that moved most" is false on its own table: New York to New England moved 0.1, Mid-Atlantic to Midwest fell from 5.5 to 1.9 and is left out | Yes, but would not send it on until three things are fixed |
| Designer | The region's panel opens with the lead's own sentence; "Texas went from 32% to 47%" never says percent of what | (not asked) |

Mended:

1. **The lead says what was news.** California drew 4.8 GW from the Southwest, 69% more than this year's average on that border (2.8). The region's panel no longer opens with the lead's sentence.
2. **The six borders** are the six furthest from their first year held, whatever that year is, each labelled with it. The test for a disputed year is now a third apart, not half. The ten
   or so borders that never reached half a gigawatt fold away, and the signs are explained in a note under the table, not in its title.
3. **A gap column**: made, less used, less sent, for every region, the Lower 48 and any hour.
4. On the Southwest's week, the hours in which the reports give Palo Verde more than it can make are marked on the band itself, so the step on 17 December does not read as an outage.
5. Use less wind and sun is a line for every hour. Clocks are named on every hourly chart. The handle under the map no longer draws a line at Sunday midnight while the average shows.
6. The fuel headline is a sentence, and says why: the sun in Texas (1% to 16%), Indian Point's closing in New York (EIA-860M's retired generators). Canada's says how far it still is from 2020.
7. The region's yearly shares carry the percent made without burning fuel; a year with no average says "not held". Phone: the map's figures stand clear of its names, the records' dates show, no gaps under headings.

Not changed: "Northwest" is EIA's own region, 17 operators wide; the page says how many, and draws it as EIA does.

## Pass 3

Before: `stills/grid_p2_1440.jpg`, `stills/grid_p2_390.jpg`. After: `stills/grid_p3_1440.jpg`, `stills/grid_p3_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | The red 2026 bar for Canada floats above the common baseline; the map prints a flow (Mid-Atlantic to Midwest) that the page's own table withholds | No |
| Trader | The same flow; then a December week set against a January to November mean | No, not yet |
| Designer | Four unrelated facts in a row under the headline; the Canada bar; "furthest from their first year held" is a sort rule printed as a title | (not asked) |

Mended:

1. **Like against like in the headline.** 4.8 GW against 3.9 in the same seven days of 2025 (the two sides' reports that week: 3.7 and 4.1, from `eia930_daily_interchange`), not against the
   year's mean. "69% more" was mostly the season.
2. **A border whose two sides disagree is marked on the map** (a dagger, and note 1 names them), as the yearly table already did. The largest gaps in the balance are named in the same note.
3. **Every Canada bar stands on one baseline**; the headline says the finding (a recovery, to less than half of 2020). Withheld years in the six small charts print a dagger, not a blank.
4. The space between what is made and what is used is named "taken in" where it is wide. What fills below zero in California is painted as storage; its discharge stays in "everything else", as reported.
5. The region's yearly shares come first of its five small charts, with the fuels burned on top, so the headline's percent can be seen. The week's chart says how far Eastern time is ahead of the region.
6. The records' key says "earlier years, from 2018" (New York's stands from then). Phone: 1.4 GW sits by its own line; the Palo Verde warning is back; the table's title says which years it shows.

Not changed: California's batteries are not split out by hour from CAISO's own table: the page is one source, EIA-930, and mixing two counts of the same hour would put a false step in the stack.

## Pass 4

Before: `stills/grid_p3_1440.jpg`, `stills/grid_p3_390.jpg`. After: `stills/grid_p4_1440.jpg`, `stills/grid_p4_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | "Up from 3.9" is drawn nowhere, and the page's own yearly chart shows that flow falling from 4.8 to 2.8 | No, not yet |
| Trader | California's battery discharge is hidden in "Everything else"; the headline reads as growth against a falling trend | Yes, would keep it open |
| Designer | The paragraph under the headline is four unrelated facts; a lowercase specification line over the Southwest's chart; "not held" and "held for only a few months" are a database's words | (not asked) |

Mended:

1. **The headline's flow is drawn beside it, year by year,** and the chart says what the headline does not: over the whole year the flow is at its lowest since 2019. The paragraph keeps only the Southwest's own balance.
2. **Lines and hours say what they are.** On a region's chart the two lines are named where they run; its days and hours are the region's own, not Eastern. Over the small weeks the key says that the line above the
   stack is power taken in and below it power sent out, and that California's batteries give back in "everything else".
3. **A database's words are gone**: "Net sent", "Only a few months of both years to compare", a star where a month is missing. "Eight of thirteen regions had their highest hour since 2018 this year" puts the count's start in the headline.
4. Red marks one thing: this year, or the region chosen. Power taken in is a light grey, not red. The six small charts say that they share a scale, and print a peak that is neither first nor last.
5. The note of 170 words is three. Phone: the map's five largest flows are listed under it with the dagger the note explains.

Not changed: California's 1.9 gigawatts of gap is stated in the table and in note 1 as unexplained by the reports, because it is. The Canada to New England figure for 2026 (0.03 GW, over 8,544 hours) is as reported.

## Pass 5

Before: `stills/grid_p4_1440.jpg`, `stills/grid_p4_390.jpg`. After: `stills/grid_p5_1440.jpg`, `stills/grid_p5_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | "4.8, up from 3.9" sets one side's report against the mean of two; the bars set a December week against whole years | No |
| Trader | The same: "compare the same side and name it"; the same week in each year | Yes, would send it to a colleague |
| Designer | The orange bar draws the eye against its own title; the region's introduction reads like filled slots | (not asked) |

Mended:

1. **One count throughout.** The headline and its chart are the same seven days of every year from 2019, all as California's own operators reported them (`yardstick.json`, made for the home page from `eia930_daily_interchange`):
   4.8 GW, up from 4.1 in 2025. The yearly fall, 4.8 to 2.8, is said under the chart's title.
2. **A region's introduction explains its headline**: the source that did it, with its share then and now. Its table gains the week's highest and lowest hour and the steepest three-hour climb of what wind and sun leave.
3. **Doubt is carried where it bites.** Note 5 says what the Southwest's nuclear share would be with Palo Verde held to its rating. The Carolinas' row is grey while hours are missing. Every region compared over fewer than eleven
   months says so in its row. The phone explains its dagger beside it.
4. Notes run in the order they are met. The line of use less wind and sun is named on the phone too. A border's peak is not printed when it reads as the figure beside it.
5. Northwest's row says how far that region reaches: 17 operators, to Nevada and Colorado.

Not changed: the discharge of California's batteries cannot be parted from "other" in EIA's hourly table; the key, the table and note 4 say so.

## Pass 6

Before: `stills/grid_p5_1440.jpg`, `stills/grid_p5_390.jpg`. After: `stills/grid_p6_1440.jpg`, `stills/grid_p6_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | "Up from 4.1" makes news of an ordinary week; every region's bar is as long as every other's | No |
| Trader | The map prints one side of a border whose two sides disagree | Yes, would send it to a colleague |
| Designer | The same headline; one style for the marks of notes; the regions' two orders | (not asked) |

Mended:

1. **The headline is the week's own finding**: California took in 5.9 GW, the most of any region, mostly from the Southwest. It is read from the table beside it and seen on the map under it. The years of the same week stay as the chart, with the yearly fall said.
2. **A region's bar has the area of its power**: as wide as the mix, as tall as what it makes. New England no longer looks like the Mid-Atlantic.
3. **A disputed border gives both figures.** `both_sides.py` adds up this week from each side's own reports (`both.json`, from the archive's `eia930_daily_interchange`): Mid-Atlantic to Midwest is 0.8 GW by one side and 1.9 by the other, and the map says so. On the
   headline's border the two agree within 0.1.
4. **Use, less wind and sun, has its own strip** under the region's chart, with its height; it no longer crosses the colours of the fuels. California's evening bulge is named: batteries giving back.
5. On the phone the time chart follows the map, before the key and the list. The small weeks say that they run west to east. The records' chart says which year is left off its scale. One red for this year, one size for notes' marks.

Not changed: the scale of the country's chart starts at 400 GW, as it says; from zero the days' shape is lost at this height.

## Pass 7

Before: `stills/grid_p6_1440.jpg`, `stills/grid_p6_390.jpg`. After: `stills/grid_p7_1440.jpg`, `stills/grid_p7_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | The headline's 5.9 is made of 4.8 and a line with no number; 4.8 stood for a week and for a year | No |
| Trader | 23.2 made and 31.0 used leave 7.8 to explain, imports explain 5.9; the Midwest's row counts one side of a disputed border | Yes |
| Designer | "That was 19%" is read before its subject; labels that read as queries | (not asked) |

Mended:

1. **The lead adds up in sight**: made, used, net imports, what the reports leave unexplained (1.9), then who sent it: 4.8 and 1.2, both now numbered on the map. The page opens on California, the region the headline names. The yearly sentence is gone from under a weekly chart.
2. **Note 2 counts the disputed border both ways**: the table uses the Midwest's own 1.9; at 0.8 the Midwest's gap would be +0.4, not +1.5, and the Mid-Atlantic's would grow. The trader found this by adding up the row; the page now says it.
3. **Heavy week or light**: under each region's use, its change on the same seven weekdays of 2025, by the region's own days, only where every hour is held. The East used less (New York and New England 11% less), the Northwest 10% more.
4. A region's charts have short titles with the unit beneath; its table names the hours plainly. Where a region has few borders, each border's years are drawn under them.
5. The Lower 48's bar is said to show shares only. The records' chart says why the Northwest's 2020 is off it. A new trial fails the page on any "NaN" or "undefined": this pass had one, seen by eye.

## Pass 8

Before: `stills/grid_p7_1440.jpg`, `stills/grid_p7_390.jpg`. After: `stills/grid_p8_1440.jpg`, `stills/grid_p8_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | One battery fleet in two colors; a flat opening chart where the years show a fall | No |
| Trader | California's "1.9 unexplained" sits in the hours its batteries charge: is charging counted twice? | Yes |
| Designer | Four unconnected facts under California; the same grey bars everywhere | (not asked) |

Mended:

1. **The gap has a cause, and the page gives it.** Tested on the hours: in the 117 hours of the week when California's batteries were not charging, its reports miss by 0.4 GW; in the 48 when they took more than 2 GW, by 7.4, while they were taking 6.5 (correlation -0.97). The 548 hours before the week and the 98 after it give the same. Texas, with charging on the same scale, has no gap. So California's reported use seems to include charging, which is also taken off what it made. The lead, note 1, the region's opening and its highest hour now say so; without it the week's use would be 29.1 GW, not 31.0. Worked out for every region by the page; only California meets the test.
2. **One battery color**: California's "other", which is its batteries, is drawn with storage in one green, above and below zero, in the week, the November day and the table. The empty rows are gone, and a region's shares are of all it made (gas is 46%, not 48%).
3. **The table can be read**: every bar one height, the change on 2025 in a column of its own with the Lower 48's (-3%), and "none" where hours are missing.
4. The opening chart's caption gives the whole years: 4.8 in 2019, 3.4 in 2020, 2.8 so far in 2026. The map numbers the Northwest's 1.4 to the Southwest. On the phone no figure lies on the orange line. Flows are drawn in the color of a flow, not of gas.
5. Regions with fewer than ten months of both years are listed apart. The Northwest, whose reports miss by 4% of its use, is named in note 1 as one to read with care.

Not changed: the weather. The station table on this machine ends in September, so the East's 8 to 11% fall in use is not explained; that is for the review.

## Pass 9

Before: `stills/grid_p8_1440.jpg`, `stills/grid_p8_390.jpg`. After: `stills/grid_p9_1440.jpg`, `stills/grid_p9_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | It answers for thirteen regions and never plainly for the country | No |
| Trader | California's net load and its steepest rise still count charging as load | Yes |
| Designer | Four unrelated facts under California, and a headline that repeats the lead's | (not asked) |

Mended:

1. **The country is answered.** Under the headline a bar gives what made the Lower 48's power (gas 40%, nuclear 19%, coal 16%, wind 12%) and its use against last year. "The Lower 48" is the first name in the row of regions, with its own week, sources, highest hour and trade with Canada and Mexico.
2. **Charging is out of California's use wherever the page works from it**: use without charging 29.1 GW; less wind and sun 21.4, not 23.3; highest hour 33.9 GW at 6 pm Tuesday, not 36.5 at 9 am Monday; the steepest three hours 22.8 GW, not 17.9. Read from the average day of each month, charging went from nothing in 2019 to 1.5 GW in 2026, so use has grown about 4% since 2019, not 9%. What the batteries took and what they gave are separate rows, and gas is 42% of what was made before charging.
3. **California's panel has one subject**, its batteries, in place of four facts and a repeat of the lead. What the batteries gave is their band less the 0.8 GW other plants filed there made in 2019.
4. The opening chart's caption no longer argues with its bars: these weeks held steady while the whole year's average fell from 4.8 to 2.8.
5. Regions with a disputed border carry a dagger; "none" is now "n/a"; the phone's percentages have their heading; each small week prints what was made and used, and says when the wind fell.

Not changed: the Northwest stays one region, as EIA draws it.

## After pass 9: read, not mended

Three readers read pass 9. Work stopped here at Samuel's word (26 December, UTC), so nothing below is mended.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | California's highest and lowest hours leave charging out; the line beside them does not | No |
| Trader | The country's batteries are netted across regions: its charging equals California's alone | Yes |
| Designer | On the phone, six fuel bars of one length: 5% sun is as long as 40% gas | (not asked) |

To mend first, in this order:

1. **Batteries.** (a) The country's -1.9 GW is one region set off against another; add each region's giving and taking hour by hour. (b) California shows 2.9 given and 1.9 taken, which batteries cannot do. Its band averages 0.98 GW net over the week, so at least that much is other plants, not the 0.8 of 2019; with it, both giving and taking come to 2.2. "Up to 26%" and "29.1" change with it. (c) Draw use with and without charging as two lines, and mark the highest and lowest hours.
2. **The phone's fuel bar** in proportion, and the 3% the national bar does not name.
3. **"Taken in, net"** split by neighbor, hour by hour; yearly averages of power taken in hang down, as the hourly strip does.

Also named: the opening chart shows an ordinary December week while the yearly fall from 4.8 to 2.8 is in small type; the records chart does not say which year held the record before; peak hours and steepest rises for every region side by side; the Northwest's 2.1 GW gap needs a mark on its row; the table of larger borders could fold; "Press a region's name" belongs under its heading.

## Pass 10

Before: `stills/grid_p9_1440.jpg`, `stills/grid_p9_390.jpg`. After: `stills/grid_p10_1440.jpg`, `stills/grid_p10_390.jpg`.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | California's highest and lowest hours leave charging out; the line beside them does not | No |
| Trader | The country's batteries are netted across regions: its charging equals California's alone | Yes |
| Designer | On the phone, six fuel bars of one length: 5% sun is as long as 40% gas | (not asked) |

Mended (session 43509, 29 December):

1. **The country's storage is added up, not netted.** Each region's giving and taking, hour by hour: 5.6 GW given and 5.6 taken, where pass 9 showed 1.9 taken, EIA's national figure, in which one region's charging cancels another's giving. Tennessee, the Mid-Atlantic and New York do not list storage; they are counted together, as the national figure less the other regions', and note 4 says so (pass 9 named only two of the three). The country's chart draws both what was given and what was taken.
2. **California's batteries give back what they took: 2.2 GW and 2.2**, not 2.9 and 1.9. The other plants filed in the same band are taken as a level 1.0 GW, the band's average over the week, not the 0.8 of 2019. That assumes the batteries gave back all they took; note 4 says so, and that the batteries gave a little less if they lose some. With it: batteries met up to 25% of use (8.4 GW at 5 pm Monday), not 26% (8.6); use without charging 28.8 GW, not 29.1; less wind and sun 21.1, not 21.4; lowest hour 20.2, not 21.2; fastest three-hour rise 23.8, not 22.8. The highest hour stays 33.9. The test of pass 8 holds better: in the 49 hours they took more than 2 GW the reports miss by 7.3 while they took 7.4 (pass 9: 7.4 against 6.5). By the same rule on each month's average day, charging was 1.9 GW in 2026, not 1.5, so use has grown about 2% since 2019, not 4% (reported: 9%). The lead says the gap of 1.9 is close to the 2.2 taken, not that it equals it.
3. **Use is drawn twice where charging is counted as use**: dashed as reported, solid with charging left out, each named. Every region's week marks its highest and lowest hour with a dot and its figure.
4. **The country's bar is one bar in proportion at every width**, with a key under it, and a seventh part, "Other" 3% (what storage gave, 1%, and everything else, 2%), so that it adds up. A trial measures the phone's bar. The shares of a region's table are rounded so that they add up to 100 (California's came to 102 on the first try).
5. **The borders hour by hour, by neighbor**: the three largest each in a color, the rest together; power sent stands on the line and power taken hangs from it. California took from the Southwest in every hour (up to 6.3 GW) and sent the Northwest power in 39 hours, up to 2.1 GW, which the net strip hid. Each year's average hangs from the line too where power was taken.

Two new trials: storage gives no more than it takes in the country's table and in California's, and the shares add up; the phone's bar is in proportion.

Not changed: the Lower 48's hours were read again from the live set, where EIA had revised a few (made 495.4 GW, was 495.3; no share moved). The average day of a month (2019 beside 2026) still draws batteries and other as one band.

Not done, from "Also named": the opening chart's ordinary week against the yearly fall; which year held each record before; peak hours and steepest rises side by side; a mark on the Northwest's gap; folding the table of larger borders; "Press a region's name" under its heading.

## After pass 10: read, not mended

Three readers read pass 10 on 29 December. The grid page has had its ten passes, so nothing below is mended: it is what a pass 11 would take up, in this order.

| Who | What they named first | Would they run it, or keep it |
|---|---|---|
| Graphics editor | California's use line dives inside the stack at midday, under a key that says "inside it, power sent out" | No, not yet |
| Trader | "The last whole week, 13 to 19 December" on a page dated 29 December | Keep it open, yes; send it on, not yet |
| Designer | Headlines and decks are filled templates: the standfirst is subtraction in prose | (not asked) |

To mend first, in this order:

1. **The week.** The page is dated 29 December and its week is 13 to 19 December; 20 to 26 December is the last whole week. Load it, or say "the latest week held" and why. All three readers named it.
2. **California's use, one meaning.** The table and the map card use 31.0 (the 5.9 taken in is "19% of its use"); the panel's "highest use 33.9" leaves charging out; dragging to Wednesday noon shows 36.1 used, above that highest; "Its use each year" still draws 30.3 to 32.9 (9%) beside words that say 2%. In the week chart the solid use line runs inside the stack at midday, which the key reads as power sent out while the bars beneath show power taken in. One definition everywhere, or both labelled everywhere, and charging hatched in the stack.
3. **What is estimated is said to be.** Batteries give exactly what they take (2.2 and 2.2 in California, 5.6 and 5.6 in the country), so no losses; the "8.4 gigawatts, 25%" of the headline is the "other" band less a level 1.0 GW. Mark both as estimates where they stand, not only in note 4.
4. **Regions against the Lower 48.** The regions sum to 498.9 made and 504.2 used against 495.4 and 501.3. Note 3 blames the Carolinas' missing hours, but at Wednesday noon, with every region reporting, they still sum to 517.0 and 526.1 against 514.1 and 522.8: about 3 GW to be explained.
5. **Averages said to be averages.** "The country made 495 gigawatts and used 501" and "took in 5.9 gigawatts" are weekly averages (the hourly intake reached 9.2): add "on average". "Set their record" means since July 2018: say "highest since 2018".
6. **The map's east.** The dotted arcs tangle; "1.6 GW" and "1.7 GW" hang over the Atlantic naming no pair; "0.8 or 1.9" reads as New York's figure; the 1, 3 and 5 line widths look alike. Label by pair, as the phone's list does.
7. **Marks on the table's rows.** The Northwest's "+10%" stands bare while note 1 says to read it with care (gap 2.1 GW, 4% of use); the Southeast's "n/a" names no missing hours; "-11%" for New York and New England is unexplained.

Also named: the top-right bars print "4.8" for the week beside "from 4.8 in 2019 to 2.8 so far in 2026", two 4.8s of different meaning over bars that barely move; on the phone a dragged hour draws a red line with no figure for that hour in sight, the "batteries" label is dropped so that "taken in" sits on the battery band, the region tabs wrap into four ragged rows and "Average" does not say what it returns to; thirteen region panels have equal weight and only two captions, both the same sentence; one chart form (grey bars, the last one red) is used four times; superscripts and daggers stand in display type; labels read as sums ("Use, less charging, wind and sun, up to 32.7"); flow panels with daggers where bars should be, their first labels drifting; the Carolinas' "not reported" slab fills half its panel under a header that reads as a whole week; three styles of control ("Play the week" boxed on the map and underlined elsewhere).

Mended since: the red "1 Issue" badge in the pressed-state pictures was the dev server's own (its note that eval is not supported, which the console check sets aside), not the page's. The trial pictures now leave it out (`check.mjs`, session 43708), so a later pass's readers will not see it.

Must not change, by the readers: the headline that states a finding and the plain admission that the reports "seem to count" charging as use; one colour a source; "made / used" on every small panel; the Carolinas' "not reported" block; "0.8 or 1.9" where two sides disagree; the phone's list of largest flows and its tap card; the numbered notes; the Gap column; California's use dashed as reported and solid with charging left out; the Southwest-to-California bars; the sums that close (net sent -2.4 against -2.3; sources 23.2 and 495.3, shares 100; 28.8 less 2.4 less 5.3 is 21.1; Canada's borders sum to each yearly bar; regional gaps within 0.1).

To check in the data: one reader recalls a higher all-time peak for the Mid-Atlantic grid than the 162.6 shown, which is the highest in these reports since July 2018.
