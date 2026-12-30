# Geothermal pass 1: the design director

Read alone from the stills in `runs/c1002/g2w` (desk, all 20) and `runs/c1002/g2n` (phone, 15 of 25). No earlier review, note or source code was opened.

**Desk: 7 out of 10. Phone: 6 out of 10.**

It looks like a newspaper's graphics page and not like a dashboard: one voice in the headlines, one frame, flat ink, few legends. It loses points where a drawing says something its own caption or a sister page denies. Four charts do that. On the phone two charts were redrawn and their notes were not.

## What must not be touched

- The frame: the masthead, the thick rule, the row of pages, the serif headline that states a finding with its standfirst at the right. It holds on all eleven pages.
- The type: serif for argument, sans for labels, monospace for figures. Three jobs, three faces, never mixed.
- `niche_1440_1`, the three Fervo bars. One argument read in two seconds, with the percent inside the bar.
- `capital_1440_1`, the money bar over the dashed loan on one scale. The best chart of the report: the empty box is longer than the full one, and that is the story.
- `cost_1440_1`, the fifteen blocks with the cost line dropped through them.
- `trends_1440_1`, the grid requests against the dashed line of the whole fleet.
- `believe_1440_1`, the ruled table. Text is the right form there. Do not turn it into a chart.
- The phone's own forms: the vertical timeline (`niche_390_1`), the investors as a list (`investors_390_1`), the beliefs as stacked entries (`believe_390_1`).

## Faults, worst first

### 1. The running megawatts are drawn inside the wrong contract
- **Where:** `trends_1440_1`, second bar, the solid red block "In operation 36" at the left of the 396 of "Fervo to Google". `trends_390_1` says it in words: "396 Fervo to Google, 36 of it running".
- **Why:** `buyers_1440_1` says the Google contract has its first power in the middle of 2028, and puts the delivery ("33 MW delivering since 30 September 2026") on the 658 row of earlier buyers. `niche_1440_1` also dates first power to Google to the middle of 2028. The two pages cannot both be right, and an investor will compare them.
- **Smallest mend:** move the solid block to the left end of the 658, correct the phone's two lines, and use one figure, 33 or 36, with its basis stated.

### 2. The phone draws a drilled well as not drilled
- **Where:** `wells_390_1`, fifth bar, Mazama's Project Athena: an empty outline from 0 to 10,350 ft.
- **Why:** the note above it says the outline is "the mile Mazama still means to drill". The desk (`wells_1440_1`) draws the same 10,350 ft solid and only the next mile as outline. The phone shows the reverse of its own note, and the mile is missing.
- **Smallest mend:** a solid bar to 10,350, then the outline to the same end as on the desk.

### 3. The wells chart has the wrong form for its headline
- **Where:** `wells_1440_1`, the whole chart.
- **Why:** the headline says no page tells how much heat a well gives. The chart is about depth, and no mark in it shows what is missing. It also hangs unlike lengths from one "Ground" line: the note admits Sawtooth 7 is measured along the hole and the first two are vertical. The most striking bar on the page, twice as deep as the others, is therefore not a depth.
- **Form I would order:** a table of the six wells, one row each, with columns for depth, temperature, days, flow, decline and water lost. The last three columns stand empty all the way down. The hole in the table is the argument, and it works at 390 px.
- **Smallest mend if the chart stays:** draw Sawtooth 7 hatched, with "length of hole, not depth" on the bar itself.

### 4. Fervo changes color, twice on one page
- **Where:** `capital_1440_1` and `capital_1440_2`.
- **Why:** in the first chart red is Fervo's listing only, 2,173.5 of 3,052.4, or 71%. The standfirst beside it says 85.0% is Fervo's, and `niche_1440_1` draws the same total 85% red. In the third chart Fervo is beige and red is "Everyone else". A reader who learned on page one that red is Fervo reads the last chart backwards. Both phone stills do the same.
- **Smallest mend:** Fervo is red wherever Fervo is split from the others. In the first chart, color Fervo's part of the project debt red too (2,594.9 less 2,173.5 is 421.4). In the third, swap the two colors.

