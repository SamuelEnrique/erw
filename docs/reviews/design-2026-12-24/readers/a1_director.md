# Pass 1, AI power: the design director

Read cold, from the pictures only: 37 desk and 23 phone pictures of 19 pages. The twentieth page, Full text, had no picture. Sources was shown only at its top. A picture cannot show how large a finger's target is, so the raised numbers are judged by eye.

## Scores

- **Desk: 7.5 out of 10.** A real newspaper page: sure type, strong headlines, almost no decoration. It loses points where the lead drawing does not prove its own headline (Capital, What runs) and where red and black change meaning from page to page.
- **Phone: 6.5 out of 10.** Most tables were rebuilt for the phone and not merely squeezed. It loses points for one plainly broken axis (Not known), for date charts whose years scroll out of sight, and for two places where the order of the parts is wrong.

I would hold two things from press: the broken axis on the phone's Not known page, and the Capital lead drawing. The rest can run and be mended after.

## The judgement by heading

- **Hierarchy.** Headline, deck, rule, drawing title, unit line, key: always in that order, and it works. The weak spot is the name of the report. "On-site power for AI datacenters" is about 13 px in the top right corner, on every page, under a masthead several times its size.
- **Composition.** The wide headline with the narrow serif deck is good. Investors breaks it: a seven-line deck beside a two-line headline leaves a hole. Late sets a drawing left of its headline, which goes wrong on the phone.
- **The right drawing.** Right on Cost, Promises, Companies, Investors, Afterwards. Wrong or incomplete on Capital, What runs and Rules.
- **Scale and labels.** Bars start at zero and carry their values. The date charts carry no "today", which is the one line they need. Two headlines speak in years over an axis in months.
- **Color.** The palette is disciplined, the meaning is not. Red also marks engines, a kind of finance, small section labels and the draft note. Two pages have no red in the lead drawing where the headline has a clear subject.
- **Type.** The serif and the sans are well matched. The typewriter face is overused: whole phrases such as "after 365 days" are set in it at display size, and figures inside one drawing appear in two faces.
- **Rhythm.** Strong rules and generous space. Return (seven sections) and Companies (34 rows, then 12, then 8) run long.
- **Sameness.** Of the first six pages, five lead with names at left and horizontal bars at right. Cost, Afterwards, Investors and Companies are the relief, and they come late. I would not redesign for this; mending What runs and Capital breaks the run by itself.

## What must not be touched

1. **The Cost lead** (`cost_desk_1`, top half). Columns rising by what the money buys, grouped under four serif names. The best drawing in the report. The headline can be read off it without the words.
2. **The Promises pairs** (`trends_desk_1`). Pale bar for the first promise, dark for the latest word, a thin red line for the gap. Lateness is seen, not explained. Add to it as below, but keep the form.
3. **The counted squares and the investor grid** (`startups_desk_1`, `exit_desk_1` lower right, `investors_desk_1`). One mark is one thing. The phone version of the grid, with company names beside the squares, is the best phone rewrite here.

Also leave alone: the front page's headline and two-column opening, the Beliefs table with its red rows, and the hatched, gray and dashed states on What runs.

## The faults, worst first

### 1. Not known, phone: the axis labels print on top of each other
- **Where:** `unknown_phone_1`, first strip, about 645 px down.
- **Wrong:** "January 2027" and "April" overlap, and so do "October", "January 2028" and "April". It cannot be read, and it is the only scale for sixteen rows.
- **Mend:** under 600 px print short labels: "Jan 27", "Apr", "Jul", "Oct", "Jan 28", and drop the last April. Keep all the gridlines.

### 2. Capital: the lead drawing does not show the headline, and seems to contradict it
- **Where:** `capital_desk_1`, top left panel; `capital_phone_1`, first strip.
- **Wrong:** the headline says 21 rounds made USD 3.4 billion and five took 77 percent. Neither the total nor the share is drawn. The longest bar under "Young companies" is Crusoe at 3,900, more than the whole 3.4 billion. The reason stands only in the small note at the foot.
- **Mend:** put one full-width bar above the panels, 3.4 billion long: five red parts (1,000, 750, 550, 175, 150) and one gray part for the other 16 rounds. Label it "Five rounds, 77 percent" and "Sixteen rounds, 23 percent". Then list the outlined firms after the red ones, under a small line, "Not counted in the 21".

### 3. What runs: the headline's 2 GW is not in the lead drawing
- **Where:** `map_desk_1`, whole; the proof is in `map_desk_2`, first row of the lower table.
- **Wrong:** the headline is about one count of 2 GW at four projects. Under it stands a list of about twenty plants that says it must never be added. The 2 GW arrives a screen and a half later as a red sliver a few pixels wide.
- **Mend:** swap the two blocks. "Who counts, what they count, and what they found" goes directly under the headline with its bars made two or three times wider; the list of plants follows under its own title.

