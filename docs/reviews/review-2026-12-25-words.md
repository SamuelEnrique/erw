# New words for every page a visitor will see

For Samuel. Chain 1007, 25 December 2026. Internal. Only words are offered here: no file of the site was changed and nothing was landed.

**In short.** 86 pages have a new title, one sentence with one real figure (all but 7, which have none to give), one thing to try first, plain labels and plain error messages. Today's words stand beside the new ones: put yes or no in the last column.

**Who read them.** 435 readings by an AI model, each told to be one person: a venture partner, a graduate student of history or a grid engineer. Each worked alone and saw only the new words. They were asked what the page is for and whether they would click.
On the last reading of each page, 236 of 252 would. None of them is a person: show the first five pages to three strangers before 4 January.

**How to mark it.** "Yes to all but Q8, 3.2, 7 and W4" is enough. Q is a question, 3.2 is row 2 of page 3, 7 is the whole of page 7, W is a word and D a definition. Each page has at most five rows here; its labels, buttons and messages (4,578 in all) are behind the link
in its last row, numbered the same way. Unmarked means no: nothing goes up without your word.

**If you have ten minutes,** read the eleven questions and the five pages under them. **The films' words need not wait for 4 January:** those four pages are public today. Only the line under each of three films waits, for the film to be recorded again.

## What needs your word

Each is a word you chose yourself, or a rule of yours the new words bend.

| No. | The question | Why it is asked | My advice | Yes or no |
|---|---|---|---|---|
| Q1 | "license needed" becomes "not shown without its publisher's permission"? | Your standard's words, on almost every page. Readers asked whose license, theirs or ours, and two took it for a paywall. "We need a license" was tried next, and the investor read it as a legal fault of ours. | Yes | |
| Q2 | MISO's "paused while terms are reviewed" becomes "not shown while we review MISO's terms"? | Your words in `docs/voice.md`. Readers asked what is paused, and whose terms. | Yes | |
| Q3 | Home's title becomes "US energy in numbers you can check"? | You chose "The live, citable record of the US energy system" on 18 October. It would stay as the site's one-line description. | Yes | |
| Q4 | That one-line description loses "live" and "the record"? | All nine readers of the menu and the site's description stopped there: "live" was heard as seconds old, "the record" taken for EIA's. The offer: "US energy in numbers, updated every day, each with its source". | Yes | |
| Q5 | Dates as "22 December 2026" in a sentence, not 2026-12-22? | `docs/voice.md` asks for the short form. In a sentence a reader stops at it; in tables it stays. | Yes | |
| Q6 | Three names change: "Power prices" for Prices, "Power plants" for Generators, "Ask about Texas" for Ask ERCOT? | "Prices" stands beside "Price board" and reads as the same page. To most people a generator is a machine for a power cut. ERCOT is a company that is not ours, and the button promises that it will answer. | Yes to all three | |
| Q7 | The box keeps the name "Assumptions", and only the part that opens inside it is renamed ("Your battery", "Your datacenter")? | Your ruling of 15 October named the box. The part inside took the same name, so two things are called one. | Yes | |
| Q8 | The menu group "Games" becomes "Learn"? | Your name of 12 October. Nine of the first twelve readers of the home page and the menu stopped at it: "I would never open Games at work, so I would miss the ten-minute tour, which is the part I need." | Yes | |
| Q9 | The Terms page says that a visitor may quote a figure or reprint a chart, naming us and the publisher? | You said so on 22 December for the findings only. On Terms it is the first thing readers look for, and the page does not say. | Yes, for the 557 tables whose license is settled | |
| Q10 | 15 February 2021 leaves the battery game? | It is the first day of the Texas blackouts, in which people died. The storm has its own page. | Yes | |
| Q11 | About keeps your sentence with "live, harmonized reservoir" and "GSE"? | All six readers stopped at the warehouse that is also a reservoir, and four at GSE, which is what Fannie Mae is. A plainer one stands under that page, for the day you want it. | Your sentence, your call | |

## Before 4 January: words do not mend a number

Another window reads every number of these pages: `docs/reviews/review-2026-12-25-numbers.md` on `wip/c1003-numbers`. As of 23:42 UTC on 25 December it says that **nine of the pages below should not open as they stand**, nor any `/grid` page until its row C1003-65 is mended. The nine: what a power plant could earn (`/cost-of-power/seller`),
the network page, California's grid page, `/supply`, `/forecast`, `/curtailment/where-when`, `/conditions`, `/policy` and California's heat of 2020. No figure that review calls wrong stands in a new sentence here.

## What words cannot mend

Most new labels are true today. Where code must change first, the page says "Code first". The faults that stand on more than one page:

- **A plus sign that means two things.** The price board takes real-time from day-ahead in one table and the reverse in the next; every hub's page does the reverse. One order, everywhere.
- **Peak days in California** are six a week in one table of the price board and five in another.
- **One price, two changes in a year:** 52 weeks back on Supply, 365 days or more on the price board.
- **Times in UTC** on pages that a Texan reads. The place's own time would do more than any word here.
- **The button "Show"** stands beside lists that act by themselves. Readers waited for it. Hide it when scripts run.
- **Names of our own tables** still come out of the code in some answers of Ask, under the studies and in the list of data faults, where nine entries also name your approvals.
- **"Public" counts too much.** `/data` and `/about` print 616 public tables with 178,828,531 rows. By the site's own license record, 59 of them (5,267,461 rows) are not settled, 50 of those marked "license needed". Settled: 557 tables, 173,561,070 rows.
- **The footer** says every number on the site is read from the ERW's tables. Some are typed into the pages (row C1003-118). The new footer says what is true.
- **The tour's seventh stop** sends a visitor to the Digest, which stays shut on 4 January. It must leave the tour that day.

## Landing them is its own job

- **Tests hold 718 of today's words, on 77 pages.** `docs/state/c1007/held_words.py` lists each with its test. Change the test in the same commit.
- **Three phrases are a switch:** "sent or stored", "never sent" and "nothing is uploaded" (`site/lib/usage.ts:45`). On a page that carries one, only the visit is counted. The new words keep the phrase wherever it stands today.
- **Terms and Privacy** print the day they last changed. New words there move that day.
- **The definitions belong in one file** the pages read, or the next page will write its own again.

## What the readers taught

- **Half of what they asked for was one sentence.** Of 435 changes, 216 were to the line under the title. So each page has one figure there, with its day.
- **The investor is the hardest to win:** 25 of the 34 times a reader would not click. Two reasons come back: a figure that does not say what it is worth to anyone, and a first step that is a chore (look up a word, download a file, do a problem set).
- **"Why?" follows nearly every figure.** Where our data cannot say, the new words say so in one line.

## What was not done

- **The last readings were stopped part way, on your word, to save the allowance.** Rounds 12 to 14 were to give 126 answers and gave 51; 50 of them would click. What they call wrong is kept (`docs/state/c1007/readers/round12.json` to `round14.json`) and not worked in, but for one sentence of the battery film. It touches 18 pages: `demo_battery`, `explore_peak_premium`, `forecast`, `grid_clean`, `grid_mix`, `map_resources`, `prices_compare`, `prices_ercot`, `prices_hub`, `storage_places`, `ask`, `event_caiso_2020`, `event_caiso_2022`, `event_elliott`, `event_uri`, `policy`, `ai_energy`, `play_ev`. For these the table at the end may count fewer than three readers.
- **The numbers review was last read at 23:42 UTC on 25 December.** Rows after C1003-181 are not looked at here.
- **No page was seen.** The labels were read from the code; nothing was built and no browser was opened. Where a label sits on the page is as the code says.
- **45 pages changed at the top after their last readers.** The last table of this page names them. One page has had no reader at all: "What a datacenter pays: every grid on one page" (`cost_of_power_allgrids`).
- **Eleven sorts of page have no words here,** because they stay shut on 4 January: Thesis Builder, Deals, Equities, Contracts, Shoulder, Digest, Roundup, Email, the method notes, Licenses and the Data standard. Research, Datacenters, Ask and About wait for your word and are written.

## The five pages that gain most

### 1. Home (`/`)

**Why it gains:** Everybody lands here. Four strangers read it on 10 December and all four lost the thread within fifteen seconds: the title is followed by nine prices under codes, three of them blank. The new top says what the site is, gives a figure that touches every household, and sends the reader to a state of their own.

A visitor asks: What is happening to US energy, and where can I find numbers I can trust?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 1.1 | **Title** | The live, citable record of the US energy system. | US energy in numbers you can check | |
| 1.2 | **Under the title** | (nothing) | The price of electricity for US homes rose 32.6 percent in the five years to October 2026, not adjusted for inflation. | |
| 1.3 | **Try first** | (nothing) | Pick your own state, and see what homes there pay for electricity and what its power plants run on. | |

<details><summary>Its 62 labels and messages, 1.4 to 1.65</summary>

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 1.4 | a small line of its own, under the sentence | (nothing) | A Stanford student research project, built on public data | |
| 1.5 | on the figure in the sentence under the title | (nothing) | From the federal energy statistics office (EIA): the average for all US homes | |
| 1.6 | the first words of what to try first | (nothing) | Pick your own state | |
| 1.7 | over the strip of prices | Right now | Power, gas and oil prices | |
| 1.8 | the strip: Texas | ERCOT, Hub Average | Texas average (ERCOT) | |
| 1.9 | the strip: California | CAISO, SP15 hub (south) | Southern California (CAISO) | |
| 1.10 | the strip: the plains | SPP, North hub | Central plains, north (SPP) | |
| 1.11 | the strip, on the name of each of the three places | (nothing) | Market name: {ERCOT four-hub average, CAISO SP15 or SPP North hub} | |
| 1.12 | the strip: gas | Henry Hub natural gas | Natural gas at Henry Hub | |
| 1.13 | the strip: US oil | WTI crude, Cushing | US crude oil (WTI) | |
| 1.14 | the strip: world oil | Brent crude | World crude oil (Brent) | |
| 1.15 | under each power price | real time, the interval from {time} | Real-time price, {time} Central time, {date} | |
| 1.16 | under each fuel price | daily spot, {date} | Spot price, {date} | |
| 1.17 | under the strip; the words price board are the link | Each figure opens the price board, which holds every price with its moves. | Press a price to see how it has moved, or open the price board. | |
| 1.18 | under the strip | Prices as each ISO and EIA publish them. | Published by the grid operators and EIA. Power is wholesale, before delivery. | |
| 1.19 | over the daily chart | Today's chart | Chart of the day | |
| 1.20 | under the daily chart | Drawn by code from the scanner's strongest flag of the day | Chosen and drawn by our software: a record, or a large recent change. | |
| 1.21 | under the daily chart | Source: EIA, ERW table eia_retail_fuel_prices | Source: {publisher}, {name of its report} | |
| 1.22 | under the daily chart | today's and every day's chart | More findings, each with its chart and data | |
| 1.23 | over the five groups of tools | The five groups | What you can find here | |
| 1.24 | Economics: how its line begins | What energy costs and earns | What energy costs, and who earns from it | |
| 1.25 | Economics, in its line | every price on one board | power, gas and oil prices | |
| 1.26 | Economics, in its line | the cost of power | what a datacenter pays for power | |
| 1.27 | Economics, in its line | what a battery earns | what a large battery could earn | |
| 1.28 | Economics, in its line | what a generator earns | what a new power plant could earn | |
| 1.29 | Economics, in its line | the tax on a barrel | how states tax oil and gas | |
| 1.30 | Economics: the words beside its figure | What the model's 4-hour battery in ERCOT would have earned with perfect foresight of prices | The most a four-hour Texas battery could have earned per kilowatt, before yearly costs | |
| 1.31 | Economics: the same sentence goes on | with perfect foresight of prices | {month} to {month}, had every price been known in advance; our calculation | |
| 1.32 | Economics: on that figure | 4-hour battery | Runs four hours on one charge; paid for power sold and reserve kept ready | |
| 1.33 | Grid: how its line begins | The grid as it runs | How electricity is made, moved and used | |
| 1.34 | Grid, in its line | one grid at a time | the whole country, or one grid at a time | |
| 1.35 | Grid, in its line | the network of balancing authorities and the power they trade | the power that crosses from one region to the next | |
| 1.36 | Grid, in its line | demand growth | where demand is growing | |
| 1.37 | Grid, in its line | curtailment | wind and solar power that went unused | |
| 1.38 | Grid: the words beside its figure | ERCOT's demand at {time} UTC on {date}, the newest hour held. | Power use on Texas's main grid, {time} Central time, {date} (EIA) | |
| 1.39 | Infrastructure: how its line begins | What is built, where and by whom | What is being built, where and by whom | |
| 1.40 | Infrastructure, in its line | the project map | power plants and batteries on a map | |
| 1.41 | Infrastructure, in its line | the datacenter tracker | datacenters and other very large customers | |
| 1.42 | Infrastructure, in its line | the battery fleet | the country's large batteries | |
| 1.43 | Infrastructure, in its line | the deals | the deals behind them | |
| 1.44 | Infrastructure, in its line, a new last part | (nothing) | your own state | |
| 1.45 | Infrastructure: the words beside its figure | Batteries EIA lists as operating in the US, a few standby and out-of-service units among them, nameplate power, from its monthly generator inventory. | What the large US batteries could deliver together, by EIA's list of {month} | |
| 1.46 | Analysis: how its line begins | Every answer from the tables | What the figures show | |
| 1.47 | Analysis, in its line | research on demand | findings with their data | |
| 1.48 | Analysis, in its line | a warehouse you can ask | an AI model that answers your question from our data and shows its source | |
| 1.49 | Analysis, in its line | events | storms and heat waves hour by hour | |
| 1.50 | Analysis, in its line | policy | what regulators propose and decide | |
| 1.51 | Analysis: the words beside its figure | Analyses you can run in the research library, each with the inputs you choose: seven findings, three of them in two versions, and the impact study. | longer studies, which you can run again with your own assumptions | |
| 1.52 | Games: how its line begins | Learn by playing | Where to start if energy is new to you | |
| 1.53 | Games, in its line | the battery game | run a battery for a day | |
| 1.54 | Games, in its line | the EV game | see whether an electric car would pay for itself | |
| 1.55 | Games, in its line | the tour | take the ten-minute tour | |
| 1.56 | Games, in its line | a bill built line by line | read an electric bill line by line | |
| 1.57 | Games, in its line | eleven problem sets for a class | use the problem sets in class | |
| 1.58 | Games: the words beside its figure | Batteries EIA lists as operating in ERCOT, standby and out-of-service units among them, the real fleet the battery game sets beside your own. | What the large batteries on Texas's main grid could deliver together (EIA) | |
| 1.59 | at the foot; Data and methods is the link | Every figure of the strip and the groups is read from the ERW's tables and checked against them, and today's chart from its table | Where each figure comes from, and how it is worked out: Data and methods | |
| 1.60 | Message: always, one line in place of the empty prices of the strip | license needed | New York, New England, and the Mid-Atlantic to Illinois (PJM): not shown without their publishers' permission. Midwest to Louisiana (MISO): not shown while we review MISO's terms. We have no prices for the Southeast and most of the West. | |
| 1.61 | Message: the newest price of a grid has not arrived | latest_prices has no row for ercot:HB_HUBAVG | The newest price here has not reached us yet. Press to see the earlier ones. | |
| 1.62 | Message: the newest price of a fuel has not arrived | eia_fuel_spot_prices has no row for eia:henry_hub | EIA's newest price has not reached us yet. Press to see the earlier ones. | |
| 1.63 | Message: no daily chart has been drawn | No daily chart is held yet (docs/digest/charts/ is empty). | No chart to show just now; one is drawn on most weekdays. The prices above are not affected. | |
| 1.64 | Message: a group's figure cannot be read | the table was read and holds no row for this figure | This figure is missing right now. The pages still work. | |
| 1.65 | Message: the Digest's page is open while the Digest is paused (it stays shut, so this is not drawn) | Paused: no Digest is written for now. The newest is of {date}: read it and the archive. Every past Roundup stays too. | Our brief of energy news, the Digest, is paused. The last one is of {date}, and every past issue can still be read. | |

</details>

Figure, date and file: 32.6, October 2026, `site/data/states/us.json`.

**Code first:** The hours are UTC today. "Central time" is true only once code turns the hour and the date. The words on the Deals pages and the Thesis Builder wait until those open.

### 2. Demos (`/demos`)

**Why it gains:** It is open to everyone today, with its three films, and each film says something that is not so (rows C1003-71 to 73 of the numbers review). "Demos" and a line about recordings become three questions, one answer, and under each film the sentence that makes it true. These words need not wait for 4 January.

A visitor asks: What can this site tell me, before I use it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 2.1 | **Title** | Demos | Three electricity questions, each answered in a ten-second film | |
| 2.2 | **Under the title** | Three tools, ten seconds each, recorded from the real pages. | What a battery could earn, who sends electricity to whom, and what wholesale power costs a hundred-megawatt datacenter: USD 29.85 million in North Texas, before delivery, in the twelve months to October 2026. | |
| 2.3 | **Try first** | (nothing) | Start with the third film: of the hundred hours its datacenter switched off, 38 were among the hundred most expensive. | |

<details><summary>Its 13 labels and messages, 2.4 to 2.16</summary>

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 2.4 | `/demos/battery`, title | What a battery earns | What a battery could earn, and whether it pays | |
| 2.5 | `/demos/battery`, line | Change an assumption and the answer changes: how long the battery lasts, then how it is scheduled. | Twenty years like this one would not repay the battery, even with every price known in advance (the first two results). A model, not a real battery; its debt is a fifth of the cost. | |
| 2.6 | `/demos/network`, title | The power grid as a network | Who sends electricity to whom | |
| 2.7 | `/demos/network`, line | Who sends power to whom, hour by hour: California's evening on the map, then Texas during Uri in three dimensions. | On Thanksgiving 2026 at 6 p.m. California's grid took in nearly a third of its power, 7,434 MW (6,931 at 5). The film shows less, 6,740 and 6,337, partly from neighbors' reports. | |
| 2.8 | `/demos/datacenter`, title | What a datacenter pays | What a datacenter pays for wholesale power | |
| 2.9 | `/demos/datacenter`, line | Describe a load and what it pays changes: when it turns off, then its size; then the hubs of two grids side by side. | A model: its hundred hours off, picked the day before, caught 38 of the hundred most expensive. Catching all, it would pay USD 30.10 a megawatt-hour, not 31.80. The "foreseen" saving is for 125 hours. | |
| 2.10 | the browser's tab | Demos | Three electricity questions, each answered in a ten-second film | |
| 2.11 | under each film | Recorded from the page on {date}; its figures are that day's. | Filmed from this site as it stood on {30 November 2026} | |
| 2.12 | read aloud in place of a film | {title}: a ten-second recording of the page, no sound | {title}: a ten-second film, without sound | |
| 2.13 | under each film | This demo alone | Watch it larger | |
| 2.14 | under each film, once the tools are open to visitors | Open the tool | Try it with your own numbers | |
| 2.15 | Message: a film does not start by itself, as on a phone that saves data | (nothing) | Tap the picture to start the film. | |
| 2.16 | Message: a film has not been made | Not recorded yet. | This film is not ready yet. | |

</details>

Figure, date and file: 29.85, October 2026, `docs/reviews/demos-2026-11-29.md`.

### 3. What a battery earns (`/cost-of-power/battery`)

**Why it gains:** It is sure to open. Today its first screen says that a battery "earned" money nobody was paid and "covered its debt 2.58 times"; that it does not repay its owners stands far below, in initials. The new line says both at once.

A visitor asks: How much could a grid battery earn, and does that pay for building it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 3.1 | **Title** | What a battery earns | What a grid battery could earn | |
| 3.2 | **Under the title** | What a grid battery earned from energy and from ancillary services together, by year and by stream, whether that covers its debt, and whether it is worth building. The battery is split hour by hour between the two, so nothing is counted twice. | With every price known in advance, a hundred-megawatt, 4-hour Texas battery could have made USD 8.04 million, after paying to charge, in the year to October 2026; even twenty such years would not repay its owners. | |
| 3.3 | **Try first** | (nothing) | Press 8 hours instead of 4 and see whether the extra income keeps up with the extra cost to build. | |

