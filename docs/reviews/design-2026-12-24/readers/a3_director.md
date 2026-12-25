# Pass 3, AI power: the design director

Read cold from the 60 pictures, every one of them, with nothing else open. Places are given as picture name and rough pixel height in that picture. I judged the drawing and the page, not the truth of the figures. Hit areas are invisible in a picture, so I can say only that neighbouring source numbers are visibly spread apart on the phone.

## Scores

- **Computer: 8 out of 10.** It looks like a newspaper that knows what it is. The faults are in what a color or an axis says, not in taste.
- **Phone: 7 out of 10.** The pages were redrawn for the phone and not merely squeezed. It loses points for axes that vanish, one broken axis number, and a few stray lines.

I would hold the press for faults 1 and 2. The rest can run and be mended after.

## The judgment, by heading

- **Hierarchy.** Very good at the top of every page: finding, short standfirst, rule, drawing. Weaker lower down, where side remarks are set as large as findings on some pages and small on others (fault 9).
- **Composition.** Calm, on one grid, with real white space. The one bad hole is under a two-line headline that stands beside an eight-line standfirst (fault 11).
- **The right drawing.** Mostly yes, and often better than yes. The exceptions are the lead of "What runs", which does not draw its headline, and the front page, which draws half of it (faults 4 and 5).
- **Scale and labels.** Bars share honest zero lines and values sit beside the marks. The cost axis is broken, and the phone loses its axes on long charts (faults 1 and 6).
- **Color.** Restrained, and red is scarce. But red contradicts the headline on "The wait", is a mere category on "Who can still sell", and a signed deal is hollow on two pages and filled on two others (faults 2, 3 and 7).
- **Type.** The serif headlines and the plain sans text are a strong pair. The large figures are set in two different faces (fault 8).
- **Rhythm.** Good on Cost, Afterwards, Rules and Capital, where a wide drawing is followed by quiet text. Flat on Companies and Beliefs, which are long tables from top to bottom, though that suits a reader who looks things up.
- **Sameness.** The opening is the same on every page, and that is right for a report. The horizontal bar in a ruled row is the drawing on most pages. Cost, Afterwards, Investors, Rules and the strip on Capital break it in time. "What runs" and "Buyers" are the nearest twins: many of the same plants, with the same five fills. I would not add more kinds of drawing.

## What must not be touched

1. **The slipped dates on Promises** (`trends_desk_1`, 480 to 1490). A pale bar for the first promise, a red one under it for the new date, a thin red line for the slip, and one black line for today. This is the best drawing in the report. The phone keeps it whole by repeating the years over each group (`trends_phone_1`).
2. **The columns on Cost** (`cost_desk_1`, 410 to 1090). Four groups climbing from 0.60 to 5.70, with the short text standing in the empty space over the low columns. Its phone version, turned on its side, is also right.
3. **The investor grid** (`investors_desk_1`, 510 to 1260). One red row that proves the headline at a glance. On the phone it becomes names beside squares instead of a shrunken grid (`investors_phone_1`), which is exactly the right translation.

Also leave alone: the red and black squares that count the deals on Contracts (`compare_desk_1`, 610 and 994) and the companies (`startups_desk_1`, 495); the two permit bars with their red medians (`rules_desk_1`, 1200 to 1375); the bracket under each seller's bar that says what it has (`sellers_desk_1`, 505 to 920); the masthead and the two-row list of pages.

## The faults, worst first

### 1. The cost axis loses two numbers, and on the phone it prints a wrong one

- **Where.** `cost_desk_1`, 1622, the chart "A megawatt-hour, for a load that runs all year". `cost_phone_1`, foot of the second strip, 1423.
- **What is wrong.** The label "Texas industry pays 71.9" sits in the row of axis numbers and covers them. On the computer the axis reads 0, 25, 50, then the label, then 125: the 75 and the 100 are gone. On the phone the label also covers the first figure of 125, so the axis appears to run 0, 25, 50, 25. In a paper that sells its numbers this cannot go out.
- **Mend.** Give the label its own line above the axis numbers, as "24 December 2026" already has on Promises. Remove the white ground behind it. Restore 75 and 100 on the computer. On the phone show 0, 50 and 100 only.

### 2. On "The wait", red marks the number that is not in the headline

- **Where.** `wait_desk_1`, 829 to 890, the landlord's row. The same in `wait_phone_1`, first strip, 1405 to 1440.
- **What is wrong.** The headline says a landlord needs 13 to 32 months. That bar is black. The red bar above it says 9.5 to 21.2, which the headline never mentions. For the seller of computing the red bars are the headline's. So red is right in the top half and wrong in the bottom half, and the eye takes away the wrong landlord figure.
- **Mend.** Red for the three bars the headline names (2.6 to 4.1, 4.2 to 6.6, 13 to 32) and gray for the other three. Change the key to "The count in the headline" and "The other way of counting". Begin each small line at the left with its case in words, "Lost for good:" or "Only starts later:", so that the case no longer hangs on the color.

### 3. A signed deal is hollow on two pages and filled on two others

