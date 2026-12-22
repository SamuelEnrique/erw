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

## Batteries, two directions (session 33006)

What the audit found on today's page: it gives USD 80.40 per kW, debt covered 2.58 times and an NPV of USD -58.39 million, and never says in a sentence whether the battery is worth building. The answer is two screens down on a phone. Whether the page opens at all is still Samuel's word (the audit's item 1); these are drawings either way.

| | A, "Is it worth building?" | B, "Paid to wait, paid to work" |
|---|---|---|
| First screen | The verdict, yes or no, then what it earned and what it would need | How many cents of each dollar came from standing by |
| The motion is | The owners' cash, year by year: building digs a hole and each year fills some of it | The share paid for waiting, twelve months at a time, draining from 81 cents to 33 |
| Pictures | [1280](bat-a_1280.png), [390](bat-a_390.png), [film](bat-a.mp4) | [1280](bat-b_1280.png), [390](bat-b_390.png), [film](bat-b.mp4) |
| Strong at | The question a lender or a council asks; "every year pays like 2023" shows why people still build them | The market's story since 2018 in one picture |
| Weak at | The verdict rests on Lazard's midpoint cost and a 12 percent return, and both are printed under the chart | It does not say whether the battery pays |

**Recommendation: A.** It says the thing today's page leaves the reader to work out: covering the debt 2.58 times is not the same as paying off. A 4-hour battery in Texas would need about USD 195 a kW and earned 80.

Figures: the page's own download (`/cost-of-power/battery/months.csv`) through `docs/state/c985/tools/design_earn_data.py`, and the page's own arithmetic (`site/lib/battery/finance.ts`), which gives back 80.40, 33 percent, 2.58 and -58.39 exactly. The USD 195.36 is new: it is the income at which that same arithmetic gives an NPV of zero. Both pages say that the model knew every price in advance, and that it took 5.71 times the reserve income ERCOT's storage was awarded from January to August 2026.

## Generators, two directions (session 33007)

What the audit found on today's page: solar's USD 58.54 per kW and debt covered 0.65 times are there, among many other figures, and the revenue chart stops at 2022 on a phone.

| | A, "What the sun is worth" | B, "Which plant pays its way?" |
|---|---|---|
| First screen | Cents a plant was paid for every dollar of the average price | Six plants, solar and wind on three grids, against one line |
| The motion is | The months: solar in Texas went from 134 cents in the year to June 2019 to 71 in the year to October 2026 | Twelve months of income adding up toward the debt and the upkeep |
| Pictures | [1280](gen-a_1280.png), [390](gen-a_390.png), [film](gen-a.mp4) | [1280](gen-b_1280.png), [390](gen-b_390.png), [film](gen-b.mp4) |
| Strong at | The one idea a newcomer needs: a plant is paid the price of its own hours | A verdict at a glance, comparable across grids: one of six pays |
| Weak at | It is a share, so it says nothing of cost | The one that passes, solar on SPP, rests on a small fleet and 26 months of prices, and the page says so |

**Recommendation: B as the page's opening, A as the first chart under it.** B answers "should I build one here?"; A explains why the answer is mostly no.

Figures: the page's own download (`/cost-of-power/seller/months.csv`) for each grid and plant, through the same tool. USD 58.54 and 0.65 match today's page. Two others are a choice: the drawing has solar's price at USD 23.06 per MWh and the average at 32.41, today's headline says 23.22 and 32.49 for the same twelve months. Both pairs are already on today's page, which explains them: the headline weighs hours by the whole fleet's generation, the drawing by output per MW built (`docs/methods/generator_earns_algorithm.md`, edge cases 7 and 8). For solar on SPP the two weighings differ by 5.5 percent in that note, more than elsewhere.

## Price board, two directions (session 33008)

What the audit found on today's page: a block of table names and licenses comes first, then an empty workbench, and an old day is ranked beside a new one without saying so. Both directions put fourteen prices first, date each one, and say in words which feeds are behind.

| | A, "Is that a lot?" | B, "What moved." |
|---|---|---|
| First screen | Each price on its own past year, low at the left and high at the right | What rose and what fell since the end of September, in order |
| The motion is | The marks walking the last 90 days and stopping on the latest price | The bars growing day by day; once a week the rows change places |
| Pictures | [1280](board-a_1280.png), [390](board-a_390.png), [film](board-a.mp4) | [1280](board-b_1280.png), [390](board-b_390.png), [film](board-b.mp4) |
| Strong at | Telling a newcomer whether a number is high, which a list of prices never does | The question a trader or a reporter opens the page with |
| Weak at | One bad day sets the year's high for power, so power always looks low; the page says so | It depends on the day chosen as the start |

**Recommendation: A, with B as its second tab.** The full board of 1,225 rows stays one link away.

Figures: `site/data/board.json`, the board's own file as built on 21 December, through `docs/state/c985/tools/design_board_data.py`, copied and not recomputed. B works out two things in the page: the percent change since 30 September, and a mean of the last seven days for the three power rows. PJM, NYISO, ISO-NE and MISO are named as not priced.

**Two feeds are behind in that file:** ERCOT's day-ahead price stops on 29 November (22 days) and Henry Hub on 24 November (27 days). That is the data's fault, not the design's, and it will show on whichever page is picked.

## Storage, two directions (session 33009)

What the audit found on today's page: 56,772.20 MW to the hundredth, tables cut on a phone, and no short answer first. Both directions open on one sentence and one drawing, and nothing is cut at 390 px.

| | A, "Who has the batteries?" | B, "The night shift." |
|---|---|---|
| First screen | Eight places in order, with Texas first by power | The average day of Texas's batteries: filling below the line, giving back above it |
| The motion is | The fleet growing month by month since January 2015 | The same day growing month by month, January to October 2026 |
| Pictures | [1280](storage-a_1280.png), [390](storage-a_390.png), [film](storage-a.mp4) | [1280](storage-b_1280.png), [390](storage-b_390.png), [film](storage-b.mp4) |
| Strong at | One switch, MW to MWh, moves the lead from Texas to California, which most readers do not expect | Shows what a battery is for without a word of explanation |
| Weak at | A bar chart of eight rows, five of them small | Texas and California only, ten months of the first and fourteen of the second |

**Recommendation: A, with B as its second figure.** The page is asked "how much and where" first.

Figures: `storage_buildout_monthly` (EIA-860M of October 2026), `eia930_all_storage` (Texas) and `caiso_battery_storage` (California), through `docs/state/c985/tools/design_infra_data.py`. The eight places add to the US total, 56,772.2 MW. "Would last about 1.7 hours" is MWh over MW, the page's own division, and reads a little low where a plant does not report its MWh. Months under 95 percent of their hours are left out: Texas November 2024, December 2025 and November 2026; California August 2025 and November 2026. **Texas before December 2025 is left out too:** EIA-930 carried only what those batteries gave, not what they took (`docs/methods/eia930_all_storage.md`), so a drawing of it shows batteries that never charge. The first version of this direction, pushed as `edee45f29`, drew those months; its film and pictures are replaced.

## Curtailment, two directions (session 33010)

What the audit found on today's page: the answer is there but under a long headline, and the charts are too small on both screens.

| | A, "Too much of a good thing." | B, "The season of waste." |
|---|---|---|
| First screen | The average day of 2026, hour by hour, sun over wind | A calendar: years down, months across, darker for a larger share turned away |
| The motion is | The midday hump growing year by year from 2019 | The months filling in order from May 2014 |
| Pictures | [1280](waste-a_1280.png), [390](waste-a_390.png), [film](waste-a.mp4) | [1280](waste-b_1280.png), [390](waste-b_390.png), [film](waste-b.mp4) |
| Strong at | Says at a glance that it is a midday, solar matter | Twelve years, two grids and the spring pattern in one picture, with every figure printed on a wide screen |
| Weak at | California only | On a phone the cells are colour alone; the slider gives each month's figure |

**Recommendation: B, with A under it.** B holds both grids and the share, which is what the audit's sentence needs.

Figures: `site/data/curtailment_profile.json` and `site/data/curtailment/shares.json`, the page's own files, copied. California's January to October 2026 comes to 6.52 percent, as on the page. The same months come to 5.30 million MWh in the hour-of-day file and 5.29 million in the monthly one, 0.2 percent apart; A shows the first.

## Queues, two directions (session 33011)

What the audit found on today's page: all three charts are cut at about 2013 on a phone, so the years that carry the story are missing.

| | A, "Of every hundred." | B, "The wait." |
|---|---|---|
| First screen | A hundred squares: 19 built, 71 withdrawn, 10 still open | Eighteen columns, 1.8 years in 2008 to 5.4 in 2025 |
| The motion is | The hundred being decided one by one | The years arriving one by one |
| Pictures | [1280](queue-a_1280.png), [390](queue-a_390.png), [film](queue-a.mp4) | [1280](queue-b_1280.png), [390](queue-b_390.png), [film](queue-b.mp4) |
| Strong at | The one figure people quote, made countable | Shows the wait getting longer, with every year on a phone |
| Weak at | The order the squares are decided in is only a drawing, and the note says so | Counts only the few that were built |

**Recommendation: A, with B under it.** Both have the same two choosers (where, and what kind of plant) and refuse a group too small to speak for.

Figures: `site/data/queues.json`, the page's own file, from Berkeley Lab's Queued Up, copied. The shares of 18.78, 70.89 and 10.33 percent are rounded to whole squares that add to a hundred.

## Policy, two directions (session 33012)

What the audit found on today's page: it opens on a view that may not be shown ("license needed"), the charts ignore the filter, and the table is cut on a phone. Both directions open on what can be shown, and in both the choice moves the sentence, the drawing and the list together.

| | A, "What is due." | B, "The paper trail." |
|---|---|---|
| First screen | The next sixty days, a square for every date an agency has set | Who wrote how much on energy, month by month |
| The motion is | The days arriving in order, and the count with them | The months arriving in order |
| Pictures | [1280](policy-a_1280.png), [390](policy-a_390.png), [film](policy-a.mp4) | [1280](policy-b_1280.png), [390](policy-b_390.png), [film](policy-b.mp4) |
| Strong at | The one thing a reader can act on, each date with the sentence that sets it | The shape of the whole record, and the newest papers of any month |
| Weak at | It goes stale in a day if the file is not rebuilt | Counts paper, not weight: a rule and a meeting notice are one square each |

**Recommendation: A, with B as its second tab.**

Figures: `site/data/policy/monitor.json`, the page's own public file, as built on 21 December. Kept: the 1,630 of 1,639 records whose source is a government address. A date ahead is kept only when its own sentence names the day: 297 are. No model-written summary or score is shown. In B a record sits in the month of its latest document, so an old month holds what has gone quiet since; the note says so.

## Map, two directions (session 33013)

What the audit found on today's page: no map on the first screen at either width, and on a phone a thumb-high strip after about twenty figures. Both directions put the map first.

| | A, "Every plant still running." | B, "What is coming." |
|---|---|---|
| First screen | Every operating unit in the order it opened, beside the capacity of each kind | Every unit not open yet, in the year its owner gives, beside the six states with the most |
| The motion is | 1920 to 2026, one year at a time | 2026 to 2039, one year at a time |
| Pictures | [1280](map-a_1280.png), [390](map-a_390.png), [film](map-a.mp4) | [1280](map-b_1280.png), [390](map-b_390.png), [film](map-b.mp4) |
| Strong at | A century of building in ten seconds, and one kind of plant at a time | The question a site buyer or a neighbour asks first |
| Weak at | Closed plants are missing, so early years show what lasted, not what there was | Owners' dates slip, and some plans are dropped |

**Recommendation: A as the opening, with B one switch away.** Neither replaces the finder: clicking one plant, and everything near an address, stay on the full map.

Figures: `site/data/map_v2.json` (EIA-860M of October 2026) through `docs/state/c985/tools/design_map_data.mjs`: 28,780 operating units, 1,428,117.4 MW, as on the page; 98,449.6 MW under construction and 190,057.1 MW planned. 231 units, 6,496.5 MW, lie where the projection does not reach and are not drawn; A's figures leave them out, B's totals and states keep them. The 278 datacenters and the queues are not used: the first are held.

## Companies, two directions (session 33014)

What the audit found on today's page: "Footprint MW" ranks the table and is never explained, its parts do not add up in the row, and every MW column is off the screen on a phone.

| | A, "Half of it." | B, "Look one up." |
|---|---|---|
| First screen | All operating capacity as one field; the 85 largest companies cover half | One company and four numbers: runs, owns in others' plants, is building or planning, has asked Texas to connect |
| The motion is | The companies laid in one by one, largest first, to scale | Five large companies in turn, until the reader types a name |
| Pictures | [1280](firm-a_1280.png), [390](firm-a_390.png), [film](firm-a.mp4) | [1280](firm-b_1280.png), [390](firm-b_390.png), [film](firm-b.mp4) |
| Strong at | A fact worth repeating, drawn exactly | Drops "footprint" and shows its parts, which are not added |
| Weak at | Not a tool: it answers one question | Holds 293 companies here, not the 12,708 of the directory |

**Recommendation: B as the page, with A's sentence and field above it.**

Figures: `site/data/companies/index.json`, the page's own public file. The 85 of 6,087 is worked out here from its operating MW (716,593.8 of 1,428,117.4). A company is an operator as EIA names it, so sister companies count apart, and the holding companies behind them would be fewer.

## Battery game, two directions (session 33015)

What the audit found on today's page: a page of rules before the game, and on a phone the buttons that start it are off the screen. Both directions start by themselves and need no rules read first. Both use the game's own simulator (`site/lib/battery.ts`, the Easy rules), so a score here is a score there.

| | A, "Buy low, sell high." | B, "Eight choices." |
|---|---|---|
| First screen | The perfect battery plays the day; one button hands it over | The day in eight parts, the best answer being filled in |
| The motion is | The clock crossing 96 real prices, and the battery filling and emptying | The eight choices, and what each does to the battery |
| Pictures | [1280](play-a_1280.png), [390](play-a_390.png), [film](play-a.mp4) | [1280](play-b_1280.png), [390](play-b_390.png), [film](play-b.mp4) |
| Strong at | It feels like a game; three big buttons under one thumb, a day in forty seconds | No hurry, works for anybody, and there is an answer to find |
| Weak at | Forty seconds is quick for a first try | Less of a thrill, and the best plan is on show before the first try |

**Recommendation: A as the game, B as the version for a reader who wants no clock.** Neither has the leaderboard, the harder rules or today's prices; those stay on the full game.

Figures: `site/data/design985/play.json`, seven of the game's own days (five of Texas, two of Southern California). The perfect scores are the full game's method; the best of eight is the best of all 6,561 plans, each one run. On five of the seven days more than half of those plans lose money, which is what the line on the page says. Both were played by touch at 390 px (`docs/state/c985/tools/play_test.mjs`): the chart and the three buttons fit in one screen, buying fills the battery, selling raises the score, and the best plan tapped in is known as the best.

## EV game, two directions (session 33015)

What the audit found on today's page: the answer is under the sliders, and the page never says that it counts only the price and the fuel. Both directions answer first and say it.

| | A, "Should you get an EV?" | B, "Where an EV pays." |
|---|---|---|
| First screen | Yes or no in one sentence, for the reader's state, miles and years | The map, each state filling in when its EV has earned back its price |
| The motion is | The two bills growing year by year until one passes the other | Eight years passing over fifty states and DC |
| Pictures | [1280](ev-a_1280.png), [390](ev-a_390.png), [film](ev-a.mp4) | [1280](ev-b_1280.png), [390](ev-b_390.png), [film](ev-b.mp4) |
| Strong at | The question the reader came with, answered before anything is touched | A picture worth sharing: 2.5 years in Washington, 14.2 in Hawaii |
| Weak at | One pair of cars; a reader with another car goes to the full page | 42 states carry their region's gasoline price, since EIA publishes none of their own; the note says so |

**Recommendation: A, with B under it.**

Figures: `site/data/ev_prices.json` and the page's own arithmetic (`site/lib/ev.ts`), with the page's own starting values. Nothing is counted but the price of the car and what it runs on, and A says so in a full line, not a footnote. Left out and named: repairs, insurance, a home charger, resale.

## About, two directions (session 33016)

What the audit found on today's page: it says how the ERW is built, not what a reader can find out with it, and its four counts compete. Both directions say in one line what the ERW is and who it is for, and use one count.

| | A, "What can you find out here?" | B, "What is in it." |
|---|---|---|
| First screen | Three questions, each answered in a sentence with the way to its tool | Every record kept over time, a line each, by subject |
| The motion is | The figures behind the three answers, drawn one after another | 1919 to 2026, the lines growing as the records begin |
| Pictures | [1280](about-a_1280.png), [390](about-a_390.png), [film](about-a.mp4) | [1280](about-b_1280.png), [390](about-b_390.png), [film](about-b.mp4) |
| Strong at | What the fresh reader asked for: questions first, tools a click away | How much there is and how far back, seen at once |
| Weak at | Three questions stand for thirty tools | Little happens before 1970, so the film starts slowly; the subjects are a guide, not a count to quote |

**Recommendation: A, with B on the Data and methods page.** How a file becomes a table, the before and after and the lineage map stay on Data and methods.

Figures: `site/data/design985/about.json`, by `docs/state/c985/tools/design_about_data.mjs`. The tables are the 678 the live About page's own rule lists (`site/lib/about.ts`) from the catalogue of 22 December; 564 of them are kept over time and drawn in B. A's three answers are the figures of the Curtailment, Datacenters and Companies directions. The names under "Built at Stanford" are those on today's page.

## Power prices, two directions (session 33017)

What the audit found on today's page: from midnight to about 11 am Central every day-ahead price reads "no data", the hubs carry codes, and the license and table notes stand between the reader and the price. The fresh reader asked for one compact table of plain names with the real-time price, the day-ahead price and the local time. Both directions show the newest whole day held, so the page is never empty in the morning, and both put license, tables and sources in one note at the foot.

| | A, "What power costs." | B, "Promised and paid." |
|---|---|---|
| First screen | Nine places on one scale, dearest and cheapest named in a sentence | One place: the price agreed the day before, against the price when the hour came |
| The motion is | A day passing, every 15 minutes, each place's dot sliding along what it has cost so far | The same day arriving quarter hour by quarter hour under the line that was agreed |
| Pictures | [1280](prices-a_1280.png), [390](prices-a_390.png), [film](prices-a.mp4) | [1280](prices-b_1280.png), [390](prices-b_390.png), [film](prices-b.mp4) |
| Strong at | The one table the reader asked for, and it moves | Explains day-ahead and real time to somebody who has never met them |
| Weak at | Each place on its own clock, so 5 p.m. in California is not 5 p.m. in Texas | One place at a time |

**Recommendation: A for Power prices, B for "One hub's prices"** (`/prices/<hub>`): the price and the chart under it are then of the same day.

Figures: `site/data/design985/price.json`, by `docs/state/c985/tools/design_price_data.py`: ERCOT, CAISO and SPP only, whole days of 11, 13 and 16 to 20 December 2026, read from the public live set. New York, New England, PJM and the Midwest are not there and the page says why.

## ERCOT peak premium, two directions (session 33018)

What the audit found on today's page: four download links that answer 403, and no plain sentence at the top. The fresh reader asked for one opening sentence and the premium drawn by year.

| | A, "The evening costs more now." | B, "Every hour of a Texas year." |
|---|---|---|
| First screen | The shape of the day, the evening in red against noon, and the premium by year below it | Three whole years, 2015, 2020 and 2025, every hour a coloured cell |
| The motion is | 2015 to 2026, the evening rising out of a flat day | The three years filling in, day by day, with the count of dearer evenings |
| Pictures | [1280](peak-a_1280.png), [390](peak-a_390.png), [film](peak-a.mp4) | [1280](peak-b_1280.png), [390](peak-b_390.png), [film](peak-b.mp4) |
| Strong at | The answer in one sentence and one picture | Shows that it is most days, not a few bad ones |
| Weak at | Medians hide the worst days | Needs the key; says less about how much |

**Recommendation: A, with B under it.** The two copies of this page (`/prices?tab=ercot` and `/explore/ercot-peak-premium`) should become one.

Figures: the middle quarter-hour price of 4 to 9 p.m. less that of noon to 4, ERCOT's hub average, real time: -0.16 in 2015, 14.52 in 2025, 13.75 in 2026 to 26 August. The evening cost more than midday on 147 of 365 days in 2015, 189 of 366 in 2020 and 333 of 365 in 2025. The page's own block medians are matched.

## Where power is cheap, two directions (session 33019)

What the audit found on today's page: "Held, not shown" is about thirty rows of refusals, longer than the answer. Both directions put it in one line of the note.

| | A, "Where power is cheap." | B, "A hundred hours of power." |
|---|---|---|
| First screen | 13 places ranked, cheapest first | The same places, each as a hundred squares: hours below zero, up to $200, over $200 |
| The motion is | The year's ranking sliding into October's own | The hours counted out, a square at a time |
| Pictures | [1280](cheap-a_1280.png), [390](cheap-a_390.png), [film](cheap-a.mp4) | [1280](cheap-b_1280.png), [390](cheap-b_390.png), [film](cheap-b.mp4) |
| Strong at | The answer at once, and that one month can turn it over | Two places with one average are not the same place to be |
| Weak at | An average hides the hours | Long on a phone |

**Recommendation: A, with B as the second look.**

Figures: year to October 2026, 13 places in ERCOT, CAISO and SPP. The southern Plains is cheapest at 28.95 USD a MWh (8,736 of 8,760 hours held), Austin dearest at 39.01. The two ERCOT averages and four load zones that repeat a hub are left out.

## Demand growth, two directions (session 33020)

What the audit found on today's page: it opens on a note about its other two views, before its own answer. Both directions open on the answer. The second copy, `/explore/demand-growth`, should go.

| | A, "Who is using more?" | B, "Which hours grew." |
|---|---|---|
| First screen | Seven grids and the Lower 48, each above or below 2019 | The day in 24 bars: how much more is used at each hour than in 2019 |
| The motion is | 2019 to 2025, the bars parting from one line | The same years, the night growing past the day |
| Pictures | [1280](demand-a_1280.png), [390](demand-a_390.png), [film](demand-a.mp4) | [1280](demand-b_1280.png), [390](demand-b_390.png), [film](demand-b.mp4) |
| Strong at | The ranking everybody asks for: Texas 27.2 percent up, New York 2.7 down | A finding few have seen: the country's demand grew most at 2 a.m., by 40 GW, and least at 10 a.m., by 23 |
| Weak at | Says nothing of when | Needs a word about panels on roofs, which the note gives |

**Recommendation: A, with B as the second look.**

Figures: `site/data/design985/use.json`, from the page's own file (`site/data/demand_growth.json`, EIA-930). Full years only; weather is not taken out, and the page says so.

## Supply, two directions (session 33021)

What the audit found on today's page: it was six weeks old (stocks of 6 November), nothing on the first screen says its figures are changes, and regional flows read like a different page. Both directions keep to what is in store, say the date of the newest week in the headline, and compare it with the five years before by the page's own rule.

| | A, "Gas for the winter." | B, "Six tanks." |
|---|---|---|
| First screen | Gas in the ground against the usual, in one sentence and one line | Six stocks as six tanks, each drawn to the most it ever held |
| The motion is | The last twelve months, week by week, moving through the five-year range | The same weeks, all six tanks rising and falling |
| Pictures | [1280](supply-a_1280.png), [390](supply-a_390.png), [film](supply-a.mp4) | [1280](supply-b_1280.png), [390](supply-b_390.png), [film](supply-b.mp4) |
| Strong at | The one number a gas trader opens the page for | The strategic reserve's fall, 412 to 267 million barrels in a year, needs no words |
| Weak at | Gas only | Six things to watch at once |

**Recommendation: B, with A opened by a tap on the first tank.**

Figures: `site/data/design985/use.json`, by `docs/state/c985/tools/design_use_data.py`, from EIA's weekly stocks to 4 December 2026. Its own five-year mean for 6 November, 3,808.6 Bcf, is the page's.

## Severance tax, two directions (session 33022)

What the audit found on today's page: the first screen is an eight-line caveat, no input shows on a phone, and "Savings $0.00" says nothing about what an exemption is worth. Both directions answer first and keep the caveat in the note. The lease tab stays the tool it is.

| | A, "What the state takes." | B, "What an exemption is worth." |
|---|---|---|
| First screen | One barrel, three states, the tax in dollars | Your barrels and your price; the tax with no break, then with each |
| The motion is | The price of oil from 2016 to November 2026, the four taxes swelling with it | The breaks taken one after another, the tax falling |
| Pictures | [1280](sever-a_1280.png), [390](sever-a_390.png), [film](sever-a.mp4) | [1280](sever-b_1280.png), [390](sever-b_390.png), [film](sever-b.mp4) |
| Strong at | A story for a reader with no well | The calculator with its answer on top |
| Weak at | Today's rates on old prices, which the note has to say | Dry, for whoever has no well |

**Recommendation: B for the page, A for the way in to it.**

Figures: the page's own rules file and its own function (`site/lib/severance.ts`), so the two cannot differ: 1,000 barrels in Texas at 89.38 USD owe 4,111.48 USD. The gas price in B is a round figure for the reader to change, and says so. New Mexico's fourth tax is set by district; the middle one is used and the range is given.

## What Texas's batteries were awarded, two directions (session 33023)

What the audit found on today's page: it opens with what it is not, three periods compete, and on a phone the money columns are cut off. Both directions use one period, January to August 2026.

| | A, "On paper and in Texas." | B, "Paid for what?" |
|---|---|---|
| First screen | Two bars: what the batteries were awarded, and what a perfect plan made | One dollar split in six: selling power, and five ways of standing ready |
| The motion is | Eight months piling up, one bar outrunning the other | The dollar re-dividing month by month |
| Pictures | [1280](award-a_1280.png), [390](award-a_390.png), [film](award-a.mp4) | [1280](award-b_1280.png), [390](award-b_390.png), [film](award-b.mp4) |
| Strong at | The gap a lender must know about | What a battery is for |
| Weak at | Says how big the gap is, not why | No model beside it |

**Recommendation: A, with B under it.** The three-way split of the gap stays on the full page: the page itself calls it an allocation, not a measurement.

Figures: `site/data/design985/money.json`, by `docs/state/c985/tools/design_money_data.py`, from the public live set: 7.55 against 33.71 USD a kW, as on the page. Day-ahead awards are not a battery's income, and both say so.

## Local impact, two directions (session 33024)

What the audit found on today's page: scenarios A and B open identical, and the tax total leaves out property tax without saying so beside it. Neither direction shows a tax total.

| | A, "Who builds it, who stays." | B, "Seven plants, one size." |
|---|---|---|
| First screen | One plant, its jobs as marks: on the site, at suppliers, where wages are spent | Seven kinds of plant of 100 MW, ranked by the work they give |
| The motion is | The building crowd leaving and the few who run it staying | Thirty years of running added to the building, the ranking changing on the way |
| Pictures | [1280](impact-a_1280.png), [390](impact-a_390.png), [film](impact-a.mp4) | [1280](impact-b_1280.png), [390](impact-b_390.png), [film](impact-b.mp4) |
| Strong at | The question a county asks | A real comparison, in place of two identical scenarios |
| Weak at | One plant at a time | Compares plants, not power: a MW of wind makes less over a year than a MW of coal |

**Recommendation: A.**

Figures: by `docs/state/c985/tools/design_jobs_data.mjs`, which runs the live tool's own function at its own settings: 200 MW of wind in Texas is 515 years of building work and 44.7 jobs a year, as on the page.

## What was checked on every page

- Stillness with "reduce motion" asked for, a name and a size for every control, one h1, no text under 12 px, no sideways scroll, at 1280 and 390 px:
  `docs/state/c985/tools/still.mjs`, all pass.
- AccessLint on each page: the faults it found (two button names, one link known only by its color, one name used twice) are mended.
- Hallmark's static lint, on the home and Thesis Builder pages only: its gate on focus rings is waived by the brand, which draws the ring for the whole site (`site/app/tokens.css`).
- Each film's last frame against its page after the same ten seconds: `docs/state/c985/tools/last_frame.mjs`. It found nothing wrong but one film,
  Generators B, which stopped a month before its answer; the recorder is mended and that film made again. Home A never stands still, so there only the dots differ.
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