### 4. The date charts have no "today"
- **Where:** `trends_desk_1` lead, `unknown_desk_1` lead, `rules_desk_1` lead, and the same on the phone.
- **Wrong:** Promises sorts plants into late and due, but nothing shows where 24 December 2026 falls. The reader has to take the sorting on trust.
- **Mend:** one thin black vertical line through all rows at 24 December 2026, labelled "24 Dec 2026" at the top. The same helper serves all three.

### 5. Promises, phone: the years scroll away and no bar carries a date
- **Where:** `trends_phone_1`, axis at about 695 px in strip 1; the Due rows are in strip 2.
- **Wrong:** most drawings here print a value beside the bar. This one prints none, so by the second screen a bar has no meaning beyond its shape. Not known and the makers' years on Who can still sell have the same single axis, though their rows state the date in words.
- **Mend:** repeat the row of years under each group name (Kept, Late, Due), as Capital already does for its panels.

### 6. Solid and hollow change meaning between pages
- **Where:** `unknown_desk_1` against `niche_desk_1`, `wait_desk_1` and `rules_desk_1`; `buyers_desk_1` against `map_desk_1`.
- **Wrong:** a date still to come is a ring on three pages and a solid black dot on Not known. Nebius at Vineland is hatched on What runs and solid black on Buyers. Contracted plants are dashed on one and plainly outlined on the other. A reader who learned the key is misled by the next page.
- **Mend:** make the dots on Not known rings, with a red ring for 8 October. On Buyers use the hatch for "runs in part" and copy the What runs key.

### 7. Red is spent on things the headline is not about
- **Where:** `sellers_desk_1` lower right (engines red, turbines black, under a headline about 2030); `return_desk_2`, "What outside money is paid" (one of three marks red for its kind); `niche_desk_1` (small section labels and the whole draft paragraph); `believe_desk_2` (the numbers 1 to 4).
- **Mend:** on the makers' chart drop the engine and turbine key, since the row names say which it is, and make the bars that start in 2030 or later red. On Return make all three marks black. On the front page set the section labels in dark gray and keep only the word "Draft" red.

### 8. The wait: the headline crosses the colors
- **Where:** `wait_desk_1`, lead, landlord group.
- **Wrong:** "a few months" is the red bars, but "one to three years" for a landlord is the black bar, 13 to 32. The landlord's red bar says 9.5 to 21.2, which is not what the headline says.
- **Mend:** make red the bars the headline names: the seller's two for lost time and the landlord's 13 to 32. Make the other three gray. The row labels already say which basis each bar has, so rewrite them in full and drop the key.

### 9. Contracts and Buyers: a clear subject and no red
- **Where:** `compare_desk_1`, the ten gray squares at about 1000 px; `buyers_desk_1`, lead.
- **Wrong:** the ten undisclosed deals are the headline, yet they are the palest marks on the page. On Buyers the eye goes to the longest outline and not to Meta.
- **Mend:** make the ten squares red and leave the bars gray. On Buyers print the count beside the name, "Meta, 4 plants", and set the names Meta, Microsoft and the two unnamed buyers in red.

### 10. Two phone pages put the parts in the wrong order
- **Where:** `late_phone_1`, strip 3, about 540 to 1030 px; `cost_phone_1`, strip 1, about 700 to 1000 px.
- **Wrong:** on Who pays the model drawing comes before the headline that explains it. On Cost a heading and a paragraph stand between the key and the first bar, so the key is off the screen when it is needed.
- **Mend:** under 600 px give the headline block `order: -1` on Who pays. On Cost move "A machine is not a plant" below the last bar.

### 11. The front page: years in the headline, months on the axis
- **Where:** `niche_desk_1` and `niche_phone_1`, lead.
- **Wrong:** "two to six years away" must be worked out from 25, 50 and 74. The first half of the headline, the long contract, is told in prose and not drawn.
- **Mend:** the gridlines already fall every 12 months, so print 0 to 7 and the word "years". Keep the months beside the bars and write "25 to 50 months" on the first.

### 12. Promises: the Bloom bar uses another scale in the same place
- **Where:** `trends_desk_1`, about 1380 px; `trends_phone_1`, strip 2.
- **Wrong:** 90 and 55 days are drawn from the same left edge as the year 2025, so at a glance they look like years. "Beaten" is also last, though the headline puts "kept or beaten" together.
- **Mend:** move Beaten directly under Kept, and replace the two bars by the words "55 days, against 90 promised".