- **Where.** `map_desk_2`, 342 to 580, and `buyers_desk_1`, 606 to 1426: "Contracted" is an empty outline. Against `compare_desk_1`, 1035, where the same Kilby contract is solid gray, and `sellers_desk_1`, 535, where "Promised to a customer" is solid black.
- **What is wrong.** The house rule says an outline is not firm. On Buyers the headline says Microsoft "has signed for the largest", and the largest bar is hollow, as if it were a rumor. Next to it a dashed outline means planned, so the difference between signed and hoped for is one broken line.
- **Mend.** On both pages fill "Contracted" with the pale tone already used for "First date given" on Promises, with a thin dark edge. Keep the dashed outline for permitted or planned. The order then reads black, hatched, gray, pale, dashed. It is one shared fill and one word in two keys.

### 4. The lead drawing on "What runs" does not show the ten sites

- **Where.** `map_desk_1`, 440 to 718. `map_phone_1`, first strip, 700 to 1300.
- **What is wrong.** The headline opens with "Ten sites are shown running". The drawing under it counts gigawatts by five counters, and its only red mark is a sliver about 4 pixels wide on the computer and a hairline on the phone. The ten can be found only by counting rows in the next chart, eight and then two. Two long gray bars of things not yet built rule the top of the page.
- **Mend.** Put a row of ten squares first, eight black and two hatched, with "8 run" and "2 run in part" under them. The squares exist already on Companies. Keep the table of counters under it, with the 2 and its name in red so that the row is found by its words. Add the counts to the group titles below: "Runs, eight sites" and "Runs in part, two".

### 5. The front page proves half of its headline, in two units

- **Where.** `niche_desk_1`, 440 to 1080. `niche_phone_1`, foot of the first strip and top of the second.
- **What is wrong.** The headline makes two claims: a ten-year contract pays the plant back, and so does a grid three to five years away. Only the second is drawn. The first, 5.4 years at the Ohio plant, is in the text alone. Also, the axis is in years and every label is in months, so the reader must divide by twelve to check a bar against the scale. The gray note has to explain this, which is the sign that it needs mending. "Afterwards" draws the same measure in months.
- **Mend.** Number the axis in months, 0, 12, 24 and so on, and write "3 years" and "5 years" small under 36 and 60. Then add one row at the top under its own small title, "With a ten-year contract": the Ohio plant, a mark at 65 months, labelled "cost back 5.4 years after it opens". Cut the sentence about the two units.

### 6. On the phone, long charts lose their axis, and one has none

- **Where.** `sellers_phone_1`, third strip, 850, to the top of the fourth: the nine deals have gridlines and no numbers at all. In the same drawing "37 to 48 months" runs about 8 pixels past the right margin (fourth strip, 187). `buyers_phone_1`, 709: one axis at the top, then about 2,200 pixels of bars. The same, less badly, on `niche_phone_1`.
- **What is wrong.** A gridline without a number is decoration. The small outlines on the nine deals are 10 to 50 pixels wide and float in space.
- **Mend.** Repeat the row of axis numbers under each group title, as Promises and Capital already do on the phone. For the nine deals put 0, 12, 24, 36 and 48 at the top and again after the fifth row. Drop the word "months" beside each bar, since the note says it, and the overrun goes too.

### 7. Red means "engine" in the makers' chart

- **Where.** `sellers_desk_1`, 1337 to 1560, lower right. `sellers_phone_1`, foot of the second strip and top of the third.
- **What is wrong.** The headline is about years, 2029 to 2032, and says nothing of engines against turbines. Red picks out Caterpillar and Wärtsilä for no reason the reader is given, one screen below a chart where red meant "unsold".
- **Mend.** Make every bar black and remove the key. The names at the left already say engines or turbines; add "engines" to Wärtsilä's line if that is what is meant. Keep the open end of its bar as a black outline.

### 8. Large figures are set in two faces

- **Where.** Typewriter figures: `return_desk_1`, 1210 (12.5%), `rules_desk_1`, 1232 (19.5), `wait_desk_1`, 1558 (9.5), `capital_desk_1`, 647. Plain sans figures: `startups_desk_1`, 541, `unknown_desk_1`, 506, `exit_desk_1`, 1486, `investors_desk_1`, 702.
- **What is wrong.** At small sizes the typewriter face lines up columns and is useful. At large sizes it leaves a hole on both sides of the decimal point, and "12.5%", the largest figure in the report, looks like three separate pieces.
- **Mend.** One style for every figure above about 18 pixels: the plain sans, light, with figures of equal width. Keep the typewriter face for bar labels and axes.

### 9. Side remarks are as large as findings on some pages

- **Where.** Small, and right, on `wait_desk_1`, 1038, and `sellers_desk_1`, 1055. Large on `late_desk_1`, 1422, `return_desk_2`, 645 to 685, `compare_desk_1`, 1667, `exit_desk_1`, 1117, and `buyers_desk_1`, 1582.
- **What is wrong.** The same thing, two or three short texts side by side, has two sizes. At the large size two headings of equal weight sit next to each other and compete, and both compete with the finding below.
- **Mend.** Use the smaller heading of "The wait" wherever texts stand side by side in columns. Keep the large one for a section that has the full width or its own drawing.