<details><summary>Its 131 labels and messages, 3.4 to 3.134</summary>

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 3.4 | above the title, the first of three tabs | What a datacenter pays | What a datacenter would pay | |
| 3.5 | above the title, the second tab | What a generator earns | What a power plant could earn | |
| 3.6 | above the title, the third tab | What a battery earns | What a battery could earn | |
| 3.7 | the first fold of the box | Assumptions | Your battery | |
| 3.8 | the box, under Grid, the two that open | ERCOT, CAISO | Texas (ERCOT); California (CAISO) | |
| 3.9 | the box, under Grid, the five that are closed | PJM, NYISO, ISO-NE, MISO, SPP | PJM; NYISO; ISO-NE; MISO; SPP | |
| 3.10 | the box, hover on each of the five | (nothing) | Mid-Atlantic to Illinois; New York; New England; Midwest to Louisiana; central plains | |
| 3.11 | the box, the small words after Texas | HB_HUBAVG, from 2018 | at the Texas average price, from 2018 | |
| 3.12 | the box, under Grid, the first of three links after 'Where in a grid' | hubs and zones by hours priced below zero | where prices fall below zero most often | |
| 3.13 | the box, under Grid, the second link | the lines that bind | which power lines are full | |
| 3.14 | the box, three buttons: 2 hours, 4 hours, 8 hours; each acts at once | Duration | Battery hours | |
| 3.15 | the box, the hover after Battery hours | The energy the battery stores, in hours of its rated power: a 4-hour battery stores 4 MWh for each MW | How long a full battery can run flat out before it is empty. | |
| 3.16 | the box, a choice of two | Strategy | Prices known in advance | |
| 3.17 | the first choice under Prices known in advance | Perfect foresight | Every real-time price (perfect foresight) | |
| 3.18 | the second choice under Prices known in advance | Day-ahead schedule | Only the day-ahead prices | |
| 3.19 | hover on Perfect foresight | Perfect foresight: energy at the hourly real-time price and ancillary services at day-ahead prices, all known in advance; optimistic, not a forecast, and not an upper bound | No operator knows every price in advance, so this is a generous figure. | |
| 3.20 | hover on Only the day-ahead prices | Day-ahead schedule: the battery is scheduled against day-ahead energy and ancillary prices and paid those prices, with no real-time trading; its offers are assumed to clear. | As if it knew the day-ahead prices before making its offers: still generous. | |
| 3.21 | under Size, only for Texas above 500 MW | MW sells more regulation than ERCOT buys | In many hours Texas buys less Regulation Up or Down than {size} MW | |
| 3.22 | under Size. Grid, Prices known in advance and Size wait for it; the hours do not | Show | Show the result | |
| 3.23 | the box, a switch of two | Units | Figures are for | |
| 3.24 | the two sides of Figures are for | Per kW; This battery (100 MW) | One kilowatt; The whole battery (100 MW) | |
| 3.25 | the hover after Figures are for | Per kW of rated power, or this battery: the figures for 100 MW of power. The headline's first figure is always per kW. | One kilowatt lets you compare sizes. The whole battery gives the total. | |
| 3.26 | the box, a menu | Price years | Prices of | |
| 3.27 | the choices of Prices of | Every month held; Every month held, less Winter Storm Uri (February 2021) | All months since {month}, as an average year; the same without {event} | |
| 3.28 | the choices of Prices of, a year not yet full | 2026, 10 months held, January to October (their sum, not a full year) | 2026, January to October only (part of a year) | |
| 3.29 | under Prices of | Default: the last twelve months, the page's own figure. Each window is the page's figure under those years (price_years_by_window, built from the same tables). | Pick another year to see the same battery at that year's prices. | |
| 3.30 | at the foot of the first fold | Defaults for 4 hours: capital 1,110 USD/kW and fixed O&M 22 USD/kW a year. The costs, the debt and a contract are set under Financing, below | Costs start at Lazard's published figures. Change them under Costs and debt. | |
| 3.31 | the second fold of the box | Headline figures | Results to show | |
| 3.32 | inside Results to show | Up to 6 of 8, in this order. Each is scenario A's. | Choose up to six. | |
| 3.33 | result tile 1, and its tick box | Last twelve months, all streams | Income over the last twelve months, before yearly costs | |
| 3.34 | result tile 2, and its tick box | A bad month: the 10th percentile, last 36 months | A bad month: about one in ten paid this or less | |
| 3.35 | result tile 3, and its tick box | Debt coverage, last twelve months | Debt payments covered | |
| 3.36 | under result tile 3 | revenue less fixed O&M, over debt payments of USD 2,261,119 a year: scenario A's debt, 20 percent of the cost at 8 percent over 20 years | Only {share} percent of the cost is borrowed here. The owners pay the rest. | |
| 3.37 | result tile 4, and its tick box | NPV at the hurdle rate | Net present value | |
| 3.38 | result tile 5, and its tick box | IRR | Yearly return to the owners | |
| 3.39 | result tile 6, and its tick box | Toll for 1.25 times coverage | Monthly hiring fee that covers the debt payments 1.25 times | |
| 3.40 | result tile 7, and its tick box | Payback year | Year the owners get their money back | |
| 3.41 | result tile 8, and its tick box | NPV per dollar of equity | Net present value per dollar the owners put in | |
| 3.42 | the third fold of the box | Charts | Charts to show | |
| 3.43 | inside Charts to show | Up to 3 of 4, side by side on a wide screen. Each has a Chart / Table toggle. | Choose up to three. | |
| 3.44 | the four tick boxes of Charts to show | Revenue by stream; Cash after costs; Cash after debt and tax; Debt | Income by year; Cash after yearly costs; Cash left for the owners; Debt | |
| 3.45 | inside Charts to show, a switch of three | Linear; Log; Adjusted | Even scale; Logarithmic scale; Tallest bar cut short | |
| 3.46 | the fourth fold of the box | Financing | Costs and debt | |
| 3.47 | Costs and debt | Reset all of A | Reset scenario A | |
| 3.48 | Costs and debt, a box | Capital cost, USD per kW | Cost to build, USD per kW | |
| 3.49 | Costs and debt, a box | Debt share, percent of capital cost | Borrowed, percent of the cost to build | |
| 3.50 | Costs and debt, a box | Term of the debt, years | Time to repay the debt, years | |
| 3.51 | Costs and debt, a box | Fixed O&M, USD per kW a year | Fixed yearly costs, USD per kW | |
| 3.52 | Costs and debt, a menu | Cycles a day, at most, full cycles | Full charges a day, up to | |
| 3.53 | Costs and debt, a box | Degradation, percent a year | Income lost to wear, percent a year | |
| 3.54 | Costs and debt, a box | Project life, years | Time in service, years | |
| 3.55 | Costs and debt, a box | Hurdle rate, percent a year | Return the owners ask for (hurdle rate), percent a year | |
| 3.56 | Costs and debt, a box | Investment tax credit, percent of capital cost | Federal tax credit for building, percent of the cost | |
| 3.57 | Costs and debt, the heading of four boxes | Degradation and augmentation | Another way to count wear | |
| 3.58 | under Another way to count wear, a menu | Degradation method, revenue cut, or capacity fade | How wear is counted | |
| 3.59 | the choices of How wear is counted | revenue cut; capacity fade with augmentation | less income each year; less storage each year, with new cells | |
| 3.60 | under Another way to count wear, a box | Capacity fade, percent a year | Storage lost to wear, percent a year | |
| 3.61 | under Another way to count wear, a menu: none, every 3, 5, 7 or 10 years | Augmentation, none, or every N years | New cells added | |
| 3.62 | under Another way to count wear, a box | Augmentation cost, USD per kWh added | Cost of new cells, USD per kWh | |
| 3.63 | Costs and debt, the heading of two boxes | The contract | A contract, if it has one | |
| 3.64 | under A contract, a box | Contract share, percent of the battery's power | Under contract, percent of the battery | |
| 3.65 | under A contract, a box | Contract price, USD per kW-month | The contract pays, USD per kW a month | |
| 3.66 | under every box of Costs and debt | Default 1,110. Lazard, Levelized Cost of Energy+, June 2025 (LCOS v10.0) | Starts at {value}: {source} | |
| 3.67 | the fifth fold of the box | Sensitivity | The chart 'Which setting moves the result most' | |
| 3.68 | inside that fold, a switch of two | Mode | Move each setting | |
| 3.69 | the two sides of Move each setting | Sourced range; Percent step | to its published low and high; up and down by a percent | |
| 3.70 | inside that fold, a box that shows with the second choice | Percent | By how many percent | |
| 3.71 | inside that fold, a switch of two | Measured in; NPV; IRR | And show the change in: net present value; yearly return to the owners | |
| 3.72 | the first of the page's three questions | What did it earn? | What could it have earned? | |
| 3.73 | the chart's title, and its two colors | Revenue by year, USD per kW; Energy; Ancillary services | Income by year, USD per kilowatt; Buying and selling electricity; Standing by (reserves) | |
| 3.74 | the chart, the hatched bar | Incomplete year | Part of a year | |
| 3.75 | the hover after the chart's title | This is optimistic, not an upper bound: before 2024 it is mostly payment for holding reserves, to a battery longer than any Texas then had | Generous: real batteries earn less. Before 2024 most of it is for standing by. | |
| 3.76 | the title of the income table | Income by stream | Where the income comes from | |
| 3.77 | the hover after that title | one column for each span: the last twelve months, each calendar year held, and your own window | Where two reserves pay the same, the split between them is arbitrary. | |
| 3.78 | above the income table, two menus of years | From; to | Average the years from; to | |
| 3.79 | above the income table, a tick box for each hard spell | Leave out | and leave out | |
| 3.80 | the tick boxes of and leave out | Uri; Elliott; the 2023 heat | Winter Storm Uri, 2021; Winter Storm Elliott, 2022; the heat of 2023 | |
| 3.81 | the head of the table's last column | Your window, a year | Your years, averaged | |
| 3.82 | the head of the table's first column | Stream | Paid for | |
| 3.83 | the first row | Energy (charge low, sell high) | Electricity, bought when cheap and sold when expensive | |
| 3.84 | the hover on the first row, when a figure is below zero | A figure below zero: over that span the battery paid more for the energy it charged than it was paid for the energy it sold. | Below zero: charging cost more than the electricity it sold brought in. | |
| 3.85 | the second row | Ancillary services | Reserves, all kinds | |
| 3.86 | a row under Reserves, Texas only | ECRS (from June 2023) | Contingency Reserve (ECRS), from June 2023 | |
| 3.87 | a row, and what it says for Texas | Capacity: None: an energy-only market | Capacity payments: none. Texas pays only for electricity and reserves | |
| 3.88 | the last row | Total, split hour by hour with no double counting | Total: no megawatt is sold twice in the same hour | |
| 3.89 | after the note under the income table | What else the model cannot see | What else this leaves out | |
| 3.90 | the same note, Texas only | the ERCOT node list | prices at each point of the Texas grid | |
| 3.91 | a fold under that note, Texas only | Each month: days held; the storage nodes' four-hour spread at the 10th percentile, median and 90th; the hub's; the share wider | Month by month, at the places where Texas batteries stand | |
| 3.92 | under the income table | Every month, CSV | Download every month (CSV) | |
| 3.93 | after the list of hard spells | the table, CSV | Download those days (CSV) | |
| 3.94 | under the second question | The assumptions of each scenario are set in the box on the left, under Financing; scenario A gives the headline. | Set both under Costs and debt. The results above follow scenario A. | |
| 3.95 | under the second question, a number with its own Reset | Stress test: scenario A repeats Winter Storm Uri, February 2021, 0 times over its life | If {event} came again: how many times in its life | |
| 3.96 | the table of A and B, first row | Revenue, last twelve months | Income over the last twelve months, before yearly costs | |
| 3.97 | the table of A and B, second row | The 10th-percentile month | A bad month: about one in ten paid this or less | |
| 3.98 | the table of A and B, the last result | Merchant tail after the debt and the contract | What the years after the loan is repaid are worth today | |
| 3.99 | the table of A and B, the line under the results | What differs | Where A and B differ | |
| 3.100 | the third question | What matters most | Which setting moves the result most | |
| 3.101 | the title of its chart | How far each assumption moves NPV, scenario A | How far each setting moves the net present value, scenario A | |
| 3.102 | the chart's two colors | Low case; High case | At its published low; At its published high | |
| 3.103 | under the chart | The chart as a table | The same numbers as a table | |
| 3.104 | Message: the answer in one sentence, above the tiles | Over the last twelve months a 100 MW, 4-hour battery in ERCOT would have earned USD 80.40 per kW with perfect foresight of prices, 33 percent of it from ancillary services, and would have covered its debt 2.58 times. | It would cost USD {cost} to build, by {Lazard's} figures. What it made that year, after yearly costs, covers its debt payments {times} times. But only {share} percent is borrowed, and after wear and tax {life} years like it leave the owners short. | |
| 3.105 | Message: the sentence under the table of A and B | Scenario A, 100 MW, 4-hour: at a hurdle rate of 12 percent and after federal income tax at 21 percent, NPV is USD -58.39 million. | If every year paid what the last twelve months did, less wear, scenario A would have a net present value of USD {amount}, after tax. Below zero means it earns its owners less than the {rate} percent a year they ask for. | |
| 3.106 | Message: beside what Texas's batteries were paid for reserves | Day-ahead ancillary services, January 2026 to August 2026: this model takes USD 2.14 per kW a month; ERCOT's storage resources were awarded USD 0.37 per kW of their power a month; the model is 5.71 times the awards. | Real batteries were paid far less for reserves. From {first} to {last} our calculation gives USD {model} per kilowatt a month; what Texas's batteries sold comes to USD {real} at the prices of the day. | |
| 3.107 | Message: the same for California | CAISO's market monitor reports that real batteries in its area with a full year of operation earned about USD 35 per kW from energy and USD 9 from regulation | In {year} real California batteries took in about USD {a} per kilowatt from electricity and USD {b} from Regulation Up and Down, says the grid operator's own market monitor. Our calculation gives USD {c} and USD {d}. | |
| 3.108 | Message: the note under the income table | Energy is priced at ERCOT's HB_HUBAVG hub, not the battery's own node; reserves are paid for being held and are assumed never called. | Electricity is priced at the Texas average, not at the point where the battery connects, which may pay more or less. Reserves are paid for standing by. What happens when they are called on, the electricity moved and the wear, is left out. | |
| 3.109 | Message: one month outweighs the rest (Texas, February 2021) | February 2021 (Winter Storm Uri) alone is 57 percent of everything this battery earned in the 106 months held; leave it out of your window to see the average without it. | {month} alone is {share} percent of everything in these {n} months. Tick the storm under 'and leave out' to see an average year without it. | |
| 3.110 | Message: a year is cut off at the top of the chart | 2021 is off the scale at 3,212.46 USD per kW: Winter Storm Uri, when reserve prices stood near the cap for days. | {year} runs off the chart at USD {amount} per kilowatt. In Winter Storm Uri reserve prices went far above the price cap. Today's rules would not allow them. | |
| 3.111 | Message: beside the box that repeats a storm | Default 0. USD 3,105.51 per kW a repeat | Each repeat adds USD {amount} per kilowatt, at the prices of that week. Reserve prices then went far above what the price cap has allowed since, so a repeat under today's rules would bring less. | |
| 3.112 | Message: the best and the worst year, under the table of A and B | The same 100 MW, 4-hour battery, at the model's efficiency and one cycle a day, earned USD 3,212.46 per kW in 2021 (scenario A's NPV USD 1.64 billion) in its highest whole year held and USD 87.40 per kW in 2025 in its lowest. | If every year of its life were like {best}, the best on record, its net present value would be USD {high}. If every year were like {worst}, the worst, USD {low}. | |
| 3.113 | Message: why Texas stops at October 2026; shown today to signed-in staff only | ERCOT's last twelve months end with October 2026 and stay there for now. The model needs ERCOT's day-ahead ancillary prices, which the warehouse holds to 30 October 2026: ERCOT publishes them on paths its robots file disallows | Texas stops at {month}. The calculation needs the grid operator's reserve prices, and it asks automated readers to stay off the pages that carry the newer ones. We do. | |
| 3.114 | Message: a contract is set | Scenario A's contract pays USD 60.00 per kW of the battery a year, and the market on the rest USD 40.20: USD 100.20 in all, beside USD 80.40 for the same battery with no contract | Scenario {A}: the contract pays USD {x} per kilowatt a year and the market USD {y} on the rest, USD {z} in all. With no contract it would have been USD {w}. | |
| 3.115 | Message: how to read the chart What matters most | Each row moves one assumption of scenario A to its published low case and its published high case, holds the others, and draws where NPV lands from the scenario's own NPV (the line); the longest bars are the assumptions that matter most. | Each row changes one setting of scenario {A} and leaves the rest alone. The longer the bar, the more that setting moves the result. The line down the middle is the scenario as you set it. | |
| 3.116 | Message: nothing on the chart is pointed at yet | Point at a row, or tab to it, for the two values. | Point at a row, or tap it, to read its two results. | |
| 3.117 | Message: settings with no bar on that chart | No published range, so no row: interest rate | Not drawn, because we found no published low and high for them: {list}. | |
| 3.118 | Message: A and B are the same, as they are at first | A and B hold the same assumptions. | A and B are the same so far. Change a setting of B to compare them. | |
| 3.119 | Message: a grid whose prices need a license (PJM, New York, New England) | held, not shown: license needed | not shown without its publisher's permission | |
| 3.120 | Message: MISO in the list of grids | held, not shown: license needed | not shown while we review MISO's terms | |
| 3.121 | Message: SPP in the list of grids | coming | being checked, not open yet | |
| 3.122 | Message: under the list of grids | The other five grids, in words only: PJM's prices are licensed and not held; SPP is built and in review; NYISO's, ISO-NE's and MISO's prices are held, not shown (license needed). SPP's energy prices are on the seller tab. | Five grids are closed for now, each for the reason beside it. A battery in the central plains can be seen on What a power plant could earn, without reserves. | |
| 3.123 | Message: the database did not answer | The table could not be read, so no number is shown | Our database did not answer, so there is nothing to show. Please open the page again in a minute. | |
| 3.124 | Message: no month for the battery asked for | No month is held for this battery in ERCOT. | We have no prices for this battery in {grid} yet. Try another number of battery hours or another grid. | |
| 3.125 | Message: fewer than twelve months in a row | no twelve consecutive months are held, so there is no last-twelve-months figure. | We do not have twelve months in a row for this battery, so there is no yearly figure. The chart below shows the months we have. | |
| 3.126 | Message: a figure is missing in a tile or a table | not held | we have no figure | |
| 3.127 | Message: a reserve's own row once a hard spell is left out | the products are not held by the day, so their cells are not held once an event is left out | we have no figure without the storm | |
| 3.128 | Message: no yearly return can be worked out | no single rate from -99 to 1,000 percent sets NPV to zero | No yearly return: at these prices the owners do not get their money back. | |
| 3.129 | Message: the chart What matters most has nothing to move | Scenario A has no single rate of return (from -99 to 1,000 percent), so there is no IRR to move. | This scenario has no yearly return to move. Switch the chart to net present value. | |
| 3.130 | Message: a number typed outside its limits | was typed: the field runs from 0 to 10,000, so 10,000 is used. | You typed {typed}. This box takes {low} to {high}, so {used} is used. | |
| 3.131 | Message: an address asks for a size, a grid or hours the page does not have | is outside the size field's bounds, 1 to 5,000 MW | The link asked for {asked}, which this page does not have. It shows {shown} instead. | |
| 3.132 | Message: an address names a place the page does not price | This tool prices energy at one place in ERCOT, its HB_HUBAVG hub: the hub, zone or node the address names is not held here, so the HB_HUBAVG hub is shown. | This page has one price for each grid, so it shows {place}. For other points of the Texas grid, see {link}. | |
| 3.133 | Message: the other efficiencies and charges a day cannot be offered | Round-trip efficiency and cycles a day: only the model's own step is held for ERCOT. | Only one efficiency and one number of charges a day are ready for this battery. | |
| 3.134 | Message: the menu Prices of could not be filled | The price years could not be read when the page was drawn: the last twelve months are shown. | The other years did not load. The last twelve months are shown; open the page again for the rest. | |

</details>

Figure, date and file: 8.04, October 2026, `site/data/battery_scenario_steps.json`.

### 4. The grid: the network (`/grid?view=network`)

**Why it gains:** The film on `/demos/network` leads here. The title names the Lower 48 and never says electricity or flows, and the first sentence is untrue (row C1003-41 of the numbers review). A stranger could not say what the page was for.

A visitor asks: Which parts of the country send power to which, hour by hour?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 4.1 | **Title** | The Lower 48 states | How power moves between US grids | |
| 4.2 | **Under the title** | The 70 balancing authorities of EIA-930's network, the US ones that file the form and the operators in Canada and Mexico they trade with, and the power they exchange. | Most of Texas has its own grid: in the freeze of February 2021 it drew at most 1,197 MW from its neighbors, about a fiftieth of its demand. | |
| 4.3 | **Try first** | (nothing) | Press The Texas freeze of February 2021 to watch who sent power to whom, hour by hour. | |

