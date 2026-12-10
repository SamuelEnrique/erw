# For Samuel: the difference from PUDL, and the Friday walk (the portable laptop, chain 830)

Energy Research Warehouse (ERW). Kept current through the night; newest state first. Session 15400, begun 08:26 UTC on 10 December 2026 (00:26 PST). Step by step: `docs/state/progress_c830.md`.

## In six lines (11:53 UTC)

1. **What is on the site's main line now:** window 1's first landing (11:40 UTC), the carbon row and the Decisions page as they stood before tonight's mends. The CO2 row prints 4,502 t; the mended one prints 4,721 t. That one figure tells you which state you are looking at.
2. **What to open on Friday:** [`friday.md`](friday.md). Its first screen is the five minutes, what main prints now, five things not to do and a sentence for each record if it is pointed at.
3. **The rows:** 39 with the other windows (27 for window 1, 12 for window 2). 30 are mended on their branches, none of those mends has landed, 9 are open: FW13, FW18, FW24, FW25, FW26, FW27 (window 1); FV1 and FV4 (after 20 December), FV3 (window 2's one statement for you).
4. **Yours to decide:** the five questions at the foot of this page, the IRR ruling window 1 left for you (in the list of rows), and window 2's three questions in its `window2.md`.
5. **What the laptop did not do:** see any of tonight's new pages in a browser (it has had 650 to 1,350 MB free since 09:59 UTC; a build needs 2,000), or finish the whole test suite (stopped for memory at 09:39 UTC and not started again). Everything it reports was read from code and data, run through the branches' own scripts, or counted again from the live set.
6. **What it found right is said as plainly as what it found wrong:** the CO2 row by two routes, three worked records' tons and sums, the fourth record's three outside sources read at EIA, ten Research answers against their own rows, and steps 1, 2 and 6 from the live set.

## Where it stands (11:43 UTC)

- **Parts A and C are done. Part B is written for all six steps of the path; its browser reads still wait. Part D goes on.**
- **At 11:20 UTC: 29 of the 35 rows are mended on the two branches, 6 are open, none has landed.** (At 11:36 UTC a thirty-sixth row, FW24, low: 7 open.) Between 11:08 and 11:18 window 1 answered FW21 and FW22 and added a fourth worked record; window 2 mended FV2 and FV5 to FV11. The lines below were written earlier in the night and keep their times; where one says a row is open, the list of rows further down is the current one. Three things changed for the room: (1) worked record 1 now prints its tons both ways (2,473 t against 791 t, and 680 t against 501 t with the charge left at midnight counted), so "West avoids more on either counting" is what the screen shows; (2) the IRR on the first screen reads "none" again, as production does; (3) Research's fifth card can now be stopped on, and the wrong cards for a typed question are refusals (the path still types nothing). One new row: the fourth worked record's answer turns on which gas plant is chosen (FW23), and `friday.md` has the sentence that gives both.
- **Window 1's first landing reached main at 11:40 UTC, and it is the state before tonight's mends** (`task/c820-AB`: the carbon row and the Decisions page; read by the laptop from main's own files at 11:43 UTC). On main now: the CO2 row prints 4,502 t (4,721 t after the mends); half a cycle a day prints -1,108 t (row FW16); worked record 1 prints 637 t against 501 t; the Decisions page's count adds megawatts and tons across records (869 MW, 448,220 t: row FW11); no fourth record; no Research page. **So the laptop's rows FW8 to FW16 are on the page you would open today, and their mends are one landing away** (`wip/c820-gateC`, with window 2's branch asked for at 11:30). `friday.md` opens with what to say in either state; the glance is the CO2 row. Of the 39 rows (FW27 at 12:01 UTC): 30 mended on the branches (FW23 since 11:31), 9 open, none of the mends landed.
- **The landing is being put together (11:32 UTC).** Window 1's gate branch (`wip/c820-gateC`) holds its own work with every mend, the laptop's own-file check for the `erw` package (row 77) and main. Window 2 asked for its branch at 11:30 UTC (its row 60), which step 5 needs. The laptop merged the two locally with main: no conflict, fourteen test files that touch them pass (193 passed, 1 skipped, 11:31 UTC), no frozen file changed. The whole suite, the site build and the snapshot of the live pages are window 1's. Nothing has landed yet.
- **[`friday.md`](friday.md) now opens with the five minutes on one screen:** six rows (time, address, what to do, the figure, what it needs), five things not to do, and the fallback for each branch that has not landed. If you read one thing, read that table.
- **All six steps of [`friday.md`](friday.md) have an address, a click, a figure and a fallback.** Steps 1, 2 and 6 run on production today. Steps 3, 4 and 5 need two branches landed by window 1: its own `wip/c820f-curtail` (at `b10228cbc` it holds the carbon row, the Decisions page and tonight's mends; the two earlier branches are inside it) and window 2's `wip/c825`. Neither changes a file of the freeze's list (checked again at 10:49 UTC on the new heads).
- **Window 1 mended eight of the laptop's rows on its branch between 10:36 and 10:39 UTC (FW8 to FW12 and FW14 to FW16; not landed), and two figures of the path changed with them.** The CO2 row reads 4,721 t where it read 4,502 t (the energy left stored at midnight is no longer counted twice). Worked record 1 reads West 2,473 t against Houston 791 t where it read 637 t against 501 t. The laptop re-ran the branch's replication and its printout and got both; window 1's tests for the mends pass on a local merge. `friday.md` carries the new figures and keeps the old ones for the case that an earlier head lands: **one glance tells which, the CO2 row (4,721 t: mended; 4,502 t: not).**
- **What to carry into the room, in one breath (rewritten at 10:45 UTC):** in step 4 make the record beforehand; West is better than Houston by USD 4.5 million and avoids more carbon at average rates: **give the direction of the carbon difference and not its size** (the screen prints 2,473 t against 791 t; it is 136 t apart if the charge still stored at midnight is counted and 1,682 t if it is not, and West's model battery ends its days holding 9 percent of its charge for a reason nobody has written down: row FW21, found at 10:54 UTC after the laptop had itself written "about 1,700 t more" at 10:45). In step 5 show the stored second card and type nothing; stay off the fifth card. (Until 10:45 this line said the two hubs' carbon was about the same; from 10:45 to 10:54 it gave a size. Each was the figure of its hour. The direction is what holds under both.)
- **By 10:58 UTC window 1 had mended ten more (FW1 to FW7, FW17, FW19, FW20): 18 of its 22 rows are mended on its branch, none landed.** Step 2's figures are the same on the mended panel (run through the branch's own library). One mend changes the path's first screen: the default scenario's IRR reads "more than one" (-54.5 and -10.3 percent) where production reads "none" (row FW22). **The sentence for either: "about minus 10 percent a year: USD 888 per kW of equity in, USD 482 out over twenty years."**
- **39 rows are with the other windows** (27 for window 1, 12 for window 2; the thirty-ninth, FW27, at 12:01 UTC; the thirty-eighth, FW26, at 11:56 UTC; the thirty-seventh, FW25, at 11:46 UTC; the thirty-sixth, FW24, at 11:36 UTC). Landed so far: the carbon row and the Decisions page themselves (window 1's first landing, 11:40 UTC), and none of the mends; 29 are mended on the two branches; 6 are open (11:20 UTC; 19 and 16 at 11:13). Open first, below. **The row that blocked step 5's landing is mended:** window 2's branch failed one test of the gate from 10:38 UTC (FV12), window 2 added the line at 11:07, and both windows' newest heads merged locally with main pass the eleven test files that touch them (111 passed, 11:08 UTC).
- **Window 2's Research page holds ten stored answers since 11:03 UTC** (five more: gas in storage, crude by state, nuclear outages, California's allowance price, data center construction). The laptop recounted each new sentence from the card's own rows: all come back. The second card is still the one the path shows. Typing is still out: "Which state produces the most crude oil?" gets the card about New Mexico's growth (FV7).
- **No Thesis Builder report cleared the bar tonight** (window 2, 11:04 UTC: nine tries, the best 6 and 6; the tries and their eighteen verdicts are kept for you in `docs/state/c825/reports` on its branch). The path never opened one.
- **Friday's figures will not move under you (found at 10:31 UTC).** The battery tab's ERCOT months are November 2025 to October 2026 and cannot roll before Friday: ERCOT's ancillary prices end on 30 October under your ruling of 6 November, so November has no row. Steps 1 to 4 stand as written. `friday.md` had warned that the CO2 row could turn to "not held" overnight; for ERCOT it cannot, and that warning is corrected with its time. The other side of it: someone may ask why "the last twelve months" end in October, the page does not say (FW19), and step 1 now has the sentence.
- **Three of window 2's five stored Research answers were recomputed on the laptop from the live set (read only) and agree to the last digit.** Window 1's new Texas-by-zone file was re-added and is right in every sum. The laptop reports what is right as well as what is not.
- **One correction of the laptop's own:** from 09:53 to 10:14 `friday.md` advised quoting the half-cycle CO2 figure as proof that a battery can add carbon. That sign comes from the model's day boundary (FW16). The advice is taken out. **A second, at 10:45:** `friday.md` said "do not say West avoids more carbon" (136 t between the hubs). After the mend of that same day boundary the two hubs differ by 1,682 t, and at 10:45 the laptop wrote "West avoids about 1,700 t a year more". **A third, at 10:54:** it checked that figure before the night ended and found that nearly all of it is the day-end rule acting on one hub (row FW21). The advice that stands is the one that was true all night: West avoids more, and the size is not to be quoted. (The day-end rule is what the laptop's own row FW16 asked window 1 for, and window 1 built it as asked within the hour. FW21 is the laptop finding where its own request reaches further than it saw, not a fault in window 1's mend.)
- **Not yet seen in a browser by the laptop:** the CO2 row, the Decisions page, the Research page, Ask's own controls, the battery tab at 1440 and 1920 px. The laptop has had 650 to 900 MB free since 09:59 UTC (your own applications; nothing of this chain's is running); a build needs 2 GB and a browser 1.5. It closes nothing it did not start. (Read at 10:33 UTC: Chrome holds the most, 51 processes and 3.7 GB resident, and the machine has 37 GB committed against a limit of 43; closing Chrome's windows would likely be enough.) The commands that finish the reads are in the note (`docs/state/note_2026-12-10_portable_c830.md`).
- **The whole test suite did not finish on the laptop** (stopped by Claude Code for low memory at 09:39 UTC, 42 of 43 ended processes OK) and was not started again. Window 1's gate runs it in full when it lands `wip/c830-own-file`.

## Where it stood (09:50 UTC, with lines added until 10:21)

- **Parts A and C are done; part B is written for everything that exists; part D goes on.**
- **Part C: the `erw` package now checks a reader's own file on the reader's machine and sends it nowhere** (`erw.check_file`, branch `wip/c830-own-file`, row 77 of the laptop's landing file for window 1). Its 45 tests pass, one of which fails if a socket opens. (At 09:59 UTC a second commit: tried on sixteen made-up files of the kind a spreadsheet writes, the check misread one with a decimal comma on every row; it now refuses that file and says what to write.) **The whole test suite did not finish on the laptop:** Claude Code stopped it for low memory with 43 of 73 processes ended, 42 of them OK; the one that was not is the laptop's own (Windows blocks a map library's file here), not the branch. It was not started again; window 1's gate runs it in full when it lands the branch.
- **Part B: window 1's Decisions page reached its branch at 09:38 UTC** and is read: step 4 of [`friday.md`](friday.md) now has its address, its click and record 1's figures, and four more rows went to window 1 (FW10 to FW13, below). **Not yet seen in a browser by the laptop:** the CO2 row, the Decisions page, Ask's own controls, the battery tab at 1440 px. The laptop has had 1.3 to 1.7 GB free since 09:42 and a build needs 2; it does not close anything it did not start. Window 2's typed Research page is not pushed yet.
- **Windows 1 and 2 have 27 rows from the walk** (16 and 11, as of 10:21 UTC). Mended so far: none.
- **Three of window 2's five stored Research answers were recomputed on the laptop from the live set (read only) and agree to the last digit** (the evening premium, curtailment, large loads). The one `friday.md` shows, the second, could not be checked here.
- **Since 10:13 UTC window 2's Research page is on its branch with five stored answers,** and step 5 of `friday.md` has its address and its figure: on Friday show the stored second card (half of a 2-hour Texas battery's discharge revenue in 2025 came in 178 of its 730 discharge hours) and type nothing. A typed question waits on the data machine's worker, which must be restarted after the landing before it can answer (FV10).
- **Since 10:00 UTC all six steps of the path are written.** Window 2's Research engine reached its branch; step 5 of [`friday.md`](friday.md) lists the five questions it answers. **The one thing to carry into the room from it: type one of the five as written and do not hand over the keyboard.** The engine matches a question by its words, so "How long do data centers wait to connect in Virginia?" gets a confident card about Texas (FV7, below).

## Where it stood (09:19 UTC)

- **Part A is done:** the count, the one screen, and the two new sections of `docs/positioning.md`.
- **Part B (the Friday walk): walked for everything that exists,** eleven fault rows written for windows 1 and 2, and [`friday.md`](friday.md) written. Still to see in a browser: window 1's CO2 row (the laptop is short of memory for a second build just now), and the two pages not pushed yet (Decisions, Research's typed question).
- **Part C (a reader's own file): the code and its 43 tests are on the branch `wip/c830-own-file`.** The whole suite is still to run before the row for window 1.
- **Part D, first step, done (09:26 UTC):** the same count beside Electricity Maps and EIA's Hourly Electric Grid Monitor, in `difference.md`, section 7. **35 of the ERW's 601 public tables are EIA-930 itself, 42.9 percent of its rows,** and 26 more are computed from it: for demand, generation and interchange in the Lower 48 the federal monitor already gives everything the ERW holds, sooner. Electricity Maps is ahead on world coverage, forecasts and a published carbon method. What the ERW adds beside both is prices, queues and rules joined to those hours. 424 of the 601 tables were found beside none of the four projects read.
- The laptop began on battery at 17 percent; it has been on AC since about 08:38 UTC.

## The three counts, and the file that recounts them

Recount: `python docs/reviews/accelerator-2026-12-10/build_difference.py --check` (exit 0 when `difference.csv` and `difference_totals.md` still agree with `warehouse/metadata/coverage.csv`).

1. **506 of the ERW's 601 public tables come from sources PUDL's pages do not list** (84 percent of tables, 52 percent of rows). PUDL lists the source of 67, part of 23, and names 5 as wanted or not yet integrated. For the United States alone: 379 of 474 not listed.
2. **464 of 601 were found on neither PUDL's nor Grid Status's pages.** Among them all 12 large-load rule and tariff tables, all 14 policy, alert and event tables, and the 11 tables behind the revenue and cost models.
3. **The reverse: 55 ERW tables, a third of the ERW's public rows, repeat federal forms PUDL already holds,** with more years and better linking. Of PUDL's 23 sources the ERW publishes nothing from 12.

## The five sentences

1. "PUDL is the open record of the federal forms, and where we repeat it we should read it: that is 55 of our tables and a third of our rows."
2. "Four of five of our public tables, 506 of 601, come from sources PUDL's pages do not list; they are the market and the rules around it, not the forms."
3. "None of our 33 price and congestion tables, 8 ancillary service tables or 15 queue tables comes from a source PUDL lists; Grid Status covers much of that ground, faster and at the node."
4. "On neither's pages did we find what a large load is asked to sign: 12 tables of large-load rules and tariffs, read filing by filing."
5. "The tables are there to end in a decision: 11 tables behind what a battery or a generator earns and what a datacenter pays, with no counterpart found on either's pages. What we do not have yet is PUDL's strength: a released version of the whole warehouse that anyone can cite; one starter table is released."

Each with its count: `difference.md`, section 5.

## Where a neighbor is ahead (say it before they do)

- **PUDL: a release a paper can cite** (a DOI for each stable release, of everything it holds). The ERW's released version (v1.0) holds one starter table; the rest of the warehouse is in no released version. This is the weakest row of the comparison. (Corrected at 08:47 UTC: the first writing said "no released version", from `docs/platform-tools.md`, tool 19, which is behind `package/README.md`.)
- **PUDL: the forms in depth.** 2001 to 2025 for EIA-860 and 861, CEMS from 1995, FERC Form 1, the Electric Quarterly Reports in the open. The ERW's EIA-860 is a snapshot and its monthly EIA-923 is 2025 alone.
- **PUDL: users and funders it can name.** The ERW can name none.
- **Grid Status: the node, the minute, nine grid operators, an API and since 23 November an MCP server.**
- **CommonGrid: an editable, citable registry under an open license,** with rates, programs and substations the ERW does not hold.
- **The Stanford platform's stated plan** includes outages with unserved energy and equity by demographics. The ERW has neither.

## Three things to know before Friday

- **The Stanford platform's public page names no data source.** That it draws on PUDL was not found on any page read, so no document here says it. If you say it on Friday, it is from your own conversation.
- **PUDL's release note of 8 December says:** "Due to reduced funding, 2027 will return to quarterly releases only." It is on their public page; how to use it is yours to judge.
- **One clean technical difference to offer:** PUDL's own EIA-930 page says EIA's hourly CO2 estimates "have not (yet) been integrated into PUDL". The ERW holds them from July 2018 and computes hourly carbon intensity from them.

## Two things that can break Friday with nobody touching a page

- **Ask's monthly ceiling.** The question tools stop at USD 30 of model spend a month and answer "with a plain message" until the month turns. December stood at USD 16.16 on 10 December, nearly all from evaluation runs of 4 to 6 December (one was USD 10.49 in a day). Two more runs of that size before Friday and Ask does not answer in the room. Read `/internal/ask` on Friday morning; no window should run the Ask evaluation before the meeting unless you say so.
- **The new CO2 row.** It shows a figure only while its file covers the page's twelve months, and the daily run does not rebuild the file (FW8). Look at the row on Friday morning. (Corrected at 10:31 UTC: this cannot happen for ERCOT before Friday, because its months cannot roll; see "Friday's figures will not move under you" at the top. One thing can break Friday unattended, not two.)

## All 39 rows (as of 12:01 UTC): 9 open (two of them for after 20 December), 30 mended on the two windows' branches (one in part), none landed

One line each; the detail is in the list under this one and in the two windows' files. "W1" is window 1, "W2" window 2. This list was regrouped at 11:04 UTC and again at 11:20 UTC, after both windows answered most of what was open: the open ones come first.

**Nothing open blocks a landing as of 11:20 UTC.** Both windows' newest heads merged locally with main pass thirteen test files that touch them (177 passed, 1 skipped, 11:18 UTC); neither changes a frozen file. The whole suite and the site build are the gate's.

**Open, on the path, and what `friday.md` does about each:**

1. **FW23 (W1): mended on window 1's branch at 11:31 UTC, read by the laptop at 11:52 UTC (the record now gives both plants, with the laptop's own sums to the ton; Texas's capital; 627 MW; the shared load counted once). As found:** Window 1's new fourth worked record (a 300 MW Texas load on the grid against its own gas plant) shows one plant's result, and the sign of the dollars turns on the plant.** With EIA's simple-cycle turbine the grid's energy is cheaper by USD 18.0 million a year; with EIA's combined cycle, from the same table, the plant's is cheaper by USD 16.9 million (the laptop's sum), and the carbon gap falls from 508,000 t to 65,000 t. Every figure on the record is EIA's (the laptop read the table) except one: "1,227 MW a unit" should be 627. The path shows record 1; `friday.md` has the sentence if record 4 is pointed at.
2. **FW13 (W1). Record 1's NPV is a third convention beside the tab's two.** The join between the tab's two is mended (FW1, below); the record's still has no line. The sentence is in step 4.
3. **FV1 (W2), after 20 December. Thesis Builder's "Finished reports" are not finished.** Not opened. None of the three topics cleared the bar (nine tries, best 6 and 6). The list is in a frozen file (`site/lib/thesis/showcase.ts`), so window 2 has written the change for 21 December (its `docs/state/after_freeze.md`, AF1, read at 11:23 UTC).

2a. **FW25 (W1), found at 11:46 UTC; on main now. Worked record 2 answers "the cost of power" for a 300 MW load with wholesale energy dollars, and California comes out USD 11.5 million a year cheaper than Texas.** The record says "wholesale" and does not say that delivery and demand charges are in neither figure; record 4 says it for the same Texas load, and the ERW's own datacenter page holds Texas's delivery charges and none for California. `friday.md` has the sentence.
3a. **FW24 (W1), found at 11:36 UTC, low. Worked record 3 (the 50 MW load in California that runs in curtailment hours) gives a saving in energy dollars and does not say the load is 50 MW of plant doing what 19 MW does flat** (38 percent of the hours); its flat option reads "8,016 of 8,016" hours over means of 7,656. Its sums come back and both options count the same hours. `friday.md` has the sentence if it is pointed at.

**Open, off the path:**

4. **FW18 (W1). The two tabs name one carbon figure two ways.** Which words is yours.
5. **FV3 (W2). Thesis Builder's runs list: 70 rows, six failed, one "Running" since 4 December.** Window 2 has put the one statement that closes that run to you as its own question 1 (default: no write).
6. **FV4 (W2), after 20 December. "Companies 0" and "PitchBook pending" on 55 of 70 runs** (a frozen file; window 2's AF2).

**One ruling window 1 left for you (under FW22, not a sixth question: the list below is full at five).** At the defaults two rates set the battery's NPV to zero, -54.5 and -10.3 percent. Window 1's head prints "none", as production does, and names both rates in the note. Printing the greater one (-10.3 percent) as the IRR is the other choice. With no word from you, "none" stands; `friday.md` has the sentence for the room either way.

**Mended on window 1's branch `wip/c820f-curtail` (head `7d6e6ef56`, 11:15 UTC), waiting to land. They stay listed until they do:**

- **Mended 10:36 to 10:39 UTC; the laptop re-ran the figures (the replication, the records' printout, its own recount) and the branch's tests:**
  - **FW16.** The charge still stored at a day's end is left out of the tons: the CO2 row reads 4,721 t (was 4,502), and half a cycle a day no longer reads as carbon added.
  - **FW11.** The count on the Decisions page: option A's megawatts, tons by record, never added (was 869 MW and 448,220 t). With the fourth record it reads 750 MW, one load in it twice (FW23, above).
  - **FW10.** Both records' tons over the days or hours held at both options. Record 2 counted again by the laptop from the live set: right to the third decimal.
  - **FW15, FW14, FW12.** Each figure's span beside it; "the same dispatch in A and B" in place of "0 t"; the license cell says which rows are public.
  - **FW8, FW9.** The carbon file is rebuilt by the data machine's daily step; a grid with no case says so in the row.
- **Mended 10:44 to 10:58 UTC; read by the laptop in the code, step 2 run through the branch's own library (same figures), tests pass:**
  - **FW1.** The after-tax panel now prints the page's own NPV beside its own, with the settings that join them.
  - **FW2, FW3, FW5, FW6.** The credit's price stops at USD 1.00; a typed value outside its bounds says "taken as ..."; the fieldsets shrink at 1280 px; no "-0.00" or "1 years".
  - **FW4.** IRR says "more than one" with the rates in the note, or that no equity is paid in.
  - **FW7, FW17, FW19, FW20.** The validator blocks a header that names a column twice; the unsourced line is out of the curtailment note; the battery tab says why ERCOT's months stop at October; the worked records date their months from the file's build. Read as commits, not run here.
- **Mended 11:12 to 11:15 UTC; the record's printout run by the laptop, the note read:**
  - **FW22.** The default scenario's IRR reads "none" again, as production does; the note names the two rates. The choice of printing one is left for you (above).
  - **FW21.** Record 1 prints its tons both ways (2,473 t against 791 t with the day-end rule; 680 t against 501 t with the left charge counted), and the note says what the leftover is by hub: all reserve backing at Houston and the hub average; at West 68 percent reserve backing, 27 percent charge bought at negative prices, 5 percent neither. Window 1's reading corrects the laptop's own test, which looked at the hub average and found nothing. Not recounted by the laptop (the hourly solution is not on it). West avoids more on either counting.

**Mended on window 2's branch `wip/c825` (head `698d7f62c`, 11:18 UTC), waiting to land:**

- **FV12 (11:07).** The Research page is listed in the test that lists the server files reading the disk.
- **FV7 and FV8 (11:11), tried by the laptop on the engine's own matching rule.** Of forty-two questions tried, the wrong cards are now refusals (another place, another measure, a held grid's city, PJM, Europe). Four still get a card for something else, all of one kind ("Which state produces the most crude oil?" gets the state that grew most); each card now says which question it answers. The path still types nothing.
- **FV9 and FV11 (11:11), read in the rebuilt answers.** The cards name ERCOT's bus average; the fifth card's source line says which rows were read and that the held grids' were not. It is now a line worth showing.
- **FV10 (11:11), in part, by window 2's own word.** The page says a typed question is taken within about a minute. The worker's restart after the landing is still a step somebody has to do.
- **FV5, FV6 (11:15) and FV2 (11:18), read as commits.** The two curtailment findings name each other; "FIVE GRIDS" is out of the title; a percent against a year more than ten years back no longer leads a report. The stored cards and reports keep their words until their next run.

**FW26 (W1), found at 11:56 UTC; low, off the path:** a browser store that holds one entry of another shape (an `id` and no options) takes the whole Decisions page to the framework's error screen, the worked records and the remove button with it. Tonight's button cannot make such an entry; it becomes real when the record's shape next changes under the same key. Run in node on the branch's own functions, not seen in a browser.

**FW27 (W1), found at 12:01 UTC; low:** the line "Copy the citation line" puts on the clipboard carries, for worked record 1, one counting of the carbon alone (-1,682 t; the other, -179 t, is on the page and not in the line); every line says its span twice; and "ERCO" and "CISO" (EIA's codes) stand unexplained beside "ERCOT". `friday.md` says not to hand that line over.

That is 39 rows: 27 for window 1 (21 mended on its branch, 6 open: FW13, FW18, FW24, FW25, FW26, FW27) and 12 for window 2 (9 mended on its branch, 3 open: FV1, FV3, FV4).

## The faults as they were found, with their detail

The numbers in this list are the order of finding, not of weight; the list above is the order to read. Walked on a local build of main on 10 December (09:02 to 09:11 UTC), the internal view. Each is a row for the window that owns the page; the laptop changed nothing. **Mended so far: none** (written 09:19 UTC; this line is kept current).

1. **Two NPVs for one scenario on the battery tab, and no line joining them** (FW1, window 1). Scenario A reads USD -58.39 million; the after-tax panel under it reads USD -40.67 million. They are one model: with the credit off, a tax-paying owner and no bonus depreciation the panel prints USD -58.39 million to the cent. The page does not say so. Open.
2. **"Credit sold at USD 1.0120 per dollar"** (FW2, window 1): the panel's third table when the credit's price is typed as 0.92. Open.
3. **Thesis Builder's "Finished reports" are not finished** (FV1, window 2): three reports of 5 and 6 December, none over the bar, the first opening with a figure from the reactor table window 2 corrected tonight. Open.
   **And one that is not on main yet, found in the code of window 1's carbon branch (FW8): the new CO2 row goes to "not held" on its own when the page's twelve months roll,** because nothing in the daily run rebuilds the file behind it. Look at the row on Friday morning. Open.
4. **The after-tax panel takes any input** (FW3, window 1): a price of -1 or 1.5, a state rate of 150, a qualified investment of 500 percent (an NPV above zero beside an IRR of -54.5 percent). Open.
5. **IRR "none" for two different cases, and an IRR of 100.6 percent on no equity** (FW4, window 1). Open.
6. **The battery tab is wider than a 1280 px window in the internal view** (FW5, window 1): 1,321 px. Use 1440 px or wider on Friday until it is mended. Open.
7. **Thesis Builder's runs list** (FV3, window 2): 70 rows, six failed, one "Running" since 4 December. Open.
8. **A lead sentence no person would write** (FV2, window 2): "up from 8,749 MW in 1997, a rise of 6,186%". Open.
9. **Small words on the battery tab** (FW6, window 1): "1 years", "-0.00", session numbers shown to a reader. Open.
10. **The validator passes a file whose header names `value` twice** (FW7, window 1), found while writing part C. Open.

**On window 1's Decisions page, read on its branch before it lands (09:49 UTC), worst first:**

11. **The page's count is the figure a reviewer will repeat, and it is not what it sounds like** (FW11): "869 MW across both options of each" counts every project twice, and of "448,220 t CO2 between the options" 98 percent is the gap between Texas's and California's grids for one 300 MW load. The words under it say "not savings". Do not read the line out on Friday. Open.
12. **Record 2's carbon difference is taken over unequal hours** (FW10): Texas over 8,664 hours, California over 8,448, so California's advantage of 440,025 t is overstated by about 9,000 t. Record 3 does it rightly. Open.
13. **"public (license needed)" in one cell of the sources** (FW12), for three price tables whose rows read here are public. Open.
14. **A third NPV convention** (FW13): record 1 is a tax-paying owner claiming the credit; the tab's headline has no credit; the tab's panel is a standalone project selling it. With FW1, three in five minutes. Open.

15. **A record of a financing comparison reads "0 t CO2" between its options** (FW14): a scenario's tons depend on its efficiency and cycles alone, and the record does not say the carbon could not have differed. Open.
16. **A battery record's dollars are over the project's life and its tons over one year** (FW15), under one period line; the method note says "the same period". Open.

**On the CO2 row's data, found at 10:14 UTC, and a correction of the laptop's own advice:**

19. **At half a cycle a day the CO2 row says the battery adds carbon (-1,108 t), and the sign is the model's day boundary, not the battery's** (FW16). Each day of the model starts empty; at half a cycle it leaves 0.41 MWh per MW stored at every midnight and counts the carbon of buying it again. Without that the figure would be about +30 t per MW in place of -11. At the default (one cycle) the effect is small: the 4,502 t is understated by about 5 percent. **From 09:53 to 10:14 `friday.md` told you to quote the half-cycle case as proof that a battery can add carbon. That advice was wrong and is taken out;** the document now says not to set cycles to 0.5 on Friday. Open.

**On window 2's Research engine, read on its branch before it lands (10:02 UTC):**

17. **A typed question about another place or another measure gets a confident card** (FV7): Virginia's or New York's ("NY") data center waits are answered with Texas's large-load card, a 4-hour battery with the 2-hour card, an emissions question with the price premium card; and the card does not say which of its five questions it is answering. This is the worst of the night's finds for a live room, because the card is correct and looks like an answer. Open.
18. **Short names pass the refusal for held grids** (FV8): "New York" is refused, rightly; "NY", "Chicago", "Boston" and "PJM" are not. No held figure is shown; the answer is to another question. Open.
20. **A question typed into Research on the day it lands does not come back until the data machine's worker is restarted** (FV10), and the page's waiting line gives no time. The five stored answers on the same page need no wait. Open.
21. **Two cards call ERCOT's bus average "the hub average"** (FV9); a third card, the battery tab and the peak-premium page use the hub average proper. Sized at 10:19 UTC: the first card names 2022 as the premium's highest year (USD 13.68); at the hub average the highest year is 2025 (USD 14.52). The finding itself holds at both. Open.
25. **The battery tab does not say that ERCOT's months have stopped at October 2026, or why** (FW19). Honest cause (a publisher's robots file, honoured under your ruling of 6 November); no line on the page. After Friday is fine. Open.
24. **The two tabs name one carbon figure two ways** (FW18): the battery's row is "CO2 avoided", the generator's new row is "CO2 of its output ... not the CO2 it displaces", and both are output times the grid's average rate. Which words to keep is a ruling on words, so it is yours; until you say, nothing changes. Not on Friday's path. Open.
23. **A published figure in window 1's new curtailment note has no address** (FW17: "2024: over 8 TWh, Modo Energy"). Small, not on Friday's path. Open.
22. **A Research card's source line names every publisher its tables hold, not the ones it read** (FV11): the flat-load card reads "ISO-NE; MISO; NYISO ... license needed" and "MISO ... read 2026-12-10" under figures of three public grids. No held figure is shown and MISO was not requested; the line says otherwise. Open.

What is right on the Decisions page and worth saying: every record names its period, the hours or days it leaves out by date, each table with when it was read, and under each difference "Modeled. A difference, not a saving." A record a reader makes stays in the reader's browser, so on Friday make it in the browser you present from.

On frozen reviewer pages, for after 20 December (listed in `friday.md`, nothing changed): Ask's second example says "By Berkeley Lab's count" and returns the ERW's own median (48.7 months against Berkeley Lab's 48.05; window 2 found the table's fault tonight); Ask's stored answer cites a table held since 21 October; the heading "Finished reports"; "Companies 0, PitchBook pending" on 55 of 70 runs.

## The walk

[`friday.md`](friday.md): the five-minute path in six steps, with what not to click. Three of its steps are walked and written (the battery decision, the same after tax, Ask); the CO2 row is checked from window 1's files and waits for a browser read; the decision record and Research's typed answer wait for windows 1 and 2 to push them. It is read again at the end of the night. (09:50 UTC: the decision record is now written from window 1's branch, with record 1's figures: a 100 MW, 2-hour battery at ERCOT's West hub against Houston, NPV USD -2.68 million against USD -7.20 million after tax, 637 t against 501 t of CO2 avoided. Research's typed answer still waits.) (10:47 UTC: on window 1's mended branch those tons are 2,473 t against 791 t, and the CO2 row 4,721 t; `friday.md` carries both sets and says how to tell which landed.)

**The one sentence for the room, from the walk:** at last year's prices the default battery (100 MW, 4 hours, ERCOT) does not pay back, with or without the credit, and the page says so. With 2023's prices it does (NPV USD 170.06 million). A tool that says no, and shows which assumption turns it to yes, is what the path shows.

## Yes or no (each default applies after 24 hours of silence)

1. **Should the ERW plan to read PUDL for the 55 tables that repeat it,** in place of its own readers of EIA-860, 861, 923 and the EIA-930 history? Default: yes, as a row for window 1 to plan after 20 December; nothing changes before then.
2. **`scripts/check_positioning.py` fails on main today for two reasons older than tonight** (a fourth file now imports the `gridstatus` library; `site/data/findings_audit.json` names the hosted service). Should window 1 bring the checker and section 5.3 of `docs/positioning.md` up to date? Default: yes, a row for window 1.
3. **Two NPVs for one scenario on the battery tab (FW1).** Should the after-tax panel keep its own starting choices (a standalone project, 100 percent bonus depreciation) and gain one line that says which three settings give the page's figure? Default: yes, the line only; no default is changed. The other way is to start the panel from the page's conventions, which window 1's lender's read also raises (its item 1: with full bonus a standalone project never uses USD 458 per kW of its loss); that moves a figure and needs your word.
4. **Thesis Builder's "Finished reports" on Friday (FV1).** None has cleared the bar of 7 (window 2 closed the work at 11:04 UTC: nine tries, best 6 and 6). Should the three reports of 5 and 6 December leave that list until one has? Default: yes, on 21 December. **Corrected at 11:23 UTC:** this question said the list was the store's rows and not frozen. It is `SHOWCASE` in `site/lib/thesis/showcase.ts`, a file of the freeze's list, as window 2 read and wrote down (its `docs/state/after_freeze.md`, AF1). So nothing changes before Friday whatever the answer; `friday.md` already says not to open them.
5. **Ask's second example says "By Berkeley Lab's count" and returns the ERW's own median** (48.7 months against Berkeley Lab's 48.05 for ERCOT in 2025; window 2's row 58). The words are in a frozen file. Should the example be replaced after 20 December unless the table's mend has landed by then? Default: yes, a row for after 20 December; until then `friday.md` says not to press it.