### 5. The outline has several meanings
- **Where:** the key at the foot of `niche_1440_2` says "An outline is what is not built or not closed". But the 396, 658, 100 and 50 MW are outlined on `trends_1440_1` and solid on `buyers_1440_1`; on `startups_1440_1` an outline is a company at the edge; on `unknown_1440_1` it is the rest of the 29.
- **Why:** it is the report's best sign, and it is spent on four things.
- **Smallest mend:** keep the outline for "not built or not closed". Use a beige fill for the edge companies and for the rest of the 29. On the buyers page, say in the note that solid there means signed, not built.

### 6. The timeline is not to scale and does not say so
- **Where:** `niche_1440_1`, "What was done in 2026, and the next dates".
- **Why:** measured on the still, 14 May to 30 September (139 days) is 254 px and 30 September to 16 December (77 days) is 140 px, so about 1.8 px a day. Then 16 December to 1 January, 16 days, is also about 141 px. The eighteen months after it run at about 1 px a day. A continuous line claims a scale. The "Not known" page has the same problem and declares it.
- **Form I would order:** five equal columns with a rule over each and no line, since the dates carry the order. The phone's list already does this well.
- **Smallest mend:** break the line after 16 December and add "not to scale" to the note.

### 7. The investors chart contradicts its headline, and its form is heavy
- **Where:** `investors_1440_1`. The headline and the red row give Nabors 4 as the most. Lower down the US Department of Energy has 6, in the same column of counts.
- **Why:** the note says gray is public money, but nothing separates the two groups. Eighteen slanted names serve 25 dots in 162 cells, so most of the drawing is empty grid. Under it, "Venture firms, one company each" contains Underground Ventures, which "lists three of the 29".
- **Form I would order:** the phone's list, set wide, with each company as a named block as on the startups page. No slanted type and no grid.
- **Smallest mend:** a rule and the subhead "Public money, not investors" above the Department's row, and Underground Ventures out from under that heading.

### 8. The investors note on the phone describes a chart that is not there
- **Where:** `investors_390_1`, "A dot is a company whose round or award names them. Gray is public money." There is no dot and no gray. The 4 of Nabors and the 3 of Grantham are both red, while the desk has only the 4 in red.
- **Smallest mend:** a phone note, "The companies whose round or award names them", the same public money subhead, and the 3 in black.

### 9. The share price bars hide the finding
- **Where:** `capital_1440_1`, "What one Fervo share cost". The headline is that the last private backers were under water for a while. The reader must compare 7.79 with 11.36 across the tallest bar. The slots are equal, though they stand for years at the left and weeks at the right, and Series A, B and C-1 have no date.
- **Form I would order:** steps on a true time axis, private then market, with a line at 11.36 carried across the market side. The dip under the line is the headline.
- **Smallest mend:** keep the bars and draw a thin line at 11.36 from Series E-1 to the last close, labeled "last private price".
- **Phone:** `capital_390_1` numbers the bars 1 to 9 and puts the names in a key below. Turn the bars on their side, with the name on each, as the cost chart does.

### 10. The map never draws its three quarters
- **Where:** `map_1440_1`. The headline is 77.2%. The chart gives three separate red bars (830.3, 191.0 and 78.0) at the far right, each at most 217 px wide on a page of 1,240. The reader must add them.
- **Form I would order:** one full-width bar above the table, 77.2% red and 22.8% gray, in the same form as the first page. The table then becomes the directory it already is.
- **Smallest mend:** a bracket beside the three red rows with "1,099.3, or 77.2%".

### 11. The payback is drawn firmer than it is
- **Where:** `cost_1440_1`, second chart. The headline says "comes back in the ninth year". The blocks are gross, and the text at the right says running cost would take about a quarter. They are solid red, at a price "nobody has confirmed".
- **Also:** the 7,000 is red in the first chart of the page and black in the second.
- **Smallest mend:** "gross revenue equals the first blocks' cost in the ninth year" in the headline, the blocks as outlines by the report's own rule, and the 7,000 in one color.

