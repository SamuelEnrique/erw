# Geothermal pass 2, the design director

Read on 24 December 2026 from the stills in `runs/c1002/g5w` (desk) and `runs/c1002/g5n` (phone). Read whole: all 20 desk stills, 17 phone stills. No earlier review, note or source code was opened. Pixel places are x, y on the still.

## Scores

| | Score | In one line |
|---|---|---|
| The desk | 7.1 | A real newspaper page: one masthead, one headline style, strong rules. The color law breaks on seven pages, and one table has lost its padding |
| The phone | 6.6 | Well re-set, nothing runs off the page. Two charts collide with their own labels, and one table has lost its columns but kept its note |
| Overall | **6.9** | Not tonight as it stands. Faults 1 to 3 hold the page; with them mended it is near 8 |

## What must not be touched

- The masthead, the thick rule, the row of tabs and the single red tab. They make eleven pages one paper.
- The headline as a finding, in two or three lines at the left, with the standfirst at x 953. It is the strongest habit of the paper.
- trends, the first chart: 1,453.2 above and 1,204 below on one scale, outlined because unbuilt, with the 36 MW filled. The best drawing in the report, and the pattern for faults 1 and 2.
- capital, the first chart: the dashed box of 4,800 under the solid bar of 3,052.4. The headline is seen before it is read.
- capital, the share price columns, with the last private price carried across as a dashed line.
- investors, the list: Nabors in red, four chips, public money kept apart below.
- cost, the fifteen boxes of revenue under the two costs (desk). A payback anyone can count.
- The phone's turn of the share columns and the wells into rows, and its dated list on niche.

## The faults, worst first

### 1. One contract is drawn three ways, and solid ink stands for plants that do not exist

The law is: solid runs or is closed, outline is not built or not closed. The key at the foot of niche says the same ("an outline is what is not built, not signed or not closed").

- `trends_1440_1`, second bar, y 598 to 680: the 658, 396, 100 and 50 MW are **outlines**, with 36 filled. Right.
- `buyers_1440_1`, first chart, y 452 to 692: the same 658, 396, 100 and 50 are **solid**. Its deck has to say "Solid is signed ... it is not yet built", against the paper's own key.
- `niche_1440_1`, third bar, y 641 to 716: the same 1,054 is **solid cardinal**, under a headline that says 36 of it runs.
- `buyers_1440_1`, Zanskar, y 616: solid, while its own note says "Nevada's commission has still to decide".

Smallest mend: three states, used everywhere. Filled is running or closed. A solid outline is signed and not built. A dashed outline is not signed or not closed (capital already draws the loan so). On buyers, outline the first four rows, fill 36 of the 658 (about 43 px), and dash the five below. The deck then falls to one line.

### 2. The front page's chart shows half of its headline

`niche_1440_1` and `niche_390_1`, "How much of the niche is Fervo Energy". The headline is "36 of its 1,054 MW are running". The 36 is nowhere in the drawing, and the third bar, the largest red on the page, says the opposite. This is the first picture an investor sees.

Smallest mend: draw the third bar as trends does: Fervo's 1,054 as a cardinal outline, the first 36 MW filled (about 24 px of 813), labeled "36 running".

### 3. The beliefs table has lost its padding

`believe_1440_1`, all eight rows, and `believe_390_1` and `_2`, every row. The numeral and the first line hang on the rule above, and the last line stands on the rule below: "to USD 5,500 by 2028" (y 556, rule at 569), "wells, not in the toolmaker" (y 943, rule at 956). On the phone "through 2027." and the red "2" are pressed on the two sides of one hairline (y 796 to 820). The table that carries the thesis is the only one that looks broken.

Smallest mend: 14 px above and below in every cell on the desk; 20 px above and 16 px below each belief on the phone.

### 4. The dates page draws the future in solid ink, and its headline in the wrong color

`unknown_1440_1`, "When each answer is due", and `unknown_390_1`. Nothing here has happened, yet all nine marks are solid. Red means "a company or a commission decides", which is not the headline. The headline's one thing, 1 January 2027, is a black mark 8 px wide at (644, 487). On niche that same date is an open red circle.

Smallest mend: outline all nine, make the first cardinal, delete the legend. The words of each row already say who delivers and who decides.

### 5. The wells chart does not show its headline, and puts a target where a measurement goes

`wells_1440_1`. The headline is hotter rock and faster drilling. The drawing's one scale is depth. Heat is only a printed number, speed only a caption on two of the six.

- Project Athena, x 989: "750°F is the target" stands beside the drilled end at 10,350 ft, and the drilled part is red, "rock above 500°F". No temperature is given for that well as drilled. The target belongs at the foot of the outline.
- Sawtooth 7, x 616: 19,500 ft of measured hole is drawn on an axis named "Feet down from the ground". The deck confesses it; the drawing still says it is twice as deep as its neighbors.

Smallest mend: move "750°F target" to the foot of the outline (y 858), leave "10,350 ft in 15 days" at the drilled end, and draw that drilled part in ink. Name the axis "Feet of hole". A better one, if there is an hour: order the six by temperature, so that the heat climbs across the page.