### 10. The line to be judged against disappears under the bars

- **Where.** `sellers_desk_2`, 1107 to 1293, the load of 500. `compare_desk_2`, 408 to 594, the plant's cost of 1,000.
- **What is wrong.** Both drawings ask how far a bar passes a line. The line is black and runs behind black or red bars, so it cannot be seen at the one place where it matters.
- **Mend.** Draw the line over the bars and make it white where it crosses one. Also on Contracts, the plant's cost is a stated figure and stands in outline, which should mean not firm: make it gray.

### 11. Long standfirsts leave a hole under short headlines

- **Where.** `investors_desk_1`, 330 to 495, the worst. Also `capital_desk_1`, `compare_desk_1`, `trends_desk_1` and `rules_desk_1`, each around 330 to 460.
- **What is wrong.** Eight lines at the right and two at the left push the drawing down and leave a gap under the headline. The standfirst is doing the work of a paragraph.
- **Mend.** At most four lines. On Investors move the sentence about the USD 105 billion guarantee to the text under the grid. On Promises move the sentence on Socrates North to its row, which already says it.

### 12. The strip on Capital leaves two of its five rounds unnamed, and says the rest twice

- **Where.** `capital_desk_1`, 513 and 600 to 690. `capital_phone_1`, first strip, 700.
- **What is wrong.** Two red pieces are blank. The other three and the gray one repeat the sums printed right under them. "The other sixteen 796" is dark on mid gray and hard to read.
- **Mend.** Print only a name in each piece on the computer, "Reverion" and "Emerald" included at a smaller size, and leave the sums to the row below. On the phone leave the strip bare. Use the pale tone for the sixteen so that dark words read on it.

### 13. The large deals on Capital have no finding

- **Where.** `capital_desk_1`, 782, a section that fills half the page.
- **What is wrong.** Every other large chart sits under a sentence that says what it shows. This one has only its label, "Large deals of the year, by what the money was for", and four small charts for the reader to interpret alone.
- **Mend.** Set a heading at the section size over it, from what is drawn, for example "The largest deal bought a whole company: Alphabet paid USD 5.9 billion for Intersect", and turn that one bar red.

### 14. The table of companies loses its column titles, and its blanks look like mistakes

- **Where.** `startups_desk_1`, 700, then all of `startups_desk_2` down to 1420. Blank cells under "Customer it names" throughout.
- **What is wrong.** Six columns run on for more than two screens under titles that have scrolled away. Half the cells in one column are empty, and only a small line at the top explains why.
- **Mend.** Repeat the gray row of titles under each group title, or let it stay at the top of the screen. Print "none named" in gray in each blank cell.

### 15. On the phone, source numbers stand alone on a line in Contracts

- **Where.** `compare_phone_1`, second strip, 410, 540, 669, 799, 929 and 1363.
- **What is wrong.** Where the leaving terms are not disclosed the phone drops that line but keeps its source, so "34" or "98" stands alone under the buyer like a figure that lost its label.
- **Mend.** Put the number at the end of the buyer's line, or keep the line and print "Not disclosed" before it.

### 16. On the phone, the dates ahead in Texas have no year

- **Where.** `rules_phone_1`, first strip, 1079 to 1390.
- **What is wrong.** On the computer the axis gives the year. On the phone the dates become a list, "12 January" to "7 December", while the only years are far above, over the red bars.
- **Mend.** On the phone write the year in full for each date, or put a small "2027" at the head of the list.

### 17. Small things, five minutes each

- `rules_desk_1`, 575 to 590: three rings touch the words "January 2027". Raise the month names by 8 pixels.
- `return_desk_2`, 219 to 435, and `return_phone_1`, third strip: the axis numbers hang under their lines. On `exit_desk_1`, 527 to 857, they stand over them. Choose over.
- `return_desk_1`, 836: a red outline that the key does not explain. Add "in outline: nothing spent on running, for comparison".
- `buyers_desk_1`, 555: the headline makes three claims and only Meta is red. Write "4 plants" under Meta, and set Microsoft and the two unnamed buyers in red as well.
- `unknown_desk_1`, 1742, and its phone page: "Next: Sources" is underlined and the "Next" of every other page is not. Underline the title on all of them, since it is a link.
- `sellers_desk_2`, 386 to 406: the gridlines stop short in the first row. Let them fill the row.
- `believe_desk_1`, 484: column titles are black and bold under a thick rule. Every other table has them gray under a thin one. Match the others.
- `niche_desk_2`, 1524 and 1672: the note on the raised numbers is said twice, 150 pixels apart. Keep the first and drop it from the band on this page.
- `return_phone_1`, second strip: six sliders stand between the 12.5% and the curve they move, so the two are not seen together. Put the curve right under the figure.

## Order of work

Faults 1, 2 and 7 are a color or a label each, and remove what misleads. Then 3 and 4, which make the report's own rules true. Then 5 and 6. Faults 8 and 9 are one style each and lift every page at once.