<details><summary>Its 99 labels and messages, 4.4 to 4.102</summary>

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 4.4 | the tab, on hover | The balancing authorities in EIA-930, with their neighbours in Canada and Mexico, and the power they exchange, with this grid in view. | Who sends power to whom, hour by hour, with Canada and Mexico. | |
| 4.5 | above the picture | Show as | Draw it as | |
| 4.6 | above the picture | Network | Circles and lines | |
| 4.7 | above the picture | Gravity | Circles, importers at the center | |
| 4.8 | above the picture | Watch: | Watch | |
| 4.9 | above the picture | Latest week held | The week to {date} | |
| 4.10 | above the picture | Texas during Uri | The Texas freeze of February 2021 | |
| 4.11 | above the picture | The June 2025 heat | The eastern heat wave of June 2025 | |
| 4.12 | above the picture | A day since | Any day since 2019 | |
| 4.13 | above the picture | Play the year | Play {year} day by day | |
| 4.14 | under them, the slider | Hour shown | Hour | |
| 4.15 | beside the slider | Eastern | {hour} on {date}, New York time | |
| 4.16 | beside the slider | Prices: off | Show wholesale prices | |
| 4.17 | above the picture | Showing: | Showing {name}, {date} to {date} | |
| 4.18 | above the picture | the hour shown | What is missing from these hours | |
| 4.19 | above the picture, when it is the map | Color the areas by: | Color the map by | |
| 4.20 | above the picture, when it is the map | Carbon | CO2 | |
| 4.21 | above the picture, when it is the map | Price | Wholesale price | |
| 4.22 | the map's price menu | The price measure | Which price | |
| 4.23 | the map's price menu | Day-ahead, the newest day | Day-ahead price, {date} | |
| 4.24 | the map's price menu | On-peak hours of that day | Peak hours of that day | |
| 4.25 | the map's price menu | That day's four dearest less four cheapest hours | Average of the day's four most expensive hours minus its four cheapest | |
| 4.26 | the map's price menu | Hours below zero, 30 days | Share of hours with a price below zero, 30 days | |
| 4.27 | on the map | Reset | Whole map | |
| 4.28 | under the map | Not on the map: no boundary in the file | {n} areas with no published border, by name | |
| 4.29 | under the map | Line width, megawatts: | Thickness of a line, in MW | |
| 4.30 | under the map | The dash runs from the exporter to the importer. | Dashes run from the area sending power to the one taking it. | |
| 4.31 | under the map | Boundaries: | Borders: {source}, {date} | |
| 4.32 | under the picture | Drag to rotate, scroll or pinch to zoom, click or tap a grid; it turns slowly until touched. | Drag to turn it. Press a circle to see who supplies that area. | |
| 4.33 | under the map | Hover a region for its name and figures, click it for its panel; hover a tie for its megawatts. | Press an area to see who supplies it. | |
| 4.34 | under the picture | Carbon intensity of generation: | Color: CO2 for each megawatt-hour made, {hour} on {date} | |
| 4.35 | under the picture | Sphere: demand (the seven ISOs) or interchange volume (the others) | Size: demand for the seven grid operators; power sent and taken for the others | |
| 4.36 | under the picture, with prices shown | Outer ring: the hub price, heavier as it is higher | Outer ring: the wholesale price, thicker as it is higher | |
| 4.37 | under the picture | Show a balancing authority: | Or pick an area by name | |
| 4.38 | that menu | none | Pick an area | |
| 4.39 | the panel of an area | CAISO's grid page | See {place} by itself | |
| 4.40 | the panel of an area | EIA region: | Part of {region} | |
| 4.41 | the panel of an area | Net imports this hour | Taken in from its neighbors | |
| 4.42 | the panel of an area | Who is supplying it, largest first | Its neighbors this hour, largest supplier first | |
| 4.43 | the panel of an area | Hub price this hour | Wholesale price this hour, at its main trading hub | |
| 4.44 | the panel of an area | Carbon intensity of generation | CO2 for each megawatt-hour made | |
| 4.45 | the panel of an area | Over the last twelve months | Over the twelve months to {month} | |
| 4.46 | the panel of an area | Trace the power | See who supplied its suppliers | |
| 4.47 | the panel of an area, while a year plays | this day | That day | |
| 4.48 | the panel of an area | What a trace is | What these flows cannot tell you | |
| 4.49 | the panel of an area | Its own facts | About this area | |
| 4.50 | the panel of an area | What it owns | Its power plants | |
| 4.51 | the panel of an area | largest plants | The {n} largest power plants | |
| 4.52 | the panel of an area | Coming and going | Planned to open and to close, {year} to {year} | |
| 4.53 | the panel of an area | What it generates | What makes its electricity | |
| 4.54 | the panel of an area | Whom it trades with | Who it sent power to and took it from, {year} | |
| 4.55 | the panel of an area | Its size | Its demand | |
| 4.56 | the panel of an area | What is said of large loads there | Datacenters and other big customers there | |
| 4.57 | the panel of an area | public rows, newest first | {n} public documents, newest first | |
| 4.58 | the panel of an area | Its region, Texas, summed over | The same for the whole of {region} | |
| 4.59 | under the picture | A grid's neighbours, last twelve months | What it sent to and took from each neighbor, {month} to {month} | |
| 4.60 | that table | Net imports, MWh | Taken in minus sent out, MWh | |
| 4.61 | that table | Share of demand | Percent of its demand | |
| 4.62 | under the picture | The seven grids, the hour shown | The seven grids whose operator runs a market, {hour} on {date} | |
| 4.63 | that table | Net export, MW | Sent out minus taken in, MW | |
| 4.64 | that table | Ties reporting | Neighbors with figures for this hour | |
| 4.65 | under that table | How these figures are signed | What a figure below zero means | |
| 4.66 | the table of one grid | Direction | In or out | |
| 4.67 | under the picture | How fresh this week is | What is missing from this week | |
| 4.68 | under the picture | why the network runs behind | Why it ends two days ago | |
| 4.69 | above the picture, for one of the thirteen regions | Choose one to open its panel: | {region} is {n} areas. Press one to see who supplies it | |
| 4.70 | Message: the sentence above the picture, the Lower 48 | Of the seven big grids, CAISO took in the most: MW more than it sent out | In that hour the largest flow between two of the seven grids whose operator runs a market was {mw} MW, from {giver} to {taker}, by {taker}'s count. Each side counts for itself, and the two can differ. | |
| 4.71 | Message: the sentence above the picture, one grid | MW more than it sent out in the hour starting, the newest that every reporting pair holds. | {place} took in {mw} MW more than it sent out at {hour} on {date}, {share} percent of its demand. The largest flow in came from {neighbor}. | |
| 4.72 | Message: under that sentence | The balancing authorities of EIA-930's network, the US ones that file the form and the operators in Canada and Mexico they trade with, and the power they exchange. | The Lower 48 is three grids, East, West and Texas, joined by a few small links. Inside them seven regional grid operators and some sixty others each keep one area in balance, and pass power to their neighbors every hour. | |
| 4.73 | Message: the hover beside it | Watch a story, replay any day since | The address of the page changes with what you look at. Copy it to show someone the same hour. | |
| 4.74 | Message: the key above the picture | Each ball is one balancing authority: larger where more power is used or traded, green where its power carries less CO2 and red where it carries more. A line is a trade between two, and the dots on it run from the one sending power to the one taking it. | Each circle is one area: green where its power released less CO2, red where more, gray where not published. Dots run from the area sending power to the one taking it. The seven grid operators' circles show demand, the others power sent and taken. | |
| 4.75 | Message: how far behind the figures are | The newest hour shown, began hours before this page was drawn | The flows end at {hour} on {date}. EIA publishes a day's flows two mornings later. | |
| 4.76 | Message: the hourly figures did not load | The hourly copy could not be read, so this is the daily copy | The hourly figures could not be loaded. These are from an older copy and end at {hour} on {date}. Reload the page in a minute. | |
| 4.77 | Message: EIA is late | EIA has published nothing newer | EIA has published no flows after {hour} on {date}. New ones appear here within an hour of EIA publishing them. | |
| 4.78 | Message: the fold on missing hours | The latest week held: refreshed | The slider starts at the last hour with every pair of neighbors reporting: {hour} on {date}. Later hours are there too, with some pairs missing. Silent for two days or more: {pairs}. | |
| 4.79 | Message: the yearly figures did not load | The last twelve months could not be read, so the panel shows none: | The yearly figures could not be loaded; the hour's are not affected. Reload the page in a minute. | |
| 4.80 | Message: a story or a year did not load | could not be loaded | {name} could not be loaded. Press it again. | |
| 4.81 | Message: a shared address names an hour that has passed out of the week | is no longer in this view; the newest is shown. | The hour in this link has left the week shown. Pick its day under Any day since 2019. | |
| 4.82 | Message: EIA has nothing for the day chosen | EIA's file holds no flow for this day: nothing is drawn between the grids, and nothing stands in for it. | not published: EIA has no flows for this day. Try the day before or after. | |
| 4.83 | Message: EIA has only part of the day chosen | EIA's file holds of the usual pairs for this day: what is not drawn was not reported. | Only {n} of the usual {m} pairs of neighbors reported this day. A missing line is a missing report, not a line at rest. | |
| 4.84 | Message: the browser cannot draw the picture | This browser cannot draw 3D (WebGL is not available), so the network is not shown. | Your browser cannot draw this picture. Choose Map above: it shows the same flows. | |
| 4.85 | Message: the panel, an area's demand is missing | its demand for this hour is not held | we have no figure for its demand in that hour | |
| 4.86 | Message: the panel, no neighbor reported | no tie reported this hour | no flow published for this hour | |
| 4.87 | Message: the panel, a price that needs a license | Not shown: PJM's prices are licensed | not shown without its publisher's permission | |
| 4.88 | Message: the panel, an area with no market price | No public hub price in the warehouse | we have no figure: this area has no public market price | |
| 4.89 | Message: the panel, a share is not shown | Not held: a share needs the grid's demand, which this view gives for ERCOT, CAISO and SPP only | Worked out for Texas, California and the central plains only so far. | |
| 4.90 | Message: the panel, three counts differ | The three measures disagree | EIA's figures can be added up in three ways: neighbor by neighbor, by the area's own total, or as what it used minus what it made. They give {low} to {high} percent. | |
| 4.91 | Message: the panel, how many days stand behind the year | days held, left out | {n} of {m} days counted. The others were not published whole. | |
| 4.92 | Message: the panel, no supplier found | No neighbour supplied it on net over this period. | Over these days it sent every neighbor at least as much as it took. | |
| 4.93 | Message: the fold on suppliers' suppliers | These are physical flows over the ties, as each balancing authority reported them: not contracts, and not where the power was generated. A supplier's own suppliers are its net inflows over the same period; nothing says their power is the power passed on. | These are flows on the lines, not contracts. The second step shows where each supplier's own power came from in the same days. EIA's figures do not say whether it was the same power that was passed on. | |
| 4.94 | Message: the table of neighbors, nothing picked | Click a grid, or choose one above. | Press a circle in the picture, or pick an area by name above. | |
| 4.95 | Message: the table of neighbors, an area without a year | the neighbours' twelve months need a grid's demand, which the table behind them | Worked out for Texas, California and the central plains only so far. Pick one of them above. | |
| 4.96 | Message: the map, prices on their way | Reading the prices... | Loading the prices | |
| 4.97 | Message: the map, prices did not load | The price file is not on the site yet. | The prices did not load. Reload the page in a minute, or color the map by CO2. | |
| 4.98 | Message: the map, areas without a color | Blank: (license needed or paused), and areas with no public price | Blank: {places}, whose prices we may not show, and areas with no public price. | |
| 4.99 | Message: the panel's facts have not arrived or do not exist | Not held: the server has no facts file for | We have no figures yet on this area's plants or demand. | |
| 4.100 | Message: the panel's facts, an area that sends out more than it takes | It sent out, net, power equal to percent of its demand. | On balance it sent out electricity equal to {share} percent of what it used. | |
| 4.101 | Message: the panel's facts, an area that takes in more than it sends | Net imports met percent of its demand. | Its neighbors supplied {share} percent of what it used. | |
| 4.102 | Message: the figures of one grid are missing for the hour | the snapshot holds no flow for | EIA has no flows for {place} at {hour} on {date}. Move the slider back a few hours. | |

</details>

Figure, date and file: 1,197, February 2021, `site/public/network/story_uri_2021.json`.

**Code first:** The view should not open until its first sentence is mended (row C1003-41). No `/grid` page opens before row C1003-65 of the numbers review is mended.

### 5. Prices (`/prices`)

**Why it gains:** The plainest question on the site, what does power cost near me, is answered in codes such as TH_ZP26_GEN-APND, and an empty cell names our own tables. With names, one figure and one thing to do, a visitor can find the nearest city.

A visitor asks: What does wholesale power cost at this hour in Texas, California and the central plains?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 5.1 | **Title** | Power prices | Wholesale power prices in Texas, California and the central plains | |
| 5.2 | **Under the title** | The newest real-time and day-ahead power prices at every public hub and zone of six ISOs, refreshed every 15 minutes, from each ISO's market data. | On Christmas Day, 25 December 2026, the day-ahead price of wholesale power averaged USD 44.93 per megawatt-hour in Northern California and USD 9.37 in Texas. | |
| 5.3 | **Try first** | Select a hub or zone for its last 30 days. | Press Texas average, in the first table: a chart shows its last thirty days, hour by hour. | |
| 5.4 | **In the menu** | Prices | Power prices | |

<details><summary>Its 27 labels and messages, 5.5 to 5.31</summary>

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 5.5 | above the title | Every hub and zone | Newest prices, every place we show | |
| 5.6 | above the title | ERCOT | Texas prices, evening against early afternoon | |
| 5.7 | under the title | Tables and licenses | Sources and licenses | |
| 5.8 | under the title | where power is cheap | Compare every place over the last month or the last year | |
| 5.9 | under the title | Method | How these figures are worked out | |
| 5.10 | above each grid's table | ERCOT | Texas (ERCOT) | |
| 5.11 | every table | Hub or zone | Place | |
| 5.12 | every table, first column | HB_HUBAVG | Texas average | |
| 5.13 | California's table, first column | TH_SP15_GEN-APND | Southern California | |
| 5.14 | the central plains' table, first column | SPPNORTH_HUB | Central plains, north | |
| 5.15 | every table, beside one place | main | our pick to stand for this grid | |
| 5.16 | every table | Real time, USD/MWh | Real-time price, USD per megawatt-hour | |
| 5.17 | every table | Interval start (UTC) | Starting at, {Texas} time | |
| 5.18 | every table, after the time | 15-minute settlement point price | for 15 minutes | |
| 5.19 | every table | Day-ahead, this hour or the newest held, USD/MWh | Day-ahead price for this hour, USD per megawatt-hour | |
| 5.20 | every table | Hour start (UTC) | Hour starting, {Texas} time | |
| 5.21 | every table, beside the hour | (newest held) | (an earlier hour, the newest we have) | |
| 5.22 | Message: always, under the title: the grid with no table | prices are licensed for internal use and are not shown. | We show Texas, California and the central plains. Prices for PJM (New Jersey to Illinois), New York and New England need their publishers' permission to be shown here, and we are reviewing MISO's terms. Most of the Southeast and West have no such market. | |
| 5.23 | Message: always, under the title | refreshed every 15 minutes | Real-time prices are read every 15 minutes, day-ahead prices once a day, at {eleven} hubs. | |
| 5.24 | Message: New York and New England: both price cells | license needed | not shown without its publisher's permission | |
| 5.25 | Message: the Midwest (MISO): both price cells | license needed | not shown while we review MISO's terms | |
| 5.26 | Message: the read of the newest prices failed | real-time prices | The real-time prices did not load. Reload the page in a minute; the day-ahead prices below are not affected. | |
| 5.27 | Message: the read of one grid's day-ahead prices failed | day-ahead | The day-ahead prices for {grid} did not load. Reload the page in a minute. | |
| 5.28 | Message: a grid with no price at all in the last day | rows in latest_prices or | We have no price for {grid} from the last day. The operator may be late, or our reading of it may have failed; each place's page still has its last month. | |
| 5.29 | Message: a place with no real-time price | no data: not in latest_prices | no real-time price yet | |
| 5.30 | Message: a place with no day-ahead price in the last day | row since | no day-ahead price since {time}, {Texas} time | |
| 5.31 | Message: the hover of an earlier hour's day-ahead price | no data: this hour is not in | The day-ahead price for this hour has not reached us yet. The newest we have is for the hour starting {time}, {Texas} time. | |

</details>

Figure, date and file: 44.93, 25 December 2026, `site/data/board.json`; 9.37, 25 December 2026, `site/data/board.json`.

## Every other page, in the order of the menu

### Home, and what every page carries

Above: Home is number 1.

#### 6. The header, the menu, the footer and the pieces every page shares (`every page`)

A visitor asks: What is this site, and where do I find what I came for?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 6.1 | **Title** | ERW | Energy Research Warehouse | |
| 6.2 | **Under the title** | The live, citable record of the US energy system: prices, flows, projects, deals and policy across power, gas, oil, nuclear, renewables, storage and transmission. | The live, citable record of the US energy system: what power, natural gas and oil cost, how electricity is made and used, and what is being built. | |
| 6.3 | **Try first** | (nothing) | In the menu, press Infrastructure, then States, for what homes pay in yours; or Economics, then Datacenters, for what one pays for power. | |
| 6.4 on | The rest | [99 labels and messages](words-2026-12-25/shared.md) | side by side | |

**Code first:** Every chart by the hour prints UTC. The place's own time needs code; until then the label must say UTC.

### The tour and the films

Above: Demos is number 2.

#### 7. The tour (`/tour`)

A visitor asks: I know little about US energy: where do I start, and how long will it take?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 7.1 | **Title** | The tour | A ten-minute tour of US electricity | |
| 7.2 | **Under the title** | 16 stops through the Energy Research Warehouse for a first visit, about 10 minutes in all: the three tools, the grid, research, the price board and the daily digest, then the whole country: every region of the grid, a storm across the country, demand in every region. Each stop says what to look at and opens the page. | The tour runs from what makes US electricity, 41 percent of it natural gas in the twelve months to October 2026, to prices, demand and what is being built. | |
| 7.3 | **Try first** | (nothing) | Press Start the tour. Each stop names one thing to look for on another page: open it, look, then come back for the next. | |
| 7.4 on | The rest | [5 labels and messages](words-2026-12-25/tour.md) | side by side | |

Figure, date and file: 41, October 2026, `site/data/states/us.json`.

**Code first:** The Digest is stop 7 and stays shut: it must leave the list, and the count of stops with it. Five of six readers asked for each stop's chart inside the tour, or a Next button on the page it opens.

#### 8. One stop of the tour (`/tour/1 and on`)

A visitor asks: What should I look at here, and where do I go next?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 8.1 | **Title** | What a battery earns | What a grid battery could earn | |
| 8.2 | **Under the title** | A grid battery of your size in ERCOT or CAISO: what it earned from selling power and from the grid's reserves, year by year, and whether that pays for building it. | A battery buys cheap power, sells it later and is paid to stand in reserve: what a year could have earned, had every price been known in advance, and whether twenty like it repay the cost. | |
| 8.3 | **Try first** | Read "What did it earn?", then "Is it worth building?". Change the battery's hours under "Assumptions" and watch both move. | Open the full page. Under Battery hours, press 8 instead of 4, and see whether the extra income keeps up with the extra cost. | |
| 8.4 on | The rest | [60 labels and messages](words-2026-12-25/tour_stop.md) | side by side | |

No figure: The words above are the first stop's. A stop carries no figure of its own (site/lib/tour.ts): the page it opens gives one, with its date, and a second copy here would fall behind it. See the first of the doubts.

**Code first:** check-tour.mjs looks for the names in quotation marks and must be given the new ones. Stop 2 must not lead to the solar view until row C1003-19 is mended.

#### 9. Film: a battery (`/demos/battery`)

A visitor asks: What could a grid battery earn, and is it worth building?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 9.1 | **Title** | What a battery earns | A ten-second film of what a battery could earn | |
| 9.2 | **Under the title** | Change an assumption and the answer changes: how long the battery lasts, then how it is scheduled. | With every price known in advance, a hundred-megawatt four-hour battery could have made USD 8.04 million in Texas in the year to October 2026; twenty such years would not repay it. | |
| 9.3 | **Try first** | (nothing) | Watch the bars: when the battery lasts two hours instead of four, it earns less in every year shown. | |
| 9.4 on | The rest | [9 labels and messages](words-2026-12-25/demo_battery.md) | side by side | |

Figure, date and file: 8.04, October 2026, `docs/reviews/demos-2026-11-29.md`.

**Code first:** The line under the film stays until the film is recorded again (row C1003-73).

#### 10. Film: the grid network (`/demos/network`)

A visitor asks: Where does electricity travel, and what happens in a storm?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 10.1 | **Title** | The power grid as a network | A ten-second film of who sends electricity to whom | |
| 10.2 | **Under the title** | Who sends power to whom, hour by hour: California's evening on the map, then Texas during Uri in three dimensions. | California's evening, then Texas in a winter storm: on the morning of 15 February 2021 wholesale power there cost USD 8,910 per megawatt-hour, and its few lines to other grids brought almost none. | |
| 10.3 | **Try first** | (nothing) | Watch California as evening comes: beside the map, the list shows which neighboring grids send it electricity. | |
| 10.4 on | The rest | [8 labels and messages](words-2026-12-25/demo_network.md) | side by side | |

Figure, date and file: 8,910, 15 February 2021, `docs/reviews/demos-2026-11-29.md`.

**Code first:** The line under the film stays until the film is recorded again (row C1003-72).

#### 11. Film: a datacenter (`/demos/datacenter`)

A visitor asks: What would a large datacenter pay for its power?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 11.1 | **Title** | What a datacenter pays | A ten-second film of what a datacenter pays for power | |
| 11.2 | **Under the title** | Describe a load and what it pays changes: when it turns off, then its size; then the hubs of two grids side by side. | A hundred-megawatt Texas datacenter would have paid USD 29.85 million for wholesale power in the year to October 2026, or USD 27.54 million by switching off for a hundred hours that looked expensive the day before. | |
| 11.3 | **Try first** | (nothing) | Watch the cost on the right fall when the datacenter switches off for a hundred hours, about four days of the year. | |
| 11.4 on | The rest | [8 labels and messages](words-2026-12-25/demo_datacenter.md) | side by side | |

Figure, date and file: 29.85, October 2026, `docs/reviews/demos-2026-11-29.md`; 27.54, October 2026, `docs/reviews/demos-2026-11-29.md`.

**Code first:** The line under the film stays until the film is recorded again (row C1003-71).

### Economics

Above: Prices is number 5.

#### 12. Price board (`/board`)

A visitor asks: What do power, natural gas and oil cost in the United States, and which way are they moving?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 12.1 | **Title** | Price board | US power, natural gas and oil prices | |
| 12.2 | **Under the title** | (nothing) | Day-ahead wholesale power in Texas averaged USD 27.88 per megawatt-hour on 24 December 2026, 36.9 percent more than on the same day a year before. | |
| 12.3 | **Try first** | Click any row to open it in the markets workbench. A group opens and closes on its title; every row is in the page either way. | Press What evening electricity has cost in Texas since 2015: ten years ago the evening cost no more than the afternoon. | |
| 12.4 on | The rest | [177 labels and messages](words-2026-12-25/board.md) | side by side | |

Figure, date and file: 27.88, 24 December 2026, `site/data/board.json`; 36.9, 24 December 2026, `site/data/board.json`.

**Code first:** Two states share one wording: a figure we may not show, and one its publisher only sells. Code must tell them apart.

#### 13. Prices: ERCOT (`/prices?tab=ercot`)

