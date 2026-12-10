# Friday 11 December: the walk, and a five-minute path

Written by the portable laptop (chain 830, session 15402) on 10 December 2026. For Samuel. Everything here is in the internal view, from his own account.

## The five minutes on one screen

"A developer is deciding whether to build a 100 MW, 4-hour battery in Texas. What did that battery earn last year, and does it pay back?" Everything below is that one decision. Each row is written out in full under "The path"; nothing here is new.

| Time | Where | Do | The figure | Needs |
|---|---|---|---|---|
| 0:00 | `/cost-of-power/battery?grid=ercot&dur=4&strat=foresight&mw=100` | scroll to "What did it earn?", then "Is it worth building?"; then "Price years": 2023 | USD 80.40 per kW; NPV USD -58.39 million. With 2023's prices: NPV USD 170.06 million, IRR 45.3 percent | production today |
| 1:15 | the same page, "After tax, to an operator's depth" | type 2026, 0.92 and 0 | NPV USD -40.67 million with the 30 percent credit sold at 0.92; IRR to equity -6.0 percent | production today |
| 2:30 | the same page, the row "CO2 avoided, last twelve months" | read it | "about 4,500 t a year, at average rates" (the row prints 4,502 t) | window 1's branch landed |
| 3:15 | `/internal/decisions`, open in its own tab with the record made beforehand | switch to the tab | worked record 1: West hub NPV USD -2,675,429, Houston USD -7,196,025; West is better by USD 4.5 million; the carbon of the two is about the same | window 1's branch landed |
| 4:00 | `/internal/research`, "Five questions, answered", the second card | scroll; type nothing | half of a 2-hour Texas battery's discharge revenue in 2025 came in 178 of its 730 discharge hours | window 2's branch landed |
| 4:40 | `/ask` | the first example, then "Ask". An answer takes up to two minutes: press it at 0:00 in its own tab and come back here, or show the stored answer (step 6) | 8,927 MW of large loads approved to energize, with its table and query | production today |

**Five things not to do:** do not set "Cycles a day" to 0.5; do not read out the count on the Decisions page (869 MW, 448,220 t); do not say West "avoids more carbon"; do not type into either Research box or hand over the keyboard; do not press Ask's second example. Why, for each, is under "What not to click on Friday".

**If a branch has not landed:** step 3, show the method note and say "built this week, in review"; step 4, the battery tab's own "Scenario B"; step 5, a chosen card on `/research`. Each fallback is written under its step.

**How this was read.** As an outside reviewer who asks one thing of every screen: what decision does this serve, for whom, and can I already get it elsewhere. Then as someone trying to break it. A local build of main at `1ba2a950a`, served on the laptop at 09:02 UTC, the internal view, 1280 px, never production. Every control of the battery tab was driven to its ends by script; the page's text at each state is kept on the laptop (`runs/c830/walk/`). The figures below are what that build printed on 10 December. A figure built from the last twelve whole months moves when a new month completes. **For ERCOT that cannot happen before Friday** (found at 10:31 UTC): the tab's months are November 2025 to October 2026 and stay there, because ERCOT's day-ahead ancillary prices end on 30 October in the warehouse and are not asked for again under the ruling of 6 November (ERCOT's robots file disallows the path they come from). So the figures of steps 1 to 4 stand on Friday as written, unless a table is corrected in between: read them once on the day all the same.

**What is walked and what is not, as of 10:26 UTC.**

