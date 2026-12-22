# Design directions, chain 985: the home page and Thesis Builder

Energy Research Warehouse (ERW). For Samuel's pick. Nothing here has landed and nothing here lands without that pick.
Branch `wip/c985-launch`. The pages are working pages (`site/app/design/`), read by the development server on the old laptop;
they are in no menu and ask not to be indexed.

Each direction has a picture at 1280 px and one at 390 px (`<name>_1280.png`, `<name>_390.png`) and a ten-second recording at its true
speed (`<name>.mp4`, 1280 by 800, no sound).

## The home page

| | A, the exchange | B, one hundred squares | C, the year's bill |
|---|---|---|---|
| Files | `home-a` | `home-b` | `home-c` |
| It bets on | The grid as one machine: power moving between regions, hour by hour | One plain sentence anyone can repeat: "The sun made 18 of every 100 MWh" | Money: what a year of power costs a load that never switches off |
| The motion | One dot is 250 MWh crossing a region line in the hour | One square is one MWh in a hundred; the sun's squares arrive and leave through the day | One cell is one hour; the year draws a day at a time while the bill adds up |
| Who it is for, on the first screen | "For people who buy power, build it, trade it or report on it, and want a number they can cite." | "The Energy Research Warehouse is for whoever gets asked where the number came from: developers, traders, lenders, regulators, reporters and students." | "ERW is for anyone who has to put a number on US energy and stand behind it: the developer, the lender, the planner, the reporter, the class." |
| What a visitor can do at once | Follow a region, step an hour | Follow a source, pick an hour | Set the size and the grid, read any hour |
| Where the tools are | One table, a figure from each | "Start from what you do", five readers | Three ways: look it up, ask it, make the case |
| The character | Beside the Texas fact, at the foot | Beside Ask ERW | Beside the line on who ERW is for |
| Weak at | Needs a moment to read; the map is small on a phone | Says least about prices, which most readers come for | Speaks first to one reader, the large load |

**Recommendation: B for the first screen.** It is read in two seconds, it works best on a phone, and the sentence can be quoted. C's
panel is the strongest second module, or the first screen if the launch is aimed at large loads.

### Where each figure comes from

| Figure | Source |
|---|---|
| Flows between regions, 2026-12-13 to 2026-12-19 | EIA, Form EIA-930, `eia930_all_interchange`: the pairs of balancing authorities summed to EIA's regions |
| Demand and generation by source, 2026-12-19 | EIA, Form EIA-930, `eia930_all_demand`, `eia930_all_generation` |
| The year of prices, 2025-12 to 2026-11 | Each grid's real-time prices as the Datacenters page holds them (`site/app/design/home-c`). The averages equal that page's own: ERCOT 33.93, CAISO 29.39, SPP 31.92 USD per MWh |
| Prices now, counts of rows and tables, findings, questions | Read live by the page as the site's own pages read them; the pictures show the time of each read |

The figures of the motions are copied to `site/data/design985/home.json` by `docs/state/c985/tools/design_home_data.mjs`. No price of a grid whose
license is not settled (NYISO, ISO-NE, MISO, PJM) is shown; A's map shows those regions' flows, which are EIA's and in the public domain.

## Thesis Builder

The page has no finished report to show (none has been read against its sources and approved), so none is shown, quoted or drawn here.
What each direction shows instead is the tool's own material: real series, and the tool's own rule for picking them.

| | A, the line comes first | B, the sieve | C, every number, traced |
|---|---|---|---|
| Files | `thesis-a` | `thesis-b` | `thesis-c` |
| It bets on | One real line, large: a trend you can see | The size of the warehouse, and how little of it a niche needs | Trust: a paragraph whose every number can be walked back to its rows |
| The motion | The series draws a month at a time; the figure is the month just drawn | 16,082 series are read; the ones that share no word with the niche step aside, eighty are left | Each number in turn lights the months it came from, with the rows and the arithmetic beside it |
| Who it is for, on the first screen | "For an investor or a founder with one energy niche in mind" | "For investors and founders who will be asked how they know" | "For the investor who reads the footnotes, and the founder who has to write them" |
| The niche | A box and four to try, at the left | One wide choice across the page | A box and four to try, under the proof |
| The character | "A trend with no line under it is an opinion." | "It does not pick winners." | Beside the line on who it is for |
| Weak at | Looks most like the other tools | The catalog's own names are rough ("production, B50001"), and a visitor sees them | The box to ask in is below the first screen |

**Recommendation: C.** It is the only one that shows what sets the tool apart, and it needs no finished report to do it. When a report is
approved, its own first Fact can take the paragraph's place.