A visitor asks: How much more does wholesale power cost in Texas in the evening than in the early afternoon?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 13.1 | **Title** | ERCOT peak premium | Wholesale power prices in Texas, evening against early afternoon | |
| 13.2 | **Under the title** | real-time prices spread across the day, for each hub and each year since 2015, from ERCOT's settlement point prices. | In 2025 the median real-time price of wholesale power in Texas was USD 37.04 per megawatt-hour from four to nine in the evening, and USD 22.52 from noon to four. | |
| 13.3 | **Try first** | (nothing) | Under Place, pick West Texas hub, and read the figure named How much more the evening cost. | |
| 13.4 | **In the menu** | ERCOT | Texas (ERCOT), evening against midday | |
| 13.5 on | The rest | [39 labels and messages](words-2026-12-25/prices_ercot.md) | side by side | |

Figure, date and file: 37.04, 2025, `docs/reviews/explore-model-audit-2026-11-26/ercot_tab_first_state.html`; 22.52, 2025, `docs/reviews/explore-model-audit-2026-11-26/ercot_tab_first_state.html`.

#### 14. One hub's prices (`/prices/ercot%3AHB_HUBAVG`)

A visitor asks: What has wholesale power cost in Texas over the last thirty days, hour by hour?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 14.1 | **Title** | ERCOT, Hub Average | Wholesale power in Texas, hour by hour | |
| 14.2 | **Under the title** | (nothing) | The day-ahead price of wholesale power in Texas averaged USD 23.40 per megawatt-hour over the thirty days to 24 December 2026, a little over two cents a kilowatt-hour. | |
| 14.3 | **Try first** | (nothing) | Under Compare with, pick Southern California: a table shows in how many hours of the last thirty days Texas was cheaper. | |
| 14.4 on | The rest | [32 labels and messages](words-2026-12-25/prices_hub.md) | side by side | |

Figure, date and file: 23.40, 24 December 2026, `site/data/board.json`.

**Code first:** Peak hours are counted in Central time and the chart is in UTC: one clock needs code.

#### 15. Where power is cheap (`/prices/compare`)

A visitor asks: Where is wholesale power cheapest in Texas, California and the central plains?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 15.1 | **Title** | Where power is cheap | Cheapest wholesale power in Texas, California and the central plains | |
| 15.2 | **Under the title** | side by side: the average price, how often it falls below zero or climbs above USD 200, how far the dearest hours of the day stand above the cheapest, and how clean the grid behind it is. | Over the twelve months to October 2026, day-ahead wholesale power averaged USD 29 per megawatt-hour on the southern central plains, around Oklahoma, the cheapest place shown, and USD 39 in Austin, the most expensive. | |
| 15.3 | **Try first** | (nothing) | Under Sort by, press Hours below zero: the places where sellers most often paid to have their power taken come first. | |
| 15.4 on | The rest | [38 labels and messages](words-2026-12-25/prices_compare.md) | side by side | |

Figure, date and file: 29, October 2026, `site/data/price_compare.json`; 39, October 2026, `site/data/price_compare.json`.

#### 16. Explorer: ERCOT peak premium (`/explore/ercot-peak-premium`)

A visitor asks: How has the wholesale price of evening power in Texas changed since 2015?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 16.1 | **Title** | ERCOT peak premium | Wholesale evening power in Texas, year against year | |
| 16.2 | **Under the title** | The peak premium is how much higher and how much wider ERCOT's real-time price runs from 16:00 to 21:00 than at midday: the peak median minus the midday median, and the peak block's interquartile range (Q3 minus Q1), for each hub and each year or month since 2015. | In Texas in 2025, the median wholesale price of power was USD 14.52 higher per megawatt-hour from four to nine in the evening than from noon to four; in 2015, USD 0.16 lower, unadjusted for inflation. | |
| 16.3 | **Try first** | (nothing) | Under Time of year, pick August: see whether the evening cost more than the early afternoon in each of the two years. | |
| 16.4 on | The rest | [52 labels and messages](words-2026-12-25/explore_peak_premium.md) | side by side | |

Figure, date and file: 14.52, 2025, `docs/reviews/explore-model-audit-2026-11-26/peak_default_view.html`; 0.16, 2015, `docs/reviews/explore-model-audit-2026-11-26/peak_default_view.html`.

**Code first:** From 2 January the page opens on 2015 against 2026 (row C1003-136): the sentence must be filled by code.

#### 17. Supply and trade (`/supply`)

A visitor asks: Does the US have more natural gas and oil stored than usual, and who sends electricity to whom?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 17.1 | **Title** | Supply and trade | US natural gas, oil and electricity supply against recent years | |
| 17.2 | **Under the title** | Tighter or looser than last week, last year and normal for the season | The US emergency oil reserve held 263.1 million barrels on 11 December 2026, 36.2 percent less than a year before. | |
| 17.3 | **Try first** | (nothing) | Press Emergency oil reserve, last row of the second table: a chart sets this year against the five years before. | |
| 17.4 on | The rest | [183 labels and messages](words-2026-12-25/supply.md) | side by side | |

Figure, date and file: 263.1, 11 December 2026, `site/data/supply.json`; 36.2, 11 December 2026, `site/data/supply.json`.

**Code first:** The page should not open until row C1003-100 is mended: gas in storage against normal is not worked EIA's way. The oil reserve should be the first card. Two states share one wording: a figure we may not show, and one its publisher only sells. Code must tell them apart.

#### 18. Severance tax (`/severance`)

A visitor asks: How much of my oil or gas does the state take, and could it be less?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 18.1 | **Title** | Severance tax calculator: Texas, Louisiana, New Mexico | What an oil or gas well owes in state tax | |
| 18.2 | **Under the title** | What a month of oil, gas or condensate owes in state production taxes at the base rate, what it owes with the reduced rates and exemptions a well may qualify for, and the difference. | Texas took in USD 5.88 billion from its severance tax on oil in the fiscal year 2026, yet a well brought back after two idle years can owe none of this tax for five years. | |
| 18.3 | **Try first** | (nothing) | Press Two-Year Inactive Well Exemption and see the tax on a thousand barrels fall to zero. | |
| 18.4 on | The rest | [44 labels and messages](words-2026-12-25/severance.md) | side by side | |

Figure, date and file: 5.88, 2026, `site/data/severance_collections.json`.

**Code first:** Prices and rates must name their months: Texas's newest certified price on the page is August's, and New Mexico's district rates are last year's (rows C1003-166 and 167).

#### 19. Severance tax for a lease (`/severance?tab=lease`)

A visitor asks: What tax do my wells owe the state, and which of them may owe less?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 19.1 | **Title** | Severance tax for a lease: every well, every month | State tax on all the wells of a lease | |
| 19.2 | **Under the title** | For each well and month the tool computes the state production tax at the base rate and with the reduced rates you tick, and flags each rule whose thresholds the well's own numbers meet, with the statute or agency page that states it. | Taxed in full, Texas's oil would have brought the state USD 7.18 billion in the fiscal year 2026; it took in USD 5.88 billion, partly because some wells owe less or nothing. | |
| 19.3 | **Try first** | (nothing) | Press Try it with made-up wells and see which of them may owe less tax. | |
| 19.4 on | The rest | [58 labels and messages](words-2026-12-25/severance_lease.md) | side by side | |

Figure, date and file: 7.18, 2026, `site/data/severance_collections.json`; 5.88, 2026, `site/data/severance_collections.json`.

#### 20. Local impact (`/impact`)

A visitor asks: How many jobs and how much tax would a power plant or a datacenter bring to my state?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 20.1 | **Title** | Local impact | Jobs and taxes from a datacenter or power plant | |
| 20.2 | **Under the title** | Jobs, earnings and state and local taxes of a wind, solar (photovoltaic or concentrating), gas, geothermal, coal or biomass plant or a datacenter, year by year from its construction to the end of its operation, with their present value: two scenarios side by side. | A typical announced datacenter promises 54 permanent jobs for each billion dollars it costs, and at least 25 states waive state sales tax on its equipment, by documents read up to 27 November 2026. | |
| 20.3 | **Try first** | (nothing) | Pick Datacenter under What is built, then Virginia under State, and see the jobs that stay and the sales tax the state gives up. | |
| 20.4 on | The rest | [131 labels and messages](words-2026-12-25/impact.md) | side by side | |

Figure, date and file: 54, 27 November 2026, `site/data/forecast/datacenter_announced.json`; 25, 27 November 2026, `site/data/forecast/datacenter_rules.json`.

**Code first:** The page should open on a datacenter (`/impact?tech=datacenter&state=va`), not on a Texas wind farm. A state whose rule we have without its local rate needs its own message (row C1003-168).

### Batteries, power plants and datacenters

Above: What a battery earns is number 3.

#### 21. What Texas's batteries were awarded (`/cost-of-power/battery/awards`)

A visitor asks: How much do real batteries in Texas take in, beside what they could have?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 21.1 | **Title** | What Texas's batteries were awarded day-ahead | What real batteries in Texas took in | |
| 21.2 | **Under the title** | What this is not. These are day-ahead awards only: no real-time settlement, no deployment energy, no contracts. So this is a floor on market revenue and not what any battery earned. It is what ERCOT's storage resources were awarded in the day-ahead market, each award at the price ERCOT printed beside it, 60 days after the day. | Every hundred megawatts of batteries in Texas took in about USD 717,000 from the market in the six months to July 2026, little more than a third of what perfect timing would have brought. | |
| 21.3 | **Try first** | (nothing) | Point at a month in the chart to see how much came from electricity and how much from standing by. | |
| 21.4 on | The rest | [85 labels and messages](words-2026-12-25/battery_awards.md) | side by side | |

Figure, date and file: 717,000, July 2026, `docs/methods/ercot_storage_realtime.md`.

**Code first:** The sentence is worked out at the foot of the page today and must be printed at the top.

#### 22. What a battery saves a customer (`/battery/customer`)

A visitor asks: How much would a battery take off my business's power bill?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 22.1 | **Title** | What a battery saves a customer | What a battery saves on a business power bill | |
| 22.2 | **Under the title** | A business that pays a demand charge can lower its bill with a battery in two ways: by discharging through its peak, so the highest demand on the meter is lower, and by charging when energy is cheap and discharging when it is dear. | A hundred-kilowatt, 4-hour battery could take USD 11,830 a year off the power bill of a mid-sized business in Seattle, at the city's rates of 2026 and before the battery is paid for. | |
| 22.3 | **Try first** | Type your own bill and a battery's size to see what each is worth. | Type 8 under How long your peak lasts and see how much of the saving goes. | |
| 22.4 on | The rest | [53 labels and messages](words-2026-12-25/battery_customer.md) | side by side | |

Figure, date and file: 11,830, 2026, `docs/methods/battery_customer.md`.

**Code first:** The page can give a battery more than its power allows once a visitor types a size (rows C1003-116 and 117).

#### 23. What a generator earns (`/cost-of-power/seller`)

A visitor asks: What could a solar farm, a wind farm or a gas plant earn selling its electricity?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 23.1 | **Title** | What a generator earns | What a power plant could earn | |
| 23.2 | **Under the title** | What a solar plant, a wind plant, a battery or a gas peaker earned selling at the hub price: by year, the price it received against the flat average, whether that covers its debt, and whether it is worth building, with or without a contract. | At real-time wholesale prices, Texas solar power was worth 46 percent more than the average price in 2023, and 28.5 percent less than the average in the twelve months to October 2026. | |
| 23.3 | **Try first** | (nothing) | Pick Gas peaker under Kind of plant and see what a plant that, unlike solar, waits for good prices could have earned. | |
| 23.4 | **In the menu** | Generators | Power plants | |
| 23.5 on | The rest | [110 labels and messages](words-2026-12-25/seller.md) | side by side | |

Figure, date and file: 46, 2023, `site/data/seller/capture.json`; 28.5, October 2026, `site/data/seller/capture.json`.

**Code first:** The page should not open until row C1003-19 is mended: a Texas solar plant's income stands about a fifth too high.

#### 24. What a datacenter pays (`/cost-of-power`)

A visitor asks: What would a datacenter pay for its electricity, and where would it pay less?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 24.1 | **Title** | Datacenters | What a datacenter would pay for wholesale electricity | |
| 24.2 | **Under the title** | What a large load pays for power, grid by grid | At each hour's real-time wholesale price, with no contract, a hundred-megawatt datacenter in North Texas would have paid USD 29.72 million for electricity in the twelve months to November 2026, before delivery, taxes and fees. | |
| 24.3 | **Try first** | (nothing) | Pick California (CAISO) under Grid and see what the same electricity would have cost at wholesale prices there. | |
| 24.4 on | The rest | [174 labels and messages](words-2026-12-25/cost_of_power.md) | side by side | |

Figure, date and file: 29.72, November 2026, `site/data/curtailment/free_energy.json`.

**Code first:** 2026 must not be a choice until row C1003-75 is mended: ten months are charged as a whole year.

#### 25. What a datacenter pays: every grid on one page (`/cost-of-power?view=allgrids`)

A visitor asks: How do the regions of the country compare as places for a new datacenter?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 25.1 | **Title** | Datacenters | How US regions compare for a new datacenter | |
| 25.2 | **Under the title** | What a large load pays for power, grid by grid | On average, a datacenter's electricity came with three times as much CO2 in the Midwest as in California in the year to November 2026: 453 kilograms a megawatt-hour against 143. | |
| 25.3 | **Try first** | Press a place's name for everything its file holds. | Press your region's name to see its peak demand, its CO2, the power plants waiting to connect and the rules for large users. | |
| 25.4 on | The rest | [151 labels and messages](words-2026-12-25/cost_of_power_allgrids.md) | side by side | |

Figure, date and file: 453, November 2026, `site/data/siting/regions/table.json`; 143, November 2026, `site/data/siting/regions/table.json`.

#### 26. What a datacenter pays: grid by grid (`/cost-of-power?view=grids`)

A visitor asks: On which grid, and at which hour, is wholesale electricity cheap?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 26.1 | **Title** | Datacenters | Where and when wholesale electricity is cheap, on three grids | |
| 26.2 | **Under the title** | What a large load pays for power, grid by grid | In Texas in November 2026, the real-time wholesale price averaged USD 52.97 a megawatt-hour at five in the afternoon and 19.31 at nine in the morning: when a datacenter runs can matter more than where. | |
| 26.3 | **Try first** | (nothing) | In the Texas chart of hours, press or point at any square of November 2026 to read the price at that hour. | |
| 26.4 on | The rest | [53 labels and messages](words-2026-12-25/cost_of_power_grids.md) | side by side | |

Figure, date and file: 52.97, November 2026, `site/data/datacenter/ercot_2026.json`; 19.31, November 2026, `site/data/datacenter/ercot_2026.json`.

**Code first:** A month that is not over needs "so far", or the page takes the newest whole month (row C1003-62).

### The grid

Above: The grid: the network is number 4.

#### 27. The grid: the Lower 48 (`/grid`)

A visitor asks: How much electricity is the United States using, and what is making it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 27.1 | **Title** | The Lower 48 states | US electricity, hour by hour and year by year | |
| 27.2 | **Under the title** | What the grid is doing in the latest hours held, and what generates the power: now, the average day of any month, year after year, and how hard the system works. | US power plants made 4.43 billion megawatt-hours of electricity in 2025, more than in any other year since 2001. | |
| 27.3 | **Try first** | (nothing) | Under Pick a grid, press Texas (ERCOT) to see how much power most of Texas is using and what makes it. | |
| 27.4 on | The rest | [80 labels and messages](words-2026-12-25/grid_us48.md) | side by side | |

Figure, date and file: 4.43, 2025, `site/data/mix_history.json`; 2001, 2025, `site/data/mix_history.json`.

**Code first:** The four tabs share one title and have no line today: each needs a place for both. No `/grid` page opens before row C1003-65 of the numbers review is mended.

#### 28. The grid: one grid (Texas) (`/grid?grid=ercot`)

A visitor asks: How much electricity is Texas using, what makes it, and what does it cost?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 28.1 | **Title** | ERCOT: Electric Reliability Council of Texas | Texas electricity, hour by hour | |
| 28.2 | **Under the title** | What the grid is doing in the latest hours held, and what generates the power: now, the average day of any month, year after year, and how hard the system works. | Wholesale power for the next day cost USD 23.40 per megawatt-hour on the main Texas grid, 2.3 cents a kilowatt-hour, averaged over the thirty days to 24 December 2026. | |
| 28.3 | **Try first** | (nothing) | Under The wholesale price of power, press What a datacenter would pay for electricity here, to see it month by month. | |
| 28.4 on | The rest | [81 labels and messages](words-2026-12-25/grid_one.md) | side by side | |

Figure, date and file: USD 23.40, 24 December 2026, `site/data/board.json`; 2.3 cents, 24 December 2026, `site/data/board.json`.

**Code first:** No `/grid` page opens before row C1003-65 of the numbers review is mended. California's page should not open as it stands (rows C1003-51 and 52).

#### 29. The grid: the mix (`/grid?view=mix`)

A visitor asks: What is US electricity made from, and how has that changed?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 29.1 | **Title** | Energy mix | What makes US electricity | |
| 29.2 | **Under the title** | (nothing) | Natural gas made 40.8 percent of the electricity from US power plants in 2025, up from 17.1 percent in 2001. | |
| 29.3 | **Try first** | (nothing) | Press State by state, then your state, to see what its power plants have made electricity from each year since 2001. | |
| 29.4 on | The rest | [87 labels and messages](words-2026-12-25/grid_mix.md) | side by side | |

Figure, date and file: 40.8, 2025, `site/data/mix_history.json`; 17.1, 2001, `site/data/mix_history.json`.

**Code first:** No `/grid` page opens before row C1003-65 of the numbers review is mended.

#### 30. The grid: how clean (`/grid?view=clean`)

A visitor asks: How clean is my grid's electricity, and at what hour is it cleanest?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 30.1 | **Title** | The Lower 48 states | How clean the power is on seven US grids | |
| 30.2 | **Under the title** | How much CO2 the power carries, in the latest hour EIA has estimated and since 2018, and how clean each hour is. | On the main Texas grid, nuclear, wind, solar and hydropower made 47.3 percent of the electricity from January to November 2026, up from 31.7 percent in the same months of 2019. | |
| 30.3 | **Try first** | (nothing) | Under Pick a grid, press Texas (ERCOT), and see under Moving use into the cleanest hours what a company would save. | |
| 30.4 on | The rest | [58 labels and messages](words-2026-12-25/grid_clean.md) | side by side | |

Figure, date and file: 47.3, November 2026, `site/data/mix/ercot.json`; 31.7, 2019, `site/data/mix/ercot.json`.

**Code first:** The hours are UTC: "cleanest hour" in the grid's own time needs code. No `/grid` page opens before row C1003-65 of the numbers review is mended.

#### 31. The grid: exchange (`/grid?view=exchange`)

A visitor asks: Which parts of the US lean on their neighbors for power, and by how much?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 31.1 | **Title** | The Lower 48 states | How much electricity US grids take from their neighbors | |
| 31.2 | **Under the title** | The seven grids around the Lower 48, each sized by its generation and pulled by its imports; and the power this grid sends to and takes from its neighbours. | New England took in 8.1 million MWh more electricity than it sent out in 2025, down from 22.7 million in 2019. | |
| 31.3 | **Try first** | (nothing) | Under Or pick another part of the country, pick New England to see what Canada and New York sent it, month by month. | |
| 31.4 on | The rest | [51 labels and messages](words-2026-12-25/grid_exchange.md) | side by side | |

Figure, date and file: 8.1, 2025, `site/data/regions/trade/ne.json`; 22.7, 2019, `site/data/regions/trade/ne.json`.

**Code first:** New England's total for a year is not printed on the page yet: code must add up the twelve months. No `/grid` page opens before row C1003-65 of the numbers review is mended.

#### 32. Grid conditions (`/conditions`)

A visitor asks: How close did my grid come to running short of power?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 32.1 | **Title** | Grid conditions | What strained US power grids, day by day | |
| 32.2 | **Under the title** | Is the grid tight, and is it congested: demand against the day-ahead forecast, the megawatts out of service, the constraints binding, the scarcity adder and the alerts and notices the operators list, each a strip on one time axis. | On 6 September 2022, in a heat wave, California's demand averaged 51,104 MW over its busiest hour, the most since July 2018, and the grid operator declared its highest emergency without ordering blackouts. | |
| 32.3 | **Try first** | (nothing) | Under Heat wave, freeze or other event, pick California's heat wave of September 2022 to see each of its days hour by hour. | |
| 32.4 on | The rest | [50 labels and messages](words-2026-12-25/conditions.md) | side by side | |

Figure, date and file: 51,104, 6 September 2022, `site/data/conditions/caiso.json`; 2018, 6 September 2022, `site/data/conditions/caiso.json`.

**Code first:** The page should not open until row C1003-140 is mended: California's demand counts batteries charging.

#### 33. Congestion (`/congestion`)

A visitor asks: What does it cost when power lines are full?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 33.1 | **Title** | Congestion | How full power lines move the wholesale price of electricity | |
| 33.2 | **Under the title** | Where the wires were full: the transmission constraints that bound in each operator's day-ahead market, with the shadow price the operator published, and the part of each hub's and zone's price that the operator puts down to congestion. | In 2026, to 24 December, full power lines made wholesale power in the north of the central plains USD 5.34 per megawatt-hour more expensive than in the south, about a sixth of its price. | |
| 33.3 | **Try first** | (nothing) | Press North hub in the table of places to see in which hours and months full lines raised its price most. | |
| 33.4 on | The rest | [49 labels and messages](words-2026-12-25/congestion.md) | side by side | |

Figure, date and file: USD 5.34, 2026, `site/data/conditions/congestion.json`; 24 December, 2026, `site/data/conditions/congestion.json`.

**Code first:** "The most expensive" list counts one case of a line, not the line (row C1003-122).

#### 34. California's Flex Alerts (`/grid/caiso/alerts`)