| Step of the path | Walked | On |
|---|---|---|
| 1. The battery decision, before tax | yes, every control | main |
| 2. The same decision after tax | yes, every input to its ends | main |
| 3. Tons of CO2 on that decision | the method, the page's code, the data file and the replication read and run; the page's row not yet seen in a browser (the laptop has had too little memory for a second build since 09:11) | window 1's branch `wip/c820d-carbon` |
| 4. The decision record (Decisions) | the page's code and method note read, and the three worked records printed by the branch's own script (09:48 UTC); not yet seen in a browser | window 1's branch `wip/c820e-decisions` |
| 5. Research answering a typed question | the engine, its five answer modules and the page read as code; its matching rule tried on thirty questions (10:02 UTC); the five stored answers read from the branch's file (10:16 UTC); no answer run here (none of its tables is on the laptop) and the page not yet seen in a browser | window 2's branch `wip/c825` |
| 6. Ask, one question whose answer cites its table | the page read; no question asked (the laptop's model spend is USD 0 and its build holds no model key) | main |
| A finished Thesis Builder report | none exists, and two of the three will not by Friday. From window 2's own table (`window2.md` on `wip/c825`, as it stood at 10:25 UTC), against a bar of 7 from both readers: the nuclear report was tried three times (4 and 4, 6 and 6, 5 and 4) and is stopped; the datacenter report three times (5 and 4, 5 and 5, 4 and 4) and is stopped; the storage report's first try scored 3 and 3 and its second was running | window 2 |

The faults are rows for the owning windows, worst first: nineteen for window 1 (`docs/state/landing_request_window1.md`, FW1 to FW19; FW8 to FW18 from its branches' code and data, FW17 and FW18 not on this path; FW19 from main) and twelve for window 2 (`docs/state/landing_request_window2.md`, FV1 to FV12; the last six from its branch's code and tests). The laptop changed nothing on any page. Which are mended is kept in `portable.md`.

**What has to land before Friday for the path to run as written** (as of 10:26 UTC none of the three had; each step below has a fallback that exists on production today):

| Step | Needs | State at 10:26 UTC |
|---|---|---|
| 3. Tons of CO2 | window 1's carbon row (`wip/c820d-carbon`, carried in `wip/c820e-decisions`) | on its branch, not landed |
| 4. The decision record | window 1's `wip/c820e-decisions` (the page and the button) | on its branch since 09:38 UTC, not landed |
| 5. Research's typed answer | window 2's `wip/c825` (the engine, the page, the five stored answers); for a question typed live, also the data machine's worker restarted after the landing (FV10) | on its branch since 10:13 UTC, not landed. **As it stands it does not pass the gate:** one test fails, because the new page reads a file from the disk and is not listed where the suite lists such files (row FV12 for window 2, found at 10:38 UTC; the mend is one line) |

Steps 1, 2 and 6 run on production as it is. None of the three branches changes a file of the reviewer freeze (checked against `scripts/scv_freeze.py files` at 10:05 and again at 10:22 UTC).

## Before the meeting

1. Open the internal view once (`https://erw-flame.vercel.app/internal/open`) and keep the browser open. The door counts every unlock.
2. Open each address of the path in its own tab, in order, and leave them loaded. An address carries its settings, so a reload gives the same screen.
3. Set the window to 1440 px or wider. At 1280 px the battery tab is 1,321 px wide in the internal view and shows a sideways scroll bar (FW5).
4. Open `https://erw-flame.vercel.app/internal/ask` and read two lines: the day's spend against its ceiling of USD 3.00, and the month's against USD 30.00. On 10 December at 09:02 UTC the month stood at USD 16.1571, all but USD 0.17 of it from evaluation runs of 4 to 6 December (one of them USD 10.49 in a day). The page's own words: "When a ceiling is reached the tools answer with a plain message and call no model until the day or the month turns over." One more evaluation run of that size before Friday leaves about USD 3 of the month; two close Ask until January. If either ceiling is reached, use step 6's fallback, the stored answer.
5. Look at the CO2 row of step 3 once. (Until 10:32 UTC this line said it can turn to "not held" overnight. For ERCOT it cannot before Friday: see the note there.)
6. If the Decisions page has landed: make step 4's record now, in this browser, and leave `/internal/decisions` open in its own tab. A record lives in the browser it was made in; one made on another machine or in a private window is not there.

## The path

It opens with a decision. The grid map is not on it.

### 1. The decision (0:00 to 1:15)

**Say:** "A developer is deciding whether to build a 100 MW, 4-hour battery in Texas. What did that battery earn last year, and does it pay back?"

- **Address:** `https://erw-flame.vercel.app/cost-of-power/battery?grid=ercot&dur=4&strat=foresight&mw=100`
- **Click:** nothing. Scroll to "What did it earn?", then to "Is it worth building?".
- **See:** the sentence "Over the last twelve months a 100 MW, 4-hour battery in ERCOT earned USD 80.40 per kW, 33 percent of it from ancillary services, and covered its debt 2.58 times." Three cards: USD 80.40 per kW (USD 8.04 million, November 2025 to October 2026); a bad month USD 475,477 (December 2024); debt coverage 2.58 times. Under "Scenarios A and B": NPV at the hurdle rate USD -58.39 million; IRR none.
- **The figure on the day:** USD 80.40 per kW; NPV USD -58.39 million. The answer at last year's prices is no. Say so: a tool that says no is the point.
- **Then one click:** the "Price years" box, choose "2023". NPV becomes USD 170.06 million and IRR 45.3 percent. The decision turns on which years the reader believes, and the page lets the reader choose (address: add `&py=year_2023`).

**The likeliest question:** "Can I get this from PUDL, from Grid Status, or from the platform the Accelerator already funds?"

- The count (`difference.md`, section 1; `difference.csv`): of the ERW's 601 public tables, 33 are wholesale prices and congestion and 8 are ancillary service prices. PUDL's pages list none of the 41. Grid Status's pages describe data of the kind 17 of the 33 hold; a model of a project's revenue was not found on the pages read. The Accelerator project's page names no data source, and a tool that prices a project was not found on it (`difference.md`, section 2, row "Get a project's revenue after tax at a node", and section 6 for the pages read).
- Say plainly where they are ahead: Grid Status holds nodal prices at 75,000 points and the ERW's battery is priced at the hub. The page says so itself ("Energy is priced at ERCOT's HB_HUBAVG hub, not the battery's own node").

**The second question:** "Is the model right?" The page answers before he does: "this model takes USD 2.14 per kW a month; ERCOT's storage resources were awarded USD 0.37 ... the model is 5.71 times the awards", and "February 2021 (Winter Storm Uri) alone is 57 percent of everything this battery earned in the 106 months held". The evidence: 25 published figures compared, each with its gap (`https://erw-flame.vercel.app/data/methods/battery_earns_algorithm#cross-checks`), and the hour-by-hour CSV with a Stata do-file and its Python mirror at the foot of the page.

**A third, from anyone who reads dates:** "It is December. Why do the last twelve months end in October?" The page does not say (row FW19 for window 1), so say it: a month enters when every one of its days is in the table, and ERCOT's November is not, because its day-ahead ancillary prices are published on a part of ERCOT's site that its robots file closes to automated readers. The ERW stopped asking on 6 November and holds those prices to 30 October. A third of this battery's income is ancillary services, so the months wait until those prices can be had by a route ERCOT allows, and nothing is estimated in between (how and when is Samuel's to say; no plan is written here). California's tab has November. It is the same rule as the license refusals of step 5: the warehouse does not take what a publisher says not to take.