### 13. The same terms give two answers on Return
- **Where:** `return_desk_1`, the lead's second row (13 to 15) and the red 12.5% below it; also "Paid back in year 7" against 5.4 years on `niche_desk_1`.
- **Wrong:** both pairs can be reconciled, by rounding and by the start of the count, but a reader sees two contradictions. The first pair is on one page.
- **Mend:** print the lead's low end as 12.5, and label the ring "Paid back 5.4 years after service starts" if that is the sum. The author of the sum must confirm it.

### 14. Rules: the third stop is missing from the drawing
- **Where:** `rules_desk_1`, lead, right of 19 January.
- **Wrong:** the headline has two stops and a promised third. Only two are drawn. On the phone the axis also keeps only two labels for seventeen months.
- **Mend:** add a red dashed outline that starts at 19 January 2027 and is open at the right, labelled "A third stop, promised; its form and length are not known". On the phone add ticks for April, July and October.

### 15. Typewriter figures, and two faces in one drawing
- **Where:** `late_desk_1`, about 1320 px ("after 365 days", "USD 3.22 billion"); `compare_desk_2`, first drawing (615 inside the bar in one face, 615 beside it in another); big numerals on `wait_desk_1` against those on `startups_desk_1`.
- **Wrong:** at that size the three phrases on Who pays shout louder than the section headlines below them, and they are side facts.
- **Mend:** set every figure in a drawing in the sans face with even-width numerals. Bring the three phrases on Who pays down to about 24 px.

### 16. A range is drawn in four ways
- **Where:** floating bar on `niche_desk_1`; solid then outline on `sellers_desk_2`; solid with a white cut on `late_desk_2` and `exit_desk_1`; two rings on a stem on `exit_desk_1`.
- **Wrong:** the white cut is never in the key on Afterwards. On Who pays it looks like a slider handle.
- **Mend:** where a bar starts at zero use solid to the low end and outline to the high end, as on Who can still sell. On Afterwards the outline is taken, so keep the cut there and add to the unit line: "A white line marks the low figure."

### 17. Who can still sell: the subject is the last row
- **Where:** `sellers_desk_1`, about 910 px; `sellers_phone_1`, where it falls on the second strip.
- **Mend:** put ProPetro first, then the others by size.

### 18. Empty cells that say nothing
- **Where:** `map_desk_1`, xAI COLOSSUS and the Southwest datacenter have no bar and no word; `startups_desk_1` and `startups_desk_2`, many blanks under "Customer it names".
- **Wrong:** a blank can mean zero, unknown or a mistake.
- **Mend:** print "size not told" and "none named" in the gray note style.

### 19. Companies: the second seven cannot be seen
- **Where:** `startups_desk_1`, the outlined squares at right.
- **Wrong:** the headline's "seven have no more than a prototype or a plan" is split into 3 and 4 among four groups that look the same.
- **Mend:** draw one thin bracket over the last two groups with "7" above it.

### 20. Who pays: the blocks are of two heights
- **Where:** `late_desk_1`, matrix, first three rows.
- **Wrong:** two blocks are about 46 px high and the third about 30, which looks like a quantity. Beside the rings they are very heavy.
- **Mend:** one square of 30 px in every row, the size of the rings.

### 21. The words differ between desk and phone
- **Where:** `compare_desk_1` "if he leaves", `compare_phone_1` "if it leaves"; `believe_desk_1` "has his price rewritten", `believe_phone_1` "has its price rewritten"; `unknown_desk_1` "though his kind is told", `unknown_phone_1` "though the kind of buyer is told". The front page index says "he" on both.
- **Wrong:** either the pictures come from two builds or the text does. I cannot tell which from here.
- **Mend:** settle on "it", change the front page index to match, and take both sets of pictures again from one build.

### 22. Small things
- `cost_desk_2` and `cost_phone_1`: the line for the Texas price runs into the labels "59 to 71" and "52 to 63". Put those labels left of their bars. The key shows a square for the grid price, and the drawing uses a ring and a line.
- `wait_phone_1`, strip 2: the steps are spaced evenly though the desk drawing is to scale. Add "In order, not to scale", as the front page does.
- `wait_desk_1`, lower drawing: the study's dates count from today and Oncor's months from a request. Make the two Oncor marks gray and add "a different clock" to the key.
- `return_phone_1`, strip 3: "5 years" and "7 years" almost touch. Print "5", "7", "10", "15" and the word "years" once.
- `investors_desk_1`: move the sentence on the USD 105 billion guarantee below the grid, and the hole under the headline closes.
- `investors_desk_1`: company names are plain on the desk and underlined on the phone. Make them the same.
- All pages: set the report's name at about 20 px, where "Thesis Builder" is now, and move "Thesis Builder" to the small line at right.
- Phone, raised numbers: pairs such as "65 285" stand close together in small gray notes. Check with a finger, or by measuring, that each has its own target.