| Figure | Source |
|---|---|
| US net generation from solar, wind and nuclear, 2001-01 to 2026-09 | EIA, Electric Power Operational Data, `state_generation_mix_monthly`. The newest solar month was checked against the live set |
| Solar output cut on CAISO, 2014-06 to 2026-11 | CAISO, `iso_curtailment_monthly` |
| 16,082 series, how many share a word, the eighty and their order | `warehouse/thesis/series.py` (`file_catalog`, `narrow`), run by `docs/state/c985/tools/design_thesis_data.py` with no model. A real run also asks a small model for up to twelve words more; the page says so |
| The seven parts, the eight steps, 3 to 5 minutes, "Live runs are off" | The page's own words (`site/lib/thesis/`) |

The series each niche is drawn with was picked by hand from the eighty. The sentences are written by the page from the series' own values, and
the page says they are not from a report.

## Research

The audit's complaint: the filter comes before the finding, the finding does not say what changed, and four names stand for one library.

| | A, the answer first | B, where does it end? |
|---|---|---|
| Files | `research-a` | `research-b` |
| It bets on | A reader in a hurry: the sentence, its two figures, its chart, and every other day beside it. No filter: fourteen rows need none | A reader who stays: the first years draw, the reader says where the line ends, the real years answer |
| The motion | The finding's own chart draws itself (the site's `Stage`, as today) | The hidden years draw to the real figure. Left alone it answers by itself; once a hand is on it, it waits |
| Who it is for, on the first screen | "For the reporter on deadline and the analyst who has to defend a slide" | "For anyone who talks about energy for a living, and would rather be wrong here than on stage" |
| Weak at | Quiet: close to today's page, put in order | Only nine of the fourteen findings run over years, and the newest is not the one that opens |

**Recommendation: A for the page, with B's guess offered on the findings that run over years.** A answers in one second; B is what somebody sends to a friend.
Every sentence, chart and figure is the approved finding's own (`site/data/findings/daily/findings.json`). B's nine questions are new words.

## Ask

The audit's complaint: the sample answer reads like a database log, and nobody can check it in a click.

| | A, twelve rows, one answer | B, how far back can you ask? |
|---|---|---|
| Files | `ask-a` | `ask-b` |
| It bets on | Proof: an answer worked again in front of the reader from the rows it came from | Scope: what there is to ask about, and since when |
| The motion | Each month's row is read and joins the sum, until it is the figure Ask gave | A year hand moves from 1986 to now, and each subject's bar grows from the first day its table holds |
| Who it is for, on the first screen | "For people who need one figure on US power or fuel, and will be asked where it came from" | "For anyone with a question about US power or fuel and no afternoon to spend in spreadsheets" |
| Weak at | Five questions can be shown so, because their answers are twelve rows; most answers are not | It shows no answer |

**Recommendation: A.** It is the same promise as Thesis Builder's C, and the two would read as one house.

| Figure | Source |
|---|---|
| The five questions and answers, and the three it turned down | `site/data/grid_ask_examples.json`: answers of a recorded evaluation graded right, word for word; the refusals are shortened to their first sentence or two |
| The twelve rows of each | `iso_curtailment_monthly`, `carbon_intensity_monthly`. `docs/state/c985/tools/design_ask_data.py` stops if the rows no longer give the stored figure; all five did |
| How far back each subject goes | `warehouse/metadata/coverage.csv`, first and last time of each table |

No model was called for either. The Ask button is off on both, and says so.

## Grid, the Lower 48