**Fallback:** the address reloads the same screen. If the page does not load, the same figures are in `https://erw-flame.vercel.app/cost-of-power/battery/months.csv` (each month's energy, ancillary and total for 100 MW, 4-hour).

### 2. The same decision after tax (1:15 to 2:30)

**Say:** "A lender wants it after tax, with the investment credit."

- **Address:** the same page. Scroll to "After tax, to an operator's depth (internal view)".
- **Click:** type three things, which the panel asks for and has no default for: "Year construction began" 2026; "Price per dollar of credit" 0.92; "State income tax rate" 0.
- **See:** Credit rate 30.00 percent; Credit USD 333.00; Credit's cash USD 306.36; Depreciable basis USD 943.50; Equity paid in USD 888.00 (all per kW); NPV at 12.00 percent "USD -406.70; USD -40.67 million"; IRR to equity -6.0 percent; a table of each year to year 20; then "NPV and IRR by capital cost, adders and the credit's price".
- **The figure on the day:** NPV USD -40.67 million with the 30 percent credit sold at 0.92. With both adders (energy community and domestic content) the table's cell reads -202.46 per kW and -1.0 percent. Still no, at last year's prices.

**Three things to know before he asks (rows FW1 to FW3):**

- **Two NPVs for scenario A are now on one screen:** USD -58.39 million above and USD -40.67 million here, and no line on the page says why. They are one model. Checked on the build: with "Claim the credit" off, "The owner" set to "a tax-paying owner" and "Bonus depreciation" 0, the panel prints USD -583.94 per kW, USD -58.39 million, the figure above to the cent. The panel differs because it carries losses forward for a standalone project, takes 100 percent bonus depreciation and claims the credit. Say that sentence yourself until the page does.
- **The third table is headed "Credit sold at USD 1.0120 per dollar"** when the price is 0.92: the page's ten percent step goes past a dollar. Typing 0.90 instead gives a top step of 0.99; the figures above are then different (the credit's cash is 0.02 x 333 = USD 6.66 per kW lower, so NPV is about USD -413.36 per kW; read it on the day).
- **Do not type past the ends.** A price above 1, a negative price, a state rate above 100 or a qualified investment above 100 are all taken and printed as results.

**The likeliest question:** "Who checked the tax?" The method note, `docs/methods/battery_after_tax.md`, with each line's section of the statute; the page's own words: "Confirm the project's eligibility, its credit rate and its tax class with counsel before use." The year table lets him check one year by hand: year 1 income 80.40, fixed O&M 22.00, interest 17.76, depreciation 943.50, so taxable income -902.86 (it does). Window 1 did exactly that tonight, as a lender would: fourteen lines of this project's year 0 and year 1 by hand beside the model, "every line agrees to the cent" (`docs/reviews/accelerator-2026-12-10/aftertax_read.md`, on window 1's branch `wip/c820e-decisions` until it lands).

**The lender's follow-ups, from the same read (listed there, not modeled; know them before he asks):** the 2025 law's rules on prohibited foreign entities, which can take the whole credit; recapture within five years; the limit on interest deductions, which binds by a little in year 1; Texas's franchise tax and local property tax, which are not income taxes and are not in the state rate; and that with 100 percent bonus depreciation a standalone project never uses USD 458 per kW of its loss (the panel shows it: "Loss unused at the end USD 458.35").

**Fallback:** if the panel shows "To compute: ..." it is waiting for one of the three inputs. If it will not compute, stay on step 1's NPV, which is after federal tax at 21 percent already.

### 3. Tons of CO2 on the same decision (2:30 to 3:15)

Built by window 1 tonight, on `wip/c820d-carbon`; on the page only after it lands. The Accelerator's own feedback asked for the emissions impact in numbers.

- **Address:** the same page, "Scenarios A and B", the new row "CO2 avoided, last twelve months".
- **See:** for scenario A at the defaults, 4,502 t (metric tons, for 100 MW, "at the grid's average rate in each hour; negative: added"), over 359 of 364 days, with the days left out named.
- **The figure on the day:** 4,502 t of CO2 avoided over the twelve months, 45.0 t per MW. The laptop ran window 1's replication file on its hour-by-hour CSV on 10 December and got the same: 45.0214 t per MW, 359 days kept, 5 left out. By month it runs from 9.3 t per MW (February 2026) to -2.1 (September 2026, when the battery added carbon).

**The likeliest question:** "Average or marginal?" Average, and the page's hover tip says so. `docs/methods/battery_carbon.md`, section 4, compares it with one published study (WattTime, November 2025): the ERW's California case has the sign of that study's marginal figure at a third of its size, and the opposite sign to its average-rate figure. The note's own sentence: "Marginal rates ... are the measure a decision should rest on. The ERW does not hold them." Say it first. A figure whose sign depends on the rate chosen is a reason to fund the marginal rates, not a result to defend.

**The second question:** "Is 4,502 tons large?" No. It is 45 t per MW a year against a capital cost of USD 1,110 per kW. The row's use is the difference between two choices (B less A is printed under B), not the total. **And how firm is it?** It is a small difference of two large figures: per MW the battery's discharge displaces 444 t and its charging causes 399 t (the branch's file), so the 45 t left is a tenth of either, and a 1 percent error in the hours' intensity moves it by about 9 percent. Say "about 4,500 t, at average rates", not four digits.

**The third:** "PUDL has emissions." PUDL's pages say the EIA-930 CO2 files "have not (yet) been integrated into PUDL" (`difference.md`, section 6, the PUDL pages read on 10 December); the ERW's hourly intensity table is built from them. Of the ERW's 19 emissions tables PUDL's pages list none as held and two as planned.

**Look at this row once on Friday morning.** It is drawn only while the file behind it covers the page's own twelve months, and nothing in the daily run rebuilds that file (row FW8 for window 1, read in the branch's code): on the first morning after a new month completes for a grid, every cell of its row reads "not held", with "built for 2025-11 to 2026-10, not the page's twelve months". **Corrected at 10:32 UTC: that cannot happen for ERCOT before Friday.** Its months cannot roll while its ancillary prices end on 30 October (the note at the head of this document), and the branch's file is built for exactly the months the page holds, for ERCOT and for California (whose months rolled to November already and roll next in January). If the row reads "not held" all the same, something else has changed: use the fallback below for this step and read step 1's figure again.