### 6. The phone's payback chart runs through its own labels

`cost_390_1`, y 1710 to 1890. The black line falls from the 7,000 bar and touches the last letter of "The eight blocks for Google, target" (224, 1729). Both lines then break around "What Google's contract would pay in 15 years" (182 and 227, 1800), so each looks like three short strokes.

Smallest mend: on the phone, start both lines at the top of the row of boxes. The bar ends already align with them.

### 7. The phone's table of fourteen lost three columns and kept their note

`startups_390_1` from y 1900 and `startups_390_2` to y 830. Venture equity, founding year and place are gone. The note still reads "Venture equity is the thesis's count ... An empty cell is a figure no open page gives": there is no cell. The headline promises "fourteen companies on one screen"; on the phone they take about 1,050 px, more than one.

Smallest mend: print the equity in mono at the right of the description line, which is what an investor wants there, and on the phone cut the last sentence of the note. Headline: "The core: fourteen companies, together and then one by one".

### 8. Rounds by year: the red is the thing the headline takes away

`capital_1440_2`, right, and `capital_390_2`. The headline is "Without Fervo, 2026 was the largest year". The two tall red blocks are Fervo, and at a glance the largest year is 2025.

Smallest mend: Fervo in stone, everyone else in ink, the 406.0 of 2026 in cardinal.

### 9. Color used against the law elsewhere

- `map_1440_1`, the bar, y 383 to 445: ink, stone, ink. Stone marks nothing but "Conversion". On the phone (`map_390_1`, y 668 and 740) two of the four legend squares are the same ink, so the legend cannot be read back. Mend: all three in stone with the white gaps kept; on the phone drop the squares and list them in the bar's order.
- `cost_1440_1`, Coso, y 719: solid ink, with "not closed" printed beside it. Mend: outline in ink.
- `capital_1440_1`, "Venture rounds 406.0", y 480: a dark gray that the law does not have. The same 406.0 is ink in the third chart of the same page. Mend: ink.
- `trends_1440_1`, the 25 years, y 443 to 527: the same dark gray, for plants that were started. Mend: all in ink; the label under 2009 is enough.
- `capital_1440_1`, the loan's box: black, under a deck that says "Red is Fervo". It is Fervo's loan. Mend: dash it in cardinal.
- `cost_1440_1`, second chart: the solid red bar of 7,000 drops a black line to a black "8.8 years"; the outlined 5,500 drops a red one. Mend: 8.8 in cardinal, 7.0 in ink.
- Red as ornament: `niche_1440_1` and `_2` have 17 red labels (one tab, four kickers, ten page names, two dates), and every company card on startups has a red kicker (`startups_1440_2` to `_5`). Mend: page names and card kickers in gray. Then red means something when it comes.

### 10. Two charts on buyers leave their headline unmarked

`buyers_1440_1`.

- "Google is in the largest contract": the longest bar is black, 658, "to Shell, Southern California Edison ... and others". The eye reads that Google has the second largest. Mend: start that row "Fervo Energy, earlier contracts together".
- "and in the newest": the Quaise row gives no signing date. Mend: add it to the note, as the 396 row does.
- "two of them changed owner or agreed to in 2026": the four operators are four equal inks (y 1392 to 1453). Mend: The Geysers and Coso in cardinal. It is the only chart on that page with no red, and it has a clear use for it.

### 11. The beliefs headline is not in the table

`believe_1440_1`. "Four have a test with a date by the end of 2027". Which four? The reader has to hunt down the last column (by my reading 1, 5, 7 and 8), while all eight numerals are red. Mend: numerals in ink, and the four dates in the last column in bold cardinal.

### 12. "29. 4 sources" reads as 29.4 sources

`investors_1440_1` at (953, 212) and `investors_390_1` at (18, 332). The line breaks before "29." and the raised "4 sources" follows it at once. Mend: "Nabors Industries is in four of the 29 companies."

### 13. "Heat, tools" hangs out of the page

`map_1440_1`, (1291 to 1361, 462). The bar and every rule end at 1340. It is the only thing on the desk outside the margin. The bar's names also differ from the table under it: "Conversion" against "Convert and store". Mend: set the last label flush right at 1340, and use the table's words.

### 14. Numbers touch the sides of the phone's columns

`capital_390_2`, y 641 to 690: 368.3, 462.0 and 406.0 fill their 40 px columns edge to edge. Mend: set the figures above the columns on the phone, or drop the decimal.

### 15. The phone's map table is not a table

`map_390_1` from y 1015. "Venture equity, USD million:" is printed as a sentence in seven rows, with the figure ending wherever the words end. The one comparison the page is about cannot be made. Mend: the figure flush right on the line of the place's name, as investors does with its counts, and the unit once in the deck.

### 16. The phone hides the heat

`wells_390_1`, y 650 to 1020. The temperatures, 26 px on the desk, are 12 px captions on the phone. Mend: set each temperature flush right on the line of the well's name. The room is empty.

