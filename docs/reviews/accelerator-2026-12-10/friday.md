# Friday 11 December: the five minutes

For Samuel. Rewritten by lab-desktop window 2 (chain 845, session 16000) on 10 December 2026 at 19:40 UTC, from a walk in a browser. The earlier version (the portable laptop's, chain 830, written while the pages were still landing) is in this file's history at `02f853c0e`; its answers that still hold are kept below, shortened.

**The decision.** "A developer is deciding whether to build a 100 MW, 4-hour battery in Texas. What did that battery earn last year, and does it pay back?" Every step below is that one decision: before tax, after tax, in tons of CO2, written down as a record, then two questions answered from the same warehouse.

## The five minutes on one screen

Five tabs, opened before the meeting in this order ("Before the meeting" below). Every figure in the last column is what the browser printed on 10 December on a local build of main.

| Time | Tab | Do | The screen prints |
|---|---|---|---|
| 0:00 | 1, the battery tab | scroll to "What did it earn?", then to the table "Scenarios A and B" | "Over the last twelve months a 100 MW, 4-hour battery in ERCOT earned USD 80.40 per kW, 33 percent of it from ancillary services, and covered its debt 2.58 times." NPV at the hurdle rate USD -58.39 million. IRR none |
| 0:45 | 2, the same tab priced in 2023 | switch to it | "Priced in 2023, a 100 MW, 4-hour battery in ERCOT earns USD 530.14 per kW a year, and covers its debt 22.47 times." NPV USD 170.06 million. IRR 45.3 percent |
| 1:15 | 1, "After tax, to an operator's depth" | scroll down to it (the three inputs typed beforehand) | Credit rate 30.00 percent. NPV at 12.00 percent "USD -406.70; USD -40.67 million". IRR to equity -6.0 percent |
| 2:30 | 1, the row "CO2 avoided, last twelve months" | scroll back up: it is in the table of 0:00, two rows above its foot | 4,721 t, "over 359 of 364 days" |
| 3:15 | 3, Decisions | switch to it; scroll to "Worked records", the first | A, West hub: -USD 2,675,429 and 2,473 t CO2. B, Houston hub: -USD 7,196,025 and 791 t CO2. B less A: -USD 4,520,597 and -1,682 t CO2 |
| 4:00 | 4, Research by question | scroll to the second card | "In 2025, half of a 2-hour Texas battery's discharge revenue came from 178 of its 730 discharge hours (24.4%), on 108 days" |
| 4:40 | 5, Ask | press the first example, then "Ask" | "... 8,927 MW of large loads, such as datacenters, were approved to energize (ercot_large_load_status, source table)". It came in 15 seconds on the build |

**Three things on this path that the earlier version had wrong or could not see, found in the browser:**

1. **Do not change "Price years" on tab 1.** With 2023 chosen, the after-tax panel on the same tab prints NPV USD 200.14 million and IRR 74.6 percent, not USD -40.67 million, and the CO2 row prints "not held: computed for the last twelve months only". The 2023 figure is therefore its own tab (tab 2), and tab 1 stays on the last twelve months.
2. **Do not reload tab 1.** The three after-tax inputs are not kept in the address: after a reload the panel reads "To compute: ..." and the three boxes are empty. Every other setting on the tab is in the address.
3. **"Scenario B" is inside the "Financing" box, which is closed when the page loads.** Open "Financing" first; then "Scenario B" and its boxes are there.

## How this was walked

- **What:** a local build of main at `1ffaf35ed` (the site's files as landed at 16:45 UTC, window 1's third head and the Research page included), served on lab-desktop, in headless Chrome driven over the DevTools protocol, in the internal view, at 1280 and 1440 px, from 19:15 to 19:30 UTC on 10 December. Production was not opened.
- **How:** each step done as a person would (the clicks, the typing, the scrolling), the page's text read after each, pictures taken of each first screen; then every control within reach of the path taken to its ends. The scripts are `runs/c845/walk_a1.mjs` to `walk_a10.mjs` on lab-desktop; what each printed is beside them.
- **As whom:** someone who knows power systems, has already funded a grid platform, and asks of every screen what decision it serves, for whom, and whether it can be had elsewhere.
- **The faults are ten rows for window 1,** worst first, in `docs/state/landing_request_window1.md` (BW1 to BW10). None changes a figure. One is worth mending before Friday if it can be done outside the freeze (BW1, the chart of step 5); the rest can wait, and this document steers round each.
- **The three things the laptop flagged and could not see:** the Research chart's bottom axis cannot be read, as it feared (step 5 has the sentence); the small grey words on Decisions now sit under each figure at both widths and read well; Ask's first example took 15 seconds here, one run, where the page says up to two minutes.
- **Not on main at this walk:** the CO2 row at the marginal rate, which window 1 (chain 840) is building today. Step 3 is read again when it lands; until this line is replaced, step 3 below is the average-rate row alone.

## Before the meeting

1. **Open the internal view once** (`https://erw-flame.vercel.app/internal/open`) and keep that browser open. Every tab below is in that browser.
2. **A window of 1440 px or wider.** At 1280 px no page of the path has a sideways scroll bar any more; 1440 gives the battery tab's first sentence and three cards without scrolling.
3. **`/internal/ask`: read three lines.** Today's spend against USD 3.00; the month's against USD 30.00 (on 10 December at 19:25 UTC the month stood at USD 16.37, of which USD 0.21 was this walk's one question); and that the page does not say "The tools are closed". If it says closed, or a ceiling is reached, Ask answers "This tool is not answering questions right now" and step 6 is its fallback.
4. **Tab 1:** `https://erw-flame.vercel.app/cost-of-power/battery?grid=ercot&dur=4&strat=foresight&mw=100`. Scroll to "After tax, to an operator's depth" and type the three things the panel asks for and has no default for: "Year construction began" 2026; "Price per dollar of credit" 0.92; "State income tax rate" 0. The panel should print NPV "USD -406.70; USD -40.67 million". Then leave the tab loaded.
5. **Tab 2:** the same address with `&py=year_2023` at its end. It should open on "Priced in 2023 ...".
6. **Tab 3, the record.** In a spare tab of tab 1's address: open "Financing", press "Scenario B", set its "Round-trip efficiency" to 92, press "Record this comparison" once (a second press keeps a second copy). Then open `https://erw-flame.vercel.app/internal/decisions` in the same browser and close the spare tab. A record lives in the browser it was made in. It should print: A -USD 58,393,606 and 4,721 t CO2; B -USD 56,730,963 and 7,511 t CO2; B less A +USD 1,662,644 and +2,790 t CO2. A record keeps the figures of the moment it was made: if one from an earlier day is there, press its "Remove from this browser" and make it again.
7. **Tab 4:** `https://erw-flame.vercel.app/internal/research`. **Tab 5:** `https://erw-flame.vercel.app/ask`. Ask the first example once that morning, so the figure and the wait are known before the room sees them.
8. **Two glances that say production is the build that was walked:** the CO2 row of tab 1 reads 4,721 t, and on Decisions the second worked record's question reads "The wholesale cost of energy ...".

## The path

### 1. The decision (0:00 to 1:15)

- **Tab 1.** Nothing to click. At 1440 px the sentence and the three cards are on the first screen; scroll to "Is it worth building?" and the table "Scenarios A and B".
- **The screen prints:** the sentence above; three cards, "USD 80.40 per kW" (USD 8.04 million for 100 MW, 4-hour, November 2025 to October 2026), "USD 475,477" (a bad month: December 2024) and "2.58 times"; in the table, NPV at the hurdle rate "USD -58.39 million; USD -583.94 per kW at 12 percent, after federal income tax at 21 percent"; IRR "none: no single rate from -99 to 1,000 percent sets NPV to zero: 2 rates do (-54.5 and -10.3 percent)".
- **Say:** the answer at last year's prices is no, and a tool that says no is the point. If asked what the return is: "about minus 10 percent a year".
- **Tab 2:** the same battery priced in 2023 reads NPV USD 170.06 million and IRR 45.3 percent. The decision moves by USD 228 million on which years the reader believes, and the page lets the reader choose them (the box "Price years": seventeen choices, each with its own USD per kW).

**The likeliest question: "Can I get this from PUDL, from Grid Status, or from the platform the Accelerator already funds?"** The count is in `difference.md`, sections 1 and 2: of the ERW's 601 public tables, 33 are wholesale prices and congestion and 8 are ancillary service prices; PUDL's pages list none of the 41; Grid Status's pages describe data of the kind 17 of the 33 hold, and a model of a project's revenue was not found on the pages read. Say where they are ahead: Grid Status holds nodal prices at 75,000 points, and this battery is priced at the hub. The page says so itself: "Energy is priced at ERCOT's HB_HUBAVG hub, not the battery's own node".

**Also ready, each seen on the screen:**

- **"Is the model right?"** The page answers first: "this model takes USD 2.14 per kW a month; ERCOT's storage resources were awarded USD 0.37 ... the model is 5.71 times the awards", and "February 2021 (Winter Storm Uri) alone is 57 percent of everything this battery earned in the 106 months held". The ancillary third of the income is an upper bound and is labeled as one. Twenty-five published figures are compared at `/data/methods/battery_earns_algorithm#cross-checks`.
- **"It is December: why do the twelve months end in October?"** The page now says it, under "Is it worth building?": "ERCOT's last twelve months end with October 2026 and stay there for now. The model needs ERCOT's day-ahead ancillary prices, which the warehouse holds to 30 October 2026: ERCOT publishes them on paths its robots file disallows ...". The warehouse does not take what a publisher says not to take, and nothing is estimated in between.
- **"It covered its debt 2.58 times and its NPV is minus USD 58 million: which is it?"** Both: the debt is a fifth of the cost (Lazard's structure for storage, the page's sourced default). Seen in the "Debt share" box: at 41 percent the same year covers 1.26 times, at 50 percent 1.03 times (NPV USD -47.08 million). The after-tax panel prints the life's coverage too: "Coverage, lowest and mean 1.18; 1.83". A lender will see the 1.18: it is year 20, after 2.6 percent a year of degradation.
- **Not to touch:** SPP in the grid list (in review; it opens with a positive NPV, USD 9.46 million, that nobody has checked for the room); the "Financing" boxes past their ends (a debt share of 150 or a negative capital cost is worked at a bound the page does not name, row BW3); "Units" (the pressed button changes no figure on the first screen, row BW5).

**Fallback:** the address reloads the same screen. If the page does not load, the monthly figures are at `https://erw-flame.vercel.app/cost-of-power/battery/months.csv?grid=ercot&dur=4&strat=foresight&mw=100`.

### 2. The same decision after tax (1:15 to 2:30)

- **Tab 1,** "After tax, to an operator's depth (internal view)", with the three inputs typed beforehand.
- **The screen prints:** Credit rate 30.00 percent; Credit USD 333.00; Credit's cash USD 306.36; Depreciable basis USD 943.50; Debt USD 222.00; Equity paid in USD 888.00 (per kW); NPV at 12.00 percent "USD -406.70; USD -40.67 million"; IRR to equity -6.0 percent; Payback year "none in the life"; Loss unused at the end USD 458.35; then each year to year 20, and "NPV and IRR by capital cost, adders and the credit's price" (with both adders at USD 1,110: -202.46 per kW and -1.0 percent).
- **Say:** "A lender wants it after tax, with the investment credit sold at 92 cents. Still no, at last year's prices."
- **The panel now explains its own second NPV:** "Scenario A above, by the page's own conventions: NPV USD -583.94; USD -58.39 million, IRR none ... this panel starts from a standalone project with the 100 percent bonus."

**The likeliest question: "Who checked the tax?"** The method note `docs/methods/battery_after_tax.md` gives each line's section of the statute; the page says "Confirm the project's eligibility, its credit rate and its tax class with counsel before use"; and the year table lets him check a year by hand. Year 1 on the screen: income 80.40, fixed O&M 22.00, interest 17.76, federal depreciation 943.50, federal taxable -902.86. Window 1 did fourteen lines of years 0 and 1 by hand beside the model (`aftertax_read.md` in this folder): every line agrees to the cent.

**Also ready:**

- **"The credit is USD 30.6 million in cash: why is the NPV only USD 17.7 million better?"** Two things changed between the two figures, and the other is who owns the battery. Seen on the screen: with "The owner" set to "a tax-paying owner" the same panel prints "USD -272.72; USD -27.27 million". The laptop's table of 10 December (not redone here): no bonus and no credit, USD -58.39 million for a tax-paying owner and USD -70.82 million standing alone; with 100 percent bonus and the credit at 0.92, USD -27.27 million and USD -40.67 million. The owner is worth USD 13.4 million on this screen, and it is one control.
- **The bounds hold.** A price of 1.5 prints "taken as 1, the most"; -1 "taken as 0, the least"; a year of 1900 prints "To compute: the year construction began"; 2034 gives a credit rate of 22.50 percent and 2040 gives 0.00.
- **A lender's follow-ups, listed in `aftertax_read.md` and not modeled:** the 2025 law's rules on prohibited foreign entities; recapture within five years; the limit on interest deductions; Texas's franchise and property taxes, which are not in the state rate.

**Fallback:** if the panel reads "To compute: ...", one of the three inputs is empty (a reload empties all three): type them again. If it will not compute, stay on step 1's NPV, which is after federal tax at 21 percent already.

### 3. Tons of CO2 on the same decision (2:30 to 3:15)

- **Tab 1,** the table "Scenarios A and B", the row "CO2 avoided, last twelve months" ("metric tons, for 100 MW, 4-hour, at the grid's average rate in each hour; negative: added").
- **The screen prints:** "4,721 t, over 359 of 364 days; left out, no intensity held: 2025-12-02, 2025-12-03, 2025-12-04, 2025-12-05 and 1 more". Under the table: "CO2 method", and "the default case hour by hour, CSV, with a Stata do-file and its Python mirror".
- **Say:** "about 4,700 t a year, at average rates". Not four digits: per MW the discharge displaces 444 t and the charging causes 397 t, so the 47 t left is a small difference of two large figures.

**The likeliest question: "Average or marginal?"** Average, and the row says so in its own label. The method note (`docs/methods/battery_carbon.md`, section 4) says it first: "Marginal rates ... are the measure a decision should rest on. The ERW does not hold them." A published study (WattTime, November 2025, read by the laptop on 10 December) finds the opposite sign at the hourly average rate for a California battery in 2024, and says of that rate that it "is not meant to measure the emissions impact of an intervention". The answer, said without defending the row: "yes, and our note says the same; this is the figure the warehouse can compute from public data today, labeled as average." **Window 1 is building the marginal row today (chain 840). If it has landed, the row beside this one is the answer, and this step is rewritten at the end of this chain's day; if this sentence is still here, it had not landed when this file was last read.**

**Also ready, each cell seen on the screen (100 MW, t a year):**

| | 0.5 cycles | 1 cycle | 1.5 cycles | 2 cycles |
|---|---:|---:|---:|---:|
| ERCOT, 4 hours, 86 percent round trip | 2,537 | 4,721 | 4,158 | 3,987 |
| the same at 89 percent | | 6,141 | | |
| the same at 92 percent | | 7,511 | | |

At one cycle and 86 percent: 2 hours 2,153 t; 8 hours 4,839 t; day-ahead schedule 4,274 t; California (CAISO, 4 hours) 3,437 t over 340 of 364 days. SPP's row reads "not held: not built for this battery".

- **"More cycles, less carbon avoided?"** Yes on this screen (4,721 t at one cycle, 3,987 t at two). A battery run for revenue is not run for carbon: the second cycle is worth its price spread and takes in more carbon than it displaces. The page shows the gap.
- **"Why does 8 hours avoid no more than 4?"** The longer battery moves more energy and gains less on each MWh: it follows the price, not the carbon.
- **"Which file was run?"** The Python file was run and gives the row's figure; the Stata do-file was written and has not been run (Stata is on none of the machines), and says so in its first lines.
- **"PUDL has emissions."** PUDL's pages say the EIA-930 CO2 files "have not (yet) been integrated into PUDL" (`difference.md`, section 4).

**Fallback:** if the row reads "not held", "Price years" is not on the last twelve months, or the grid is not ERCOT or California. If the row is gone, show the method note and say "built this week, in review".

### 4. The decision, written down (3:15 to 4:00)

- **Tab 3,** `/internal/decisions`, with the record made beforehand. Scroll past the box at the top to the record.
- **The screen prints,** under "Made in this browser": "A 100 MW, 4-hour battery at ERCOT, HB_HUBAVG: scenario A or scenario B? (B: round-trip efficiency 92 percent against 86.)", A -USD 58,393,606 "over the life, 20 years" and 4,721 t CO2 "over the twelve months"; B -USD 56,730,963 and 7,511 t CO2; B less A +USD 1,662,644 and +2,790 t CO2, "Modeled. A difference, not a saving."; the tables read, each with publisher, license and read time; "Copy the citation line".
- **Then "Worked records", the first:** "Where does a 100 MW, 2-hour battery in Texas earn more after tax, and what does each do to CO2?" with the figures of the table at the top of this file, and under each option "CO2 if the charge left at a day's end were counted: 680 t" (West) and "501 t" (Houston).
- **Say:** "Megawatts, a place, dollars, and the carbon difference against the alternative, with its sources and its date. West is the better of two that do not clear the hurdle, by USD 4.5 million, and it avoids more carbon on either counting."

**The likeliest question: "Who is this record for?"** A developer or an investor choosing between two places or two structures. The only count that exists is the page's own, of four worked examples the ERW made itself and whatever was made in this browser; no record made by a user is counted anywhere, so state none. A record is kept in one browser and sent nowhere: what can be sent is its citation line or the battery tab's address.

**Also ready:**

- **The box at the top lists "B less A in tons" with signs that mean opposite things** (row BW2): "+2,790 t CO2" is a battery whose option B avoids more, and "+508,296 t CO2" is a load whose option B emits more. Do not read the list out; give each difference in words.
- **Give the direction between the two hubs, not a ratio.** 2,473 t against 791 t is a ratio of two small differences of large figures, and its size turns on how energy still stored at midnight is counted; the record prints both countings (680 t against 501 t), and West avoids more on either.
- **Record 2 (a 300 MW flat load, Texas or California):** USD 89,539,548 and 759,364 t against USD 78,066,879 and 344,358 t; B less A -USD 11,472,669 and -415,005 t, over the 8,352 hours held at both grids. "California cheaper than Texas?" "That is wholesale energy alone, and the record says so: delivery and demand charges are in neither figure." This is the firm carbon figure of the page: a flat load times a grid's average rate, with no dispatch model in it.
- **Record 3 (a 50 MW load in California run only in curtailment hours):** USD 13.46 against USD 28.99 per MWh and 76.2 against 128.6 kg per MWh; the row "Not in the dollars" says the idle capacity is not priced. The laptop's caution on its period (row FW33) does not hold as far as this window can see: the curtailment table on the data machine runs to 4 December 2026 07:00 UTC (read 19:35 UTC), past the record's last month. Window 1 confirms it.
- **Record 4 (the same load: join ERCOT, or a simple-cycle gas turbine on site):** B less A +USD 18,048,565 and +508,296 t; with the combined cycle "worked the same way", -USD 16,908,422 and +65,332 t. Neither counts the plant's capital (shown: USD 617,400,000) or the grid's delivery charges.
- **"How long is the wait, then?"** The row "Wait to connect" on records 2 and 4: "not measured here; stated as measured: ERCOT, approximately 220 days ...; Oncor Electric Delivery, 825 days (average) ... 687 days (median)", each with its docket and page. Oncor's is the whole wait; ERCOT's is the delay against the date asked for. Both are statements of 2025.
- **If he reads the list of tables:** `large_load_statements` reads License "internal" and a raw stamp (row BW9): "the statements are the ERW's own reading of public filings; each figure carries its docket". `ercot_all_hub_prices_history` reads "2026-09-26", a stamp behind the table's own rows (the laptop's row FW31): no figure is wrong for it.
- **The citation line** of the record made in item 6 of "Before the meeting" and of worked record 1 can be handed over: record 1's ends with both countings. A record whose two scenarios differ in money only has a clumsy line (row BW4): do not copy that one.

**Fallback:** the battery tab's own "Scenarios A and B" with B set (open "Financing", "Scenario B"): the table shows both columns and "What differs".

### 5. Research answers a question (4:00 to 4:40)

- **Tab 4,** `/internal/research` ("Research by question (internal)"). Type nothing. Scroll to "10 questions, answered" and stop on the second card.
- **The screen prints:** "WHERE A TEXAS 2-HOUR BATTERY EARNS HALF ITS REVENUE"; the sentence of the table at the top; one chart; three boxes ("of: 730 hours, half in: 178 hours"; "dearest hour: USD 1,588.81 per MWh, the half's cheapest: USD 88.20 per MWh"; "month: May, share of the half: 17.0%"); the paragraph; "The Python file, run on the CSV, reprinted all 6 numbers of the card. Stata: not run here"; the files "data (CSV)", "Python", "Stata do-file".
- **Say:** "Half the year's pay in a quarter of the hours, most often the hour starting 19:00. That is why the battery of the first tab lives or dies on a few evenings, and why the price year turned the answer. No model wrote this card: it is computed from the table, and the file under it reproduces the number."
- **The chart's bottom axis cannot be read** (row BW1; seen at both widths: after "1 18 36 54 72 90" the labels run into one string of digits to 730, and the axis has no title). Say it before he looks: "Along the bottom are the battery's 730 discharge hours of 2025, from the dearest to the cheapest; the curve is the share of the year's pay they add up to. It crosses half at hour 178." The three boxes under the chart carry the numbers. The gas storage and nuclear outage cards have the same fault; the other seven charts read well.

**The likeliest question: "Is that a model answering?"** No. The page's first paragraph ends "No model writes any of it." The engine matches a question's words to one of ten answers, each a file someone wrote, computes from the tables and runs a second file to check its own numbers. For trust that is stronger than a chat box; for breadth it is ten questions, and the page says so in its heading. If he asks his own question: "It answers ten today and refuses the rest; here is what a refusal looks like", and scroll to "Two refusals" at the foot (New York's waits, refused by the license; hydrogen in Europe in 2030, refused because no table holds it).

**Also ready:**

- **"Is this only Texas batteries?"** Scroll on: gas in storage (3,834 billion cubic feet in the week of 2026-11-27), crude by state, nuclear outages, California's carbon allowance (USD 32.88 per ton at the 2026-11 auction), data center construction (USD 63.0 billion in the twelve months to 2026-08). Do not dwell on the nuclear card: its year ends on 21 October 2026, as its own sentence says (the laptop's row FW32).
- **This card is not the battery tab's revenue,** and says so: a 2-hour battery paid for its two dearest hours a day at ERCOT's bus average (HB_BUSAVG), no charging cost counted. Its dollars will not match step 1's and should not.
- **The fifth card's source lines are exact now** ("public for the rows read (CAISO, SPP); the table also holds ISO-NE, MISO, NYISO under a license the ERW does not have, not read here"), and can be read out as the license rule of the whole warehouse. One stamp on it is stale ("read 2026-09-26" beside hours of December, the laptop's row FV14).
- **Each card prints its question three times** in its first lines (row BW8); "You asked" stands on cards the builders asked.

