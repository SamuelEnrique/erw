# Research, read as a research editor (chain 910, 14 December 2026)

Energy Research Warehouse (ERW), chain 910, session 23000, the code machine. For Samuel. Nothing here changed a page or a table. No model was called.

**What was read.** Every stored answer of `/internal/research`: the twelve cards of `site/data/research/answers.json` (built 10 December 2026, 11:10 UTC, by `warehouse/analysis/research/build_page.py`): ten answers and two refusals. Each was laid out by `runs/c910/answers_dump.py` and `runs/c910/answers_rows.py` into [`docs/state/c910/stored_answers.txt`](../state/c910/stored_answers.txt) and read whole: the question, what the card says it answers, the sentence, the paragraph, every number, the chart's series, the tables with their read days, and the reproduction flags.

**The standard.** The six tests of `docs/methods/research_editor.md`, as `docs/reviews/research-standard-2026-12-10.md` states them: (1) a question a person would ask, written before a table is opened; (2) the number beside something from the reader's world; (3) it moves a belief; (4) a person in it; (5) one breath, one or two numbers in the reader's unit; (6) a reason to say it today. To these this read adds two a decision reader needs: (7) the card's dates and read days are true on their face; (8) the card names the decision it bears on and what it leaves out of that decision.

**What this read is not.** The readers of the kill step (a fund partner, a grid engineer, an outsider) were not used: this is one editor's read against the written tests. No number was recomputed here; all ten cards carry `python_all_matched: true`, and Stata is "not run here" on all ten.

## The verdict in one screen