A visitor asks: When California asks people to use less power, do they?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 34.1 | **Title** | The Flex Alert scorecard: CAISO, 2018 to 2024 | When California asks people to use less power | |
| 34.2 | **Under the title** | When California's grid runs short, CAISO asks people to use less power: a Flex Alert, and in worse hours an Energy Emergency Alert or stage emergency. | On 38 alert days to 24 July 2024, whatever Californians saved was probably less than 247 MW on average, by our closest model, and may have been nothing. | |
| 34.3 | **Try first** | (nothing) | Press 18 August 2020 in the table of alert days to see that evening: the power used against what our model expected. | |
| 34.4 on | The rest | [45 labels and messages](words-2026-12-25/caiso_alerts.md) | side by side | |

Figure, date and file: 38, 24 July 2024, `docs/methods/flex_alert_scorecard.md`; 247, 24 July 2024, `docs/methods/flex_alert_scorecard.md`.

**Code first:** Fifteen of the 38 days are read an hour late (row C1003-137): the megawatts and dollars on the page wait for that. The new sentence does not use them.

#### 35. Demand growth (`/demand`)

A visitor asks: Where is electricity use growing fastest in the United States?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 35.1 | **Title** | Demand growth | Where electricity use is growing fastest among seven US grids | |
| 35.2 | **Under the title** | How much more power each grid uses than it did in 2019: the average over the year, the highest hour of the year, and in which months and hours of the day the growth sits. | The grid that serves most of Texas, the fastest growing of the seven, supplied 27.2 percent more electricity in 2025 than in 2019, against 7.0 percent for the Lower 48 states together. | |
| 35.3 | **Try first** | (nothing) | Under Pick a grid, press New York (NYISO): its grid supplies less than it did, and the squares show in which hours. | |
| 35.4 on | The rest | [49 labels and messages](words-2026-12-25/demand.md) | side by side | |

Figure, date and file: 27.2 percent, 2025, `site/data/demand_growth.json`; 7.0 percent, 2025, `site/data/demand_growth.json`; 2019, 2019, `site/data/demand_growth.json`.

#### 36. Demand growth: weather taken out (`/demand?view=weather`)

A visitor asks: Is electricity use really growing, or was it just a hot year?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 36.1 | **Title** | Demand growth | How much of the growth in electricity use is weather | |
| 36.2 | **Under the title** | For the seven grid operators and each year since 2021: how much demand rose against the average of 2019 to 2021, how much of that the year's weather explains, and how much it does not. | The grid that serves most of Texas supplied 26.5 percent more electricity in 2025 than on average from 2019 to 2021, lockdowns included; the weather explains less than a tenth of that. | |
| 36.3 | **Try first** | (nothing) | Under What to compare, press Winter's busiest hour: for Mid-Atlantic to Illinois (PJM), cold explains most of the growth. | |
| 36.4 on | The rest | [40 labels and messages](words-2026-12-25/demand_weather.md) | side by side | |

Figure, date and file: 26.5 percent, 2025, `site/data/demand_weather.json`; 2019, 2019, `site/data/demand_weather.json`; 2021, 2021, `site/data/demand_weather.json`.

#### 37. Demand growth: consumption (`/demand?view=consumption`)

A visitor asks: Who is buying more electricity, homes or businesses?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 37.1 | **Title** | Consumption by sector | Who is buying more electricity, state by state | |
| 37.2 | **Under the title** | Electricity sold to homes, businesses, industry and transport in every state, monthly, from EIA's monthly survey of utilities and retail sellers (Form EIA-861M). | Businesses in Nebraska bought 20 percent more electricity in the twelve months to October 2026 than in the twelve before, against 4 percent for businesses nationwide, and the state's industry bought more too. | |
| 37.3 | **Try first** | (nothing) | Look up your state in the table named Every state to see who buys more there: homes, businesses or industry. | |
| 37.4 on | The rest | [29 labels and messages](words-2026-12-25/demand_consumption.md) | side by side | |

Figure, date and file: 20 percent, October 2026, `site/data/states/ne.json`; 4 percent, October 2026, `site/data/states/us.json`.

#### 38. Demand growth: the whole country (`/demand?view=country`)

A visitor asks: Is my part of the country using more electricity than it did?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 38.1 | **Title** | Demand growth | How electricity use has changed in your region since 2019 | |
| 38.2 | **Under the title** | Demand in each of EIA's thirteen regions of the lower 48 and in every balancing authority that files with EIA: day by day, year by year since 2019, by month and hour of the day, and for a region with the weather taken out. | The Southwest, from Arizona to El Paso, drew 17.1 percent more electricity from the grid in 2025 than in 2019, weather included; New York drew 2.7 percent less. | |
| 38.3 | **Try first** | (nothing) | Under Place, pick Southwest; the squares further down show in which months and hours its use grew most. | |
| 38.4 on | The rest | [42 labels and messages](words-2026-12-25/demand_country.md) | side by side | |

Figure, date and file: 17.1 percent, 2025, `site/data/regions/demand/sw.json`; 2.7 percent, 2025, `site/data/regions/demand/ny.json`; 2019, 2019, `site/data/regions/demand/sw.json`.

#### 39. Explorer: demand growth (`/explore/demand-growth`)

A visitor asks: At what time of day is electricity use growing most?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 39.1 | **Title** | Demand growth | How much electricity use has grown, by hour and month | |
| 39.2 | **Under the title** | Demand growth is how much more power a grid used than in 2019: the change in its average hour (or its highest hour) of metered demand, in percent, over the whole year, the year so far, one month or one hour of the day. | At two in the morning the grid that serves most of Texas supplied 31.8 percent more power in 2025 than in 2019, its largest rise in percent at any hour. | |
| 39.3 | **Try first** | (nothing) | Under Time of the year or day, pick At 2 a.m. to compare the rise on every grid at that hour. | |
| 39.4 on | The rest | [39 labels and messages](words-2026-12-25/explore_demand_growth.md) | side by side | |

Figure, date and file: 31.8 percent, 2025, `site/data/demand_growth.json`; 2019, 2019, `site/data/demand_growth.json`.

#### 40. ERW forecast (`/forecast`)

A visitor asks: How much power will your region need the next day, and how far off are the forecasts?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 40.1 | **Title** | ERW forecast | How well can tomorrow's power demand be forecast? | |
| 40.2 | **Under the title** | The ERW's own day-ahead forecast of demand and price for each region and balancing authority, the operator's own forecast beside it, and how each has scored against what happened. | Texas's grid operator forecast the next day's demand to within 2.05 percent on average over the two years to 23 December 2026, less than half the miss of our own method, which ignores the weather. | |
| 40.3 | **Try first** | (nothing) | Under How it has done, find Winter Storm Uri, February 2021: it shows how badly every forecast missed when blackouts hit Texas. | |
| 40.4 on | The rest | [130 labels and messages](words-2026-12-25/forecast.md) | side by side | |

Figure, date and file: 2.05, 23 December 2026, `site/data/predict/region-tex.json`.

**Code first:** The page should not open until row C1003-105 is mended: it names a winner where its own check says there is none. The grid operator's miss should stand in percent, like the other two.

#### 41. Energy use by industry (`/industry`)

A visitor asks: Which US factories use the most energy, and what do they run on?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 41.1 | **Title** | Energy use by industry | What US industry runs on, by fuel, industry and state | |
| 41.2 | **Under the title** | How much energy American industry uses, of which fuels, in which industries and states, and what EIA projects: the industrial sector month by month, the manufacturing industries of the 2022 survey, every state year by year, and EIA's outlook to 2050. Two of each side by side. The industrial sector and the survey count different ... (56 words in all) | Natural gas supplied 42.2 percent of the energy that reached US industry in 2025, as fuel or as raw material, more than any other source. | |
| 41.3 | **Try first** | (nothing) | Pick an industry you know, such as food or paper, under Industry A, and see what it runs on. | |
| 41.4 on | The rest | [11 labels and messages](words-2026-12-25/industry.md) | side by side | |

Figure, date and file: 42.2, 2025, `site/data/industry.json`.

#### 42. Curtailment (`/curtailment`)

A visitor asks: How much wind and solar electricity goes unused, when, and why?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 42.1 | **Title** | Curtailment | Wind and solar electricity left unused | |
| 42.2 | **Under the title** | When there is more wind and sun than the grid can take, the operator turns plants down: curtailment. Wind and solar output that could have been produced and was not, by day, month and hour, at CAISO and SPP since 2014 and at ERCOT for the days held; where power is priced near nothing, by hub and zone; and what the curtailed ... (65 words in all) | California left unused 6.52 percent of the electricity its wind and solar plants could have made from January to October 2026, a year's supply for about half a million US homes. | |
| 42.3 | **Try first** | (nothing) | Press See the record month: the charts show at what hours electricity went unused, and why. | |
| 42.4 on | The rest | [118 labels and messages](words-2026-12-25/curtailment.md) | side by side | |

Figure, date and file: 6.52, January to October 2026, `site/data/curtailment/shares.json`.

**Code first:** The share runs to October and the megawatt-hours to November (row C1003-1): code must fill the two apart.

#### 43. Where and when power is spare (`/curtailment/where-when`)

A visitor asks: When and where is there more electricity than buyers want?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 43.1 | **Title** | Where and when power is spare | Where and when there is too much electricity | |
| 43.2 | **Under the title** | Where and when power went unused or unpaid: the wind and solar energy the grid operators curtailed, by hour of the day and month, and the hours each hub and zone priced below zero, over every year held. Two places can stand side by side. | Around Oklahoma, in about one hour in six from January to mid-December 2026 (17.1 percent), sellers in the real-time wholesale market paid to have their power taken. | |
| 43.3 | **Try first** | (nothing) | Under Place, pick Central plains, south, around Oklahoma: the chart shows the hours and months in which its price fell below zero. | |
| 43.4 | **In the menu** | Where and when power is spare | Surplus power | |
| 43.5 on | The rest | [54 labels and messages](words-2026-12-25/curtailment_where_when.md) | side by side | |

Figure, date and file: 17.1, January to mid-December 2026, `site/data/curtailment/where_when.json`.

**Code first:** The page should not open until rows C1003-126 to 128 are mended: SPP's 2026 takes in a new area and the ranking mixes two markets. Code must also write the last day counted.

### Infrastructure

#### 44. The project map (`/map`)

A visitor asks: What power plants stand near me, and what is planned or being built?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 44.1 | **Title** | The project map | US power plants, built and planned, on one map | |
| 44.2 | **Under the title** | Every generating unit in EIA's monthly inventory, operating and planned, the interconnection queue positions that are not withdrawn, and the datacenters the ERW holds, on one map. Choose any grids, technologies, statuses, states, kinds and sizes; click a unit for its card. | About 295,000 MW of US power plants and batteries were planned or being built in November 2026, one new megawatt for every five already built. | |
| 44.3 | **Try first** | (nothing) | Pick your own state on the map, then any dot: a card says what it is, how big, who runs it and since when. | |
| 44.4 on | The rest | [91 labels and messages](words-2026-12-25/map.md) | side by side | |

Figure, date and file: 295,000, November 2026, `site/data/map.json`.

**Code first:** Fourteen marks stand in another state or in the sea (row C1003-148), and Texas's reactors are drawn as hybrids (C1003-149).

#### 45. The project map: resources (`/map?tab=resources`)

A visitor asks: Where are the best wind, sun and fuels in the US, and where do developers ask to build?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 45.1 | **Title** | Where the resources are | Wind, sun and fuel, and the power projects waiting there | |
| 45.2 | **Under the title** | The project map shows what is built; this shows the natural resource itself: switch a layer on and point at the map for the value there. | About 22,000 MW of solar, wind, gas and battery power was waiting to connect in Pecos County, Texas, in December 2026, as much as all of Kentucky's power plants. | |
| 45.3 | **Try first** | (nothing) | Tick Projects that asked to connect, by county, then press the darkest county in Texas and see what waits there. | |
| 45.4 on | The rest | [66 labels and messages](words-2026-12-25/map_resources.md) | side by side | |

Figure, date and file: 22,000, December 2026, `site/data/map.json`.

#### 46. The project map: queues (`/map?tab=queues`)

A visitor asks: What became of the requests to join one grid, year by year?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 46.1 | **Title** | The interconnection queues | Requests to join one grid, year by year | |
| 46.2 | **Under the title** | Each ISO's queue by the year a position entered it: how many entered, how many reached operation, how many were withdrawn or still wait, and how long the ones that reached operation took. Each ISO's own status words, as the method states them. Method. | Of 361 requests made in 2021 to connect a power plant or battery to California's grid, two had been built by November 2026 and seven in ten had dropped out. | |
| 46.3 | **Try first** | (nothing) | Press Central plains (SPP): more of that year's requests were built there, but most dropped out too. | |
| 46.4 on | The rest | [31 labels and messages](words-2026-12-25/map_queues.md) | side by side | |

Figure, date and file: 361, November 2026, `replication/interconnection/page_figures.csv`; 2021, November 2026, `replication/interconnection/page_figures.csv`.

**Code first:** Shares are printed as 0.71; the words say percent, so code must multiply by a hundred.

#### 47. Datacenter tracker: by grid (`/datacenters`)

A visitor asks: How much power have datacenters been promised, who has signed, and how much is running?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 47.1 | **Title** | Datacenter power tracker | The power promised to datacenters, and the power they use | |
| 47.2 | **Under the title** | Datacenter facilities from three sources: the energy news since 2025-01-01 (the stories the ERW scores), the public site lists of nine operators, and interconnection queue positions that name a datacenter or a large load. Who runs or builds them, where, how many megawatts and how they will be powered. | On 3 August 2026 Texas's grid operator paused approvals of large datacenters; of the 8,927 megawatts of large users approved by June 2026, 3,675 ran at the same moment, less than half. | |
| 47.3 | **Try first** | (nothing) | Press Approved and running in Texas to see whether the gap is closing, report by report. | |
| 47.4 on | The rest | [90 labels and messages](words-2026-12-25/datacenters.md) | side by side | |

Figure, date and file: 8,927, June 2026, `site/data/large_load_status.json`; 3,675, June 2026, `site/data/large_load_status.json`; 3 August 2026, 3 August 2026, `docs/methods/ercot_large_load_status.md`.

**Code first:** Check that the pause of 3 August still holds on the day the page opens.

#### 48. Storage: the fleet (`/storage`)

A visitor asks: How many large batteries are on the US grid, where are they, and when do they run?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 48.1 | **Title** | Battery storage | Large batteries on the US power grid | |
| 48.2 | **Under the title** | The US battery fleet from EIA's monthly generator inventory, and how the batteries charge and discharge each hour from EIA-930. Method. What a battery earns doing it is on What a battery earns. How much has been built, and of what duration, is on the build-out; who reports each plant is on the owners. | In November 2026 the large batteries on the US grid could deliver 58,038 MW together, over a hundred times as much as ten years before. | |
| 48.3 | **Try first** | (nothing) | Watch Texas in the first chart: below zero its batteries fill up, usually on cheap power; above zero they sell it back. | |
| 48.4 on | The rest | [51 labels and messages](words-2026-12-25/storage.md) | side by side | |

Figure, date and file: 58,038, November 2026, `site/data/storage/places.json`.

#### 49. Storage: the build-out (`/storage?tab=buildout`)

A visitor asks: How fast is the US adding large batteries to the grid, and how long do they last?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 49.1 | **Title** | How much storage has been built | Growth of large batteries on the US grid | |
| 49.2 | **Under the title** | Battery storage operating on each US grid, how long it can run, and how it compares with solar, from the monthly generator inventory of the US Energy Information Administration. What the batteries do hour by hour is on the fleet; who owns them is on the owners. | Of the 58,038 MW of large batteries on the US grid in November 2026, more than half had started up in the two years before. | |
| 49.3 | **Try first** | (nothing) | Pick Texas (ERCOT), then California (CAISO), under Part of the country. California's bars are darker: a full battery there runs for more hours. | |
| 49.4 on | The rest | [40 labels and messages](words-2026-12-25/storage_buildout.md) | side by side | |

Figure, date and file: 58,038, November 2026, `site/data/storage/places.json`.

**Code first:** One blank stands for "none yet" and for "not reported": code must tell them apart. Past years' MWh are too low until row C1003-8 is mended.

#### 50. Storage: the owners (`/storage?tab=owners`)

A visitor asks: Which company names are the large US batteries listed under, and does any one dominate?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 50.1 | **Title** | Who owns the batteries | Which companies the large US batteries are listed under | |
| 50.2 | **Under the title** | Operating and planned battery storage by the company that reports each plant, on each US grid, from the monthly generator inventory of the US Energy Information Administration. How much has been built is on the build-out; what a battery earns is on What a battery earns. Method. | In September 2026 EIA's list had the large US batteries under 662 company names, none with even four percent of the megawatts, though one owner can stand behind many names. | |
| 50.3 | **Try first** | (nothing) | Pick Texas (ERCOT) under Part of the country and see which company names have the most megawatts of batteries there. | |
| 50.4 on | The rest | [25 labels and messages](words-2026-12-25/storage_owners.md) | side by side | |

Figure, date and file: 662, September 2026, `site/data/storage_owners.json`.

**Code first:** The data file is two of EIA's lists old and must be built again (row C1003-7). The parent companies all six readers asked for are data we do not hold.

#### 51. Batteries in every authority and state (`/storage/places`)

A visitor asks: How much battery power does my state have, and what is being built there?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 51.1 | **Title** | Batteries in every authority and state | Large batteries, state by state | |
| 51.2 | **Under the title** | Every battery of EIA's monthly generator inventory, by the balancing authority and the state EIA gives it: what operates, in power and energy, when it started, and what is planned. Any two side by side; the seven grids are among the authorities, as the storage page counts them. What one earns is on the battery tab. | Texas's large batteries could give more power at any one moment than any other state's in November 2026, 19,855 MW, but a full battery in California runs about twice as many hours. | |
| 51.3 | **Try first** | (nothing) | Pick your own state under Place and another under Compare with to see their large batteries side by side. | |
| 51.4 on | The rest | [31 labels and messages](words-2026-12-25/storage_places.md) | side by side | |

Figure, date and file: 19,855, November 2026, `site/data/storage/places.json`.

**Code first:** A Washington utility is shown with batteries that stand in Texas and Arizona (row C1003-147). Code must drop the letters A and B before the names.

#### 52. Companies (`/companies`)

A visitor asks: Which companies run US power plants, how big is each, and where is mine?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 52.1 | **Title** | Companies | US power companies, and how big each one is | |
| 52.2 | **Under the title** | Every company the warehouse names in a public row: EIA's operators, owners and utilities, ERCOT's interconnection queue and the NRC's licensees. The policy actions' agencies are not listed while policy_actions is held for a license. | Florida Power & Light is the largest of over twelve thousand companies: its plants could make 40,818 MW at full power in October 2026, more than all of Ohio's. | |
| 52.3 | **Try first** | (nothing) | Type one word of your power company's name, such as Edison or Duke, then press Show to see every company that carries it. | |
| 52.4 on | The rest | [39 labels and messages](words-2026-12-25/companies.md) | side by side | |

Figure, date and file: 40,818, October 2026, `site/data/companies/index.json`.

**Code first:** Print each EIA list's own month; 61 plants stand both as running and as planned (row C1003-163), and a hydrogen project as water power (C1003-164). The Total seems to count some Texas projects twice, as planned and as waiting: of 40 companies with both, 29 show the two within five percent, 6,538 MW in all (compared by size, not project by project). All three readers would drop the Total.

#### 53. One company (`/companies/eia-6452`)

A visitor asks: What does this company run, what does it plan, and how big is it among the others?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 53.1 | **Title** | {c.name} | Florida Power & Light Co, what it runs and plans | |
| 53.2 | **Under the title** | A utility that operates 40,818 MW of power plants, most of it gas, and plans 969 MW more (EIA, October 2026). Its rows name Florida, Texas, California, Georgia. 475 public rows of 7 tables name it. | Florida Power & Light, which NextEra Energy owns, can make up to 40,818 MW at any one moment, more than any other single company on EIA's list of October 2026. | |
| 53.3 | **Try first** | (nothing) | See what its plants run on in the first table, then how old they are in the chart below. | |
| 53.4 on | The rest | [45 labels and messages](words-2026-12-25/company.md) | side by side | |

Figure, date and file: 40,818, October 2026, `site/data/companies/index.json`.

**Code first:** Rank, owner and share of gas must be worked out for each company, and each of EIA's lists needs its own month (row C1003-163).

#### 54. Every state (`/states`)

A visitor asks: What does each state make its electricity from, and what do its homes pay for it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 54.1 | **Title** | Every state | How every state makes its electricity, and what homes pay | |
| 54.2 | **Under the title** | What a state runs on and how that changed since 2001, what its homes, businesses and industry buy and pay, what is built and what is coming, who operates its grid, and its emissions: one state, or two side by side, from EIA's monthly and annual figures. | Homes in Hawaii, the only state that makes most of its power from oil, paid 45.9 cents a kilowatt-hour in the year to October 2026, almost four times what homes in North Dakota paid. | |
| 54.3 | **Try first** | (nothing) | Pick your state, then one to compare it with: the first table then shows what homes pay in each. | |
| 54.4 on | The rest | [73 labels and messages](words-2026-12-25/states.md) | side by side | |

Figure, date and file: 45.9, October 2026, `site/data/states/hi.json`.

**Code first:** Rows C1003-153 to 156 and 145: build generation and gas again, draw imports and exports, print the day two authorities ended, mend the percents of people. The letters A and B before names must go.

#### 55. The interconnection queue (`/queues`)

A visitor asks: What becomes of the requests to connect new power plants to the US grid?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 55.1 | **Title** | The interconnection queue | What becomes of requests to join the US grid | |
| 55.2 | **Under the title** | Before a power plant or a battery can connect to the grid it waits in a queue for a study and an agreement. Choose a grid and a technology: how much capacity is waiting and since when, what became of the requests of earlier years, and how long the ones that were built took. From Berkeley Lab and GridTracker's record of every ... (68 words in all) | Seven in ten of the power plants and batteries that asked to join the US grid from 2000 to 2020 had dropped out by the end of 2025, and fewer than one in five were built. | |
| 55.3 | **Try first** | (nothing) | Pick Texas (ERCOT) under Part of the country to see how its requests fared, and how much power still waits there. | |
| 55.4 on | The rest | [56 labels and messages](words-2026-12-25/queues.md) | side by side | |