### 12. The totals in the grid chart sit in the wrong segment
- **Where:** `trends_1440_1` and `trends_390_1`, the requests chart. 1,072, 2,433, 1,141, 892 and 2,658 are totals of a row, printed inside the beige "Withdrawn" part, so they read as megawatts withdrawn. On the phone the 892 stands outside its bar and the others inside.
- **Smallest mend:** all totals outside the bar at the right, under the word "Requested".

### 13. The color key of "Not known" does not cover its rows
- **Where:** `unknown_1440_1` and `unknown_390_1`. The key reads "A company decides, or a court hears". No row is a court, and one red row is Nevada's commission. "By 2030" is drawn as the whole of 2030 and "By 30 September" as the month of September, though "by" is a limit and not a period.
- **Smallest mend:** "A company or a commission decides", and one end mark for every "by" date.

### 14. The beliefs send the reader to pages that have no numbers
- **Where:** `believe_1440_1` and `believe_390_1`, `believe_390_2`: "page 16", "page 2", "page 9". The pages carry names and no numbers, and the phone's own menu says "All 13 pages".
- **Also:** the standfirst says "The last column is a calendar". It is not in date order, and the phone has no column.
- **Smallest mend:** link by name ("The map"), and write "Four of the eight tests carry a date by the end of 2027".

### 15. Labels run into their sentences on the edge cards
- **Where:** `startups_1440_4`, `startups_390_7`: "What it does Space heating burns fossil fuels", "Raised No total". Only weight parts the label from the text, and the first clause is the problem, not what the company does.
- **Smallest mend:** a period after each label, as in "Words used here" on the first page.

### 16. Two units of temperature
- **Where:** `wells_1440_1` charts 629°F and then writes 265 to 365°C and 204°C under it. The first page, the beliefs and the cards use Celsius (331°C).
- **Smallest mend:** Celsius in the chart, Fahrenheit once in the note.

### 17. Small things
- `cost_1440_1`: the headline breaks between "USD" and "7,000". Bind them.
- `trends_1440_1`: the white years on gray measure about 3.2 to 1 at a small size. Darken the gray.
- `trends_390_1`: the four contract boxes have no label on them and a list below without a key. Put 396 and 658 inside, where there is room.
- `capital_1440_2`: the 51.0 and 63.6 of "Everyone else" are printed on the Fervo block. Set them inside their own block or beside it.
- `wells_390_1`: the grid lines run up against the names of the wells. Draw them only behind the bars.
- `niche_1440_1`: the third bar has no "all others". The left column stands empty from the second paragraph to the sources, which is space left over. The two beliefs would fit there.
- `unknown_1440_1`: "What we could not open" has a heading alone in the left half. Same remark.
- `believe_1440_1`: "modelled" beside "modeled" on the cost page.
- `startups_1440_1` to `startups_1440_3`: the core cards repeat "not published" as full ruled rows, four of eight for Critical Energy and for Mazama. One line at the foot, "Not published: problem, people, place, now", would shorten the longest page.

## Color, as one rule

The nearest thing to a rule on the stills is "red is the subject of the headline". It holds for the investors, the map and the buyers. It fails on the startups page (the subject is Texas, red is the core), on "Not known" (the subject is 1 January, drawn black) and on the last capital chart. Write the rule down: red is the headline's subject, one subject a chart, and Fervo is never beige.

## What I could not check

- Whether 33 or 36 MW is right, and which contract the running block serves. I know only that the stills disagree.
- Any figure against its source. I checked sums and bar lengths only where stated.
- The Sources and Full text pages, which have no stills; hover, press and focus; how the raised numbers open.
- Widths other than 1440 and 390, and the ten phone stills I did not open (`map_390_2`, `cost_390_2`, `buyers_390_2`, `unknown_390_2` and `startups_390_2` to `_6` and `_8`).
- Contrast was measured once, on a compressed still, so 3.2 to 1 is approximate.