**Do not type in the box.** A typed question goes to a queue that the data machine's worker reads once a minute. The worker was restarted on the landed code at 16:52 UTC on 10 December, and no typed question has been tried on production since. The stored cards make the point at once.

**Fallback:** `https://erw-flame.vercel.app/research`, the card "WHERE A BATTERY'S DAY SWINGS MOST" (seen on the build's page; choose it beforehand, since the page opens on the day's finding, which on 10 December is the United States' share of world oil production).

### 6. Ask (4:40 to 5:00)

- **Tab 5,** `/ask`. Press the first example, "How many megawatts of large loads, such as datacenters, had ERCOT approved to energize as of its June 2026 status report?", then "Ask".
- **While it works** the button reads "Reading the tables" and a line says "An answer takes several queries, up to two minutes." On the build the answer came in 15 seconds (one run, 19:22 UTC on 10 December, seven model calls, USD 0.21).
- **The screen prints:** "Answered from the warehouse"; "As of ERCOT's June 2026 Large Load Interconnection Status Update (dated 19 June 2026), 8,927 MW of large loads, such as datacenters, were approved to energize (ercot_large_load_status, source table). That is down from 9,062 MW in the 21 May 2026 update."; then a table: `ercot_large_load_status`, ERCOT, 5 December 2026. The model's wording can differ from run to run; the figure is the table's.
- **Twenty seconds hold fifteen.** Press "Ask" and say the next sentence while it reads. If the morning's try took longer, press it as the first act of the five minutes and come back.

**The likeliest question: "How do I know it did not make the number up?"** Every number in an answer must appear in a result of a query made for it, or it is not shown (`ARCHITECTURE.md`, section 1). **The query is not on the screen: it is in the two small "i" marks.** The one beside "Answered from the warehouse" gives the count of queries, the model and the seconds; the one beside the table's name gives what was read from it. Point at them; the earlier version of this file said the page shows the query, and it shows it only there.

**Also ready:**

- **Do not call it "the latest".** The table ends at ERCOT's report of 19 June 2026 (window 2's row 59 for window 1, still open): "the warehouse holds ERCOT's reports to 19 June".
- **The same 8,927 MW is on Research's fourth card,** computed with no model: two tools, one number.
- **Do not press the second example** ("By Berkeley Lab's count ..."): the table behind it differs from Berkeley Lab's own (48.70 against 48.05 months for ERCOT in 2025; window 2's row 58 for window 1, still open).

