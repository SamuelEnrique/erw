# For Samuel, tonight: window 2's day of 10 December (chain 845), kept current

Lab-desktop window 2, sessions 16000 onward. Last written 02:09 UTC, 11 December 2026. Parts A to C are done; part D as far as the spending cap allowed, and since then with no model call.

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
  - The box at the top of Decisions says carbon is at the average rate only, above records that print both (BW25). Window 1 has mended it on its branch; not landed at 01:40 UTC.
  - The tab prints +5,253 t where the record made from it prints +5,252 t (BW26). Window 1 leaves it until after 20 December: the tab is frozen.
- **Window 1 landed again at 01:37 UTC on 11 December** (main `8ee6938b5`). On the path it changes words only, and `friday.md` is brought to them from the landing's code, not from a browser (no local server was running):
  - Research's first paragraph says "One of the written answers" (no "ten"), and a section "Twenty more: oil and power" stands at its foot (step 5).
  - Worked record 3's line at the marginal rate now says itself why its figure is too high for curtailed hours (step 4).
  - No figure of the path is in the landing's diff.
- **Do not type in the Research box on Friday.** A typed question outside the written answers reaches a model, and a question one word beside a stored card can get that card back (part D below).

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
- **Research's written answers (the cards behind the box), read with 164 questions and no model call:** [`docs/state/c845/research_edge.md`](../state/c845/research_edge.md). This window's twenty and seven sets more, each committed before it was asked.
  - **Two wrong figures, found at 02:05 UTC 11 December** when the 52 answers of window 1's own three test sets were each worked by hand (50 right): its queue card counts "steam turbine" as gas, so CAISO's "9 gas projects" hold two geothermal projects and a solar tower by name, and ERCOT's "141 gas projects, 90.8 GW" hold two nuclear ones (139 and 88.2 GW by the report's own fuel); and one percentage is rounded twice (11.2% printed for 11.3%). Rows BW43 to BW45; neither figure is on Friday's page. In this window's own 164 questions before that, no wrong number: every figure was worked a second time from the tables.
  - **The one fault, and it recurs:** a card takes a question that carries a word it has none for, and gives its own figure without saying so. Rows BW27 to BW39.
  - **The worst cases:** the opposite of what was asked (the morning premium gets the evening premium; "where did curtailment fall" gets where it rose; least gets most; lowest gets highest), and "how much gasoline was in US stocks" gets natural gas in storage (BW37 to BW39).
  - **On Friday's page:** of twenty questions each one word beside a stored card, eight get the card back unchanged on main as landed. The line "This card answers" above the card says what it answers; the sentence does not. One more reason not to type in the box.
  - **Window 1 mended the rows within minutes of each reaching main,** on its branch, each seen mended here with the figures right (BW20, BW23, BW27 to BW36). Landed at 01:37 UTC: the mends to BW36, without BW32. Mended on its branch and seen so here, waiting for its next landing: BW32 and BW37 to BW39, which therefore still stand on main.
  - **No held grid's price is shown.** Twenty questions asked for ISO-NE's, MISO's and NYISO's prices in ten forms, on main as landed: every one refused, PJM's too. One small row on the safe side (BW42): a question that names only Massachusetts or New York is refused as if it named the grid, though the figure asked for is EIA's public one.
  - **The eighteen answers window 1's landing put on Friday's Research page** ("Twenty more: oil and power") were each worked by hand: all right.
  - **The line "no wrong number" that the Research page prints about its sixty test questions stands:** the figures of 29 of its 30 answered sentences were worked by hand here at 02:08 UTC, every one right.
  - **The guards have not cost the cards their own questions.** A sixth set asked each card its own question in a person's words ("offline" for out of service, "households" for residential, "today" for the latest day held): 16 of 20 answered on window 1's branch, every figure right. Two small rows, neither before Friday: BW40 and BW41.
- **No fourth report niche:** none of the three cleared, so long-distance transmission was not run.

## Dollars

- **USD 17.85 of USD 20 at 23:12 UTC; no further model call in this chain.** Thesis Builder USD 15.63 (177 calls); Ask USD 0.55 (two questions on the local build); Research's sixteen questions USD 1.67. No run starts at USD 18.

## Yes or no, each with a default that holds after 24 hours

1. **Should the home page say who the ERW is for above the prices** (the line "The five groups" moved to the first screen)? Default: no change. It is a change to what the ERW says it is, so it waits for your word.
2. **Hold datacenter's last try until the ERCOT large-load table is current?** The table ends on 19 June 2026 and both readers failed the report on it. Default: yes, held.
3. **Does storage stay stopped?** It failed three times at 5 and 5. The brief's seventh line bars "a trend or title about batteries or storage", which no report on battery storage can meet; neither reader rested the verdict on it. Default: yes, stopped; the brief is not edited.
4. **Keep the short search for what the companies a report already names are** (private, listed, a subsidiary and of whom)? It searches for no company; the ruling of 8 October stands. Default: yes, kept.
5. **May window 1 mend BW24 before Friday** (words only: the hover on the battery tab that says the warehouse holds no marginal rates, directly above the marginal row)? Default: yes. Window 1 holds it for after 20 December, taking the battery tab as frozen; the freeze's own list does not cover the two files the words are in (`battery/Scenarios.tsx`, `seller/SellerScenarios.tsx`), so no waiver is needed for it. The other half of this question, the Decisions box (BW25), is in window 1's landing now in flight. Until BW24 lands, `friday.md` says not to open that hover.
