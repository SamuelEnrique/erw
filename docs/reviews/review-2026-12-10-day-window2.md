# For Samuel, tonight: window 2's day of 10 December (chain 845), kept current

Lab-desktop window 2, sessions 16000 onward. Last written 05:23 UTC, 11 December 2026. Parts A to C are done; part D as far as the spending cap allowed, and since then with no model call.

## Friday's path (part A): walked in a browser, and it runs

- **The path:** [`docs/reviews/accelerator-2026-12-10/friday.md`](accelerator-2026-12-10/friday.md). Its first screen is the five minutes, each step with the figure the browser printed. Walked at 19:15 UTC, and read again at 23:20 UTC on a build of main with window 1's landing of 22:21 UTC. Production was not opened.
- **Every figure of the six steps is on the screen as written.**
- **The one thing to know before Friday: the carbon figure turns sign.** The battery tab now has two CO2 rows. At the grid's average rate the default battery avoids 4,721 t a year. At the marginal rate it adds 9,942 t ("-9,942 t"). Step 3 gives the sentence to say before he reads the second row.
  - On Decisions, worked record 1: at the average rate West avoids more than Houston; at the marginal rate both add about 5,000 t and Houston adds 397 t less. Record 4 (the grid against a gas turbine on site) turns too.
  - The old line "West avoids more carbon on either counting" is gone from step 4.
- **Two traps of the first walk, one still there:**
  - Still there: do not change "Price years" on tab 1 (the after-tax panel and the CO2 rows change with it). The 2023 figure is its own tab.
  - Gone: a reload of tab 1 is safe now. The three after-tax inputs are in the address, and tab 1's address in the document carries them.
- **The walk's ten faults (BW1 to BW10): window 1 mended eight in its landing.** Seen mended at 23:20 UTC: the Research chart's bottom axis can be read (BW1), the Decisions list gives each difference in words (BW2), a second press keeps one record (BW7), the inputs are in the address (BW10); also BW6, BW8 and BW9. Only BW4 was not read again.
- **Three small faults on the new rows** (BW24 to BW26, for window 1):
  - **Worth mending before Friday:** the hover "CO2 method" still says "the warehouse holds no marginal rates yet", directly above the marginal row (BW24). The document says not to open it. Window 1 marked it at 01:54 UTC as waiting for the freeze's end; the two files that hold those words are not in the freeze's list (`scripts/scv_freeze.py files`, 339 files), and this window has told it so. Question 5.
  - The box at the top of Decisions says carbon is at the average rate only, above records that print both (BW25). Window 1's mend landed at 02:18 UTC on 11 December (main `2bdb45a70`): the box names both rates and the list gives the marginal difference beside the average one. `friday.md` step 4 says so, from the landing's code.
  - The tab prints +5,253 t where the record made from it prints +5,252 t (BW26). Window 1 leaves it until after 20 December: the tab is frozen.
- **Window 1 landed again at 01:37 UTC on 11 December** (main `8ee6938b5`). On the path it changes words only, and `friday.md` is brought to them from the landing's code, not from a browser (no local server was running):
  - Research's first paragraph says "One of the written answers" (no "ten"), and a section "Twenty more: oil and power" stands at its foot (step 5).
  - Worked record 3's line at the marginal rate now says itself why its figure is too high for curtailed hours (step 4).
  - No figure of the path is in the landing's diff.
- **Do not type in the Research box on Friday.** A typed question outside the written answers reaches a model (part D below). The stored cards, the eighteen answers of "Twenty more" and worked records 2 and 4 of Decisions were each worked a second time by hand here and are right; record 3 comes out within one percent on the older carbon table this machine holds, and its list of tables leaves out the one its prices come from (BW46, can wait).

## Thesis Builder (part B): no report cleared the bar

- **In one line:** not cleared. Nine tries, two fresh readers each, the reading rules of 6 December unchanged: nuclear 6 and 6, 6 and 6, 6 and 7 (stopped); storage 5 and 5 three times (stopped); datacenter 5 and 5, 4 and 4, its last try held. USD 15.63.
- **What the missing year was, and that it is found now.** In the last tries the readers found every Capital row right on amount, month and lead, and every company's status right. That is what the eighteen verdicts of the morning said was missing. The stage that finds it (`warehouse/thesis/events.py`) holds 39, 61 and 19 dated events for the three niches, each from a page the run read.
- **What keeps the reports under the bar now is not the year.** It is the trends (bar line 2) and the weak pages (line 5):
  - Datacenter: the warehouse holds one table for this niche, and it ends on 19 June 2026. A page the report itself cites gives a later, higher figure.
  - Storage: no series shows curtailment rising over a year, and the warehouse holds no curtailment for Texas.
  - Nuclear: one reader gave 7, one 6. What the 6 named: megawatts thermal summed where megawatts electric were wanted, and one agreement's outcome.