**Fallback:** the stored answer already on the page ("An answer this box gave on 19 October 2026, stored as given"), which shows a figure, its table and its query without asking anything. The table it cites, `cost_of_power_monthly`, has been held since 21 October: if he asks to download it, not yet.

## What not to click on Friday

- **"Price years" on tab 1, and a reload of tab 1** (the top of this file).
- **Thesis Builder** (`/thesis`): its three "Finished reports" (none has cleared the bar of 7 of 10 from two readers; the line for it is in `docs/reviews/review-2026-12-10-day-window2.md`), "Run" (it spends and takes minutes), and the "Runs" table at its foot.
- **Either Research box** (step 5), and the "Ask for an analysis" box on `/research`, which takes a request that nothing answers.
- **Ask's second example** (step 6).
- **SPP on the battery tab,** and the "Financing" boxes past their ends (step 1).
- **"Record this comparison" twice** (step 4), and the citation line of a record that differs in money only.
- **A ratio of two carbon figures** anywhere: say the tons, "at average rates", and between record 1's hubs the direction.
- **The generator tab's CO2 row beside the battery's:** the two rows describe the same kind of figure in different words (the laptop's row FW18, open; the verb is Samuel's).

## On frozen reviewer pages: after 20 December

Nothing was changed, and no machine changes these files before the freeze ends (`scripts/scv_freeze.py files`; the rows are in `docs/state/after_freeze.md`).