The audit's complaint: the seven-day mix chart is painted over in red once a day, and there is too much page. The red is storage filling up: its
hours fall below zero and the stack is drawn over them. (Read from the data, not from the chart's code.)

| | A, a week, hour by hour | B, seven grids, seven habits |
|---|---|---|
| Files | `grid-a` | `grid-b` |
| It bets on | The question the page is opened for: how much, and from what. The same seven days, with storage in a row of its own | A thing few people have seen: when each grid works hardest |
| The motion | A hand walks through 168 hours; the figure and the table are the hour under it | A hand crosses the average day; each grid's row says its busiest hour as the hand reaches it |
| Who it is for, on the first screen | "For anyone who trades power, plans around it or writes about it" | "For whoever has to buy power, move it or keep it on" |
| Weak at | The mix since 2001 and the carbon intensity need a page or a tab of their own | It does not say what makes the power; the order of the rows can change from week to week |

**Recommendation: A for the page. B would make a good second tab, or a post.**
B began as "the evening peak rolls west". The week's figures do not say that (Texas, the Plains and the Midwest peaked in the morning), so the page does not.

## Grid, one grid (ERCOT)

The audit's complaint: "today", "yesterday" and "newest" name three different days on one page.

| | A, one day, named once | B, what the wind and sun left |
|---|---|---|
| Files | `ercot-a` | `ercot-b` |
| It bets on | Order: the newest day that use, generation and price all hold whole, named in the title, on one clock | One idea: take wind and sun off demand and look at what is left beside the price |
| The motion | A hand crosses the day over five strips; the five figures are its hour's | The wind's megawatts come off the bars, then the sun's; the least and most hours light up, with their prices |
| Who it is for, on the first screen | "For anyone with a plant, a load or a position in Texas" | "For anyone who buys, sells or finances power in Texas" |
| Weak at | A day old by design; the live demand figure of today's page is gone from the first screen | One day is an example, not evidence; the page says so |

**Recommendation: A, with B's picture as its second block.** A works for any grid whose three series are open (ERCOT, CAISO, SPP).

| Figure | Source |
|---|---|
| Generation by source and demand, 13 to 19 December 2026 | EIA, Form EIA-930, `eia930_all_generation`, `eia930_all_demand` |
| The price of 19 December 2026 | ERCOT, real-time at the hub average, `iso_rtm_hub_prices`, the plain mean of each hour's four quarters. No other grid's price is read |

All from the live set by `docs/state/c985/tools/design_grid_data.mjs`; an hour not held would stop it or stay empty, and none was.

## Datacenters, two directions (session 33005)

What the audit found on today's page: on a phone the answer stands under a screen of inputs, and the year chart stops at 2021. Both directions put the answer first and fit every year held on a phone.

| | A, "The sentence is the form" | B, "What if it could pause?" |
|---|---|---|
| First screen | One sentence holds the inputs and the answer: size, place and year are words a reader changes | One sentence and a slider: sit out the dearest hours and see what is left of the average |
| The motion is | The years held, one at a time, on one unbroken scale; it rests on the last twelve months | The dearest hours leaving the year's hours as a thread and leaving the year's bill as a slab |
| Pictures | [1280](dc-a_1280.png), [390](dc-a_390.png), [film](dc-a.mp4) | [1280](dc-b_1280.png), [390](dc-b_390.png), [film](dc-b.mp4) |
| Strong at | Answering the page's own question at once, and showing 2021 at its true height | A finding a reader repeats: in North Texas 280 hours, 3.2 percent of the year, were 21.2 percent of the bill |
| Weak at | Load shape, contract and flexibility need a second layer below | It is hindsight, and says so; it is a finding, not the calculator |

**Recommendation: A as the page, B as the block under it.** A answers the question the page asks; B is the reason to come back.

Figures: the page's own hourly files, `site/data/datacenter/`, through `docs/state/c985/tools/design_dc_data.py`. They match today's page: USD 33.93 per MWh and USD 29.72 million for 100 MW over the last twelve months at LZ_NORTH, 150.61 for 2021, 33.83 for the whole months of 2026. The three grids are those the site may show: ERCOT, CAISO and SPP. A year held in part is the mean of the hours held, and the page says how many: CAISO's 2023 has 4,297 hours, SPP's 2024 has 2,929.

Left open: on a phone A's year bars are 24 px wide, under the 44 px used elsewhere; the year list in the sentence makes the same choice at full size.

## What was checked on every page

- Stillness with "reduce motion" asked for, a name and a size for every control, one h1, no text under 12 px, no sideways scroll, at 1280 and 390 px:
  `docs/state/c985/tools/still.mjs`, all pass.
- AccessLint on each page: the faults it found (two button names, one link known only by its color, one name used twice) are mended.
- Hallmark's static lint: its gate on focus rings is waived by the brand, which draws the ring for the whole site (`site/app/tokens.css`).
- Not checked: a real phone, a screen reader, a production build (this laptop cannot make one).

## For Samuel's ruling

1. **The motion.** `docs/brand.md` section 3 says no motion. This chain's prompt asks for one signature motion on each. Each has a Pause button and
   stands still when the reader's system asks for less motion; nothing else on the page moves. A pick is also a ruling on that line.
2. **The character still wears the old E.** Only the files already in the repository are used (`site/public/brand/erw-character.svg`); the new mark
   is not on its chest yet.
3. **Home B names batteries once,** in one line under the table that says why they are not among the hundred squares. The ruling of 4 December keeps battery tools from
   reviewers; this is a figure of EIA's and not a tool. Say if it should go: without it the shares are hard to check.
4. **The line on who ERW is for** differs on each. It can be moved from one direction to another.
5. **Storage on Grid A** has a row and the character's line ("A battery is not a power plant"). It is there because leaving it out unsaid is what makes the
   totals look wrong. The same question as 3.