**Fallback:** if the row has not landed, or reads "not held", show the method note and the replication output above, and say "built this week, in review". Do not show a branch.

### 4. The decision, written down (3:15 to 4:00)

Window 1's branch `wip/c820e-decisions` holds the page since its commits of 09:35 to 09:38 UTC: `/internal/decisions`, and a button "Record this comparison" on the battery tab (under it, once pressed: "Kept in this browser." with a link "Decisions"). Not landed, and not yet seen on a build by the laptop (too little memory); what follows is from the branch's method note (`docs/methods/decision_record.md`), its page file, and its own printout of the records (`site/scripts/c820-decisions-print.mjs`, run on the laptop at 09:48 UTC).

- **Address, once it lands:** `https://erw-flame.vercel.app/internal/decisions` (no menu link: by its address, or from `/internal/pages`).
- **Click, in the room:** one, the tab of the address above, with the record already in it. The 45 seconds of this step do not hold the making of a record.
- **Before the meeting ("Before the meeting", item 6):** in a second tab of the battery page, so that the tab of steps 1 to 3 stays as written, press "Scenario B" and set its "Round-trip efficiency" to 92 (A has 86; the branch's file holds the steps 86, 89 and 92), then press "Record this comparison"; then open the address above **in the same browser**. Choose a B that changes how the battery runs: a scenario's tons depend on its efficiency and its cycles a day alone, so a B that differs only in the credit or the financing records "B less A: 0 t CO2" (row FW14). In the branch's file for this battery the tons are 4,502 at 86 percent and 7,170 at 92 percent, so the record should read B less A +2,668 t; its dollars were not seen by the laptop and are read on the day. If the tab offers only the model's own step of efficiency (it says so under the box when its step file is behind the table), make no record and show worked record 1. A record a reader makes is kept in that browser only and is sent nowhere, so a record made on another machine will not be there.
- **See:** the record just made, then three worked records, each with two options side by side (place, MW, dollars, tons, "B less A"), every table read with its publisher and read time, a line to copy as a citation, and under each difference the words "Modeled. A difference, not a saving."
- **The figure on the day, worked record 1** (a 100 MW, 2-hour battery, November 2025 to October 2026, after tax): at ERCOT's West hub NPV USD -2,675,429 and 637 t of CO2 avoided; at the Houston hub USD -7,196,025 and 501 t; B less A USD -4,520,597 and -136 t. West is the better of two that do not clear the hurdle, by USD 4.5 million; the carbon of the two is about the same. Do not say "West avoids more carbon": the 136 t between them is 1.4 t per MW, 0.6 percent of the 220 t per MW each option moves, well inside what the hours' intensity can carry (and the same battery priced at the hub average reads 1,830 t on the tab against 637 and 501 here; the laptop has asked window 1 why, under FW16). The record is still the proposal's measurement in one line: megawatts, place, dollars, and the carbon difference against the alternative, which here is none to speak of.

**Six things to know before he asks (rows FW10 to FW16 for window 1):**

- **The dollars and the tons of a battery record are over different periods:** the dollars are NPV over the project's life, the tons are one year's. The line under the record says so; the two large figures do not. Do not let anyone divide one by the other (FW15).
- **Do not set "Cycles a day, at most" to 0.5, in a record or on the tab.** At half a cycle the CO2 row reads -1,108 t ("added") for this battery, and the sign is the model's, not the battery's: each day of the model starts empty, and at half a cycle it leaves 0.41 MWh per MW stored at every midnight and counts the carbon of buying it again the next day (row FW16; without that the figure would be about +30 t per MW). (Corrected at 10:14 UTC: from 09:53 this line told Samuel to quote that case as proof that a battery can add carbon. It is not proof of that.) At one cycle, the default, the effect is small and runs the safe way: the 4,502 t is understated by about 5 percent.
- **Do not read out the line of the count.** It says "869 MW across both options of each" and "448,220 t CO2 between the options". The megawatts are every project twice, and 98 percent of the tons is the gap between Texas's and California's grids for a 300 MW load in record 2. The page says "not savings"; the room will remember the number.
- **Record 2's carbon difference is over unequal hours** (Texas 8,664 held, California 8,448), so California's advantage is overstated by about 9,000 t of 440,025. Stay on record 1.
- **"public (license needed)"** stands in the License cell of three price tables in the sources. The figures shown are ERCOT's and CAISO's, which are public; other grid operators' rows of those tables are held.
- **Record 1's NPV is a third convention** (a tax-paying owner claiming the credit), beside the tab's headline (no credit) and the tab's panel (a standalone project selling it). If he asks why -2.7 million here and -58 or -41 million before: this is a 2-hour battery at a hub's own price, with the credit claimed.

The three worked questions, in the file's own words:

1. "Where does a 100 MW, 2-hour battery in Texas earn more after tax, and what does each do to CO2?" (two ERCOT hubs, West and Houston).
2. "A 300 MW flat load: Texas or California? The cost of power, the wait where it is held, and the CO2."
3. "A 50 MW flexible load in California: run only in the hours of curtailment, or take the same energy flat?"

Each is a choice between two things with megawatts, a place and a carbon difference: the proposal's measurement, as a record. The first is the one to show: it continues steps 1 to 3 on the same page's model. This step is read again on a build when the laptop has the memory, and against `docs/reviews/accelerator-2026-12-10/window1.md` when window 1 writes it.

**Fallback that exists today:** the battery tab's own A and B. In the "Financing" box press "Scenario B", set "Investment tax credit" to 30, and the table "Scenarios A and B" shows both columns with "What differs" under them. Read on the build with the credit set on one scenario: NPV USD -27.67 million with a 30 percent credit against USD -58.39 million without (USD -17.43 million at 40 percent, USD -7.19 million at 50). The address then carries the scenario and can be sent to someone.

**The likeliest question:** "Who is this record for?" A developer or an investor choosing between two places or two structures, and the proposal's measurement: megawatts, place, and the carbon difference against the alternative. The only count that exists is the page's own, of three worked examples the ERW made itself (see "Do not read out the line of the count" above); no record made by a user is counted anywhere, so state none.

### 5. Research answers a typed question (4:00 to 4:40)

Window 2's engine reached its branch `wip/c825` between 09:54 and 10:00 UTC (`warehouse/analysis/research/engine.py` and five answer modules): a typed question is matched by its words to one of five answers, computed from the warehouse's tables with no model, and written as a card with its rows as a CSV, a Python and a Stata file, and a line saying whether the Python file gave the card's numbers again. A question it cannot answer gets a plain refusal that lists the five. The page reached the branch at 10:13 UTC (`site/app/internal/research/`), with five answers computed at 10:11 UTC and stored in it (`site/data/research/answers.json`). The laptop holds none of the seven tables the answers read, so it ran no answer itself; the figures below are the stored answers' own, read from the branch's file, and the page was not seen on a build.

- **Address, once it lands:** `https://erw-flame.vercel.app/internal/research` ("Research by question (internal)").
- **Click, in the room:** none. Scroll to "Five questions, answered" and stop on the second card. The stored answers are on the page and need no waiting.
- **See:** the card "WHERE A TEXAS 2-HOUR BATTERY EARNS HALF ITS REVENUE": one sentence with its number, one chart, the rows with their table, publisher, license and read day, and three files (CSV, Python, Stata). The page's own words above the cards: each question "was asked three times in three wordings; the three answers agreed, and each headline number matched a hand check against the tables by another route. Stata is not on the machine that computed them, so the Stata files were written but not run there."
- **The figure on the day:** "In 2025, half of a 2-hour Texas battery's discharge revenue came from 178 of its 730 discharge hours (24.4%), on 108 days." Half the year's pay in a quarter of the hours, most often the hour starting 19:00: that is why the battery of steps 1 to 4 lives or dies on a few evenings, and why the price year chosen in step 1 turns the answer. The stored answer is of 10 December and does not move.
- **If you type a question** (only one of the five below, as written): it is not answered on the page at once. It goes to a queue that the data machine's worker reads once a minute, and the page looks every 15 seconds, so allow a minute and a half; until then the page says "queued: it waits for the data machine's worker". It comes back only if that worker was restarted after the landing (row FV10 for window 2). Type nothing unless window 2 has written that it tried it on production.
- **Checked by another route on the laptop (10:20 UTC):** three of the five stored answers were recomputed from the live set, read only, and agree to the last digit: the first (the evening premium, at the settlement point it uses), the third (curtailment: CAISO 5.63 million MWh against 3.44 million; SPP 13.23 against 15.62) and the fourth (large loads). The second, the one shown, could not be checked against its source here: it is of 2025 and the live set holds ERCOT's hourly prices from October 2026 only; that check is window 2's own, as the page says. What the laptop could do it did (10:35 UTC): recount the card's sentence from the card's own 730 rows with separate code (`runs/c830/half_revenue_recount.py`: the csv module, not the card's Python file). Every figure of the sentence comes back: USD 57,864.64, 178 hours, 108 days, a threshold of USD 88.20, May with 17.0 percent of the half, the hour starting 19:00 on 44 of the 178.
- **If he asks "how concentrated is that, really?"** A quarter of the hours for half the pay is the card's figure. From the same rows, the laptop's count: the dearest 10 hours of the year hold 12.3 percent of the year's pay, the dearest 20 hold 16.7 percent, and the dearest 73 (a tenth of the hours) hold 31.3 percent. Those three are not on the card; they are sums over the CSV the card offers, and anyone can redo them from it.
- **Do not stop on the fifth card (the flat load).** Its source line names "ISO-NE; MISO; NYISO" and "license needed" under figures of three public grids, and "MISO ... read 2026-12-10" though MISO has not been requested since 4 October (row FV11 for window 2). The figures are of the public grids only, as the card's own words say; the line under them says otherwise. If he reads it: "that line lists everyone the table holds, not what this answer read; the answer read ERCOT, CAISO and SPP, and that wording is being corrected."
- **A figure that ties two steps together:** the fourth stored answer gives ERCOT's large loads approved to energize as 8,927 MW in the report of 19 June 2026 (41.2 percent of it drawing at their highest hour together). Step 6's Ask answer is the same 8,927 MW from the same table. Two tools, one with a model and one without, one number.

**The five questions it answers, in the engine's own words; the five stored cards are these, in this order. If a question is typed at all (see "If you type a question" above), it is one of these, as written:**

1. "How far has the evening price premium in Texas moved as batteries were added, year by year?"
2. "In which hours of the year does a 2-hour battery in Texas earn half of its revenue?" This is the one for this path: it continues the battery of steps 1 to 4.
3. "Where did curtailment of wind and solar rise fastest in the last two years, among the grids held?"
4. "How much of the large load ERCOT has approved to energize was drawing power at its joint peak, in the latest report and a year before?"
5. "For the same flat load, how far apart are the cheapest and the dearest public grid, in USD per MWh, this year?"

**Two sentences to have ready for question 2, the one shown.** Its card is about a 2-hour battery over the last full calendar year, paid for its two dearest hours a day with no charging cost counted, and it says so itself ("This is not the ERW battery tool's revenue"): its dollars will not match step 1's USD 80.40 per kW, and should not. And it prices at ERCOT's bus average (`HB_BUSAVG`) under the words "hub average", where the battery tab prices at the hub average (`HB_HUBAVG`): two settlement points, close and not the same (row FV9 for window 2). Where it shows: the first card says the evening premium's "highest year was 2022, at USD 13.68" and USD 13.65 in 2025; the peak-premium page, which opens on the hub average, has 2025 at USD 14.52 as its highest year (the live set, read at 10:19 UTC). Do not open the two side by side. The card's finding holds at either point: the premium did not fall as the battery fleet grew. **And one if the fifth card is looked at after step 4's worked record 2:** both price a flat load in Texas and California, the card day-ahead over this year's hours at hubs, the record in real time over November 2025 to October 2026 at a load zone; they could order the two grids differently and neither would be wrong. As stored on 10 December they agree: Texas is the dearer of the two in both (the record: USD 34.07 against 29.71 per MWh; the card: ERCOT USD 34.21 against CAISO 31.73).

**Do not hand him the keyboard, and do not improvise a question** (rows FV7 and FV8 for window 2). The match is by words. Tried on thirty questions a reviewer might type, by the engine's own rule: "How long do data centers wait to connect in Virginia?" gets the card of question 4, about Texas; so does the same question with "NY". "What did a 4-hour battery in ERCOT earn last year?" gets question 2's card, about a 2-hour battery. "Does storage in Texas raise or lower emissions at peak?" gets question 1's card, about prices. Each card is right and answers something that was not asked, and the card does not say which of the five it is answering. If he asks his own question, say: "It answers five today and refuses the rest; here is what a refusal looks like", and scroll to "Two refusals" at the foot of the same page, where two are stored: "How long did large loads in New York wait to connect, against the time the rules state?", refused because it names a grid whose data the ERW holds only under a license it does not have, and "What will hydrogen cost in Europe in 2030?", refused because no table holds it. Each refusal lists the five it does answer. Nothing is typed. (Until 10:26 UTC this line said to type a New York question; a typed question waits on the worker, row FV10, and the stored refusals show the same thing at once.)

**How the box stands today, from window 2's own read** (`docs/reviews/accelerator-2026-12-10/window2.md` on its branch `wip/c825`, "Research today"): the box on `/research` sends a question, up to ten tables and an email, writes a queued request, and the page says the answer comes by email. "It stops there": the worker skips those requests and nothing answers them. A question typed on Friday into today's box would be a promise nobody keeps.

**Do not type a question on Friday unless window 2 has written, in `window2.md`, that a typed question came back with its card on production after the landing, and then only one of the five above.** The stored cards make the point without it. Today's Research page (`https://erw-flame.vercel.app/research`) has a box headed "Ask for an analysis" ("Your question: what should the warehouse analyse?"): it takes a request; it does not answer on the spot.

**Fallback that exists today:** `https://erw-flame.vercel.app/research`: 13 charts on the build, each finding with its table, its publisher, its read date and its rows as a CSV. The claim to make is the file that reproduces the number, which a dashboard does not give (`difference.md`, section 2, row "Get a finding with a file that reproduces it"). Choose the card beforehand and keep its address: the page opens on the day's finding, whatever it is (on 10 December, the United States' share of world oil production), and a finding on oil is not the decision this path is about. The library filters by topic and grid, and "a filtered view keeps its address". The card that continues this path's decision is "WHERE A BATTERY'S DAY SWINGS MOST" (ERCOT's 195 storage nodes by their day-ahead swing): where to put the battery of steps 1 to 3. Do not open the two cards on batteries and curtailment side by side without a sentence ready: one finds more curtailment on days with more charging, the other less in hours with more charging, and the page does not join them (row FV5 for window 2).

### 6. Ask (4:40 to 5:00)

- **Address:** `https://erw-flame.vercel.app/ask`
- **Click:** the first example, "How many megawatts of large loads, such as datacenters, had ERCOT approved to energize as of its June 2026 status report?", then "Ask". It is a decision's question (how much large load a grid has let on), and it names a closed report, so its answer does not move with the hour.
- **See:** an answer with its figure and, under it, the table (`ercot_large_load_status`), the query and the read date. The page's own words: "An answer can take up to two minutes."
- **The twenty seconds of this step do not hold two minutes.** Two ways to make it fit, to try on Friday morning (the laptop has not seen Ask answer: its spend is USD 0): press "Ask" in this tab as the first act of the five minutes, before step 1's sentence, and come back to the tab at 4:40 with the answer there (the page sends one request and waits for its reply, `site/app/ask/AskWarehouse.tsx`; nothing in it runs on a timer that a background tab would slow, so the answer should be waiting); or show the stored answer of the fallback and say the live one takes up to two minutes. Try the first once that morning. Do not stand in front of a waiting box.
- **The figure on the day:** 8,927 MW, as the question answered on 6 December on a local build of main (`site/lib/chat/starters.ts`, the comment above the examples). Not asked by the laptop tonight: its model spend is USD 0. Ask it once on Friday morning, in the same browser, so that the figure is known before the room sees it.

**Do not call it "the latest".** The question names ERCOT's June 2026 report, and that is the newest the warehouse holds: the table ends at the report of 19 June 2026 (window 2's row 59 for window 1, written at 10:34 UTC: find the later reports or say in the table's header that none was published). If he asks what it is now: "the warehouse holds ERCOT's reports to 19 June; whether ERCOT has published a later one is being checked tonight." The same holds for the fourth Research card of step 5, whose own text says "later reports are not in it".

**Do not press the second example** ("By Berkeley Lab's count, how many months ..."). On 6 December it answered a median of 48.7 months over 69 projects from `interconnection_durations_summary` (`site/lib/chat/starters.ts`). Window 2 found tonight that this table differs from Berkeley Lab's own (ERCOT 2025: 48.70 against 48.05 months; for the US the table rises to 65.3 where the publisher's falls to 60.8), because the ERW recomputes the median from a public file that holds about half the projects Berkeley Lab counts (window 2's row 58 for window 1, on `wip/c825`). Until that row lands, the answer says "by Berkeley Lab's count" and is not Berkeley Lab's count.

**The likeliest question:** "How do I know it did not make the number up?" Every number in an answer must appear in a result of a query made for it (`ARCHITECTURE.md`, section 1), and the page shows the query.

**Fallback, for the two minutes:** the stored answer already on the page ("An answer this box gave on 19 October 2026, stored as given"), which shows a figure, its table and its query without asking anything. Know one thing about it: the table it cites, `cost_of_power_monthly`, has been held since 21 October ("license needed": three other grids' terms), so if he asks to download that table the answer is not yet.

## What not to click on Friday

- **Thesis Builder's three "Finished reports"** (`/thesis`). None has cleared the bar, and the first opens with a figure from the reactor table window 2 corrected tonight (FV1). Open a report only if `window2.md` lists it as finished with two scores of 7 or more.
- **"Run" on Thesis Builder.** It spends, and it takes minutes.
- **The two question boxes of Research.** The one on `/research` ("Ask for an analysis") takes a request that nothing answers (step 5, "How the box stands today"). The one on `/internal/research`, once it lands, calls no model and spends nothing, and its answer waits on the data machine's worker (FV10): show the stored cards.
- **The fifth stored Research card (the flat load) and the first card beside the peak-premium page** (FV11 and FV9, step 5).
- **SPP on the battery tab.** It opens with figures in the internal view and is in review until its license is answered.
- **The Runs table at the foot of `/thesis`:** 70 rows, six failed, one "Running" since 4 December (FV3).
- **Ask's second example** (above).
- **The count at the top of the Decisions page** (step 4): do not read "869 MW" or "448,220 t" aloud, and say "three worked examples" first (FW11).
- **"Record this comparison" with a scenario B that differs only in the credit or the financing:** the record reads "0 t CO2" between them (FW14). Use the B of step 4.
- **"Cycles a day, at most" set to 0.5:** the CO2 row then says the battery adds carbon, and that sign comes from the model's day boundary (FW16).
- **The generator tab's new CO2 row beside the battery's** (on window 1's branch since 10:22 UTC). The battery's row says "CO2 avoided"; the generator's says "CO2 of its output ... not the CO2 it displaces" for the same kind of figure (FW18). If both are open and he asks: "both are at the grid's average rate in each hour, and neither is a marginal figure; the two rows will say so in the same words."

## On frozen reviewer pages: after 20 December

Faults on pages the reviewer freeze holds (`scripts/scv_freeze.py files`). Nothing was changed, and no machine changes these files before the freeze ends.

| Where (the frozen file) | What the page shows | Why |
|---|---|---|
| `/ask`, the second example (`site/lib/chat/starters.ts`) | "By Berkeley Lab's count, how many months did the typical power project that began operating in ERCOT in 2025 take ..." | The figure it returns is the ERW's own median over 69 projects (48.7 months), not Berkeley Lab's table (48.05). The table's mend is window 2's row 58 for window 1 and is not frozen; the question's words are |
| `/ask`, the stored answer (`site/app/ask/StoredAnswer.tsx`) | "An answer this box gave on 19 October 2026, stored as given", citing `cost_of_power_monthly` | Two days after that answer the table was held ("license needed since 2026-10-21", `erw.license("cost_of_power_monthly")`): the page's one worked answer cites a table a reader may not have. Its figure is ERCOT's, a public publisher's |
| `/thesis`, the heading "Finished reports" (`site/app/thesis/page.tsx`) | Three reports of 5 and 6 December under that heading | None cleared the bar (FV1). The store's rows can change before the 20th; the heading cannot |
| `/thesis`, the "Runs" table's last two columns (the same file) | "Companies 0" and "PitchBook pending" on 55 of 70 rows | FV4 |

## The second read: an investor with ten minutes who asks who pays

Read at 09:27 UTC on 10 December, on the path as written above (steps 4 and 5 not yet pushed by their windows). An investor does not ask whether the number is right. They ask who has the problem, what it costs them today, and who would write the check. This read is what the path answers of that and what it does not. It is a read, not an answer: the answers are Samuel's.

**What the repository itself records:** "No customers, no revenue, no service level. Nothing in this repository records any of the three" (`docs/positioning.md`, section 7). No page is open to a visitor but four demos. The path therefore cannot show a payer; it can only show a decision someone pays for elsewhere today.

**Minute by minute, the question an investor asks and what the path has for it.**

| Minute | What is on the screen | The investor's question | What the path has | What it does not have |
|---|---|---|---|---|
| 0 to 1 | The battery decision: USD 80.40 per kW, NPV USD -58.39 million | "Who makes this decision, and what do they use today?" | The decision is named in the first sentence (a developer, 100 MW, 4 hours, Texas) | Who was asked. No user, interview or request is recorded in the repository, and none is stated here |
| 1 to 2 | The same with the credit: NPV USD -40.67 million | "A developer has a model in a spreadsheet and a consultant. Why this?" | The model is open to its last line: the hour-by-hour CSV, the Stata do-file and its Python mirror, 25 figures beside published ones | What the consultant's report or the spreadsheet costs. Not in the repository |
| 2 to 3 | Tons of CO2 | "Does anyone pay for the carbon figure?" | The Accelerator asked for emissions in numbers; the figure is there with its method and its limit (average, not marginal) | A buyer of it. Electricity Maps sells carbon data by API and gives Scope 2 datasets free up to five a year (`difference.md`, section 7.2): carbon intensity alone is already a product with a free tier |
| 3 to 5 | The record of a decision; Research | "Is this a tool or a report?" | A record that can be sent as an address | Whether anyone has sent one |
| 5 to 7 | Ask | "This is a chat box on public data. So is every other one." | Every number in an answer must come from a query shown under it; the table and read date are on the screen | A comparison with the others on the same question. Grid Status's pages describe an MCP server and PUDL's an agent skill (`difference.md`, sections 2 and 6): the ERW is not alone here and the path should not suggest it is |
| 7 to 10 | Questions | "Who pays?" | See below | |

**What the public pages read tonight say about who pays in this field** (each from the project's own page; `difference.md`, sections 6 and 7, and `docs/positioning.md`, sections 2.3 and 3.3):

- **Data access is what is sold.** Grid Status's pages describe paid and Enterprise subscriptions and contracts. Electricity Maps' pages describe an Enterprise API and a product for battery operators in Europe. No price of either was read, and none is stated.
- **The open projects live on grants.** PUDL's index names sustainers and grant funders, and its release note of 8 December says: "Due to reduced funding, 2027 will return to quarterly releases only."
- **The federal monitor is free,** and it is the source of 42.9 percent of the ERW's public rows.
- **A project's return after tax, as a thing sold, was not found on any page read.** That is the gap the path's first two steps stand in. It is also unproven: not found on six projects' pages is not the same as nobody sells it. Consultants and commercial revenue benchmarks were not read tonight and are not described.

**Three things in the path that an investor hears differently from a reviewer.**

1. **"The answer is no."** To a reviewer a tool that says no is honest. To an investor it raises: then who needed the tool? Step 1's second click answers it (2023's prices turn the same battery to NPV USD 170.06 million): the decision moves by USD 228 million on one assumption, and the tool shows which. Lead with that sentence for this listener.
2. **"The model takes 5.71 times what ERCOT's storage was awarded in ancillary services."** The page says it, which is right. An investor will take it as: about a quarter of the income may not be there (33 percent of the income is ancillary, and the awards are a 5.71th of what the model takes; 33 x (1 - 1/5.71) is 27 percent, over periods that are not quite the same). Have the sentence ready: the energy part stands on prices alone, and the ancillary part is an upper bound, labeled as one.
3. **"Everything is in review."** Six steps in an internal view, three of them built this week. The honest frame is what exists in the open today: the four demo pages, the released table with its DOI, the public repository with its tests. Say what opens next and when only if Samuel has decided it; no date is written here.

**What this read would change in the path for an investor** (nothing is changed above; the path is the reviewer's):

- Start at step 1's second click, not its first: the swing between two price years, then the no.
- Drop step 3 (tons) to one sentence unless they ask. It is the Accelerator's question, not an investor's.
- End on step 1's page, not on Ask: the decision is the product, and the chat box is the part most like everyone else's.

**Read again at 09:53 UTC, with step 4 now written from window 1's branch.** The row of minutes 3 to 5 above said the path had "a record that can be sent as an address". It does not: a record a reader makes is kept in that reader's browser and sent nowhere, and what can be sent is its one line of citation or the battery tab's address. For an investor that is the sharper point of the two. A record that lives in one browser is a note; the product question is who else reads it (a lender, an investment committee, a utility), and nothing built yet carries a record from one person to another. The page's count ("3 records, 869 MW, 448,220 t") will be heard as traction by this listener more than by any other, and it is three worked examples made by the ERW itself: say "three worked examples" before the number is read. What step 4 does give an investor: one sentence with megawatts, a place, dollars and a carbon difference, with its sources and its date, which is the unit a customer would be counted in.

**Read again at 10:04 UTC, with step 5 now written from window 2's branch.** An investor watching a question typed and a card come back will ask one thing: "Is that a model answering?" It is not, and that is both halves of the answer. No model is called: the engine matches the question's words to one of five answers, each a file of 113 to 150 lines that someone wrote, computes from the tables, and runs a second file to check its own numbers. For trust that is stronger than any chat box in the field, and it should be said in those words. For breadth it is five questions, and a sixth is another file to write and to check by hand; the investor will do that sum at once. Do not let the box suggest it answers anything typed (FV7 shows what happens when it tries). The honest sentence: "Ask answers anything from the tables with a model and shows its query; Research answers five questions with no model and gives you the files. The product is the second kind of answer, and the work is making the list longer." Whether that is the product is Samuel's to say.

**Read again at 10:26 UTC, with the whole document read through once more.** Step 5 now shows stored cards and types nothing, so the paragraph above reads "a card on the screen" for "a question typed and a card come back"; its point stands and is plainer: five stored answers are five, and the page says so in its own heading. Two things changed for this listener since 09:27. The Thesis Builder line: two of the three reports were stopped after three tries each below the bar, so there is no report to show an investor on Friday, and the honest sentence is that the tool's own readers failed it and the failures are written down by cause (`window2.md`). And the carbon of step 4's worked record 1: the two hubs do not differ in carbon by anything worth the name, so for an investor that record is a dollar comparison with a carbon line that says "the same".

**The questions only Samuel can answer, and that this path will draw:** who the first ten users are; what one of them pays today for the same answer; whether the payer is the developer, the lender or the offtaker. No file in the repository records an answer to any of the three, and no machine writes one.