Figure, date and file: Seven in ten, 2025, `site/data/queues.json`; 2000 to 2020, 2025, `site/data/queues.json`.

**Code first:** The shares must be worked out again first (row C1003-83).

#### 56. Queues outside the seven grids (`/queues/places`)

A visitor asks: Where no regional grid operator runs the system, what became of the requests made to each utility?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 56.1 | **Title** | Queues outside the seven grids | Joining the grid in the West and Southeast, by utility | |
| 56.2 | **Under the title** | The public interconnection queues of the utilities and federal power marketers of the West and the Southeast, outside the seven grid operators, each under the name Lawrence Berkeley National Laboratory gives its owner; and every state with people outside the seven grids, with what its queues hold. Two owners side by side. | Of 998 requests to connect a power plant or battery to Bonneville Power's lines in the Northwest, 97 had been built by the end of 2025 and six in ten had dropped out. | |
| 56.3 | **Try first** | (nothing) | Pick Florida Power & Light under Second utility: there, more has been built than at Bonneville, from a far shorter list. | |
| 56.4 | **In the menu** | Queues outside the seven grids | Requests to connect, by utility | |
| 56.5 on | The rest | [33 labels and messages](words-2026-12-25/queues_places.md) | side by side | |

Figure, date and file: 998, 2025, `site/data/queue_places.json`; 97, 2025, `site/data/queue_places.json`.

**Code first:** The table gives outcomes in MW only and the sentence counts requests. Its column of percents stays out until row C1003-145 is mended.

#### 57. Explorer: the interconnection queue (`/explore/interconnection`)

A visitor asks: How many requests to join the grid get built in California, Texas and the central plains?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 57.1 | **Title** | Interconnection queues | Joining the grid in California, Texas and the central plains | |
| 57.2 | **Under the title** | An interconnection queue is a grid operator's list of the plants and batteries asking to connect: for each of six ISOs, the positions that entered in each year and what became of them, reached operation, withdrawn or still waiting, in the ISO's own status words. | Of the 106,000 MW of power plants and batteries that developers asked to connect to California's grid in 2021, almost none was running by November 2026. | |
| 57.3 | **Try first** | (nothing) | Under Count by, pick Megawatts asked for: the last bar is that year, split by what became of it. | |
| 57.4 on | The rest | [53 labels and messages](words-2026-12-25/explore_interconnection.md) | side by side | |

Figure, date and file: 106,000, November 2026, `replication/interconnection/page_figures.csv`; 2021, November 2026, `replication/interconnection/page_figures.csv`.

**Code first:** Shares are printed as 0.71; the words say percent, so code must multiply by a hundred.

### Analysis

#### 58. Research (`/research`)

A visitor asks: What has ERW already worked out from the energy data, and can I check it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 58.1 | **Title** | Research | What we found in US energy data, chart by chart | |
| 58.2 | **Under the title** | One finding a day from US energy data, with its chart and its source. Below it, the findings library, by grid and topic. Method note. | Of the US power plants opened in 2025 that we could trace, half had asked to connect to the grid more than 5.4 years earlier, construction included. | |
| 58.3 | **Try first** | (nothing) | Under "Topic" choose "Waiting to connect to the grid", then press "Show studies" to see what share dropped out. | |
| 58.4 on | The rest | [49 labels and messages](words-2026-12-25/research.md) | side by side | |

Figure, date and file: 5.4, 2025, `site/data/findings/daily/findings.json`.

**Code first:** The figure in its first sentence should open its own chart.

#### 59. One research card (`/research/card/gas_sets_price`)

A visitor asks: How often does wholesale power in Texas cost less than the gas to make it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 59.1 | **Title** | (nothing) | Texas power for less than the gas to make it | |
| 59.2 | **Under the title** | (nothing) | In about four hours in ten of 2025, by our estimate, the real-time price of wholesale power in Texas was less than the gas alone would have cost a gas-fired plant at Henry Hub's price. | |
| 59.3 | **Try first** | (nothing) | Follow the Texas bars from year to year, then press Table above the chart for the numbers behind them. | |
| 59.4 on | The rest | [15 labels and messages](words-2026-12-25/research_card.md) | side by side | |

Figure, date and file: four hours in ten, 2025, `site/data/findings/gas_sets_price.json`.

#### 60. One week's chart (`/research/2026-W45`)

A visitor asks: What changed most in US energy that week, and how unusual was it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 60.1 | **Title** | ERW's Chart of the Week, 2026-W45 | The most unusual of the week's new US energy figures | |
| 60.2 | **Under the title** | (nothing) | US homes and businesses bought 9.0 percent more electricity in September 2026 than a year earlier, a bigger change than in any month of the three years before. | |
| 60.3 | **Try first** | (nothing) | Compare the last two Septembers on the line of monthly sales, then open How this chart was picked. | |
| 60.4 on | The rest | [12 labels and messages](words-2026-12-25/research_week.md) | side by side | |

Figure, date and file: 9.0, September 2026, `docs/analysis/2026-W49/chart_of_the_week.json`.

#### 61. Ask (`/ask`)

A visitor asks: Can I just ask my own question about US energy and get a sourced answer?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 61.1 | **Title** | Ask the warehouse | Ask a question about US electricity | |
| 61.2 | **Under the title** | A question about ERCOT, CAISO and SPP prices, US demand and generation, or fuel spot prices, answered from the warehouse's own tables. Every figure is checked against the results of the queries made for it. | Ask how much solar energy California's grid turned away in 2024, and an AI model answers from published data, with its source: 3.2 million megawatt-hours. | |
| 61.3 | **Try first** | Type a question, or pick one below. | Pick one of the questions under the box and press Ask: the answer names its source. | |
| 61.4 on | The rest | [50 labels and messages](words-2026-12-25/ask.md) | side by side | |

Figure, date and file: 3.2, 2024, `site/data/grid_ask_examples.json`.

**Code first:** The ready questions are worded anew: each must be asked once in its new words before it goes up. Answers worked out beforehand, with their date, would spare a visitor the two-minute wait: two of three asked for it.

#### 62. Ask ERCOT (`/ask/ercot`)

A visitor asks: Can I ask about power in Texas and get the figure, its source and a chart?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 62.1 | **Title** | Ask ERCOT | Ask a question about the Texas grid | |
| 62.2 | **Under the title** | A question about the Texas grid, answered from the ERCOT tables of the warehouse and the ERCOT page's own text. For the other grids it answers only what four pages show: curtailment, what a datacenter pays, the capture price and the resource layers; the general chat covers the whole warehouse. | Ask for a figure such as this one: the real-time wholesale price of power in Texas averaged 3.7 cents a kilowatt-hour in October 2026. | |
| 62.3 | **Try first** | (nothing) | Press "What was the highest demand the Texas grid has ever had, and when?" The answer comes in seconds, under the box. | |
| 62.4 | **In the menu** | Ask ERCOT | Ask about Texas | |
| 62.5 on | The rest | [36 labels and messages](words-2026-12-25/ask_ercot.md) | side by side | |

Figure, date and file: 3.7, October 2026, `site/data/problem_editions/2026-11-21.json`.

**Code first:** The ready questions are new: each must be asked once before it goes up.

#### 63. Events (`/events`)

A visitor asks: What did the big storms and heat waves do to power prices and demand?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 63.1 | **Title** | Events | What storms and heat did to power prices and use | |
| 63.2 | **Under the title** | What happened to a grid during a major event, day by day, set against the same days of earlier years. Every figure is read from the warehouse's table event_window_daily. Method. | In Winter Storm Uri wholesale power in Texas averaged USD 9.00 a kilowatt-hour on 17 February 2021, the highest price allowed, against about two cents on such days in earlier years. | |
| 63.3 | **Try first** | (nothing) | Open Winter Storm Uri: blackouts were ordered in Texas, and for three days the price hardly left its ceiling. | |
| 63.4 | **In the menu** | Events | Storms and heat waves | |
| 63.5 on | The rest | [29 labels and messages](words-2026-12-25/events.md) | side by side | |

Figure, date and file: 9.00, 17 February 2021, `docs/methods/events.md`; about two cents, 17 February 2021, `docs/reviews/events-model-audit-2026-11-26.md`.

#### 64. Event: Winter Storm Uri, 2021 (`/events/uri-2021`)

A visitor asks: What happened to the power in Texas in the winter storm of February 2021?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 64.1 | **Title** | Winter Storm Uri: ERCOT, February 2021 | What happened to power in Texas during Winter Storm Uri | |
| 64.2 | **Under the title** | In February 2021 extreme winter weather disrupted energy supply and demand, particularly in Texas, and ERCOT began implementing rotating outages at midnight on February 15 (EIA, Today in Energy). This page sets ERCOT's prices, the demand it served, its net generation and the carbon intensity of that generation over the ... (64 words in all) | From 15 February 2021 blackouts were ordered in Texas, and for about 86 hours wholesale power stood near its ceiling of nine dollars a kilowatt-hour. | |
| 64.3 | **Try first** | (nothing) | Point at or touch the highest stretch of the first chart: for three days the price lies almost flat at its ceiling. | |
| 64.4 on | The rest | [89 labels and messages](words-2026-12-25/event_uri.md) | side by side | |

Figure, date and file: 86, 15 February 2021, `site/lib/eventstudy.ts`.

**Code first:** A link to the market monitor's report is wanted; no file here counts the deaths or the homes without power.

#### 65. Event: Winter Storm Elliott, 2022 (`/events/elliott-2022`)

A visitor asks: What happened to the power in the Christmas storm of 2022, Winter Storm Elliott?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 65.1 | **Title** | Winter Storm Elliott: six grids, December 2022 | What happened to power during Winter Storm Elliott | |
| 65.2 | **Under the title** | This page sets the demand served by six grids, their peak hour each day and the carbon intensity of their generation over 2022-12-19 to 2022-12-29 against the same weekdays 364 and 728 days earlier, with ERCOT's hub prices. PJM's prices are not public in the warehouse. | At the storm's worst moment, in December 2022, 90,500 megawatts of power plants had failed or gave less than planned, about as much as Texas uses at its peak. | |
| 65.3 | **Try first** | (nothing) | Go down to Tennessee and the Carolinas, hour by hour: blackouts were ordered there, and none in Texas. | |
| 65.4 on | The rest | [12 labels and messages](words-2026-12-25/event_elliott.md) | side by side | |

Figure, date and file: 90,500, December 2022, `docs/methods/events.md`.

#### 66. Event: California heat, 2020 (`/events/caiso-heat-2020`)

A visitor asks: What happened to the power in California in the heat wave of August 2020?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 66.1 | **Title** | The August 2020 heat wave: CAISO | What happened to power in California's August 2020 heat wave | |
| 66.2 | **Under the title** | CAISO, the CPUC and the California Energy Commission wrote a Final Root Cause Analysis of "the two rotating outages in the CAISO footprint on August 14 and 15, 2020". This page sets CAISO's demand served, its peak hour each day and the carbon intensity of its generation over 2020-08-10 to 2020-08-24 against the same weekdays ... (60 words in all) | On 14 August 2020 ordered blackouts cut off 491,600 homes and businesses in California, yet four days later, with demand higher, the grid operator ordered none. | |
| 66.3 | **Try first** | (nothing) | Under "Look at one region hour by hour", find the evening of the first blackouts: solar power runs out while demand is still high. | |
| 66.4 on | The rest | [10 labels and messages](words-2026-12-25/event_caiso_2020.md) | side by side | |

Figure, date and file: 491,600, 14 August 2020, `docs/reviews/answers-c701-2026-11-26/shed/shed_c701.json`.

**Code first:** The page should not open until rows C1003-172 and 173 are mended: it draws the carbon chart these words say is missing, and a fall in water power that is hours EIA left out.

#### 67. Event: California heat, 2022 (`/events/caiso-heat-2022`)

A visitor asks: What happened to the power in California in the heat wave of September 2022?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 67.1 | **Title** | The September 2022 heat wave: CAISO | What happened to power in California's September 2022 heat wave | |
| 67.2 | **Under the title** | Ten days of heat across the West, 2022-08-31 to 2022-09-09. CAISO called Flex Alerts, asking Californians to conserve, and on one evening declared its highest emergency, an Energy Emergency Alert 3. | On 6 September 2022 California's grid operator declared its highest emergency but ordered no blackouts, as demand peaked 32 percent above the same weekday of the two years before. | |
| 67.3 | **Try first** | (nothing) | Under "Look at one region hour by hour", find the evening of the emergency: solar power fades while demand is still near its peak. | |
| 67.4 on | The rest | [10 labels and messages](words-2026-12-25/event_caiso_2022.md) | side by side | |

Figure, date and file: 32, 6 September 2022, `site/data/conditions/caiso.json`.

#### 68. Event: Texas heat, 2023 (`/events/ercot-heat-2023`)

A visitor asks: What happened to the power in Texas in the heat of August and September 2023?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 68.1 | **Title** | The summer 2023 heat: ERCOT | What happened to power in the Texas heat of 2023 | |
| 68.2 | **Under the title** | This page sets ERCOT's demand served, its peak hour each day, the carbon intensity of its generation and its hub prices over 2023-08-01 to 2023-09-10 against the same weekdays 364 and 728 days earlier. | On 6 September 2023 Texas's grid operator declared an emergency but ordered no blackouts; real-time wholesale power reached USD 5.08 a kilowatt-hour, against about three cents in a typical hour of those weeks. | |
| 68.3 | **Try first** | (nothing) | Compare the chart of price with the chart of demand: the emergency did not come on the day of the highest demand. | |
| 68.4 on | The rest | [9 labels and messages](words-2026-12-25/event_ercot_2023.md) | side by side | |

Figure, date and file: 5.08, 6 September 2023, `docs/methods/events.md`; about three cents, 6 September 2023, `site/data/datacenter/ercot_2023.json`.

#### 69. Event: COVID-19, 2020 (`/events/covid-2020`)

A visitor asks: How much less electricity did the country use in the first spring of COVID-19?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 69.1 | **Title** | COVID-19: demand in the seven ISO grids, spring 2020 | US electricity use in the first spring of COVID-19 | |
| 69.2 | **Under the title** | This page sets the electricity demand that each of the seven ISO grids, and the lower 48 states, served each day from 2020-03-01 to 2020-05-31 against the same weekday 364 and 728 days earlier, in 2019 and 2018. | In the week of 17 May 2020 the Lower 48 used about a tenth less electricity than a year earlier, its deepest weekly drop after California's stay-at-home order, not adjusted for the weather. | |
| 69.3 | **Try first** | (nothing) | Follow California's line in the first chart: above earlier years until the week of the stay-at-home order, below them for the six weeks after. | |
| 69.4 on | The rest | [17 labels and messages](words-2026-12-25/event_covid.md) | side by side | |

Figure, date and file: about a tenth, 17 May 2020, `docs/reviews/events-faults-2026-11-16.md`.

**Code first:** The same table as the 2020 heat page: take the carbon chart and California's water power out (rows C1003-172 and 173).

#### 70. Event: cold, 2025 (`/events/cold-2025`)

A visitor asks: What happened to demand for power, and to its price, in the cold of January 2025?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 70.1 | **Title** | The January 2025 cold: six grids | Power demand and wholesale prices in the January 2025 cold | |
| 70.2 | **Under the title** | In the year the warehouse's second year of hub prices covers (September 2024 to August 2025), PJM, MISO, NYISO and ISO-NE each served their highest winter hour of demand on January 21 or 22, 2025, in EIA's hourly data. | On 22 January 2025 demand for power in Texas peaked 48 percent above the same weekday of the two years before. | |
| 70.3 | **Try first** | (nothing) | Follow Texas in the first chart, then find the same day in the chart of its prices: demand stands highest, the price does not. | |
| 70.4 on | The rest | [11 labels and messages](words-2026-12-25/event_cold_2025.md) | side by side | |

Figure, date and file: 48, 22 January 2025, `docs/methods/events.md`.

#### 71. Event: heat, 2025 (`/events/east-heat-2025`)

A visitor asks: What did the June 2025 heat do to demand for power, from the Midwest to New England?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 71.1 | **Title** | The June 2025 heat: four eastern grids | Power demand in the June 2025 heat | |
| 71.2 | **Under the title** | PJM, NYISO and ISO-NE each served their highest hour of demand of September 2024 to August 2025 on June 23 or 24, 2025, in EIA's hourly data. | On 24 June 2025 demand for power in New England peaked 41 percent above the same weekday of the two years before; two days later it was below their level. | |
| 71.3 | **Try first** | (nothing) | In the first chart, follow New England and New York: in percent they rise the most, and fall back within two days. | |
| 71.4 on | The rest | [9 labels and messages](words-2026-12-25/event_heat_2025.md) | side by side | |

Figure, date and file: 41, 24 June 2025, `site/data/conditions/isone.json`.

#### 72. Event: cold, 2026 (`/events/cold-2026`)