| | Count of ten |
|---|---:|
| Every number reprinted by its Python file | 10 |
| Stata file run | 0 |
| Passes test 5 (one breath: one or two numbers in the sentence) | 2 (cards 6 and 9); 3 more nearly, with three numbers (cards 4, 5 and 8) |
| Passes test 2 (a comparison from the reader's world, not only the series against itself) | 0 |
| Passes test 4 (a person in it) | 0 |
| Passes test 3 (moves a belief) | 2 (cards 0 and 9), 1 more if reworded (card 4) |
| Its table last read in October and not since (the register's `last_run`) | 3 (cards 6, 7 and 9: 21, 21 and 24 October) |
| Its newest period more than five months before the day it was built | 1 (card 3: a report of 19 June, in a table read on 8 December) |
| Read day on the card false on its face | 2 (cards 1 and 4: a table "read 2026-09-26" whose rows run to December) |
| Words left on the card from another question | 1 (card 3) |
| Bears on a decision a developer, lender, buyer or investor makes | 5 (cards 0, 1, 3, 4, 9) |
| Gives dollars and tons for that decision | 0 |

- **As reference figures, they hold.** Each sentence is the table's own number, reproduced.
- **As findings, by the standard, none is ready to say.** Each compares a series with itself a year or two before. None stands beside something from the reader's world, and none has a person in it.
- **As decision support, five bear on a decision and none closes one.** They stop at a price, a share or a count. None carries the dollars of a project or the tons of CO2, which is what the Decisions record gives and Research does not (`docs/architecture/three-phases.md`, section 3.3, "The two halves joined").

## Each stored answer

### Card 0. The Texas evening premium and the battery fleet (`premium_batteries_texas`)

- **Sentence.** "The Texas evening premium rose from USD 0.52 per MWh in 2019 to USD 13.65 in 2025, while ERCOT's battery power in operation grew from 107 MW to 13,909 MW; its highest year was 2022, at USD 13.68".
- **Tests.** 1 yes (the question was written first, and presumes a fall). 3 yes: the premium did not fall. 5 no: six numbers in the sentence. 2 and 4 no.
- **The fault an editor marks.** The sentence leads with 2019 as its base, "the first year the fleet held 100 MW or more". That choice makes the story a rise from USD 0.52. The card's own rows hold a second reading that the sentence leaves to its last clause: the premium was USD 13.68 in 2022 with 2,130 MW in operation and USD 13.65 in 2025 with 13,909 MW. Between those it was USD 5.69 (2023) and USD 8.29 (2024). Both readings are true. A lender reads the second: over the three years in which the fleet grew 6.5 times, the premium went down and came back.
- **What it leaves out of the decision.** The premium is a difference of medians at the bus average. A battery is paid in its dearest hours, not at the median (card 1). The card says it is "not a causal estimate"; it does not say that a median cannot show what the top hours did.
- **Dates.** True: the premium read 8 December 2026; the fleet's rows read 3 October 2026 for 2015 to 2025 and 25 November for 2026. The source line gives the newest only.
- **Mend.** Lead with 2022 against 2025 and the fleet beside each; keep 2019 in the paragraph. A wording change only; no figure moves. Samuel's ruling, since it changes which true sentence leads.

### Card 1. Where a Texas 2-hour battery earns half its revenue (`battery_half_revenue_texas`)

- **Sentence.** "In 2025, half of a 2-hour Texas battery's discharge revenue came from 178 of its 730 discharge hours (24.4%), on 108 days".
- **Tests.** 1 yes. 5 no: four numbers. 3 in part: a reader cannot tell whether 24.4 percent is concentrated until told that an even spread would be 50 percent. 2 and 4 no.
- **What a lender would ask next and the card does not give.** The same figure for 2023 and 2024 (is revenue getting more concentrated?), and the share of the year's revenue in its ten best days. The rows are in the same table.
- **What it leaves out, and says.** Charging cost, losses and ancillary services. So it is revenue, not margin; the battery tab gives margin.
- **Dates: a read day false on its face.** The card says `ercot_all_hub_prices_history` was "read 2026-09-26". The register gives that table's newest observation as 6 December 2026. The year used here, 2025, was complete before 26 September, so no number is at risk; the line is still wrong about when the table was last read. Cause: `research_common.header_retrieved` reads the file's first `Retrieved:` line, and this table's later reads are written as `Appended:` lines (the same fault `docs/reviews/accelerator-2026-12-10/difference.md` section 8.3 records for the register, row FW31, since mended there).

### Card 2. Where curtailment rose fastest (`curtailment_rise_grids`)

- **Sentence.** "Of the grids held, curtailment of wind and solar rose fastest in CAISO: 5.63 million MWh in the twelve months to 2026-11, 64% more than the 3.44 million MWh two years before".
- **Tests.** 1 yes. 5 no: three numbers and two periods. 3 no: a reader expects California.
- **The fault an editor marks.** "Fastest" of two. The warehouse holds monthly curtailment for CAISO and SPP only, and SPP's fell 15.3 percent. The sentence says "of the grids held"; the plain form is "CAISO's rose 64 percent and SPP's fell 15 percent; no other grid is held".
- **What a developer needs and the card does not give.** Curtailed MWh rise when more wind and solar are built. The decision figure is the share of output curtailed, and the place and hour. The card says "A rise in curtailed MWh says how much output was turned away, not why", which is right and stops short of the rate.
- **Dates.** True and current: to November 2026, read 2 December.

### Card 3. How much of Texas's approved large load draws at its peak (`large_loads_texas_peak_share`)

- **Sentence.** "In ERCOT's report of 2026-06-19, large loads approved to energize drew 41.2% of their approved 8,927 MW at their highest hour together, against 50.1% in the report of 2025-05-28".
- **Tests.** 1 in part: the question was a stand-in for another. 5 no. 3 in part: that approved load draws about four tenths of its approval is news to a reader outside ERCOT.
- **Two faults.**
  - **Words from another question.** The "This card answers" line ends "(It stands in for New York's large-load waits, which the warehouse cannot answer honestly.)", and the paragraph and the footnote explain the New York question at length. A reader who typed the Texas question is told about a question they did not ask. The New York question has its own stored refusal (card 10).
  - **The latest report is of June.** The newest report held is 19 June 2026. The table was read on 8 December 2026 and the card says "later reports are not in it". It does not say whether ERCOT has published later ones, and that was not checked here. A reader on 14 December takes "the latest report" to be recent.
- **For the decision.** This is the stored answer nearest a large-load buyer's question and a utility planner's. It gives no wait and no price.

### Card 4. The same flat load, cheapest and dearest grid (`flat_load_spread_grids`)

- **Sentence.** "For the same flat load bought day-ahead this year, ERCOT cost USD 34.21 per MWh and SPP USD 31.32, USD 2.89 apart, over the same 8,166 hours".
- **Tests.** 1 yes. 5 nearly: three numbers of one kind. 3 as worded, no; reworded, yes (below).
- **The fault an editor marks.** The card's own paragraph holds the finding and the sentence does not: "Within one grid the hubs can sit further apart than the grids do: SPP North hub and SPP South hub are USD 5.99 apart." The grids are USD 2.89 apart. A grid's figure is the plain mean of its "main hubs", a choice of the module's; with another choice of hubs the order of the grids changes (SPP South USD 28.33 is the cheapest hub and SPP North USD 34.32 the dearest). The honest lead for a buyer: the hub matters more than the grid.
- **What it leaves out, and says.** Transmission, capacity and delivery charges; PJM is not held; three grids are held under a license.
- **Dates: a read day false on its face.** The card says `ercot_all_hub_prices_history` was "read 2026-09-26" and uses its hours to 11 December 2026; the row itself carries `read: 2026-12-10T05:22:21Z`. The engine takes a table's read day from the rows only when a row has a `table` field; this module's rows have `tables`, so the header's first line is used.

### Card 5. US gas in storage (`gas_storage_week`)

- **Sentence.** "Working gas in Lower 48 storage was 3,834 billion cubic feet in the week of 2026-11-27, 2.0% below a year before and 3.4% above the five-year average".
- **Tests.** 1 yes. 5 nearly. 3 no.
- **Dates.** True: the week of 27 November 2026, in a table read on 5 December; the register's newest week is the same. Whether EIA had published a later week by the day the page was built was not checked here (no request was made).
- **For the decision.** A gas buyer's context figure. It bears on none of the four readers' decisions directly.
- **Stated limit, kept.** The five-year average is the plain mean of the five weeks held and "EIA computes its own, which can differ slightly".

### Card 6. Where US crude output grew most (`crude_states_growth`)

- **Sentence.** "Between 2025-07 and 2026-07, crude output grew most in New Mexico: 185 thousand barrels a day more, to 2,420".
- **Tests.** 1 yes. 5 yes in form. 3 in part: "the largest fall was Texas (-72)" is in the paragraph and is the stronger line.
- **Fault: not read since October.** The question says "over the last year". The newest month is July 2026, and the table was last read on 21 October 2026 (the register's `last_run`); 137 tables were last run on 23 October and 54 on 21 October (`docs/accelerator/evidence_2026-12-14.md`, section 1.1). The card gives the months and the read day. It does not say that the table has not been read for eight weeks, and whether EIA has published later months was not checked here.

### Card 7. US nuclear capacity out of service this year (`nuclear_outage_year`)

- **Sentence.** "From 1 January to 2026-10-21, US nuclear capacity out of service averaged 8,406 MW (8.5% of the fleet), against 8,877 MW over the same days of 2025; the worst day was 2026-04-20, 22,175 MW".
- **Tests.** 1 yes. 5 no: five numbers. 3 no.
- **Fault: "this year" ends on 21 October.** The table was last read on 21 October 2026 and its newest day is that day (the register). The days after 21 October are not in it, and the paragraph says "Refuelling outages come mostly in spring and autumn". The comparison with the same days of 2025 is fair; the title's "this year" is not, for a reader in December.

### Card 8. California carbon allowance price at auction (`carb_allowance_price`)

- **Sentence.** "A current-vintage California allowance settled at USD 32.88 per ton at the 2026-11 auction; it rose 16.1% from USD 28.32 four auctions before".
- **Tests.** 1 yes. 5 nearly. 3 no. 6 yes: the November auction is the newest.
- **No fault found.** Dates true (read 8 December). The limit is stated: "An auction's price is not the secondary market's."
- **For the decision.** An input to a California generator's or a fuel buyer's cost. None of the four readers' decisions rests on it alone.

### Card 9. US spending on data center construction (`datacenter_construction_growth`)

- **Sentence.** "US private spending on data center construction was USD 63.0 billion in the twelve months to 2026-08, 38% more than the USD 45.5 billion of the twelve months before".
- **Tests.** 1 yes. 5 yes. 3 yes for a reader outside the trade. 2 no. This is the nearest of the ten to the standard.
- **Fault: not read since October.** The newest month is August 2026; the table was last read on 24 October 2026 (the register). Whether the Census Bureau has published later months was not checked here.
- **For the decision.** A venture investor's market-size figure. Stated limit, kept: "Spending put in place is not capacity built".

### Cards 10 and 11. The two stored refusals

- **New York's large-load waits.** Refused as a held grid: "it names NYISO, whose data the ERW holds only under a license it does not have ... so no figure of it is shown". Right, and plain.
- **Hydrogen in Europe in 2030.** Refused three ways at once: no hydrogen series, no forecasts, US only. Right.
- **One fault of form on both.** After its first sentence each refusal lists "The questions it answers today" from (1) to the last module's: 37 example questions in one paragraph. A reader who was refused wants the two or three nearest, not all 37.

## The stored cards against today's tables

Each stored question was asked again today through main's own engine, with no model, on the tables restored on this machine this morning (`runs/c910/stored_today.py`; output `docs/state/c910/stored_today.txt`). A difference is not a fault of the stored card: it was right for the tables of 10 December. It shows what a snapshot becomes. No scheduled run rebuilds `site/data/research/answers.json`: `build_page.py` is named in no workflow and in neither daily script.

| Card | Stored on 10 December | The same question today | What moved |
|---|---|---|---|
| 0, the premium and the fleet | fleet in 2019: 107 MW; 2026 to date: USD 13.97 | 114 MW; USD 13.92 | The fleet's 2019 figure in `storage_buildout_monthly` (rebuilt from a later EIA-860M inventory); more of 2026 |
| 4, the flat load | ERCOT USD 34.21, SPP USD 31.32, over 8,166 hours to 11 December | USD 34.07 and USD 31.17, over 8,238 hours to 14 December | Three more days |
| 5, gas in storage | week of 27 November: 3,834 Bcf, "2.0% below a year before", 3.4 percent above the five-year average | week of 4 December: 3,811 Bcf, 2.0 percent above a year before, 6.0 percent above the five-year average | A new week. The comparison with a year before changed sign |
| 7, nuclear outages | to 21 October: 8,406 MW against 8,877 MW | to 11 December: 9,162 MW against 9,266 MW | The data machine's run of 12 December read the table again (the register as merged today gives its newest day as 11 December) |
| 3, large loads | "drew 41.2% of their approved 8,927 MW" | "8,927 MW of large load was approved to energize and 3,900 MW was observed running ...; together, at their highest hour, 3,675 MW" | The answer's own code was mended after the page was built (10 December, 20:32 PST); the figures are the same report's |
| 1, 2, 8, 9 | percentages to one or two places | the same figures to six places | Rounding only (the code keeps six places since 10 December) |
| 6, crude by state | July 2026 | the same, no number differs | Nothing: the table has not been read since 21 October |

- Cards 10 and 11 are refused today as they were.
- All ten answers reprint from their Python files today.

## What the read asks for, in order

Each is a mend on a branch or a ruling; none was applied to main.

1. **The read day on a card must be true** (cards 1 and 4, and any card on `ercot_all_hub_prices_history` or `iso_hub_prices_history`). Mended on `wip/c910-research` (`db94d3b1b`): `research_common.header_retrieved` reads the newest of the header's `Retrieved:` line and the `Appended:` and newest-run lines the daily append writes, the rule the coverage builder has had since chain 840. With a test of seven cases. A row that draws on two tables still gives one read day for both; that is not mended.
2. **A card says when its table is behind its source** (cards 3, 6, 7, 9). The register holds each table's last run; a card whose table was last run more than one publishing period ago can say so in one line. Not built: it changes what every card shows, so it is for Samuel's ruling first.
3. **Card 3 loses the New York words.** A wording mend; the figures do not move. For Samuel's ruling: the words are his page's.
4. **Cards 0, 2 and 4 lead with the stronger true sentence.** For Samuel's ruling.
5. **A refusal offers the nearest three questions, not all 37.** For Samuel's ruling: it changes what every refusal shows.
6. **The stored answers are rebuilt on a schedule, or each says the day it was built in its first line.** Card 5's comparison changed sign in four days. For Samuel's ruling: the rebuild is the data machine's, and it changes what the internal page shows.
7. **The step from a figure to a decision.** Five cards bear on a decision and none gives dollars or tons. The thirty decision questions of this chain (`docs/state/c910/thirty_c910.json`), written before any table was opened, are the test of how far the warehouse can go: `docs/reviews/research-thirty-2026-12-14.md`.