### 17. Two grids, 54 px apart

`capital_1440_1`, `cost_1440_1`, `buyers_1440_1`, `unknown_1440_1`. The standfirst begins at 953 and, lower on the same page, the last text column begins at 1007. The middle column is at 633 there and at 527 on niche, trends and investors. Mend: put the two text columns of every second section at 527 and 953, the edges the paper already has. Where the section head is too wide for that, keep 633 and use one column.

### 18. Decks and source lines break early beside an empty half page

The gray decks stop near x 650 and the source lines near x 570, and leave one or two words alone: "of 2023." and "not firm." (`cost_1440_1`), "two are vertical depths." (`wells_1440_1`), "beside that." (`map_1440_1`), "no page gives." (`buyers_1440_1`), "card; our sums" (`map_1440_1`). Mend: let both run to x 913, and balance what still breaks.

### 19. Single words left alone in the index

`niche_1440_1`, y 1290 to 1700: "not", "the wells", "its price", and "2027" at the top of `niche_1440_2`. "Nine of the 29 are in Texas, where the drillers are and the hot rock is / not" loses its point to its own line break. The phone breaks them well. Mend: balance these ten lines as the page headlines are.

### 20. Words that belong to the workshop, on a page for investors

- `wells_1440_1`, standfirst: "They are being checked and are not in this draft." `unknown_1440_1`, y 1090: "No page read for this draft". Mend: say what is known, or cut.
- The same two pages say that tests of flow and heat have been published. `believe_1440_1`, row 1, says "No page gives flow or temperature over time". An investor will find that. Mend: one sentence, the same in the three places.
- `wells_1440_1` changes from °F in the drawing to °C in the text under it (265 to 365°C, 204°C). Mend: °F, with °C after it in brackets.
- `niche_1440_1`, last date: "First power is due to Google" reads as a debt or a cause. Mend: "Google is due its first power".

### 21. Small things, one line each

- `trends_1440_1`, y 1239: the dashed line of 2,713.9 disappears behind the 2025 bar, the one place it is needed. Mend: draw it over the outline.
- `startups_1440_1`, Texas: the count is nine and the red chips are five, so the row looks like five. Mend: the names of the four pale chips in cardinal.
- `startups_1440_1`, (953, 358): "What they came out of" has no rule above and sits 9 px off the chart title beside it. Mend: run the rule at y 346 across to 1340 and align the two.
- `startups_1440_1`, table: "Place in the chain" is so narrow that "Find the / resource" doubles seven rows. Mend: 40 px more, taken from the gap before the equity column.
- `startups_1440_4`: "At the edge:" opens all the visible cards of a section already named "At the edge". Mend: cut the three words.
- `startups_1440_1`, GreenFire's place, and `startups_1440_4`, Controlled Thermal Resources: straight apostrophes, curly everywhere else. Mend: curl them.
- `believe_1440_1`, row 2 "modelled", `cost_1440_1` "modeled". Mend: modeled.
- `believe_1440_1`: the dagger sits on the line ("77.2%†", "250 MW†") and is raised on every other page. Mend: raise it.
- `investors_1440_1`: "Awards and selections" is under the Department of Energy, 40 px below a heading that says it. Mend: cut the lower one.
- `niche_1440_1`: the stone end of the third bar has no "all others", though it has 100 px for it. Mend: add it.
- `buyers_1440_1`, first row: number and bar hang at the middle of a three-line name; the other eight sit on the first line. Mend: align to the first line.
- `niche_390_2`: "Next: The map" is at the left; on the other phone pages it is at the right. Mend: right.
- `niche_390_1`: the first chart begins at y 896, after two beliefs. Mend: chart first, beliefs after.
- `cost_390_1`, y 575: the large red 7,000 touches the rule above it. Mend: 4 px down.
- The key to the raised numbers, T and the dagger is only on niche. Mend: the same line at the foot of every page.

## Do the eleven pages read as one paper?

In their frame, yes: masthead, tabs, headline, standfirst, rules and the foot are the same on all eleven, and the three typefaces keep their jobs. In their drawings, not yet. The same megawatts change from outline to solid between trends and buyers, the same date from open to solid between niche and Not known, and the same USD 406.0 million from gray to ink inside one page. Mend the law once and the paper is one.

## What I could not check

- No figure was checked against its source. Bar lengths and sums were checked only against the numbers printed beside them, by eye and pixel: map, trends, cost, capital and buyers are to scale.
- That the 396 MW contract is the largest single one, and that Quaise's is the newest: the page does not show it.
- Which four beliefs the headline counts. My four are a reading.
- That no temperature exists for Project Athena as drilled: only that the still gives none.
- Anything that moves, opens or is pressed; the Sources and Full text pages; any width but 1440 and 390.
- Phone stills not opened: `buyers_390_2`, `cost_390_2`, `investors_390_2`, `unknown_390_2`, `startups_390_3` to `_6` and `_8`.