- **The reports and every verdict:** `docs/state/c845/reports/` (`nuc_try4` to `nuc_try6`, `dc_try4`, `dc_try5`, `st_try4` to `st_try6`, each with `_verdict_a` and `_verdict_b`).
- **The code is on `wip/c845`, not landed.** A row for window 1 in `docs/state/landing_request_window2.md`. No frozen file is touched.

**What the year was missing, and why** (the full table, by niche, with the page each was read on: [`docs/state/c845/missing_year.md`](../state/c845/missing_year.md)):

| Why it was missing | What the readers saw | What was built |
|---|---|---|
| The search never asked for the kind of event | offtake agreements with a named buyer (nuclear, all six verdicts); market designs going live, tax guidance and tariffs (storage, all six); a governor's order (datacenter, four of six) | a stage before the writer that asks for each kind of event across the whole span, on primary pages first |
| The outcome of an event was not followed | a filing to list told without its withdrawal (six of six); a permit pause told without its lifting (three) | the stage asks of each filing, pause or conditional commitment what became of it, with that date |
| The list was cut by recency, not weight | a county permit kept and January's largest deal dropped | each event carries a rank; the first rank stays before the newest |
| An event stood in one section and not in the others | a USD 5 billion commitment in Timing and Policy and not in Capital | the stage's events reach every section's notes, so one event is one fact |

## Is the ERW's value plain (part C)

- **The read:** [`docs/reviews/value-read-2026-12-10.md`](value-read-2026-12-10.md). Its first screen is the five places a stranger loses the thread, worst first.
- **The worst is the home page's first screen.** It prints nine prices with node codes and three "license needed" before it says who the ERW is for. The line that does say it ("The five groups") is at 1,240 px, under the fold. All four strangers left or guessed there. It is question 1 below, and nothing was changed.
- **What is right:** each of the four found a tool built for them once they were on it. The battery tab answers the lender in its first sentence. Ask answered the commission's staff member in 34 seconds with each year's peak, a chart, a table and its source.
- **Seven rows for window 1** (BW11 to BW17, none before Friday), **two for after the freeze** (AF5, AF6).

## After part C (part D)

- **Two more strangers,** at the foot of the value read. A datacenter developer is served fastest of the six: one click to a price on the first screen. The thread thins at "How soon?", which answers with a report of June. An energy journalist finds the Digest and the Roundup paused since November, and the page that would keep them ("Today's finding") is drawn for the internal view only. Rows BW18, BW19; AF7.
- **Research by any question, read with this window's own questions:** [`docs/state/c845/research_twenty.md`](../state/c845/research_twenty.md). Sixteen of twenty asked before the cap.
  - **No wrong number: nine answers, nine right by hand.** A false premise was corrected in the first words.
  - **Worst fault (BW20):** three refusals say the warehouse does not hold a table it holds, and that Research's own stored cards read (crude by state, gas in storage, nuclear outages). Worth mending before Friday if a typed question is shown.
  - Also: the large number on five of nine cards is not the answer (BW21); a "should I build" question was answered with a lean (BW22); "43 hours" were quarter hours added up (BW23).