A visitor asks: What happened to demand for power, and to its price, in the cold of January 2026?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 72.1 | **Title** | The late January 2026 cold: six grids | Power demand and wholesale prices in the January 2026 cold | |
| 72.2 | **Under the title** | In the winter of 2025 to 2026 (November to March in EIA's hourly data), five of the six grids served their highest winter hour of demand inside this window: ERCOT and SPP on 26 January 2026, ISO-NE on 25 January, MISO on 27 January and PJM on 29 January; NYISO's came on 7 February, outside it. | On Sunday 25 January 2026 Texas used 50 percent more electricity than on the matching Sundays of the two years before; its grid operator announced no ordered blackouts. | |
| 72.3 | **Try first** | (nothing) | In the chart of Texas prices, compare the day-ahead average with the real-time one: as demand peaked, the auction ran far higher. | |
| 72.4 on | The rest | [12 labels and messages](words-2026-12-25/event_cold_2026.md) | side by side | |

Figure, date and file: 50, 25 January 2026, `docs/methods/events.md`.

#### 73. Policy (`/policy`)

A visitor asks: Which energy rules and laws are coming, and can I still have a say?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 73.1 | **Title** | Policy | US energy rules and datacenter laws in the making | |
| 73.2 | **Under the title** | The regulatory actions of the last seven and thirty days, by agency and topic: federal regulators, state commissions and grid operators. | As of 25 December 2026, 81 federal energy and environment cases are open for public comment by the deadlines in their own documents, most of them about a single pipeline, dam or nuclear plant. | |
| 73.3 | **Try first** | (nothing) | Go down to "State laws on datacenters and other large users" and press the name of one: the law itself opens. | |
| 73.4 on | The rest | [61 labels and messages](words-2026-12-25/policy.md) | side by side | |

Figure, date and file: 81, 25 December 2026, `site/data/policy/monitor.json`.

**Code first:** The page should not open until rows C1003-159 to 162 are mended: withdrawn and delayed rules are said to take effect, and closed comment periods to be open.

#### 74. Energy per AI query (`/ai-energy`)

A visitor asks: How much energy does one question to an AI use, and who says so?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 74.1 | **Title** | Energy per AI query, as published | The energy AI uses, as makers and researchers report it | |
| 74.2 | **Under the title** | Each figure the publications read so far print for the energy of an AI query, a training run, a deployment or a fleet (a model maker's, a cloud operator's or a peer-reviewed paper's), not every figure ever printed, in the publication's own words, with its date and what it measures. | A typical text question to Google's Gemini assistant took 0.24 watt-hours of electricity in May 2025, by Google's own measurement: less than an average US home uses in one second. | |
| 74.3 | **Try first** | (nothing) | Under What was measured choose A question to Gemini: Google itself gives three figures for it, depending on what is counted. | |
| 74.4 | **In the menu** | AI energy use | Energy AI uses | |
| 74.5 on | The rest | [21 labels and messages](words-2026-12-25/ai_energy.md) | side by side | |

Figure, date and file: 0.24, May 2025, `site/data/ai_energy.json`.

**Code first:** Three figures of whole companies show no year on the page (row C1003-171).

### Games and lessons

#### 75. What is on a bill (`/learn/bill`)

A visitor asks: What am I paying for on my electricity bill, and how much of it is the electricity?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 75.1 | **Title** | What is on an electricity bill | What a home power bill pays for | |
| 75.2 | **Under the title** | A home's electricity bill pays for much more than the power itself: the wires and poles on the street, the high-voltage grid, meters, state programs and credits. | Bought at September 2026 wholesale prices, the electricity itself would be 11.7 percent of a San Francisco home's power bill; most of the rest pays for the wires. | |
| 75.3 | **Try first** | (nothing) | Under Build a bill press Houston (CenterPoint): the same use of electricity costs less than half as much there. | |
| 75.4 | **In the menu** | What is on a bill | What a power bill pays for | |
| 75.5 on | The rest | [31 labels and messages](words-2026-12-25/learn_bill.md) | side by side | |

Figure, date and file: 11.7, September 2026, `docs/reviews/ruling-alternatives-bill-2026-11-17.md`.

**Code first:** Show the bill's own charge for the electricity (USD 69.45) beside its wholesale price (USD 26.91).

#### 76. Problem sets (`/learn/problems`)

A visitor asks: Is there homework on US energy with real data and worked answers, ready for my class?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 76.1 | **Title** | Problem sets | Eleven problem sets on US energy, with worked answers | |
| 76.2 | **Under the title** | Questions for an undergraduate class, answered from the warehouse's own tables. Each question names its tables, and each answer opens to a worked solution with the actual numbers and a line on why it matters. | In October 2026 the real-time wholesale price of power in Texas averaged USD 62.40 a megawatt-hour between seven and eight in the evening, almost three times what it was between eleven and noon. | |
| 76.3 | **Try first** | (nothing) | Open Power prices and a home bill. It starts with a worked example, then asks five questions; press Show answer to check yours. | |
| 76.4 on | The rest | [46 labels and messages](words-2026-12-25/learn_problems.md) | side by side | |

Figure, date and file: 62.40, October 2026, `site/data/problem_editions/2026-11-21.json`.

**Code first:** Three sets have answers the numbers review doubts: Know your grid, question 3 and the worked example (C1003-51); Networks and money, question 3 (C1003-41); The forecast's report card, the last question (C1003-105). The 65 questions inside the sets still use our own words and were not rewritten.

#### 77. One problem set (`/learn/problems/know-your-grid`)

A visitor asks: Can I work out for myself how the Texas and California power grids differ?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 77.1 | **Title** | Know your grid: ERCOT and CAISO side by side | Two power grids compared, Texas and California | |
| 77.2 | **Under the title** | Peak demand, generation mix, the battery cycle and carbon intensity, from the latest data. | On one autumn day, 14 November 2026, making a megawatt-hour of electricity on the Texas grid released 281 kilograms of CO2, more than twice as much as on California's main grid. | |
| 77.3 | **Try first** | (nothing) | Read the worked example at the top, then try the first question before you press Show answer. | |
| 77.4 on | The rest | [59 labels and messages](words-2026-12-25/learn_set.md) | side by side | |

Figure, date and file: 281, 14 November 2026, `site/data/problem_editions/2026-11-21.json`.

**Code first:** Take the teacher's link and the answers off the students' copy: the file named as data holds the answers too. Build a new dated copy, because 14 November 2026 is a part day.

#### 78. The home battery game (`/play/battery`)

A visitor asks: Could I make money with a battery at home, if I could buy and sell power?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 78.1 | **Title** | The home battery game | Run a home battery for a day of real prices | |
| 78.2 | **Under the title** | You own one home battery. A real day of wholesale power prices goes by in about 90 seconds, fifteen minutes at a time: charge when power is cheap, sell when it is dear, and see what a battery that knew every price would have earned. | On 10 August 2023 the wholesale price of electricity in Texas rose from under three cents a kilowatt-hour in the morning to USD 3.84 in the afternoon. | |
| 78.3 | **Try first** | (nothing) | Keep Easy, choose A hot August day and press Start. Charge while the line is low, sell when it is high. | |
| 78.4 on | The rest | [64 labels and messages](words-2026-12-25/play_battery.md) | side by side | |

Figure, date and file: 3.84, 10 August 2023, `site/data/battery_levels.json`.

**Code first:** Show every price per kilowatt-hour, and open on the August day of the first sentence. USD 60.97 on today's page holds USD 16.18 of the game's own bonus: without it the plan earns USD 44.79.

#### 79. The EV game (`/play/ev`)

A visitor asks: Would an electric car cost my family less than one that runs on gasoline?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 79.1 | **Title** | Should your family get an EV? | Would an electric car save your family money? | |
| 79.2 | **Under the title** | What driving costs where you live, on gasoline and on electricity, and how long an EV takes to pay back what it costs more to buy. Change any number; point at or tap a small square to see where a number comes from. | Charging a small electric SUV at home for a year costs USD 1,375 less than filling a gasoline one, at average US prices from August and November 2026. | |
| 79.3 | **Try first** | (nothing) | Under Your state choose your own, then Hawaii, where home electricity is the most expensive: there the answer turns to no. | |
| 79.4 | **In the menu** | The EV game | Electric or gasoline car | |
| 79.5 on | The rest | [40 labels and messages](words-2026-12-25/play_ev.md) | side by side | |

Figure, date and file: 1,375, August and November 2026, `site/data/ev_prices.json`.

**Code first:** The first sentence needs a second form for when the electric car costs no more to buy. A person must confirm the two car prices.

### About, and the pages for a wrong turn

#### 80. Data and methods (`/data`)

A visitor asks: Where does a figure come from, may I use it, and how do I cite it?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 80.1 | **Title** | Data and methods | Find, download and cite US energy data | |
| 80.2 | **Under the title** | Every table in the site's catalogue, the publisher it comes from, and how each tool computes what it shows. | Each table names its source, and the open ones download as a spreadsheet file, such as US crude oil imports month by month since 1920. | |
| 80.3 | **Try first** | To cite a table today, copy the line that begins # Cite: at the top of its CSV. | Open the list of tables and press Download beside the one you want: the file's first lines name its source, ready to cite. | |
| 80.4 on | The rest | [53 labels and messages](words-2026-12-25/data.md) | side by side | |

Figure, date and file: 1920, 1920, `warehouse/metadata/coverage.csv`.

**Code first:** The count "Public" (616 tables) takes in 59 that the license record calls unsettled. The new label is true only once build_status.py counts by that record: 557.

#### 81. Known data faults (`/data/faults`)

A visitor asks: Can I trust the published figures, and what is wrong with them?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 81.1 | **Title** | Known data faults | Errors and gaps in US energy data | |
| 81.2 | **Under the title** | What the ERW's sources publish is not always right. This page lists every fault an ERW session has found in a publisher's data: values that are wrong, missing, shifted in time or impossible. | For two years every hourly figure for California's electricity stood under the wrong hour in the federal record: one of the 30 errors we had found by 24 December 2026. | |
| 81.3 | **Try first** | (nothing) | Press an entry in the list to see the proof, the days it covers, and what we do about it. | |
| 81.4 on | The rest | [91 labels and messages](words-2026-12-25/data_faults.md) | side by side | |

Figure, date and file: 30, 24 December 2026, `site/data/data_faults.json`.

**Code first:** The text of each entry names our sessions and approvals and is written in warehouse/faults/faults.yaml: it must be rewritten there.

#### 82. About (`/about`)

A visitor asks: Who makes these figures, and why should I trust them?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 82.1 | **Title** | About the ERW | About the Energy Research Warehouse | |
| 82.2 | **Under the title** | The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools. | (no change) | |
| 82.3 | **Try first** | (nothing) | Under One format for every source, see how three grid operators each publish their own prices, then the same prices in one table. | |
| 82.4 on | The rest | [31 labels and messages](words-2026-12-25/about.md) | side by side | |

No figure: Samuel's own sentence of 16 November 2026, kept word for word. See doubts.

**Code first:** The same count as on Data: 557 tables are free to publish, not 616.

#### 83. Terms (`/terms`)

A visitor asks: What do you promise, and what may I do with this?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 83.1 | **Title** | Terms | Terms of use and privacy | |
| 83.2 | **Under the title** | The ERW is a Stanford student research project. Nothing on this site is investment advice. All of it may contain errors or gaps, and comes with no warranty. | The Energy Research Warehouse is a Stanford student research project: nothing here is investment advice, figures may contain errors, and each source keeps its own license. | |
| 83.3 | **Try first** | (nothing) | Read the five lines under In summary; below them, whose figures these are and what we keep about you, in full. | |
| 83.4 on | The rest | [7 labels and messages](words-2026-12-25/terms.md) | side by side | |

No figure: Legal words: a restatement of the paragraph under the title. The last clause points at the line Samuel settled on 22 December 2026 for under each finding (site/lib/reuse.ts) and promises nothing new.

#### 84. Privacy (`/privacy`)

A visitor asks: What do you record about me?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 84.1 | **Title** | Privacy | Privacy, and what we record | |
| 84.2 | **Under the title** | This site sets no tracking cookies, runs no advertising or analytics service, and keeps no profile of anyone. | This site sets no tracking cookies, runs no advertising or analytics service, and keeps no profile of anyone. We count ourselves how its pages are used, in a way that cannot follow a person. | |
| 84.3 | **Try first** | (nothing) | Read the five things we write down: the page, its name, one of four actions, the day, and a one-day code for your browser. | |
| 84.4 on | The rest | [7 labels and messages](words-2026-12-25/privacy.md) | side by side | |

No figure: A promise. The first sentence is kept word for word, for tests hold the code to it; the second is the page's own next sentence ('It counts how its tools are used, in a way that cannot follow a person') in plain words.

#### 85. The in-review page (`any page that is still shut`)

A visitor asks: Why can I not see this page, and what can I see instead?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 85.1 | **Title** | In review | The page you asked for is not open yet | |
| 85.2 | **Under the title** | This tool is in review and will open when it is approved. | We are still checking this page; the ones below are open to everyone. | |
| 85.3 | **Try first** | (nothing) | Try {States}, the open page closest to the one you asked for: {pick your own, and see what electricity costs there}. | |
| 85.4 on | The rest | [54 labels and messages](words-2026-12-25/in_review.md) | side by side | |

No figure: The page stands for any address that is shut; no figure belongs to it.

**Code first:** The short line of each page must be read again on the day against the pages that are open.

#### 86. The not-found page (`any address the site does not hold`)

A visitor asks: Where did the page go, and where do I go now?

| No. | Where | Words today | New words | Yes or no |
|---|---|---|---|---|
| 86.1 | **Title** | No page at this address | There is no page at this address | |
| 86.2 | **Under the title** | The address may be mistyped, or the page may have moved. | The address may be mistyped, or the page may have moved; every page of the site is in the menu above. | |
| 86.3 | **Try first** | (nothing) | Go to the home page, or ask a question about US electricity in your own words. | |
| 86.4 on | The rest | [5 labels and messages](words-2026-12-25/not_found.md) | side by side | |

No figure: The page stands for any wrong address; no figure belongs to it.

**Code first:** The link to Ask is new and needs one line of code.

## One word, one meaning

Each row is a word that means more than one thing on today's pages, with the lines of code where it does, and the one meaning it keeps.

| No. | The word | What it means today, and where | Settled | Yes or no |
|---|---|---|---|---|
| W1 | held, not held | Opposite things, a line apart. The price board's "not held yet" means we lack a price, and its "This row is held, not shown" means we have it and may not show it (`lib/board.ts:130`). Reserves are "held" (standing by), and so is a month with nine days in ten (`lib/batterystack.ts:172`). "Not held" is also a cell EIA left blank (`industry/page.tsx:52`) and a figure left out on purpose (`events/caiso-heat-2020/page.tsx:27`). | The word leaves every sentence about our data. We lack it: "we have no figure". We may not show it: "not shown without its publisher's permission". The publisher left it blank: "not published". We left it out on purpose: "left out", and why. Reserves are "standing by". | |
| W2 | license needed, licensed source needed, held: license needed | Two states under three wordings: we have it and may not show it, or its publisher only sells it (`lib/board.ts:83`, `lib/license.ts:15`, `lib/batterystack.ts:40`). Three readers asked whose license, theirs or ours; two took it for a paywall. My first new wording, "we need a license", was read by a partner as a legal fault of ours. | We have it and may not show it: "not shown without its publisher's permission". Only sold: "we have no figure: its publisher sells it". The old words were your own: see Q1. | |
| W3 | paused while terms are reviewed | MISO only, and `/prices` prints "license needed" for the same prices. Readers asked what is paused, and whose terms. | "not shown while we review MISO's terms", on every page. Your own words too: see Q2. | |
| W4 | no data | On `/prices` the same two words mean that the read failed, that the operator has not published the hour, or that the place is not in our table (`prices/page.tsx:176`). | Failed: "did not load. Reload the page in a minute." Not out: "not published yet". Not ours: "we have no figure". | |
| W5 | stale, late, old | "Stale" after 3 to 135 days on the price board, by the kind of price (`lib/board.ts:163`), and after 3 days on the peak-hours page (`explore/Explore.tsx:73`). | "overdue": a newer figure should have come by now and has not. The page prints the day of the newest one beside it. | |
| W6 | load, demand, demand served, consumption | "Load" is demand (`events/elliott-2022/page.tsx:43`), a datacenter (`cost-of-power/page.tsx:143`), an area of buyers ("load zone") and a constant user ("flat load"). "Demand served" is demand on one page and demand less those cut off on another (`events/page.tsx:37`). | "demand" for the power the grid has to supply, hour by hour; "electricity used" over a time; "a datacenter" or "a large user" for the customer; "zone" for the area. After a blackout: "the electricity customers got". | |
| W7 | power, electricity, energy | "Power" is a rate (`storage/buildout/view.tsx:39`), a week's electricity (`/supply`) and a year's purchase (`cost-of-power/page.tsx:279`). "Energy" is income from selling electricity (`battery/Income.tsx:113`), electricity without delivery (`cost-of-power/page.tsx:322`) and what a battery stores (`SellerForm.tsx:85`). | "power" for a rate, in megawatts, and in "power price" and "power plant"; "electricity" for an amount, in megawatt-hours; "energy" only for all fuels together. | |
| W8 | peak | Four to nine in the evening, every day of the year (`lib/explore/peakpremium.ts:16`); six in the morning to ten at night on working days (`lib/peakblock.ts:38`); the highest hour of demand of a day (`grid/Reliability.tsx:43`); the hour the batteries give most (`storage/page.tsx:250`). | "evening, 4 to 9 p.m."; "peak hours" only for 6 a.m. to 10 p.m. on working days, in California on Saturdays too; "highest demand" in a sentence, "peak demand" only in a label; "the hour they gave most". | |
| W9 | peak days in California | Monday to Saturday in one table of the price board, Monday to Friday in the week's table on the same page (`BoardView.tsx:321`). | The words now say which days. The two tables should use one rule: that is code. | |
| W10 | spread | On the price board alone: power less its fuel, one place less another, a day's highest hour less its lowest, and any two prices subtracted. On `/prices/compare`, four hours less four hours of an average day (`lib/pricecompare.ts:32`). | "daily price spread", with the number of hours; "power minus the gas to make it (spark spread)"; "gap between two places"; "A less B". | |
| W11 | which price is taken from which | Day-ahead less real-time in one table of the price board (`board.json`, "Day-ahead minus real time, by hub"), real-time less day-ahead in the week's table and on every hub's page (`prices/[entity]/page.tsx:198`). A plus sign means opposite things. | Always day-ahead minus real-time, always A minus B. Until code turns the sums round, each label says which way its own table goes. | |
| W12 | hub, hub average, bus average | A hub is the average price of an area, one of ERCOT's four, two averages of the four, the price that stands for a whole grid, and a place where gas is traded (`BoardView.tsx:360`). "Hub Average" and "Bus Average hub" stand one under the other (`lib/pricecompare.ts:113`). | "the Texas average (ERCOT)" for the hub average. "Houston hub" keeps its name. The bus average is "Texas average over single points". Gas: "Henry Hub", by name only. | |
| W13 | node | One of ERCOT's price points, the battery's own place, and the code after the colon of any place, hubs included (`lib/format.ts:33`). | "node": one point on the grid with its own price. A code is "the operator's code". | |
| W14 | grid, ISO, market, region | A grid is one operator's area, any one of seventy areas down to a small utility (`network/Network.tsx:821`), a region outside the operators (`queues/page.tsx:204`) and a menu of the site. ISO is the same thing as the operator. A market is an auction and a place (`prices/compare/page.tsx:201`). A region is one of EIA's thirteen, one of four Census regions (`industry/page.tsx:177`), a price zone (`cost-of-power/LoadPanel.tsx:45`) or a grid (`grid/Conditions.tsx:299`). | "grid operator" for the body; "grid" for its area; "region" only for EIA's thirteen; "market" only for day-ahead or real-time; "part of the country" for a list that mixes them; "area" for the seventy. | |
| W15 | names of places | Codes in some menus, full names in others; "Midwest" has three borders on one page (`supply/page.tsx:38`): the gas region, the oil area and the electricity region. | The place, then the code: Texas (ERCOT), California (CAISO), Central plains (SPP), Midwest to Louisiana (MISO), Mid-Atlantic to Illinois (PJM), New York (NYISO), New England (ISO-NE). On `/supply` each table names its own borders. | |
| W16 | Lower 48 | "Lower 48", "US48", "US Lower 48", "the lower 48 states", "the whole country". On `/storage` it is a battery total that leaves out California, New York and PJM (`storage/page.tsx:47`). | "Lower 48", and nothing else; the battery total is named by what is in it. | |
| W17 | source, fuel, mix | "Source" is what power is made from (`grid/NowView.tsx:198`), where a figure comes from, and a mark that a figure is as printed (`lib/tiers.ts:4`). "Fuel" counts sunshine and water (`mix/views.tsx:95`). | "Source": where a figure comes from. "Made from": what the power is made from. "Fuel": only what is burned, and uranium. The mark reads "as published". | |
| W18 | generator, plant, unit, asset, resource | "Generator" is a company's plant (`app/page.tsx:153`) and any machine on EIA's list, a battery included (`storage/buildout/view.tsx:102`). "Asset" and "resource" also mean a power plant; "plant" two lines from crops (`lib/resources.ts:352`). | "power plant"; "battery"; "battery unit" for one line of EIA's list; "project" for what does not run yet. | |
| W19 | planned, being built | "Planned" leaves out what is under construction on one table of `/storage` (`storage/page.tsx:96`) and counts it in another (`:385`) and on two other tabs. "Being built" on a grid's page means asking to connect (`grid/YourGrid.tsx:508`). | "being built"; "planned, not started"; the two together "being built or planned"; and "waiting to connect" for the queues. | |
| W20 | active, completed, operating | "Active" means still waiting (`queues/page.tsx:231`). "Completed" means running in California and a signed agreement in Texas, built or not (`grid/YourGrid.tsx:378`). "Operating" counts batteries on standby and out of service (`storage/page.tsx:63`). | "waiting"; "running" or "agreement signed"; "on EIA's list as operating", with the standby units named once. | |
| W21 | queue, request, position, entry | One thing, three names on three pages (`queues/page.tsx:202`, `project_map.py:107`, the places page). | "waiting list" in a sentence, "interconnection queue" once for the trade, "request" for one line of it. | |
| W22 | capacity, coverage, contract | "Capacity" is the size of a plant, a payment for being available (`battery/Income.tsx:116`), a charge (`cost-of-power/page.tsx:346`) and what a battery loses with age (`lib/battery/finance.ts:90`). "Coverage" is income over debt payments (`lib/battery/view.ts:26`) and what data we have. | "capacity" only for the most power a plant or battery can deliver; "capacity payment"; "storage lost with age"; "debt payments covered"; "what we have, and since when". | |
| W23 | duration | Used on three pages; two explain it as "energy over power" (`storage/buildout/view.tsx:39`). | "battery hours", with "duration" once, for people in the trade. Never "longer-lasting": five readers took it for years of service. | |
| W24 | storage | Batteries only on `/storage`; pumped water too on the map and in the queues (`project_map.py:138`); gas underground on `/supply` (`lib/countryfiles.ts:38`). | "batteries" where it is batteries; "storage, pumped water included"; "gas in storage". | |
| W25 | fleet | All batteries on EIA's list, those running or those of every stage (`storage/page.tsx:369`), and a company's machines that run AI (`lib/tour.ts:116`). | "the batteries", "all the machines". | |
| W26 | earned, received, revenue | For a battery, what a model works out with every price known (`cost-of-power/battery/page.tsx:214`); for a fleet of plants, what its output was worth at market prices (`seller/page.tsx:214`). Nobody was paid either sum. | "could have earned, had every price been known in advance"; "was worth at market prices"; "were paid" only for money that changed hands. Never "at most". | |
| W27 | award | Megawatts the grid operator bought, and on the same page the dollars paid for them (`battery/awards/page.tsx:199`). | "award": the amount a grid operator agreed to buy. The money is "paid for its awards". | |
| W28 | today, now, latest, yesterday, the last 24 hours | "Today" is a list of September (`storage/owners/view.tsx:131`), the newest finding whatever its date, the newest local day and the day by UTC (`lib/chat/limits.ts:65`). "Latest" is about two days ago (`network/Network.tsx:614`). "Yesterday" is two or three days ago (`grid/Conditions.tsx:265`). | The date itself. "Today" only for the visitor's own day, and in "as one sum paid today". | |
| W29 | the last twelve months | They end in October 2026 on the battery and power plant pages (`lib/seller2.ts:44`) and in November 2026 on the datacenter page (`cost-of-power/page.tsx:276`). | "the twelve months to October 2026": always with its last month. | |
| W30 | interchange, exchange, trade, net import, net export | Four words for electricity crossing a border, and a plus sign that means "sent" in one chart and "took" in another on the same page (`grid/ExchangeView.tsx:59`, `:119`). Three readers took "power exchange" for a marketplace, which it is to the trade. | "imports and exports"; "took in" and "sent out" beside every figure; "interchange" once for the trade. A tie is "a line". | |
| W31 | finding, card, study, analysis | One chart a day and each longer card are both "findings" (`app/research/page.tsx:226`); the home page calls the longer ones "analyses". | "finding": one fact with its chart. "study": the longer piece. | |
| W32 | table, row, series, snapshot, entity, tier, live set, read | Words of our own database, on ten pages: "The tables read", "no row for", "live set" (`data/page.tsx:294`), "entity" (`prices/[entity]/page.tsx:104`). | "data", "place", "where it comes from"; "row" only for a row the visitor sees. A code name stands only where a file is downloaded. | |
| W33 | model | Our own calculation of a battery (`cost-of-power/battery/page.tsx:256`) and an AI model that read documents (`lib/tiers.ts:12`). | "our calculation"; "AI model", always with its first word. | |
| W34 | baseline, normal | The average of the same weekday one and two years before (`events/elliott-2022/page.tsx:68`), except for the Texas freeze of 2021: the same dates of 2019 and 2020 (`events/Decisions.tsx:33`), and for Covid-19. "Normal" on `/supply` is the five years before. | "the same days of earlier years", and the page names the years. | |
| W35 | flat | The same use in every hour (`lib/datacenter.ts:32`) and the plain average of all hours (`seller/page.tsx:234`). | "the same amount in every hour"; "plain average". | |
| W36 | mean, avg, average; min, max | All three on one page (`board/Workbench.tsx:260`); "Min, mean, max" on a hub's page. | "average"; "lowest" and "highest". "Median" keeps its name and is defined. | |
| W37 | year change | Against 52 weeks before on `/supply`, against the newest value at least 365 days before on the price board (`supply/page.tsx:34`): one price can show two changes. | The words say which. One rule for both would be better: that is code. | |
| W38 | range | The five years before on `/supply`, the last twelve months on the price board, three years for funds (`supply/page.tsx:74`). | Always with its years: "lowest and highest of the last twelve months". | |
| W39 | clean, carbon-free | Nuclear, wind, solar and hydro, and also any power with little CO2 (`grid/YourGrid.tsx:302`). | "carbon-free" for the four; "CO2 for each megawatt-hour" for the rate; "cleanest": the least of it. | |
| W40 | notice, alert day, signal, scarcity | An "alert day" counts emergencies (`grid/caiso/alerts/page.tsx:239`); a "signal" is a warning or a charge (`LoadAnswers.tsx:97`); "scarcity" is our own line of USD 1,000, not ERCOT's (`explorer/ercot-peak-premium/view.tsx:41`). | "warning" for any notice that power may run short, with the operator's own name for it beside it; "Flex Alert" by its name only, "hours at USD 1,000 or more". | |
| W41 | jobs | While a plant is built, years of full-time work (`impact/Forecast.tsx:236`); once it runs, people employed at one time. | "a year's full-time work" for building; "people at work" for running. | |
| W42 | local | On `/impact` the whole state, never the county or town (`impact/page.tsx:43`); on `/curtailment` a full line on some part of the grid (`curtailment/BelowSystem.tsx:28`); on `/explore/demand-growth` the grid's own clock (`lib/explore/demandgrowth.ts:38`). | "in the state"; "because one line was full"; "by the grid's own clock". "Local price" keeps its name and is defined. | |
| W43 | today's money, present value | Later payments marked down by the return the owners ask for (`play/ev/EvGame.tsx:155`), under words that most people read as corrected for inflation. | "as one sum paid today" for a cost, "worth today" for a gain; "present value" in brackets, once. Prices over years say "not adjusted for inflation". | |
| W44 | regulation | A kind of reserve (`battery/BatteryForm.tsx:103`); two readers took money "from regulation" for money from government rules. | "Regulation Up and Regulation Down", with "reserves" beside them. | |
| W45 | fault | On `/data/faults` an error a publisher printed; to anyone on a grid, a short circuit (`data/faults/page.tsx:48`). | "errors in the published data". | |
| W46 | Ask ERCOT | The name of our question box, and of a company that is not ours (`components/AskErcotLink.tsx:17`). | "Ask about Texas". | |
| W47 | dates | "2026-12-22" in some sentences and "22 December 2026" in others; `docs/voice.md` asks for the first. | "22 December 2026" in a sentence, the short form in a table. Your word: see Q5. | |

## The definitions, one for the whole site

A visitor sees one by pointing at the word.

| No. | Word | What it means | Yes or no |
|---|---|---|---|
| D1 | AI model | a program that learned from large amounts of data, for example to write text | |
| D2 | award | the amount a grid operator agreed to buy from a battery or plant | |
| D3 | backtest | a forecast method tried on past days it had not seen | |
| D4 | balancing authority | whoever keeps supply equal to demand in one area; the largest are grid operators | |
| D5 | barrel | forty-two US gallons, the unit oil is counted in | |
| D6 | battery hours | how many hours a full battery can run at full power | |
| D7 | battery unit | one entry on EIA's list, from a single container to a whole site | |
| D8 | being built or planned | on EIA's list and not yet in service; some are never built | |
| D9 | break-even heat rate | the most gas a plant could burn per megawatt-hour and still cover its fuel | |
| D10 | Brent | the North Sea crude oil that most world prices follow | |
| D11 | British thermal unit | the heat that warms a pound of water by one degree Fahrenheit | |
| D12 | busiest hour | the hour of highest demand in a year or season; the trade says peak | |
| D13 | CAISO | California Independent System Operator, the grid operator for most of California | |
| D14 | capacity | the most power a plant or battery can deliver at any one moment | |
| D15 | capacity market | auctions that pay power plants, batteries and others to be ready when needed | |
| D16 | capacity payment | what some grids pay a plant or battery just for being ready to run | |
| D17 | carbon intensity | the CO2 released for each megawatt-hour made | |
| D18 | charging | taking in electricity to store it, from the grid or a plant beside it | |
| D19 | congestion | full lines that keep cheap power from reaching some places | |
| D20 | CPUC | California Public Utilities Commission, which sets what the state's private utilities may charge | |
| D21 | CSV | a plain table file that any spreadsheet can open | |
| D22 | curtailment | wind or solar power that was available and not taken | |
| D23 | daily price spread | the gap between a day's dearest and cheapest hours; the page says how many | |
| D24 | day-ahead price | the price an auction sets the day before for each hour's power | |
| D25 | demand | the power the grid has to supply, averaged over each hour | |
| D26 | discharging | giving stored electricity back to the grid | |
| D27 | dropped out (withdrawn) | given up by its developer, or canceled by whoever keeps the list | |
| D28 | EIA | U.S. Energy Information Administration, the federal government's energy statistics office | |
| D29 | ERCOT | Electric Reliability Council of Texas, the grid operator for most of Texas | |
| D30 | FERC | Federal Energy Regulatory Commission: oversees interstate gas pipelines and wholesale power, except ERCOT's | |
| D31 | filing | a document that a company or a utility must hand to its regulator | |
| D32 | fixed yearly costs (fixed O&M) | what operating, maintaining and insuring it costs each year, used or not | |
| D33 | Flex Alert | a call from California's grid operator to use less power for some hours | |
| D34 | full power (nameplate) | the most its maker says it can deliver at any one moment | |
| D35 | futures | contracts to buy or sell in a later month, at a price agreed beforehand | |
| D36 | generation | the electricity that power plants, wind farms and solar farms make | |
| D37 | geothermal | power made with heat from deep underground | |
| D38 | gigawatt (GW) | one thousand megawatts | |
| D39 | gigawatt-hour (GWh) | one thousand megawatt-hours, a year's electricity for about ninety-four US homes | |
| D40 | grid | here, the area one grid operator runs, such as most of Texas | |
| D41 | grid operator | whoever runs the high-voltage lines of an area; seven also run its market | |
| D42 | heat rate | the fuel, in million British thermal units, that one megawatt-hour takes to make | |
| D43 | Henry Hub | the Louisiana pipeline junction whose gas price the country quotes | |
| D44 | hub | a set of points on the wires whose average price stands for an area | |
| D45 | imports and exports | power crossing between one grid and its neighbors; grid operators say interchange | |
| D46 | income | sales, minus what it pays for fuel or charging; before yearly costs | |
| D47 | industrial sector | factories, farms, mines, oil and gas fields and building sites; not datacenters | |
| D48 | interconnection queue | projects that asked to connect and still wait, neither running nor dropped out | |
| D49 | ISO-NE | ISO New England, the grid operator for the six New England states | |
| D50 | kilowatt (kW) | one thousand watts of power; a US home uses 1.2 on average | |
| D51 | kilowatt-hour (kWh) | the unit on a home power bill; a thousand make one megawatt-hour | |
| D52 | large user | a customer so big that special rules apply; in Texas, seventy-five megawatts or more | |
| D53 | line at its limit | a line or transformer carrying all the power it safely can | |
| D54 | LNG | liquefied natural gas, chilled so that a ship can carry it | |
| D55 | local price | the wholesale price of power at one point on the grid | |
| D56 | Lower 48 | the United States without Alaska and Hawaii | |
| D57 | median | the middle value, with half of the others above it and half below | |
| D58 | megawatt (MW) | one million watts; while it flows, enough for about eight hundred US homes | |
| D59 | megawatt-hour (MWh) | one megawatt for one hour, about what a US home uses in five weeks | |
| D60 | MISO | Midcontinent Independent System Operator, the grid operator from Minnesota to Louisiana | |
| D61 | MMBtu | one million British thermal units, the unit gas is priced in | |
| D62 | natural gas | a gas, mostly methane, from underground wells; burned for heat and electricity | |
| D63 | net demand | the demand left after wind and solar | |
| D64 | net electricity | electricity a factory buys or makes without fuel, minus what it sells | |
| D65 | net present value | what the owners' future cash is worth today, minus what they put in | |
| D66 | node | one point on the grid with its own price | |
| D67 | nominal dollars | dollars as they were spent that year, not adjusted for inflation | |
| D68 | not known | the list does not say what became of the request | |
| D69 | not published | the publisher left this figure out of its own table | |
| D70 | not shown without its publisher's permission | its publisher must agree in writing before we show it, and has not yet | |
| D71 | NYISO | New York Independent System Operator, the grid operator for New York State | |
| D72 | off-peak hours | nights, Sundays, holidays and, outside California, Saturdays | |
| D73 | overdue | a newer figure should have come by now and has not | |
| D74 | p-value (p) | how often chance alone would give a result at least this large | |
| D75 | PADD | one of five federal oil districts, such as the Gulf Coast or East Coast | |
| D76 | peak demand | the highest demand of a day, a season or a year | |
| D77 | peak hours | 6 a.m. to 10 p.m. on working days; California's market adds Saturdays | |
| D78 | peaker | a power plant, usually gas, run only when demand and prices are highest | |
| D79 | perfect foresight | as if every price had been known in advance | |
| D80 | PJM | PJM Interconnection, the grid operator from New Jersey to Illinois | |
| D81 | planned | on EIA's list and not yet in service; some are never built | |
| D82 | PUE | power usage effectiveness: all a datacenter draws, divided by what its computers draw | |
| D83 | Python | a free programming language, much used for data | |
| D84 | real-time price | the price set every few minutes as the power is used | |
| D85 | region | one of the thirteen areas EIA splits the Lower 48 into | |
| D86 | reserves | standby power, and fine adjustments, that a grid operator pays for | |
| D87 | rest of the country | everywhere outside the seven grids that run a market, such as Florida or Arizona | |
| D88 | round-trip efficiency | the share of the electricity used to charge a battery that it gives back | |
| D89 | severance tax | a state tax on oil, gas, coal and other minerals taken from the ground | |
| D90 | sold a day ahead | sold at auction the day before, at a price set for each hour | |
| D91 | spark spread | the price of power minus the cost of the gas to make it | |
| D92 | spot price | the price for a sale delivered soon: next-day gas, crude within weeks | |
| D93 | SPP | Southwest Power Pool, the grid operator from North Dakota to the Texas Panhandle | |
| D94 | standard error (SE) | how far off an estimate typically is, by chance alone | |
| D95 | Stata | a statistics program that many economists use | |
| D96 | terawatt-hour (TWh) | one million megawatt-hours | |
| D97 | Texas average (ERCOT) | the plain average of prices at Texas's four main trading hubs | |
| D98 | trillion Btu (TBtu) | a trillion British thermal units, about the energy in 28,000 homes' yearly electricity | |
| D99 | USD per megawatt-hour | the unit wholesale power is priced in; USD 10 is one cent a kilowatt-hour | |
| D100 | UTC | the world's standard clock, in winter six hours ahead of Texas, eight of California | |
| D101 | utility | a company or agency that sells power or runs the wires in one area | |
| D102 | we have no figure | nobody has published one that we have found, or we have not collected it | |
| D103 | wholesale price | what power costs before a utility delivers it, not what most homes pay | |
| D104 | WTI | West Texas Intermediate, the main US crude oil price | |
| D105 | yearly return to the owners (IRR) | what the owners' own money would earn a year over the project's life | |
| D106 | zone | an area where everyone buying power for customers pays one average price | |

## Who read each page

<details><summary>One line a page</summary>

| Page | Readings | Would click, last reading | Who would not, and why | Changed since at the top |
|---|---|---|---|---|
| 1. Home | 9, in 3 readings | 3 of 3 |  |  |
| 2. Demos | 6, in 2 readings | 2 of 3 | The engineer: The units are right and the headline sum works out at about USD 34 a megawatt-hour, which I believe. But the first film shows something any of us already knows, the sentence gives the ending away, and further down the page admits its ... (51 words in all) | first step |
| 3. What a battery earns | 9, in 3 readings | 3 of 3 |  |  |
| 4. The grid: the network | 6, in 2 readings | 3 of 3 |  |  |
| 5. Prices | 6, in 2 readings | 3 of 3 |  |  |
| 6. The header, the menu, the footer and the pieces every page shares | 9, in 3 readings | 2 of 3 | The partner: The sentence under the title is clear, but the one thing I am told to try is a homeowner's question, several taps down a menu on a phone. What would keep me (Deals, Money raised, Datacenter tracker) sits in that same menu, and nothing at ... (52 words in all) | first step |
| 7. The tour | 9, in 3 readings | 2 of 3 | The engineer: The gas share looks about right and carries its dates, which is more than most energy sites manage. But this is a beginner's introduction to the trade I work in, and it makes me leave and return for every stop, so I would not give it ten ... (48 words in all) |  |
| 8. One stop of the tour | 6, in 2 readings | 3 of 3 |  | line under it |
| 9. Film: a battery | 5, in 2 readings | 2 of 2 |  | line under it |
| 10. Film: the grid network | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 11. Film: a datacenter | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 12. Price board | 9, in 3 readings | 2 of 3 | The partner: I knew at once what it is, but I read about one Christmas Day in one region, then a paragraph on the regions you do not have, including the Mid-Atlantic, where the data centers I get asked about are. Nothing there was something I could use ... (64 words in all) | line under it, first step |
| 13. Prices: ERCOT | 6, in 2 readings | 3 of 3 |  |  |
| 14. One hub's prices | 6, in 2 readings | 3 of 3 |  |  |
| 15. Where power is cheap | 6, in 2 readings | 3 of 3 |  |  |
| 16. Explorer: ERCOT peak premium | 5, in 2 readings | 2 of 2 |  |  |
| 17. Supply and trade | 6, in 2 readings | 2 of 3 | The partner: A third of the reserve gone in a year did stop me, but the page does not say why or how many barrels are left, and the step it offers is far down my phone, in the last row of a second table. The title mentions electricity, which is the ... (64 words in all) | line under it |
| 18. Severance tax | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 19. Severance tax for a lease | 3, in 1 reading | 2 of 3 | The engineer: I run a grid and have no wells, so "your wells" tells me at once that this is for somebody else. The title, the sentence under it and the first thing to try also never say the word tax, so I have to guess what is owed; it could just as ... (54 words in all) | title, line under it, first step |
| 20. Local impact | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 21. What Texas's batteries were awarded | 3, in 1 reading | 3 of 3 |  |  |
| 22. What a battery saves a customer | 3, in 1 reading | 3 of 3 |  | line under it |
| 23. What a generator earns | 6, in 2 readings | 3 of 3 |  |  |
| 24. What a datacenter pays | 6, in 2 readings | 3 of 3 |  |  |
| 25. What a datacenter pays: every grid on one page | none | | | |
| 26. What a datacenter pays: grid by grid | 3, in 1 reading | 3 of 3 |  |  |
| 27. The grid: the Lower 48 | 6, in 2 readings | 3 of 3 |  |  |
| 28. The grid: one grid (Texas) | 6, in 2 readings | 3 of 3 |  |  |
| 29. The grid: the mix | 6, in 2 readings | 3 of 3 |  |  |
| 30. The grid: how clean | 6, in 2 readings | 3 of 3 |  |  |
| 31. The grid: exchange | 6, in 2 readings | 3 of 3 |  |  |
| 32. Grid conditions | 6, in 2 readings | 2 of 3 | The partner: The title is my subject and I got it at once, but the sentence under it gives me a demand figure from one afternoon four years ago, not what strained the grid, what it cost or whether the lights stayed on. Between two meetings I won't work ... (66 words in all) | line under it |
| 33. Congestion | 6, in 2 readings | 3 of 3 |  |  |
| 34. California's Flex Alerts | 6, in 2 readings | 2 of 3 | The partner: The sentence under the title walks me through two counts and a date from 2024 and ends in "we cannot show", with no size on anything, so I have nothing to take into my next meeting. Then it wants me to find one evening from 2020 in a table ... (60 words in all) | line under it |
| 35. Demand growth | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 36. Demand growth: weather taken out | 3, in 1 reading | 3 of 3 |  | line under it, first step |
| 37. Demand growth: consumption | 3, in 1 reading | 3 of 3 |  | line under it, first step |
| 38. Demand growth: the whole country | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 39. Explorer: demand growth | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 40. ERW forecast | 6, in 2 readings | 2 of 3 | The partner: I got what I came for in one sentence: the official Texas forecast is off by about 2 percent, which I can use on the next founder who claims to beat it. Then you tell me your own forecast is more than twice as far off and send me to find ... (69 words in all) |  |
| 41. Energy use by industry | 15, in 5 readings | 3 of 3 |  |  |
| 42. Curtailment | 6, in 2 readings | 3 of 3 |  |  |
| 43. Where and when power is spare | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 44. The project map | 6, in 2 readings | 3 of 3 |  |  |
| 45. The project map: resources | 6, in 2 readings | 3 of 3 |  |  |
| 46. The project map: queues | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 47. Datacenter tracker: by grid | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 48. Storage: the fleet | 9, in 3 readings | 3 of 3 |  |  |
| 49. Storage: the build-out | 6, in 2 readings | 3 of 3 |  |  |
| 50. Storage: the owners | 6, in 2 readings | 3 of 3 |  | title, line under it |
| 51. Batteries in every authority and state | 6, in 2 readings | 3 of 3 |  |  |
| 52. Companies | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 53. One company | 3, in 1 reading | 3 of 3 |  | line under it, first step |
| 54. Every state | 6, in 2 readings | 3 of 3 |  | title, line under it, first step |
| 55. The interconnection queue | 6, in 2 readings | 3 of 3 |  |  |
| 56. Queues outside the seven grids | 6, in 2 readings | 3 of 3 |  |  |
| 57. Explorer: the interconnection queue | 6, in 2 readings | 3 of 3 |  |  |
| 58. Research | 6, in 2 readings | 3 of 3 |  | title, line under it, first step |
| 59. One research card | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 60. One week's chart | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 61. Ask | 8, in 3 readings | 2 of 2 |  |  |
| 62. Ask ERCOT | 3, in 1 reading | 3 of 3 |  | line under it, first step |
| 63. Events | 6, in 2 readings | 3 of 3 |  |  |
| 64. Event: Winter Storm Uri, 2021 | 6, in 2 readings | 3 of 3 |  |  |
| 65. Event: Winter Storm Elliott, 2022 | 6, in 2 readings | 3 of 3 |  |  |
| 66. Event: California heat, 2020 | 6, in 2 readings | 3 of 3 |  |  |
| 67. Event: California heat, 2022 | 6, in 2 readings | 3 of 3 |  |  |
| 68. Event: Texas heat, 2023 | 3, in 1 reading | 3 of 3 |  | line under it, first step |
| 69. Event: COVID-19, 2020 | 3, in 1 reading | 3 of 3 |  | line under it, first step |
| 70. Event: cold, 2025 | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 71. Event: heat, 2025 | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 72. Event: cold, 2026 | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 73. Policy | 6, in 2 readings | 3 of 3 |  |  |
| 74. Energy per AI query | 6, in 2 readings | 3 of 3 |  |  |
| 75. What is on a bill | 3, in 1 reading | 3 of 3 |  | line under it, first step |
| 76. Problem sets | 3, in 1 reading | 2 of 3 | The partner: It is coursework at about 45 minutes a set, and I have five minutes and no class to teach. The Texas evening gap is the one line that caught me, since battery companies pitch me on exactly that, but the page hands it to students instead of ... (52 words in all) | line under it, first step |
| 77. One problem set | 3, in 1 reading | 2 of 3 | The partner: It is schoolwork of about 45 minutes, and I have a phone and ten seconds; the second sentence tells me it is for students, so I would at best forward it to a new associate. The line that would have kept me, whether a solar plant or a ... (61 words in all) | line under it |
| 78. The home battery game | 3, in 1 reading | 3 of 3 |  | line under it |
| 79. The EV game | 6, in 2 readings | 3 of 3 |  |  |
| 80. Data and methods | 6, in 2 readings | 2 of 3 | The partner: I got the point in ten seconds, but the payoff is a spreadsheet file and I'm on a phone, and five weeks of hourly power prices is too short to check a founder's numbers against. I'd forward it to an associate and go to the page about what ... (62 words in all) | line under it |
| 81. Known data faults | 3, in 1 reading | 2 of 3 | The partner: It reads like the known-issues page of a product nobody has introduced to me: the top line counts your faults and fixes, and never says what a wrong figure would cost me. I would forward it to whoever builds our power models and go to my ... (47 words in all) | line under it |
| 82. About | 6, in 2 readings | 3 of 3 |  |  |
| 83. Terms | 3, in 1 reading | 3 of 3 |  | title, line under it, first step |
| 84. Privacy | 3, in 1 reading | 2 of 3 | The student: I was sent here for a seminar on infrastructure and this is the privacy page, so nothing on it helps me. The first sentence tells me all I wanted to know about privacy, and I would leave to look for the charts. | line under it, first step |
| 85. The in-review page | 6, in 2 readings | 1 of 3 | The partner: I was sent one particular thing, it is not here, and the page never says what it was or gives a firm date, so I would go back and tell the sender the link is dead. What electricity costs in my state is a question for my house, not my work; ... (78 words in all) The engineer: I followed a link to one page and got a closed door: no name, no subject, no firm date, and a first suggestion (my own state's price and fuel mix) that I know by heart. Congestion, Grid conditions and Curtailment would interest me, but ... (60 words in all) | first step |
| 86. The not-found page | 3, in 1 reading | 3 of 3 |  | line under it, first step |

</details>