| Where | What the page shows | Why |
|---|---|---|
| `/internal/research`, the chart of three cards (drawn by the frozen finding card, row AF4) | a bottom axis of digits run together, no axis title, no mark at the half | the module hands the card a title and a mark it does not draw; fewer points from the module is the mend outside the freeze (row BW1) |
| `/ask`, the second example (`site/lib/chat/starters.ts`) | "By Berkeley Lab's count ..." | the figure it returns is the ERW's own median, not Berkeley Lab's table |
| `/ask`, the stored answer (`site/app/ask/StoredAnswer.tsx`) | an answer of 19 October citing `cost_of_power_monthly` | the table has been held since 21 October |
| `/ask`, the answer's query | in two hover marks only | a reader who does not hover sees a table name and a date, not the query |
| `/thesis`, "Finished reports" and the "Runs" table (`site/app/thesis/page.tsx`) | three reports of 5 and 6 December; "Companies 0" and "PitchBook pending" on most rows | none cleared the bar (rows AF1 and AF2) |

## A second listener: an investor who asks who pays

The laptop's read of 10 December, kept in short; the answers are Samuel's and no machine writes them.

- **What the repository records:** "No customers, no revenue, no service level" (`docs/positioning.md`, section 7). The path cannot show a payer; it shows a decision someone pays for elsewhere today.
- **For this listener, start on tab 2:** the swing of USD 228 million between two price years, then the no. Step 3 becomes one sentence unless they ask. End on the battery tab, not on Ask: the decision is the product, and the chat box is the part most like everyone else's (Grid Status's pages describe an MCP server and PUDL's an agent skill, `difference.md`, sections 2 and 6).
- **"The model takes 5.71 times what ERCOT's storage was awarded"** will be heard as: about a quarter of the income may not be there. The energy part stands on prices alone; the ancillary part is an upper bound, labeled as one.
- **The count on Decisions is the ERW's own worked examples,** not traction: say "four worked examples" before the number is read.
- **Research is ten questions with no model, and an eleventh is another file to write and check.** "Ask answers anything from the tables with a model and shows its query; Research answers ten questions with no model and gives you the files."
- **The questions only Samuel can answer:** who the first ten users are; what one of them pays today for the same answer; whether the payer is the developer, the lender or the offtaker.