- **Research's written answers (the cards behind the box), read with 297 questions and a sweep of 370 more, no model call:** [`docs/state/c845/research_edge.md`](../state/c845/research_edge.md). Sixteen files of this window's own questions, each committed before it was asked, and every figure worked a second time from the tables.
  - **What Friday's Research page shows is right.** All ten stored cards' figures, each worked by hand; the eighteen answers of "Twenty more: oil and power"; and the page's line "no wrong number" about its sixty test questions (its 30 answered sentences' figures worked by hand here, all right).
  - **A day or a period the table does not hold is refused, with what is held named** (twenty questions at 03:21 UTC: a Sunday, a month not over, a week after the latest; three answered, each right and naming the day it used). A part of a period is never given as the whole.
  - **No held grid's price is shown.** Twenty questions asked for ISO-NE's, MISO's and NYISO's prices in ten forms: every one refused, PJM's too.
  - **One typed question failed with an error's name on main until 05:01 UTC (BW59, found at 03:24 UTC; mended by window 1's landing of 05:01).** "What is the Texas evening premium?", or any question on the premium that names no year and no batteries, raised "IndexError: list index out of range", and the page printed that after "Request N:". Read on main at 05:04 UTC with no model: it is refused, with the reason that it names no year. A sweep of all 37 cards (370 questions from the cards' own words, 03:33 UTC) found no other error.
  - **A question the page itself offers is refused when typed (BW60, open).** Both stored refusal cards on the page print ten questions "it answers today". Typed word for word, nine are answered; number 4, on ERCOT's large loads, is refused as "naming NYISO", because of its own parenthesis about New York. Of all 37 a refusal offers, 14 are refused as typed.
  - **Neutral throughout:** twenty questions asking why, should, which is better, will (03:23 UTC): no card gave advice, a cause, a forecast or a verdict.
  - **Three kinds of fault were found, none on Friday's page.** All are in answers to a typed question.
    - **A word the card does not look for is dropped.** Name one member of a total, or add a condition, and the card's own figure comes back. Offshore wind got all wind (168,148 MW for 1,687 MW). Wind capacity "excluding Texas" got Texas's own 44,706 MW. A price "on weekdays" or "adjusted for inflation" got the plain one. Of forty such questions, 25 were taken and 21 answered so. Rows BW48 to BW53 (mended on window 1's branch) and BW58 (open).
    - **A last digit off by one, where a figure is rounded twice:** "8.56 cents per kWh (USD 85.7 per MWh)" for 8.565. About six in a hundred of a card's possible figures sit where it happens. This window found them from the tables first and asked 28: every one main answers is one off. Rows BW45, BW52, BW54, BW56 (mended on window 1's branch, seen right at 03:17 UTC) and BW57 (LNG in Bcf a day, battery hours: open).
    - **A wrong count.** The queue card read "steam turbine" as gas: CAISO's "9 gas projects" held two geothermal projects and a solar tower. SPP's hybrids were counted as solar and left out of batteries. Rows BW43, BW44, BW55, mended on window 1's branch.
  - **Window 1's own 82 answered test sentences beyond the sixty, worked by hand: 76 right in every figure.** The six: one wrong count and five last digits. None of the six is among the eighteen the page prints.
  - **A rebuild of a stored card on newer data could land on a wrong last digit** until window 1's branch is landed. As printed today, every stored figure is right.
  - **Window 1 mends each row within minutes,** seen mended here with the figures right.
    - Landed at 01:37 and 02:18 UTC: BW20, BW23, BW25, BW27 to BW39. The turned questions (morning for evening, fell for rose) are refused on main now.
    - Landed at 03:49 UTC (main `3d810be3f`, its head `d37c629e8`): BW40 to BW46, BW48 and BW49. Main read at 03:55: it still raises IndexError on "What is the Texas evening premium?", still gives Texas's wind for "excluding Texas", and still prints 0.34 Bcf a day for April 2016.
    - Landed at 05:01 UTC (main `4ebf80f74`, its head `12aef4085`): BW50 to BW59. Main read at 05:04 with no model: the premium question with no year is refused with its reason, "excluding Texas" is refused naming the condition, April 2016's LNG is 0.33 Bcf a day, and the Southwest Power Pool's battery projects are 279 and 50.9 GW. BW57 to BW59 were read on its head `7d76b3f10` at 03:42 UTC: the seven LNG months and Iowa's battery hours right; a question with a condition the card does not apply is refused (18 of 20, eleven naming the condition; the other two answered right); a premium question with no year is refused with its reason; none of the sweep's 370 questions raises; the page's twenty come out as printed.
    - Mended on its branch at 04:33 UTC, not landed: BW60 to BW64. Read there at 04:44 UTC with 1,306 of the grid's questions, the sweep's 370 and the 37 questions a refusal offers: all five hold. The 37 offered questions are answered as typed; a year before a source begins is refused; the District of Columbia and Puerto Rico are read, every figure right by hand; no zero count; no percent from a year below zero.
    - Open: BW47 (a day of CAISO prices, waits for the data lock), BW65 to BW72 (BW72, 05:22 UTC: a date written "October 1, 2026" or "Sept 2026" is refused, and "Oct 1 2026" gets the year in place of the day; BW71, 05:15 UTC: the line a card prints under "You asked" as what it answers, typed back, is refused or taken by another card for 9 of 37 cards; BW69 and BW70, 05:08 UTC, from thirty pairs that ask a card for its latest period and then for that period by name: the generation card refuses the month it has just given when the month is named, and six more cards do the same with their latest month or week; "the latest day" of nuclear outages gets the year to date). None is on the page, whose own questions come out as printed.
  - **A grid of every value each card takes (3,340 questions; 2,194 read on its head by 04:33 UTC, the year and month blocks by sample): no error.** Seven rows, none on the page:
    - **A name the card does not know is dropped (BW62).** The District of Columbia or Puerto Rico gets the United States' figure (30 of 30). "Washington DC" gets Washington state's price. Hydro, coal or geothermal projects in a queue get all projects (65 of 65). Crude from Japan gets Canada's.
    - **"Sold to 0 customer accounts" (BW63)** for any year from 2001 to 2007: EIA gives no count before 2008 and the card prints the zero.
    - **A rise with a negative percent (BW64).** From 2015, when the Texas evening premium was USD -0.14, the premium card prints "rose ... USD 13.79 more (-9,850.0%)". The page's own premium card starts in 2019 and is right.
    - **One MW off in four of twenty seasons (BW65).** The reserve margin card rounds its MW twice (winter 2027/2028, spring 2028, fall 2027, fall 2030). The page's card, summer 2026, is right.
    - **The first year held is refused (BW66).** LNG exports in 2015, and each month of it, are refused for want of 2014, though the table holds all of 2015 (28.4 billion cubic feet by hand). Other cards answer their first year and say the year before is not held. The same in two more cards (BW68): a spot price on a day of a series' first year, and regular gasoline in a month before diesel is held.
    - **A rank that changes from run to run (BW67).** A country that sent no crude in a year is "ranked 38 of 42" on one run and "42 of 42" on the next: five countries tie at zero and the card orders them by chance. The page asks for Canada, ranked first.
    - **1,305 of the grid's sentences worked by hand, whole cards at a time, by 04:33 UTC, all right but those of BW64 and BW65:** capacity and batteries by state 312, retail power 248, generation by fuel 102, crude imports 106, spot prices 141, nuclear outages and reactors by day 95, wind and solar 67, grid notices 59, the premium's 55 pairs, LNG 27, crude by state 25, the reserve margin 25 (19 right), ERCOT's hub years 21, peak demand, batteries added, curtailment and ERCOT's battery fleet 22. And 80 refusals for a year or month not held, each right against the table.
  - **Typing in the box on Friday is still not advised:** a question no card takes goes to the model, and on main a question copied from a refusal's list can still be refused (BW60, mended on window 1's branch, not landed). The line a card prints under "You asked" is no safer to copy: of the page's 69 stored questions that are answered, 14 lines typed back are refused or get another card (BW71, 05:20 UTC). And a date must be written one way: of thirty questions with a day or a month written several ways, 8 are answered ("1 October 2026", a month spelled whole), 18 refused ("October 1, 2026", "Sept 2026", "2026-09") and 4 get the year's figure in place of the day's ("Oct 1 2026", "2026-10-01", "10/1/2026": 8,406 MW for the day's 11,989 MW) (BW72, 05:22 UTC, the same on window 1's branch).
  - **Its guards have not cost the cards their own questions:** asked in a person's words ("offline", "households", "today"), 16 of 20 are answered, every figure right. Small rows that can wait: BW40 to BW42.
- **No fourth report niche:** none of the three cleared, so long-distance transmission was not run.

## Dollars

- **USD 17.85 of USD 20 at 23:12 UTC; no further model call in this chain.** Thesis Builder USD 15.63 (177 calls); Ask USD 0.55 (two questions on the local build); Research's sixteen questions USD 1.67. No run starts at USD 18.

## Yes or no, each with a default that holds after 24 hours

1. **Should the home page say who the ERW is for above the prices** (the line "The five groups" moved to the first screen)? Default: no change. It is a change to what the ERW says it is, so it waits for your word.
2. **Hold datacenter's last try until the ERCOT large-load table is current?** The table ends on 19 June 2026 and both readers failed the report on it. Default: yes, held.
3. **Does storage stay stopped?** It failed three times at 5 and 5. The brief's seventh line bars "a trend or title about batteries or storage", which no report on battery storage can meet; neither reader rested the verdict on it. Default: yes, stopped; the brief is not edited.
4. **Keep the short search for what the companies a report already names are** (private, listed, a subsidiary and of whom)? It searches for no company; the ruling of 8 October stands. Default: yes, kept.
5. **May window 1 mend BW24 before Friday** (words only: the hover on the battery tab that says the warehouse holds no marginal rates, directly above the marginal row)? Default: yes. Window 1 holds it for after 20 December, taking the battery tab as frozen; the freeze's own list does not cover the two files the words are in (`battery/Scenarios.tsx`, `seller/SellerScenarios.tsx`), so no waiver is needed for it. The other half of this question, the Decisions box (BW25), landed at 02:18 UTC on 11 December. Until BW24 lands, `friday.md` says not to open that hover.
