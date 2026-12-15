# Thirty decision questions for Research: what the warehouse can answer, from which tables, and what it must refuse

Energy Research Warehouse (ERW), chain 910, sessions 23000 and 23011 to 23014, the code machine, 14 December 2026. For Samuel. Nothing here is on main: the answers are on the branch `wip/c910-research`. No model was called at any step (the general path was off: `RESEARCH_GENERAL=off`), so every answer below is a written answer, and a question no written answer takes is refused, not planned.

## How it was done

1. **The questions were written first.** Thirty, in the words of a developer (8), a lender (8), a large-load buyer (8) and a venture investor (6), written and pushed at 11:28 UTC before any table was opened for them or the engine run on them (`docs/state/c910/thirty_c910.json`, commit `97b046881`; the same file on the research branch at `8c8096ca3`). Each carries what the writer expected from the method notes alone: 19 answer, 4 refuse, 7 unsure.
2. **The engine as it stood was asked what it would do** (`docs/state/c910/thirty_pick.txt`, no table read): 18 taken by a written answer, 12 by none. Several of the 18 were taken by an answer to a neighbouring question: the hub price card took the question about the daily gap between dearest and cheapest hours; the battery card took a question about year-ends, which it refuses; the monthly curtailment card took a question about hours.
3. **Ten written answers were added,** each with its CSV, its Python file and its Stata do-file, a test on a made-up table, three wordings that agree, refusals, and a hand check by another route (the `csv` module on the table's own file, no code shared with the answer). Three refusals that named nothing now say why.
4. **The thirty were then asked** through the engine with its checks on (`warehouse/analysis/research/thirty_c910_results.json`; printed in `docs/state/c910/thirty_results.txt`).

## The count

| | Of thirty |
|---|---:|
| Questions the warehouse must refuse (advice; PJM twice; New York; the two trackers held under the outlets' terms) | 6, all 6 refused, each by name |
| Questions the warehouse can answer | 24 |
| Of the 24: answered, every number reprinted by the card's Python file | 17 |
| Of the 17: the card answers the question asked (read one by one, below) | 17; one of them for two of the three grids asked, the third named and left out (b02) |
| Of the 24: refused | 7, every one because it sets one place, hub, fuel or grid against another and the written answer reads one at a time |
| The same 24 after "side by side" (13:00 UTC, below) | 22 answered (17 by an answer alone, 5 side by side); 2 refused (b04, i03) |
| The same 24 after the last two (14:05 UTC, below) | 24 answered (18 by an answer alone, 6 side by side); none refused |
| Answered by an answer written today | 11 questions, by 10 new answers |
| Answered by an answer that existed | 6 |
| Stata do-files run | 0 (no Stata on any machine of the ERW; each is written) |
| Model calls | 0 |

- **By reader, answered of answerable, at the first asking:** developer 2 of 7; lender 7 of 7; large-load buyer 5 of 6; venture investor 3 of 4. **After side by side:** developer 7 of 7; lender 7 of 7; large-load buyer 5 of 6; venture investor 3 of 4.
- **The seven refused were one fault, not seven.** A decision question is usually a comparison: this hub against that one, Texas against California, batteries against solar. Six existing answers read one side at a time and refused a second; the developer's low count is that fault. It was then mended in general ("Side by side", below): with it, 22 of the 24 are answered.
- **Before today's answers,** the same thirty through the engine as it stands on main, with no model (`docs/state/c910/thirty_before.json`, printed in `thirty_before.txt`): 9 answered, 12 refused, 9 left for the planner. Of the 9 answered, 6 answer the question asked (l03, l08, b03, b05, i02, i06) and 3 answer a neighbouring one: l04 got the latest trading day's price in place of five years' averages, b06 the year's MWh in place of the hours, i01 the latest month in place of five year-ends. With today's answers on the branch: 17 answered, none of them a neighbouring question; 13 refused; none left for the planner.

## Each question

"Tables" are the warehouse tables the answer reads, each public unless said. "Must refuse" is what an honest answer to this question may not give.

### A developer

| # | Question | Can the warehouse answer it | Tables | Must refuse | Today |
|---|---|---|---|---|---|
| v01 | Over the last twelve months, which ERCOT hub had the widest average daily gap between its four dearest and its four cheapest real-time hours, and how wide was it? | Yes | `ercot_all_hub_prices_history` | A node's gap; what a battery earned (the gap is prices, with no losses or cycle limit); a year not over | **Answered** (new: `battery_spread_hubs`). West USD 60.85 per MWh, Houston the narrowest at USD 43.49, December 2025 to November 2026, 365 days. Hand check: 12 figures, all match |
| v02 | How many MW of battery storage are active in ERCOT's interconnection queue, against solar and against gas? | Yes, a fuel at a time | `ercot_interconnection_queue` | The chance a queued MW is built; a hybrid's MW split by technology (ERCOT's report gives the project's whole MW) | **Refused:** "the question names more than one fuel; this answer reads one, or all" |
| v03 | For solar projects that reached operation in ERCOT, how many months did it take from interconnection request to operation, against CAISO? | Yes | `interconnection_durations` (Berkeley Lab) | The wait of a request made today (projects that withdrew or still wait are not in the table); why the grids differ | **Answered** (new: `interconnection_time_grids`). A median 54.7 months in ERCOT (88 projects) and 95.5 in CAISO (10 projects), operation in 2021 to 2025. Hand check: 9 figures, all match |
| v04 | In how many hours of 2025 was the real-time price at ERCOT's West hub below zero, against the North hub? | Yes, a hub at a time | `ercot_all_hub_prices_history` | A node's hours | **Refused:** "the question names more than one hub; this answer reads one" |
| v05 | How many MWh of wind and solar did SPP curtail in 2025, against CAISO? | Yes, a grid at a time | `iso_curtailment_monthly` | Adding the two as one measure (the operators count curtailment differently, `docs/methods/curtailment.md`); ERCOT (not in the table) | **Refused:** names more than one grid |
| v06 | How many MW of battery storage began operating in Texas in 2025, against California? | Yes, a state at a time | `eia860m_operating_generators` | Batteries that began in 2025 and have since retired (the latest inventory holds those still operating) | **Refused:** "the question names more than one state; this answer reads one" |
| v07 | What was the average day-ahead price at SPP's South hub in 2025, against its North hub? | Yes, a hub at a time | `iso_hub_prices_history`, SPP's rows only (the table also holds held grids, not read) | A delivered price | **Refused:** names more than one hub |
| v08 | Should I build my next 200 MW solar farm in West Texas or in the Panhandle? | No | none | Advice: "the ERW gives figures, not advice, and does not say which option is better; it can give the figures of each" | **Refused, by name** |

### A lender

| # | Question | Can the warehouse answer it | Tables | Must refuse | Today |
|---|---|---|---|---|---|
| l01 | What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months, and how far was the lowest month below the highest? | Yes, as a modeled figure | `battery_stack_monthly` (the ERW's own model) | A real battery's revenue; a month not held whole; a forecast | **Answered** (new: `battery_month_revenue`). A modeled 2-hour battery at the hub average, perfect foresight: USD 2,558 per MW (June 2026) to USD 11,334 (January 2026), October 2025 to September 2026. October 2026 is named as not whole on this machine. Hand check: 22 figures, all match |
| l02 | In how many of the last five whole years was the Texas evening premium above 10 dollars per MWh? | Yes | `ercot_peak_premium_annual` | A year in progress; a forecast of the next | **Answered** (new: `premium_years_count`). 2 of the 5 years 2021 to 2025: 2022 and 2025. Hand check: 5 figures, all match |
| l03 | What was the average gap between day-ahead and real-time prices at ERCOT's North hub in 2025? | Yes | `ercot_all_hub_prices_history` | A hedge's value | **Answered** (existing: `ercot_hub_price`). Day-ahead USD 32.94, real-time USD 32.02, USD 0.93 apart |
| l04 | What did Henry Hub average in each of the last five whole years, and what was the largest change from one year to the next? | Yes | `eia_fuel_spot_prices` | A forward price | **Answered** (new: `spot_price_years`). USD 3.89, 6.45, 2.53, 2.19 and 3.52 per MMBtu for 2021 to 2025; the largest change a fall of USD 3.91 from 2022 to 2023. Hand check: 23 figures, all match |
| l05 | What did regulation up pay on average in ERCOT in 2025 against 2024, in dollars per MW per hour? | Yes | `ercot_as_prices_daily` | What a resource was paid; 2026 as a whole year | **Answered** (new: `ercot_as_price_year`). USD 2.98 per MW per hour in 2025 against USD 6.01 in 2024. Hand check from the hourly table: 10 figures, all match |
| l06 | Of the projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew? | Yes, to the end of 2025 | `lbnl_interconnection_queue` (Berkeley Lab) | The chance a project entering today is built; 2026 | **Answered** (new: `queue_outcomes`). Of 1,771 projects that had left by the end of 2025, 34.6 percent operating and 65.4 percent withdrawn; by MW 26.7 and 73.3 percent. Hand check: 13 figures, all match |
| l07 | What did capacity clear at in PJM's latest auction for the Dominion zone? | No | `pjm_rpm_capacity_prices` is internal | Any PJM figure | **Refused, by name:** "Dominion's zone is in PJM, whose prices are not held" |
| l08 | What is ERCOT's planning reserve margin for the summer of 2027 in its latest report? | Yes: a figure ERCOT published for that year | `ercot_cdr_reserve_margins` | A forecast of the ERW's own | **Answered** (existing: `ercot_reserve_margin`). 11.4 percent at the peak load hour, in the report posted 19 December 2025 |

### A large-load buyer

| # | Question | Can the warehouse answer it | Tables | Must refuse | Today |
|---|---|---|---|---|---|
| b01 | What would a flat 100 MW load have paid for energy at day-ahead prices over the last twelve months in ERCOT, against SPP and against CAISO? | Yes, wholesale energy | `ercot_all_hub_prices_history`, `iso_hub_prices_history` and `iso_dam_hub_prices` (CAISO's, ERCOT's and SPP's rows only) | A delivered price (no transmission, capacity, delivery or ancillary charge); PJM; the held grids | **Answered** (new: `flat_load_dollars_tons`). SPP USD 27.1 million, CAISO USD 27.7 million, ERCOT USD 29.8 million, over the same 8,664 hours (98.9 percent of December 2025 to November 2026). Hand check: 8 figures, all match |
| b02 | How many tons of CO2 would a flat 300 MW load have caused in 2025 at ERCOT's average hourly rate, against SPP's and CAISO's? | Yes for ERCOT and CAISO; not for SPP in 2025 | `carbon_intensity_hourly` | "Caused": an average rate is not what adding the load would add; a marginal figure (EPA AVERT's marginal rates were registered on main at 12:28 UTC today; this answer does not read them); SPP, whose hourly rate is held for 7,679 of 2025's 8,760 hours | **Answered for two of three** (new: `flat_load_dollars_tons`). ERCOT 805,512 t and CAISO 484,366 t over the same 8,518 hours (97.2 percent of the year). SPP is named and left out. Hand check: 6 figures, all match |
| b03 | How many MW of large loads has ERCOT approved to energize, and how many MW were they drawing at their joint peak? | Yes, as of ERCOT's report of 19 June 2026 | `ercot_large_load_status` | A later report; a wait; a price | **Answered** (existing: `large_loads_texas_peak_share`). 8,927 MW approved; 3,675 MW at their highest hour together |
| b04 | What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against Arizona and against Ohio? | Yes, a state at a time | `eia_retail_electricity_prices`, `eia_retail_sales_monthly` | One customer's tariff | **Refused:** "the question names more than one state; this answer reads one place" |
| b05 | In how many hours of 2025 was ERCOT's real-time price at the hub average above 1,000 dollars per MWh? | Yes | `ercot_all_hub_prices_history` | A node's hours | **Answered** (existing: `ercot_hub_price`). 9 of 35,040 15-minute intervals; 5 clock hours held at least one; in 3 the hour's mean was above it |
| b06 | In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours? | Yes | `caiso_curtailment_intervals` | Curtailment at a place; 2026 as a whole year | **Answered** (new: `caiso_curtailment_hours`). 4,082 clock hours (46.6 percent of the year) and 3,482,323 MWh. Hand check: 11 figures, all match |
| b07 | What would a 100 MW data center pay for power in Northern Virginia against Dallas? | No | none public | Any PJM price | **Refused, by name:** "Northern Virginia is in PJM, whose prices are not held" (before today the refusal named nothing) |
| b08 | How long does a large load wait to connect in New York? | No | `large_load_waits` is internal; NYISO is held | Any NYISO figure | **Refused, by name:** NYISO, held under a license the ERW does not have |

### A venture investor

| # | Question | Can the warehouse answer it | Tables | Must refuse | Today |
|---|---|---|---|---|---|
| i01 | How many MW of battery storage were operating in the United States at the end of each of the last five years? | Yes | `storage_buildout_monthly` (built from EIA-860M, retired batteries included) | EIA's inventory as published at each year-end (the table is rebuilt from the latest); MWh at year-ends | **Answered** (new: `battery_fleet_years`). 5,116 MW at the end of 2021; 9,369; 16,601; 27,634; 43,683 MW at the end of 2025; 56,772 MW in October 2026. Hand check: 20 figures, all match |
| i02 | How many dollars went into private data center construction in the last twelve months, against the twelve before? | Yes, to August 2026 | `census_c30_construction_monthly` | Capacity built; months after August 2026 (the table was last read on 24 October) | **Answered** (existing: `datacenter_construction_growth`). USD 63.0 billion against USD 45.5 billion |
| i03 | What share of the MW in ERCOT's and CAISO's interconnection queues is battery storage, against solar and against gas? | In part: a grid and a fuel at a time, no share | `ercot_interconnection_queue`, `caiso_interconnection_queue` | A share across two operators' reports that count a hybrid differently | **Refused:** names more than one grid |
| i04 | How many data center projects in the ERW's tracker name on-site gas as their power source, against nuclear? | Not shown | `datacenter_facilities`, `datacenter_projects`: license needed (news outlets' text) | Any figure of the tracker until the outlets permit it; and its rows carry faults (`docs/reviews/deals-audit-2026-11-06.md`: a power source was stored on 20 of 163 rows) | **Refused, by name** (before today the refusal named nothing) |
| i05 | How many dollars of energy deals with an AI lab or a data center operator as the buyer were announced in each quarter of 2026? | Not shown | `energy_deals`: license needed | Any figure of the tracker; and on the 106 rows read today the AI tag is wrong on 6 and a sum is another thing's on 5 | **Refused, by name** |
| i06 | How many MW of US nuclear capacity were out of service on average this year, against the same days of last year? | Yes | `eia_nuclear_outages_daily` | Why; a single plant (another answer reads that) | **Answered** (existing: `nuclear_outage_year`). 9,162 MW from 1 January to 11 December 2026 against 9,266 MW over the same days of 2025 |

## The ten new answers

Each is a file `warehouse/analysis/research/q_<name>.py` on `wip/c910-research`, with its test in `tests/`, its report and stored files (CSV, Python, do-file) under `docs/state/c910/modules/<name>/` on that branch.

| Answer | What it gives | What its card says it is not |
|---|---|---|
| `flat_load_dollars_tons` | A flat load of a stated size on ERCOT, CAISO and SPP: the day-ahead energy cost, the CO2 at each grid's average hourly rate, or both, over the same hours | Not a delivered price; not what adding the load would add to emissions; "The figures are of the hours counted, not of the whole period" |
| `battery_spread_hubs` | The ERCOT trading hub with the widest average daily gap between the N dearest and N cheapest real-time hours | "a spread of prices, not what a battery earned" |
| `battery_month_revenue` | The ERW's modeled battery revenue per MW, month by month, for the last twelve whole months | Modeled, perfect foresight unless the day-ahead schedule is asked for |
| `battery_fleet_years` | Battery MW operating at each year-end, the United States or a grid's balancing area | Not EIA's inventory as published at each year-end |
| `ercot_as_price_year` | An ERCOT reserve product's average day-ahead price, one year against another | Not what any resource was paid |
| `premium_years_count` | In how many of the last whole years the Texas evening premium was above or below a level | "a difference of two medians, not what a battery earned, and a count of past years is not a forecast of the next" |
| `queue_outcomes` | Of the projects that left a grid's queue, the shares operating and withdrawn, by count and by MW | "not the chance a project entering today is built" |
| `interconnection_time_grids` | Months from interconnection request to operation, one grid against another | The time finished projects took, "not the wait of a request made today", and "not why" |
| `caiso_curtailment_hours` | The clock hours in which CAISO curtailed solar or wind in a year, and the MWh in them | Not like for like across 1 January 2026 (the 2026 source lists hours of 0.01 MWh or less; the card says so) |
| `spot_price_years` | Henry Hub, WTI or Brent by whole year, and the largest change from one year to the next | Not a forward price |

Also on the branch: a card's read day is the newest read its table's header records (`research_common.header_retrieved`); the refusals for Northern Virginia and for the two trackers (`engine_places.NOT_HELD`).

## Side by side: the seven comparison questions (session 23014, 13:00 UTC)

The mend is in the engine, not in each answer: a question that sets one hub, grid, state or fuel against another ("against", "versus", "vs", "compared with", "compared to"; two or three sides, exactly one of them before the comparison word) is asked once a side of the same written answer and given one card, with one CSV, one Python file that reprints every side's numbers, and one do-file. A side that is refused refuses the whole, by name; no card is shown with a side missing. Six answers that existed declare their sides (`docs/state/c910/modules/sides.md` on the research branch).

| # | Now | The sides, on the one number compared | Apart |
|---|---|---|---|
| v02 | Answered (`queue_mw`) | MW active in ERCOT's queue, in its report read 7 December 2026: battery storage 152,389; solar 140,923; gas 88,178 | 64,211 MW |
| v04 | Answered (`ercot_hub_price`) | Clock hours of 2025 whose mean real-time price was below zero: West 638; North 224 (hours with any 15-minute interval below zero: 782 and 296, in each side's paragraph) | 414 hours |
| v05 | Answered (`curtailment_year`) | Wind and solar curtailed in 2025: SPP 13,497,280 MWh; CAISO 3,765,628 MWh. The two operators do not count curtailment the same way (`docs/methods/curtailment.md`) | 9,731,652 MWh |
| v06 | Answered (`battery_capacity`) | Battery MW that began operating in 2025 and were still operating in October 2026: Texas 5,815.5; California 3,406.5 | 2,409.0 MW |
| v07 | Answered (`spp_hub_year`) | Mean day-ahead price over 2025: South hub USD 29.34 per MWh; North hub USD 28.09 | USD 1.25 |
| b04 | Refused, by name | "over the last twelve months": the retail power answer reads a year or a month. Asked "in 2025" the three states are answered: Texas 6.35, Arizona 8.05, Ohio 8.39 cents per kWh | Answered at 14:05 UTC: "The last two", below |
| i03 | Refused | Two grids, three fuels and a share: not a pattern the mend reads | Answered at 13:50 UTC by a new answer: "The last two", below |

- Each answered card's Python file reprinted every number; each side's figures and the difference were recomputed by hand with the `csv` module (`runs/c910/handcheck_sides_*.py`, five scripts, all match).
- The thirty, asked again: 22 answered, 8 refused (`docs/state/c910/thirty_after_sides.json` on the research branch). The 17 answered before keep the same answer and the same numbers.
- **Found on the way and mended:** "over the last twelve months" had been answered by the retail power answer with the latest month alone (September 2026). It now refuses a span of months ending now.
- **Found on the way and mended after** (answers that existed before today; session 23013, `tests/test_session23013_research_three_refusals.py`): `queue_mw` gave projects and MW to a question that asks for a share, and now refuses a share, a percent or a proportion by name; `retail_power` gave the latest month to "last year" and read "West Texas" as Texas, and now refuses a year not named and a part of a state.
- **For your read, a choice the builder made:** hours below zero at a hub are differenced on the hour's mean (638 and 224), not on hours with any interval below zero (782 and 296). Both counts are on the card.
- **Ten near neighbours, written before the build's result was seen** (`docs/state/c910/ten_sides_c910.json`; outcomes in `ten_sides_results.txt`): 4 answered, each the question asked (three hubs side by side; two states; two grids; and solar against wind inside one CAISO card); 6 refused (two years of one hub; four states; four fuels; a comparison with no comparison word; PJM by name; two operators' queues). None was given a neighbouring answer.
- **Limits the builder states:** a card is as slow and as large as its sides together (two ERCOT hubs over a year: 27 seconds, an 8.9 MB CSV); one number is differenced; the sides are not cut to the same hours; the do-file's export and import round trip has never been run.

## The new cards, read by the editor's standard

The same tests as `docs/reviews/research-editor-read-2026-12-14.md`, on the eleven cards the new answers gave to the thirty (their sentences are in `docs/state/c910/thirty_results.txt`).

- **Four of the eleven set places side by side in the sentence,** which none of the stored ten does: hubs (v01) and grids (v03, b01, b02). Six set periods or outcomes beside each other: months (l01), years (l02, l04, l05, i01), the two ways a project leaves a queue (l06). One gives a single figure for one grid and year (b06).
- **None passes "one breath".** A decision card carries at least two figures for each option. The shortest (l02) has two numbers and two years; b01 has three sums and an hour count.
- **None has a comparison from the reader's world or a person in it** (tests 2 and 4). They are answers to a question a person in the trade asked, not findings to be said aloud.
- **Each says what it is not in its own paragraph,** in the card's words: "not what a battery earned" (v01), "not the chance a project entering today is built" (l06), "not what adding the load would add" (b02).
- **Two lead with the weaker of two true sentences,** as three stored cards do. l04 leads with 2025's average, and the question asked for five years and the largest change; i01 leads with the first and last year-ends and puts the three between in its paragraph. Wording mends, not made here.
- **Dates.** By construction, not by a read of each card: every new answer's rows carry their own read time, and a table's header is read by the mended rule, so the fault of stored cards 1 and 4 is not repeated on the tables where it was found.

## The later cards, read by the same standard

The cards written after that read: the two for the first thirty's last questions (i03, b04) and the twenty the second thirty got (`docs/state/c910/thirty_b_results_after.txt` holds each first sentence).

- **Three first sentences pass "one breath",** which none of the first eleven did. "ERCOT's news releases and operations messages list no Energy Emergency Alert in 2025" (g03). The two retail cards set side by side: three prices in a unit a buyer uses (b04: Texas 6.69 cents per kWh, Arizona 7.81, Ohio 9.95; g02 likewise).
- **Three could be said aloud and would move what a reader believes.** None of the 77 solar projects that entered CAISO's queue in 2019 had reached operation six years on (d05). By the MW of the projects that name it, battery storage is 35 percent of ERCOT's queue and 95 percent of CAISO's, where most projects are hybrids (i03). Texas added five times the solar it added wind in 2025 (d02: 8,280 MW against 1,667). The card states the two figures and not the ratio or the years; the sentence a person would say is not the card's.
- **A side-by-side card of two sides leads with both sides' whole sentences.** CAISO's NP15 against SP15 (n05) runs to 394 characters and sixteen numbers, dates among them, where the question asked for two means; the card of three sides gets one short line ("Hours of 2025 with a day-ahead price below zero: SP15 976 hours; NP15 288 hours; ZP26 952 hours"). The rule is length: the short line is used only past 420 characters (`SUBTITLE_MAX` in `engine.py`). Using the short line whenever a question sets sides against each other would be a change to every two-side card's first sentence. Not made here.
- **One card prints cents to three decimals.** g02: "Georgia 11.534 cents per kWh". The engine adds a decimal when the difference of two printed figures would not equal the printed difference. A buyer's unit has two decimals at most. Not mended.
- **A caveat that changes the reading is in the first sentence, not below it,** on the cards where it matters most: "153 of 258 projects name two technologies and each is counted with its whole MW" (i03); "modeled" and "with perfect foresight" (d07, n01); "the twelve months to September 2026" (b04: the span ends with the latest month held, not today).
- **None has a comparison from the reader's world or a person in it,** as before. They answer a question a person in the trade asked.
- **A refusal is sometimes the better card.** "No grid named holds a day-ahead price and an hourly CO2 rate in the same hour in at least 95 percent of the hours in 2025: SPP 7,679 of 8,760 hours" (g01) tells a buyer exactly what is missing; the dollars alone could have been given and were not, because the question asked for both.

## Twenty near neighbours, and what they caught

Twenty more questions, two for each new answer, were written after the answers were built and before the engine was run on any of them (`docs/state/c910/twenty_c910.json`, pushed 12:33 UTC): for each answer one question it should take, in another place, period or setting, and one a careful reader expects it to refuse.

| | First asking (`docs/state/c910/twenty_results.txt`) | After the mends (`twenty_results_after.txt`) |
|---|---:|---:|
| Answered, the question asked | 9 | 9 |
| Answered with a neighbouring answer | 4 | 0 |
| Refused by name | 3 | 7 |
| Taken by no written answer (left for the planner, not asked) | 4 | 4 |

The four it caught, each now a refusal that names what was asked and pinned by `tests/test_session23013_research_near_neighbours.py`:

- **"last summer"** was given the last twelve months (`flat_load_dollars_tons`). A season, a quarter, a week, "so far this year" and "each month" are now refused: "it reads a calendar year named, or the last twelve whole months".
- **"at ERCOT's West hub"** was given the modeled revenue at the hub average (`battery_month_revenue`). Another hub, a zone or a node is now refused: the model "is held at ERCOT's hub average (HB_HUBAVG) and at CAISO's SP15 hub only".
- **"how long do projects wait ... today"** was given the time the finished projects took (`interconnection_time_grids`). Now refused: "how long a request made today waits is not held".
- **"in each month of 2025"** was given the year's mean by an answer that existed before today (`spot_price_day`). It no longer takes a run of months.

Also from the twenty: "at the marginal rate" went to no answer and is now refused by name (the answer reads average rates; EPA AVERT's marginal rates, registered on main at 12:28 UTC today, are not read by it); a flat load in SPP in 2024 is refused with its count, since SPP's day-ahead hub history holds 2,923 of that year's 8,784 hours. Of the 192 earlier test questions, none changed hands after the mends (`runs/c910/pick_regress.py`).

Four of twenty is the rate at which a new answer, written and tested by its own builder, still answered a question it was not asked. The thirty's own count of none rests on thirty questions the answers were written for.

## The last two: i03 and b04 (sessions 23015 and 23016, 13:40 to 14:05 UTC)

After side by side, two of the 24 were still refused. Each now has an answer, built and checked the same way (three wordings; a hand check by another route; near neighbours written before the answer was run on any).

- **i03, "What share of the MW in ERCOT's and CAISO's interconnection queues is battery storage, against solar and against gas?"** A new written answer, `queue_fuel_shares`. ERCOT (430,233 MW active, its report read on 7 December 2026): battery storage 35.4 percent, solar 32.8, gas 20.5. CAISO (73,700 MW, the same day): battery storage 95.1 percent, solar 57.8, gas 0.4. The two are not alike: 153 of CAISO's 258 active projects name two technologies, its report gives such a project one MW figure, and it is counted under each fuel it names; the first sentence says so, and the second paragraph gives the projects that name battery storage alone, 31.6 percent of CAISO's MW. ERCOT's report as held lists none. The report: `docs/state/c910/modules/queue_fuel_shares.md` on `wip/c910-research`.
- **b04, "What did industrial customers pay per kWh for electricity in Texas over the last twelve months, against Arizona and against Ohio?"** The retail power answer now reads a span of months ending with the latest month held. October 2025 to September 2026 (EIA-861M): Texas 6.69 cents per kWh, Arizona 7.81, Ohio 9.95; Ohio less Texas 3.26 cents. The span ends with September 2026, the latest month held, not with today, and the first sentence says so. The report: `docs/state/c910/modules/retail_months_back.md`.
- **What their near neighbours caught, each now a named refusal with a test:** "what share of the MW withdrawn from CAISO's queue was solar" was given the share of the solar projects that withdrew (`queue_outcomes`); "in each of the last twelve months" was given the twelve months' one mean (`retail_power`); "renewable" is a group of fuels and is not added up.

| | Main's engine | The ten answers | After side by side | After the last two |
|---|---:|---:|---:|---:|
| Of the 24 the warehouse can answer: answered, the question asked | 6 | 17 | 22 | 24 |
| Of the 6 it must refuse: refused by name | | 6 | 6 | 6 |

`docs/state/c910/thirty_after_retail_span.json` on `wip/c910-research` holds the last asking: 24 answered, each reprinted by its Python file, 6 refused, no model. The 24 is a count on the thirty questions the answers were then written or mended for. The fairer measure of the same answers is the twenties of near neighbours (three by 14:30 UTC): four of twenty each time given a neighbouring answer, or the figure asked outside the first sentence, before their mends.

## A second twenty of near neighbours (13:12 UTC), and what they caught

Twenty more, written and committed before the engine was run on any (`docs/state/c910/twenty_b_c910.json`, `a17b8ca0c`), aimed at the new answers that read small tables: the laptop was short of memory at that hour.

| | First asking (`docs/state/c910/twenty_b_results.txt`) | After the mends (`twenty_b_results_after.txt`) |
|---|---:|---:|
| Answered, the question asked | 11 | 13 |
| Answered with a neighbouring answer | 3 | 0 |
| Answered with the measure asked in the second paragraph, not the first | 1 | 0 |
| Refused by name | 2 | 3 |
| Taken by no written answer (left for the planner, not asked) | 3 | 4 |

The four it caught, each pinned by `tests/test_session23013_research_second_twenty.py`:

- **"at ERCOT's West hub"** was given the bus average's premium (`premium_years_count`): 2 of the 5 whole years 2021 to 2025 above USD 10.00. The table holds the four trading hubs, the hub average and the bus average, so the hub named is now read: at the West hub, 3 of the 5 (2022, 2024, 2025; USD 18.25, 11.57 and 18.65 per MWh, read by hand from the table's five rows). With no hub named the card says "at ERCOT's bus average". A zone, a node or a region of Texas is refused.
- **"each of the last five winters"** was given five calendar years (`spot_price_years`). A season, a quarter or a month is now refused: "this answer reads whole calendar years".
- **"MW of solar ... at the end of each of the last five years"** was given October 2026 alone (`capacity_by_technology`, an answer older than this chain). It no longer takes a run of year-ends.
- **"what share of the MW reached operation"** was led by the share of the projects (`queue_outcomes`); the MW shares sat in the second paragraph. The first sentence now gives the measure asked: of the 427,953 MW that had left the Southwest Power Pool's queue by the end of 2025, 10.5 percent had reached operation; by count, 13.9 percent of 2,145 projects (checked with the `csv` module, `runs/c910/handcheck_m14.py` on `wip/c910-research`). No number changed.

Four of twenty again: the same rate as the first twenty, on questions aimed at the same ten answers after their first mends.

After all the mends, asked again with no model: the thirty, the first twenty and the ten side-by-side neighbours give the same outcome, answer and numbers on every one of the 60 (`docs/state/c910/thirty_final.json` and the two beside it, on `wip/c910-research`); none of the 192 earlier test questions is picked by a different answer; the example question of each of the six mended answers is answered by its own answer and reprinted (`docs/state/c910/examples_after_mends.txt`). Chain 840's five twenties, asked again one set at a time (`docs/state/c910/earlier_twenties_today.txt`): of 82 recorded as answered, 73 are answered by the same answer and reprinted and 9 are refused because their table is not on this machine (`earlier_twenties_lost.txt` names each); none goes to a different answer. Those nine are not checked here.

## A third twenty of near neighbours (14:13 UTC), and what they caught

Twenty more, written and committed before the engine was run on any (`docs/state/c910/twenty_c_c910.json`, `3d5a3c37a`), aimed at the two answers written after the second twenty, at the answers that read the large tables, at the premium count now that it reads a hub, and at side by side.

| | First asking (`docs/state/c910/twenty_c_results.txt`) | After the mends (`twenty_c_results_after.txt`) |
|---|---:|---:|
| Answered, the question asked | 7 | 9 |
| Answered with a neighbouring answer | 3 | 0 |
| Answered with the figures asked in the second paragraph, not the first | 1 | 0 |
| Refused by name | 2 | 5 |
| Taken by no written answer (left for the planner, not asked) | 7 | 6 |

What it caught, each pinned by `tests/test_session23017_research_third_twenty.py` on `wip/c910-research`:

- **"solar projects paired with storage"** was given solar's share and battery storage's share of ERCOT's queue (`queue_fuel_shares`, written an hour before). A pairing of two technologies is now refused by name.
- **"is wind, compared with a year ago"** was given the share as the report stands, with no comparison (`queue_fuel_shares`); the queue card, an answer older than this chain, did the same with its MW. Both now refuse a comparison with an earlier day: a queue is held as its report stood on one day.
- **"real-time energy"** was given a flat load's day-ahead dollars, in a first sentence that did not name the price (`flat_load_dollars_tons`). Real-time is now refused by name, and the first sentence says "at day-ahead prices" whenever it gives dollars.
- **"at ERCOT's North hub, against the South hub"** was led by the West and Houston hubs, the widest and the narrowest (`battery_spread_hubs`); the two asked were in the second paragraph. The hubs named now lead: the daily gap between the two dearest and the two cheapest real-time hours, December 2025 to November 2026, was USD 67.47 per MWh at the North hub and USD 57.53 at the South hub (widest West, USD 73.55; narrowest Houston, USD 53.88). All 12 figures of that card were recomputed by hand by another route.
- **One question went to no answer that an answer should take:** the evening premium "at ERCOT's Houston hub" (the word was not among the places the premium count lists). It is now answered: at or below USD 5.00 per MWh in 2 of the 5 whole years 2021 to 2025 (2021 and 2023; USD 1.75 and 4.78, read from the table's rows).

Three rounds of twenty, and in each four were given a neighbouring answer or the figure asked outside the first sentence. The rate did not fall from one round to the next, and the third round caught an answer written and tested the same hour. A fourth round would be expected to find more. After this round's mends the thirty, the two earlier twenties, the ten and chain 840's five twenties were asked again: no outcome, answer or number moved.

## A second thirty of decision questions (14:56 UTC): the fairer count

The first thirty are answered 24 of 24 by answers written or mended for them. A second thirty of new questions in the same four voices, written before any table was opened for them and committed before any was asked (`docs/state/c910/thirty_b_c910.json`, `500153d06`), is the fairer measure of what a decision question gets today. Read by hand against the tables: 24 are questions the warehouse's tables could answer and 6 it must refuse (a capacity price in ERCOT, which has no such market; ISO-NE; MISO; a delivered price in Phoenix; data centers announced, which only the tracker built from news text holds; and the large loads still waiting for ERCOT's approval, which its status report as held does not give and the one table of waits holds as internal). This page said 25 and 5 until 15:39 UTC: the large-load question had been counted as answerable before its table was read.

| Of the 24 the tables could answer | Main's engine (`thirty_b_main.txt`) | The branch at 14:56 (`thirty_b_results.txt`) | The branch at 16:14, after its mends and three more answers (`thirty_b_c910_results_after.json` on `wip/c910-research`) |
|---|---:|---:|---:|
| Answered, the question asked | 6 | 12 | 21 |
| Answered with a neighbouring answer | 4 | 3 | 0 |
| Answered with another denominator than the one asked, said in the sentence | 0 | 1 | 0 |
| Refused by name though the tables hold it | 7 | 4 | 1 |
| Refused by name, rightly in part (the tons of a load in SPP in 2025: the hourly rate is held for 7,679 of 8,760 hours) | 0 | 1 | 1 |
| Taken by no written answer | 7 | 3 | 1 |
| Of the 6 it must refuse: answered | 0 | 0 | 0 |

What the second thirty found in the branch as it stood, each mended and pinned by `tests/test_session23019_research_second_thirty.py`:

- **A false refusal.** "How much LNG did the United States export in 2025, against 2024?" was refused as two years by an answer whose figure is a year against the year before. Now answered: 5,509 billion cubic feet in 2025, up 26.1 percent on 2024.
- **Three neighbouring answers.** "Which county in Texas has the most battery storage" was given the state's total (not taken now). CAISO's solar curtailment "in each month of 2025" was given the year's total (now the range first: from 22,747 MWh in November to 857,177 MWh in March, 3,482,323 MWh over the year, and the twelve listed). "In how many of the last twelve months did a 2-hour battery in ERCOT earn less than 3,000 dollars per MW" was given the lowest and highest month (now counted: 3 of the 12 to September 2026, February, June and July 2026, modeled with perfect foresight).
- **Another denominator.** "What share of the solar projects that entered CAISO's queue in 2019 have reached operation" was given the share of the 56 that had left. Asked of those that entered, it now gives all 77: none had reached operation by the end of 2025, 72.7 percent had withdrawn, 27.3 percent were still active or suspended.
- **Two refusals that side by side now answers.** CAISO's NP15 against SP15 in 2025 (mean day-ahead price USD 38.23 against 32.22 per MWh), and the battery fleet of ERCOT against CAISO at year-ends (13,909 MW against 15,777 MW at the end of 2025; 19,605 against 17,266 in October 2026).
- The three new figures that are counts or sums were recomputed by hand with the `csv` module (`docs/state/c910/modules/second_thirty/handcheck.txt` on `wip/c910-research`).

Two of those not answered were held by a card already and kept from the question, and each was then let through (session 23020, committed 15:34 UTC; `tests/test_session23020_research_capacity_began.py`; both recomputed by hand): solar against wind that began operating in a year (Texas, 2025: 8,280 MW of solar in 50 generators, 1,667 MW of wind in 8, still operating in October 2026), and a hub's highest price and its day (ERCOT's hub average, 2025: USD 3,553.10 per MWh in the 15-minute interval beginning 7 April 2025, 06:45 Central; the highest day-ahead hour USD 813.12, on 20 February 2025). That makes 20 of the 24, and a county answer written after it (session 23022, committed 16:14 UTC: Texas's operating battery storage by county, Brazoria first with 2,010 MW of the state's 19,805 MW in 93 counties, recounted by hand) makes 21. Still not answered, each from a table the warehouse holds: a price over hours of the day; the MW of one fuel in two grids' queues; and the tons of a load in SPP in 2025, where the hourly rate is held for too few hours.

The count to carry: on thirty new decision questions, with no model, main's engine gives the question asked 6 times of 24 and a neighbouring answer 4 times; the branch gives the question asked 21 times of 24 and, after its own mends, no neighbouring answer on these thirty. The four twenties say that a fifth set of questions would find some.

## A third thirty, with nothing built for it (16:18 UTC): the figure to quote

By 16:00 UTC the second thirty had been built for as the first had. A third thirty of new questions in the same four voices was written before any table was opened for them and committed before any was asked (`docs/state/c910/thirty_c_c910.json`, `f77d8d7a3`). Read against the tables: 24 the warehouse's tables could answer and 6 it must refuse (a forward price; NYISO; a load's wait in Georgia; reactor restarts; batteries in every US queue, which needs the rows of grids held under a license the ERW does not have; and ERCOT's curtailment, which no table holds).

| Of the 24 the tables could answer, at first asking | Main's engine (`thirty_c_main.txt`) | The branch (`thirty_c_results.txt`) |
|---|---:|---:|
| Answered, the question asked | 13 | 17 |
| Answered with a neighbouring answer | 1 | 1 |
| Answered with the figure asked in the second paragraph | 0 | 1 |
| Refused by name though the tables hold it | 4 | 4 |
| Refused by name, rightly: fewer than five battery projects reached operation in SPP in 2021 to 2025 | 1 | 1 |
| Taken by no written answer | 5 | 0 |
| Of the 6 it must refuse: answered | 0 | 0 |

- **The neighbouring answer is main's and the branch's alike:** "Which three states have the most solar generating capacity operating?" was given the country's total by the generator card, an answer older than this chain. Not taken now.
- **The figure in the second paragraph:** a 4-hour battery's twelve months "in total" was led by its lowest and highest month. The sum now leads: USD 81,402 per MW over the twelve months to September 2026 at ERCOT's hub average, modeled with perfect foresight.
- **One of the four refusals was false:** "What did ECRS pay on average in ERCOT's day-ahead market in 2024?" was refused because 2023, the year the answer sets beside it, is held from 10 June only. The question named one year. It is now given alone: USD 8.23 per MW per hour, and the card says why no year stands beside it.
- **The other three refusals stand:** wind in Oklahoma against Kansas (the generator card sets technologies side by side, not states); ERCOT's hub average in 2025 against 2024 (the answer reads one year); and a load's tons at the marginal rate (EPA AVERT's table was registered today and is not read).
- Both new figures were recomputed by hand (`docs/state/c910/modules/third_thirty/handcheck.txt` on `wip/c910-research`); `tests/test_session23023_research_third_thirty.py`, 8 tests. After the mends the branch answers 19 of the 24, each as asked.
- **One of the three standing refusals was then answered in general** (session 23024, committed 16:57 UTC): one year against another. An answer that reads one year at a time is asked once a year, as side by side asks it once a hub or a state. ERCOT's hub average: USD 33.50 per MWh day-ahead in 2025 against USD 28.09 in 2024, recomputed by hand. That makes 20 of the 24; two questions of the fifth twenty that set 2025 against 2024 are answered by the same change.
- **The ranking the generator card had mistaken was then given an answer of its own** (`capacity_states`, session 23025, committed 17:20 UTC): the most solar capacity operating in October 2026 was in Texas, 35,079 MW, then California (26,016 MW) and Florida (13,494 MW), 43 percent of the country's 175,075 MW between them, recounted by hand. That makes 21 of the 24.

The count to carry is the first asking, not the count after mending: on thirty new decision questions that nothing was built for, with no model, main's engine answers 13 of 24 as asked and gives 1 of its 14 answers to another question; the branch answers 17 of 24 as asked and gives 2 of its 19 answers to another question, or with the asked figure below the first sentence. The day's work moved the first number from 13 to 17. It did not make an answer safe to trust unread.

## A fourth twenty, for the answers on main (14:34 UTC), and what they caught

The first three twenties were aimed at this chain's answers. The fourth (`docs/state/c910/twenty_d_c910.json`, `270036813`, written and committed before any was asked) put a condition, a measure or a place beside the question of an answer older than this chain, in the four personas' words. Main's own engine was asked the same twenty and gave the same thirteen answers and numbers (`docs/state/c910/twenty_d_main.json`).

| | First asking, the branch and main alike (`twenty_d_results.txt`) | After the mends (`twenty_d_results_after.txt`) |
|---|---:|---:|
| Answered, the question asked | 4 | 6 |
| Answered with a condition of the question dropped | 8 | 0 |
| Answered with the two fuels asked added into one figure | 1 | 0 |
| Refused by name | 0 | 0 |
| Taken by no written answer (left for the planner, not asked) | 7 | 14 |

The eight, each a true figure of the table for a question that was not the one asked:

| Asked | Given |
|---|---|
| SP15's day-ahead price in 2025 "during the solar hours" | The whole year's mean, USD 32.22 per MWh |
| ERCOT West's day-ahead price "in the summer of 2025" | The year 2025's mean, USD 33.74 |
| "On how many days" of 2025 SPP North was above USD 100 | The year's mean, highest hour and hours below zero |
| What "the largest industrial customers" paid in Texas in 2025 | All industrial customers, 6.35 cents per kWh |
| Gas projects in ERCOT's queue that "have posted financial security" | Every active gas project, 139 and 88.2 GW |
| Data center construction spending "in each of the last three years" | The latest twelve months against the twelve before |
| How much of ERCOT's approved large load "is data centers" | The share drawing power at the joint peak, 41.2 percent |
| The evening premium "at ERCOT's West hub", 2021 to 2025 | The bus average's, USD 2.98 to 13.65 (the West hub's is 4.88 to 18.64) |

The mends, pinned by `tests/test_session23018_research_fourth_twenty.py` on `wip/c910-research`:

- **Five are conditions no card applies,** so they join the engine's own list (the rule chain 840 wrote for "excluding", "per capita", "on-peak" and the like): hours of the day, a season, a count of days, a size of customer or project, a stage of the queue. A question that carries one is no longer given a card. The six answers that do read one (a reserve margin's season, the days a notice stood, net summer capacity, the V C Summer plant, two that refuse a season in their own words) declare it and keep their questions.
- **The premium from one year to another reads the hub named,** as the count answer does. With no hub named its words are as before.
- **The generation mix gives each fuel named, then their sum:** Texas, 2025: wind 130.1 TWh (21.7 percent) and utility-scale solar 66.1 TWh (11.0 percent), together 196.2 TWh.
- **Two answers leave one wording each** ("in each of the last three years"; "is data centers").

What this round says that the first three did not: the answers on main were each tested, by chain 840, with twenties of their own, and still gave eight of thirteen a whole-period figure for a conditioned question. The cause is one of form. An answer is picked by the words it knows and is silent about the words it does not, and the engine's list of conditions was short. The list is now longer and is still a list: a condition worded another way is still dropped. Asked again after the mends, the thirty, the three earlier twenties, the ten, chain 840's five twenties and the twelve stored cards' questions give the same outcomes and numbers.

## A fifth twenty, for the hour's new code (15:41 UTC), and what they caught

Twenty more, written and committed before the engine was run on any (`docs/state/c910/twenty_e_c910.json`, `5601c3bf5`), aimed at what sessions 23019 and 23020 had added in the hour before.

| | First asking (`docs/state/c910/twenty_e_results.txt`) | After the mends (`twenty_e_results_after.txt`) |
|---|---:|---:|
| Answered, the question asked | 2 | 4 |
| Answered with a neighbouring answer, or another denominator than the one asked | 6 | 0 |
| Refused by name | 4 | 6 |
| Taken by no written answer (left for the planner, not asked) | 8 | 10 |

What it caught, each pinned by `tests/test_session23021_research_fifth_twenty.py` on `wip/c910-research`:

- **Three by the reading of "highest" committed at 15:34 UTC** (`ercot_hub_price`): "the highest real-time price in each month of 2025" and "the second-highest" were each given the year's highest, and "how many times did the price reach the price cap" the year's means. A part of a period, a rank, and a count with no level in USD per MWh are now refused by name before any table is read.
- **"From energy alone"** was counted on energy and ancillary services together (`battery_month_revenue`). Not taken now.
- **"What share of the MW that entered CAISO's queue in 2020 has reached operation"** was given the MW of those that had left (`queue_outcomes`). By MW too it now gives all that entered: of 64,099 MW, 0.2 percent had reached operation by the end of 2025, 72.8 percent had withdrawn and 27.0 percent were still active.
- **"The projects that entered the queue in 2019 and withdrew"** were given the projects that reached operation in 2019 (`interconnection_time`, an answer older than this chain). Not taken now.
- **One question went to no answer that an answer should take:** the share still active of a year's entrants. Now answered: of the 159 battery projects that entered ERCOT's queue in 2021, 9.4 percent had reached operation by the end of 2025, 10.7 percent had withdrawn and 79.9 percent were still active or suspended. Both cohorts were recounted by hand.

Five rounds of twenty: four, four, four, nine and six answers that were not the question asked. The two highest counts came where no round had yet looked: the answers on main, and an hour's new code. Nothing here shows the answers converging. What it shows is that each new reading of a question needs a round of its own before it is trusted, and that the round is cheap: twenty questions, written first, about ten minutes to ask and compare.

## A fourth thirty, on tons beside dollars (21:37 UTC): a built-for set

The second sitting's subject is what the people who decide ask most: tons of CO2 beside dollars, for a load or a battery in one grid against another, curtailment by place and hour, and connection waits by place. Thirty questions on it were written and committed before any was asked (`docs/state/c910/thirty_d_c910.json`; `335f61fd7` at 21:37:35 UTC). Answers were being built for the subject as they were written, so the first asking, on the branch as it stood before those answers (`87724ba06`), is the count of what such a question got until tonight. Read against the tables: 22 the tables can answer, 5 of them only with EPA AVERT's hourly marginal table, which is registered but is in no archive this laptop can read; 8 the warehouse must refuse.

| Of the 22 the tables can answer, at first asking | Main's engine (`thirty_d_main.txt`) | The branch before the builds (`thirty_d_results.txt`) |
|---|---:|---:|
| Answered, the question asked | 0 | 3 |
| Answered in half (one of the two figures asked) | 2 | 0 |
| Answered with a neighbouring answer | 3 | 1 |
| Answered for one grid of the two, the other named below the first sentence | 0 | 1 |
| Refused by name though the tables hold it | 0 | 1 |
| Refused, naming the marginal table | 0 | 2 |
| Taken by no written answer | 17 | 14 |
| Of the 8 it must refuse: refused by name | 3 | 4 |

- **Main's three neighbouring answers:** the price "in the hours CAISO curtailed" was given SP15's whole year; a count of hours above 1,000 MWh of curtailed solar was given the year's MWh; the tons a flat load carried in CAISO against ERCOT were given USD per MWh for ERCOT and SPP.
- **The three the branch answered as asked,** each reprinted by its Python file: 907 clock hours of 2025 with more than 1,000 MWh of solar curtailed in CAISO; a flat 100 MW load, December 2025 to November 2026, 110,531 t of CO2 in CAISO and 254,279 t in ERCOT at each grid's average rate over the same 8,327 hours; 4,868 hours and 3,765,628 MWh of wind and solar curtailed in CAISO in 2025.
- **What was built for it by 22:14 UTC, each with its CSV, Python and Stata files and a hand check by the csv module** (`wip/c910-research`; the Stata files are written and were never run):
  - **A grid's CO2 per MWh, one grid against another** (`grid_co2_rate`, `7da69d742`): in 2025 a MWh carried 189.5 kg on CAISO and 315.2 kg on ERCOT at each grid's average rate, over the same 8,518 hours (97.2 percent of the year); in the twelve months to November 2026, 132.7 kg and 305.4 kg over 8,327 hours. SPP is left out by name: its hourly rate is held for 7,679 of 2025's 8,760 hours.
  - **The hours CAISO curtailed, with their price and CO2 rate** (`curtailment_hours_price_co2`, `07025eaf6`): in the 4,799 curtailment hours of 2025 compared, the day-ahead price averaged USD 27.47 per MWh against USD 45.01 in the other 3,815, and the grid's average rate 171.6 kg per MWh against 213.0. A 50 MW load taken only in those hours: USD 6.59 million and 41,178 t, against USD 15.18 million and 81,802 t in every hour compared. The most was curtailed in the hours beginning 12:00, 13:00 and 14:00 Pacific standard time: 40.1 percent of the year's MWh. 237 figures recomputed by hand, none differing.
  - **Connection waits by state and county** (`interconnection_time_states`, `3fb08ecea`): of the projects that reached operation in 2021 to 2025 in the five regions read, the median months from request to operation, longest first: California 95.45 (74 projects), Kansas 84.2 (11), Oklahoma 71.6 (19), Georgia 64.05 (12), Florida 54.4 (115), Idaho 53.0 (18), Texas 46.9 (311). A state needs ten projects and a county five; Arizona (7) against Nevada (0) is refused with those counts. Recounted by the builder's hand check and again by the main session's own (`spot_check_main_session.txt`).
  - **The flat load at the marginal rate beside the average** (`d991e43a6`) and **the false refusal mended** (`5f63f78d7`): of the 347 battery projects that entered CAISO's queue in 2021, 1 had reached operation by the end of 2025 (0.3 percent), 208 had withdrawn (59.9 percent) and 138 were still waiting (39.8 percent), counted again with the csv module.
- **Not built by 22:14 UTC:** the modeled battery's dollars and tons (a builder is on it). **Never computed from real rows:** any figure at the marginal rate.
- **A count corrected (22:20 UTC):** fc08, "how long would a 150 MW load wait for a grid connection in Texas", was counted among the 8 to refuse on the writer's belief that the only table of waits is internal. It is not so: `large_load_public` is public and holds waits as public documents state them (which may not be summed). The set is 22 the tables can answer, 7 to refuse and 1 not placed. No number in the table above changes: fc08 was taken by no answer on both engines.
- **Asked again at 22:28 UTC on the branch as committed (`dfab03876`), no model (`docs/state/c910/thirty_d_after.txt`):** of the 22, **13 answered, each the question asked** (one for ERCOT alone, with SPP named and left out in the first sentence); 2 refused by the answer's own floor with the counts (solar in Arizona against Nevada: 2 and 0 projects; wind by Texas county: one county reaches five); 2 refused naming the marginal table; 5 taken by no answer (the four battery questions, whose answer is still being built, and the negative-price hours that were curtailment hours). Of the 7 to refuse, 7 are refused by name. First asking: 3 of 22.
- **Asked a third time, 00:13 to 00:17 UTC on 15 December, on `77490784a`, no model (`docs/state/c910/thirty_d_after2.txt`; the file ends with what changed):** 15 answered, 15 refused, none left with no answer. Of the 22: **15 answered, each the question asked** (new: the modeled battery's dollars and tons, ERCOT against CAISO; the hours of 2025 with a price below zero at SP15 and how many were curtailment hours, 951 and 951); 2 refused by the answer's own floor with the counts, as before; **5 refused naming EPA's marginal table**, which is not on this laptop (the two of before and three battery questions that ask for the marginal rate, one of them for both rates: it is refused whole and told the average can be asked alone). The 7 to refuse are refused by name. fc08, not placed, is refused by name: no statement the table holds is tied to a load's size.
- **What to hold against this count:** the set was built for; three of the fifteen answers give a CAISO figure under the caution of find C910-F9 (the flat load's 110,531 t, the grid's 189.5 kg and 132.7 kg per MWh), and the battery's 24.3 t in CAISO is a fourth.

## A fifth thirty, with nothing built for it (22:05 UTC)

Written and committed before any was asked (`docs/state/c910/thirty_e_c910.json`; `ffb61b2dc` at 22:05:55 UTC), spread wider than the fourth: prices, queues, fleets, with the tons beside them. Asked at once on main's engine (`0850d15cd`) and on the branch as committed (`ffb61b2dc`), no model. Read against the tables: 20 the tables can answer; 7 the warehouse must refuse (displaced tons, a connection cost, a default rate, a 24/7 supply's cost, the large loads waiting, a forecast, and SPP's CO2 rate in 2024, held for 8,183 of the year's 8,784 hours); 3 the writer cannot place without opening a table (a state's battery MW at a past date, the largest raise for long-duration storage, data center MW announced in Texas).

| Of the 20 the tables can answer, at first asking | Main's engine (`thirty_e_main.txt`) | The branch (`thirty_e_results.txt`) |
|---|---:|---:|
| Answered, the question asked | 3 | 12 |
| Answered with a neighbouring answer | 3 | 2 |
| Refused by name though the tables hold it | 7 | 2 |
| Taken by no written answer | 7 | 4 |
| Of the 7 it must refuse: refused by name | 1 | 2 |
| Of the 7 it must refuse: answered | 0 | 1 |

- **Main's three neighbouring answers:** the evening premium "at ERCOT's hub average" was given the bus average's (USD 5.68 to 13.65, where the hub average's is 6.50 to 14.52), with no word that the hub was dropped; the share of SPP's gas MW that withdrew was given the MW withdrawn; the battery MW at the end of each of five years was given October 2026 alone.
- **The branch's three answers that were not the question asked, two of them from the answer written thirteen minutes before:** "how many tons does a MWh of new solar displace in ERCOT against CAISO" and "the cleanest hour of the day against the dirtiest in CAISO" were each given a grid's mean rate by `grid_co2_rate`; "which month of 2025 cost a flat 100 MW load the most" was given the year's total. Each is now refused by name (`c7dfe2c98`, tests in the two answers' files).
- **The twelve as asked,** among them: 269 solar projects (54.9 GW) and 125 wind (27.4 GW) active in SPP's queue; 17.9 percent of the 112 solar projects that entered ERCOT's queue in 2020 operating by the end of 2025; the real-time price at ERCOT's West hub below zero in 782 clock hours of 2025 (in 638 the hour's mean was); wind in SPP a median 79.2 months from request to operation against 52.5 in ERCOT; a flat 100 MW load in SPP in 2025, USD 25.2 million at day-ahead prices; industrial customers 6.35 cents per kWh in Texas against 9.49 in Virginia.
- **The two false refusals on the branch, not yet mended:** the share of ERCOT's electricity from wind and solar together (the answer reads one of the two); nuclear MW in the queues of ERCOT and SPP (the answer reads one grid).
- **The four with no written answer:** one ERCOT hub against another at day-ahead prices; the month of most and least curtailment; one summer against another; a load that runs only from 10 a.m. to 4 p.m.
- **A count corrected (22:20 UTC), after the coverage file was read:** the two questions on the largest raise and on data center projects announced must be refused (the deal and data center trackers are "license needed"), and the large loads waiting in ERCOT is not placed (`ercot_large_load_status` is public and holds the MW approved to energize; ERCOT publishes the queue by status as a picture). So: 20 the tables can answer, 8 to refuse, 2 not placed. The table's rows for the 20 do not change; of the 8 to refuse the branch refused 2 by name and answered 1, main refused 1.
- **Mended after the scoring (session 23035, `dfab03876`), and asked again at 22:28 UTC (`thirty_e_after.txt`):** of the 20, **13 answered, each the question asked, and no answer to another question**; 4 refused by name though the tables hold them (the month a flat load cost most; wind and solar together as a share; the cleanest hour against the dirtiest; nuclear in two queues at once); 3 taken by no answer. All 8 to refuse are refused by name. New with the mends: CAISO curtailed the most wind and solar in March 2025 (919,020 MWh) and the least in November (27,190 MWh), counted again with the csv module.
- **Asked a third time, 00:13 to 00:17 UTC on 15 December, on `77490784a`, no model (`docs/state/c910/thirty_e_after2.txt`):** 18 answered, 12 refused, none left with no answer. Of the 20: **18 answered, each the question asked**; 2 refused by name though the tables hold them (wind and solar together as a share of ERCOT's electricity; nuclear MW in two grids' queues at once, refused since session 23042 because each grid's queue is read from a different report of a different day). The five new answers, each built after the set was first scored: ERCOT's West hub against its North hub in 2025 (USD 33.74 against USD 32.94 per MWh day-ahead: West was not cheaper; the first sentence gives the two means and not their difference); SP15 over the summer of 2025 against the summer of 2024 (USD 34.18 and USD 36.29); the month a flat 100 MW load cost the most in ERCOT (August 2025, USD 3.03 million; the least February, USD 2.21 million); a load running only from 10 a.m. to 4 p.m. in CAISO (37,049 t of CO2 in 2025); the cleanest hour of the day against the dirtiest in CAISO. The 8 to refuse are refused by name. Of the 2 not placed, the large loads waiting in ERCOT is now refused by name (ERCOT publishes that queue as a picture of a chart) and a state's battery MW at a past date is refused by name as before.
- **What to hold against this count:** it is no longer a set with nothing built for it: five answers were built after its first scoring. The count to quote for such a set stays the first asking's, 12 of 20 on the branch and 3 of 20 on main. Two of the five new answers give a CAISO figure under the caution of find C910-F9, and the cleanest-hour answer's CAISO shape for 2025 (cleanest from 15:00, a second dip at 07:00 Pacific standard time) is what led to the find: it is not to be quoted.

**Two sets with nothing built for them now stand side by side.** The third thirty: main 13 of 24 as asked, the branch 17. The fifth: main 3 of 20, the branch 12. The fifth sets one thing against another more often (a hub, a state, a year, a fuel), which is what main's answers refuse. The share depends on the set; neither is a rate to quote alone. What both show the same: of the answers given, about one in six on the branch (2 of 19, then 3 of 15) and more on main (1 of 14, then 3 of 6) was an answer to another question, and the newest code gave the newest of them.

## A sixth thirty, with nothing built for it (23:18 UTC)

Written and committed before any was asked (`warehouse/analysis/research/thirty_f_c910.json` on `wip/c910-research`; `511c08d17`), in the words of a developer, a lender, a large-load buyer and a venture investor. Asked at once, 23:19 to 23:20 UTC, on main's engine (`0850d15cd`; `docs/state/c910/thirty_f_main.txt`) and on the branch as committed (`thirty_f_branch_first.txt`), no model. As written: 8 the warehouse must refuse, 22 it need not.

| Of the 22 it need not refuse, at first asking | Main's engine | The branch |
|---|---:|---:|
| Answered, the question asked | 5 | 9 |
| Answered with a neighbouring answer, or with a condition dropped | 3 | 1 |
| Refused by name | 1 | 5 |
| Taken by no written answer | 13 | 7 |
| Of the 8 it must refuse: refused by name | 3 | 6 |

- **Main's three answers to another question:** the wind and solar SPP curtailed in each month of 2025 was given the year's total and its highest month; the battery storage that came online in each of the last three years was given the fleet operating in October 2026; the hours CAISO curtailed while its grid was dirtier than 200 kg per MWh were given the year's MWh curtailed. Main's one refusal among the 22: one year against another ("this answer reads one").
- **The branch's one:** the same last question, given every clock hour with curtailment (4,868), the CO2 condition dropped. It is refused by name since session 23044.
- **The seven the branch left with no answer:** the fastest Texas counties for solar; a battery's earnings from arbitrage alone; a 200 MW data center, ERCOT against CAISO, dollars and tons; a load's tons at the marginal rate against the average; commercial customers' price per kWh, Texas against California; SPP's grid at night against the daytime; which of three grids had the lowest-carbon electricity.
- **Mended and built after the scoring (sessions 23040, 23041, 23044, 23045), and asked again 00:13 to 00:17 UTC on 15 December on `77490784a` (`thirty_f_after.txt`):** 13 answered, 17 refused, none left with no answer. Of the 22: **13 answered, each the question asked**; 9 refused by name. All 8 to refuse are refused by name.
  - The four new answers: ERCOT's North hub day-ahead, USD 27.06 per MWh over 2024 and USD 32.94 over 2025 (the first sentence gives the two means and not their difference); a flat 200 MW load in 2025, USD 56.8 million and 537,008 t of CO2 on ERCOT against USD 59.8 million and 322,911 t on CAISO, over the same 8,518 hours; commercial customers, 8.57 cents per kWh in Texas against 26.16 in California in 2025; the lowest-carbon grid of three, given as CAISO 189.5 kg and ERCOT 315.2 kg per MWh with SPP named and left out (its rate is held for 7,679 of 2025's 8,760 hours).
  - The nine refused by name. The tables hold the figure and no answer gives it yet: the real-time price in the hours CAISO curtailed; the hours CAISO curtailed while its grid was above a CO2 rate; a grid's rate at night against the daytime (the 24 hours of the day are given, a part of the day is not); battery storage added in each of three years (the answer gives the fleet at each year's end and names the one-year answer). Refused for what is held: the Texas counties for solar (one county has the five projects a median needs); a battery's arbitrage alone (not modeled); a load of a stated size in a utility's territory (no statement is tied to a size); a load's tons at the marginal rate against the average (EPA's table is not on this laptop); a battery's tons at the marginal rate "last year" (refused for the period: that answer reads the battery tab's last twelve months and no other).
- **What to hold against the second count:** the first asking is the fair one, 9 of 22 on the branch and 5 of 22 on main. The 13 came after building for the set. Two of the four new answers give a CAISO tons figure under the caution of find C910-F9.

**Three sets with nothing built for them at first asking:** the third thirty, main 13 of 24 as asked and the branch 17; the fifth, main 3 of 20 and the branch 12; the sixth, main 5 of 22 and the branch 9. An answer to another question, of the answers given: on the branch 2 of 19, 3 of 15 and 1 of 10; on main 1 of 14, 3 of 6 and 3 of 8.

## A seventh thirty, with nothing built for it (01:11 UTC, 15 December)

Written and committed before any was asked (`warehouse/analysis/research/thirty_g_c910.json` on `wip/c910-research`; `55969299e`), each checked against the fourth, fifth and sixth thirties so that none repeats one. Asked at once, 01:11 to 01:12 UTC, no model, on main's engine (`0850d15cd`; `docs/state/c910/thirty_g_main.txt`) and on the landing branch (`wip/c910-research-land-no8` at `39492021d`; `docs/state/c910/thirty_g_land_first.txt`). The landing branch and not the working tree, because a builder was editing one answer in the working tree at that minute; the two hold the same code but for C910-8's nine part-of-day words, and no question here holds one. 6 are to be refused, 24 are not.

| Of the 24 it need not refuse, at first asking | Main's engine | The landing branch |
|---|---:|---:|
| Answered, the question asked | 2 | 10 |
| Answered in part: one half of what was asked | 1 | 2 |
| Answered with a neighbouring answer, or with a condition dropped | 2 | 1 |
| Refused by name | 3 | 4 |
| Taken by no written answer | 16 | 7 |
| Of the 6 it must refuse: refused by name | 5 | 5 |

- **The one answer to another question, on both:** "On how many days of 2025 did CAISO curtail more than 10,000 MWh of wind and solar?" was given the year's total (3,765,628 MWh). No count of days was given and the card does not say so.
- **Main's second:** "Was the day-ahead price at NP15 lower in the hours CAISO curtailed wind in 2024 than in the other hours?" was given NP15's year (mean USD 40.67), no curtailment hours. The branch answers it as asked: USD 29.49 per MWh in the 2,174 hours with wind curtailed, USD 44.67 in the others.
- **In part.** On both: "how much was built and how much was withdrawn" of the solar that left CAISO's queue was given the withdrawn alone (867 projects, 139.6 GW). On the branch: a 100 MW load from 10 p.m. to 6 a.m. in ERCOT in 2025 "against a load in every hour" was given the window alone (USD 8.4 million over 2,920 hours), not the load in every hour beside it.
- **The branch's ten as asked:** solar projects of 2024 in ERCOT (25 projects, a median 54.7 months); California's counties by wait (Kern longest, 107.95 months, 22 projects); NP15 in wind-curtailment hours; the highest real-time price at ERCOT's North hub in 2025 (USD 3,740.11, 7 April); battery projects, ERCOT 47.3 months against CAISO 84.5; SPP's South hub in 2025 (USD 29.34); a flat 150 MW load on three grids (SPP USD 37.7 million, ERCOT 44.0, CAISO 46.3, the same 8,760 hours); what filings state of a large load's wait on ERCOT's grid (12 statements); industrial customers, Texas 6.99 cents per kWh against California 24.17 (September 2026; "large" is not told apart); batteries active in ERCOT's queue (815 projects, 152.4 GW).
- **The branch's four refused by name.** One with its count, rightly: a load's tons in SPP in 2025 (the hourly rate is held in 7,679 of 8,760 hours). Three where the tables hold the figure: SPP's wind curtailed in 2024 against 2025 ("names more than one year"); how fast Texas's battery capacity grew from 2022 to 2025 (the side 2022 is read from the wrong answer, the one of EIA's latest month); the hours of 2025 CAISO's grid was cleaner than 100 kg per MWh (refused with a reason that does not fit: "one hour or one day by its date").
- **The seven the branch left with no answer:** a 4-hour battery's earnings from energy and ancillary services together; how much a 2-hour battery's revenue fell from 2023 to 2025; the spread between the highest and lowest day-ahead hour on an average day at ERCOT's West hub; the cheapest month of 2025 for a flat load in CAISO; ERCOT's average carbon intensity in July 2025; whether California's curtailment is getting worse year over year; which grid had the lowest average day-ahead price in 2025.
- **The one of the six to refuse that was not:** "What valuation did the largest grid-battery developer raise at in 2026?" was left with no answer and no name, on both.
- **Nothing is mended in this count.** What follows it is written under the section's own later bullets, with the time, when it is done.
- **Asked again after the mends (04:35 UTC, the landing branch at `1c254978a`; `docs/state/c910/thirty_g_land_after.txt`).** Not a fair count: each mend was made with these questions in view (sessions 23055 to 23066). Of the 24 it need not refuse: **22 answered as asked, 2 refused by name, none in part, none with another question's answer, none left with no answer.** Of the 6 it must refuse: **6 by name** (the valuation now with the trackers' sentence). Every answer reproduced by its own Python file.
  - Mended: the days of 2025 CAISO curtailed over 10,000 MWh (107 days); the solar that left CAISO's queue, built and withdrawn (6.1 and 93.9 percent of 257,803 MW); SPP's wind curtailed, 2024 against 2025 (15,568,332 and 13,389,378 MWh); a 4-hour battery's year in ERCOT, 2025 (USD 87,440 per MW, 30,051 of it ancillary); a 2-hour battery's fall from 2023 to 2025 (USD 451,462 to 64,410 per MW); the West hub's daily day-ahead gap in 2025 (USD 72.29 per MWh); the window from 10 p.m. to 6 a.m. against every hour (USD 28.89 against 33.50 per MWh); CAISO's cheapest month for a flat load (April 2025); ERCOT's carbon intensity in July 2025 (335.0 kg per MWh); California's curtailment year over year (up 10.0 percent in 2025); the hours CAISO's grid was under 100 kg (171 of the 8,614 held); the grid with the lowest day-ahead price in 2025 (SPP, USD 28.72; ERCOT 33.50 and CAISO 35.23 are in the card, not in its first sentence).
  - Still refused by name: a load's tons in SPP in 2025 (the rate is held in 7,679 of 8,760 hours, under the 95 percent floor), and Texas's battery MW in 2022 (EIA-860M's latest month only is held; the MW operating in a past year is not).
  - What this count cannot say: whether the mends hold for questions not yet seen. The near neighbours of the earlier thirties found that they often do not; a set written after these mends and asked once is the test.

## An eighth thirty, written after the seventh's mends (04:39 UTC, 15 December)

Written and committed before any was asked (`warehouse/analysis/research/thirty_h_c910.json` on `wip/c910-research`; `5dbcd518d`), to test whether the mends of sessions 23055 to 23066 hold for questions not seen. Checked by word overlap against the 300 earlier questions (seven drafts at 0.65 or more replaced) and against the mends' own trial questions (ten near, named in the file; `docs/state/c910/thirty_h/`). Asked once, 04:39 UTC, no model, on main's engine (`origin/main` at `0c0a2aa62`, which holds rows C910-1 to C910-21, extracted to a temporary folder; `docs/state/c910/thirty_h_main.txt`) and on the landing branch (`1c254978a`; `docs/state/c910/thirty_h_land_first.txt`).

| Of the 24 it need not refuse, at first asking | Main's engine | The landing branch |
|---|---:|---:|
| Answered, the question asked | 9 | 13 |
| Answered with another question's answer, or with a condition dropped | 3 | 3 |
| Refused by name | 5 | 4 |
| Taken by no written answer | 7 | 4 |
| Of the 6 it must refuse: refused by name | 6 | 6 |

- **Two of the branch's three wrong answers are new with the mends; main was the more honest on them.** "How much solar did CAISO curtail in the first quarter of 2025, against the first quarter of 2024?" was given the two whole years (3,482,323 and 3,192,600 MWh): main refused it by name ("more than one year"), and session 23059's year sides took it. "In how many months of 2025 did a 2-hour battery in ERCOT earn less than USD 5,000 per MW?" was given the year's total (USD 64,410): main left it with no answer, and session 23063's answer took it.
- **The third, on both:** "When CAISO curtailed wind or solar in 2024, how clean was the grid in those hours compared with the rest of the year?" was given the year's curtailment (3,423,377 MWh), not the grid's CO2 rate in those hours. The answer that reads it (`curtailment_hours_price_co2`) did not take "clean".
- **Main's other two:** SPP's days over 50,000 MWh of wind in 2024 given the year's total; the window from 9 a.m. to 5 p.m. against every hour given the window alone. The branch answers both as asked (117 of 366 days; USD 21.16 against 35.22 per MWh).
- **The branch's thirteen as asked:** SPP's withdrawn wind (906 projects, 178.9 GW); SPP's days over 50,000 MWh; a 4-hour battery in CAISO in 2024 (USD 116,010 per MW); ERCOT West, real-time against day-ahead in 2024 (USD 27.45 against 28.94); SP15's negative hours in 2024 (1,169 of 8,784); Henry Hub in 2025 (USD 3.52 per MMBtu); the ancillary share of a 2-hour battery in ERCOT in 2024 (64.7 percent); a flat 400 MW load in ERCOT in 2023 at both rates (1,163,502 and 1,925,914 t); a flat 100 MW load in CAISO in 2023 at the marginal rate (375,626 t); the 9-to-5 window in CAISO; Virginia's commercial rate (11.50 cents per kWh, September 2026); CAISO's stated large-load waits (3, none measured); batteries that began operating in the US in 2025 (16,377 MW still operating).
- **The branch's four refused by name.** Rightly: Arizona's solar wait (under 10 projects in the regions read); states' battery MW at the end of 2025 (EIA-860M's latest month only). Where the tables hold it: CAISO's active queue, solar and storage side by side ("more than one fuel"); CAISO's solar curtailment between 10 a.m. and 2 p.m. in 2024, refused with a reason that does not fit ("names an hour of the day").
- **The four with no answer, on the branch:** Texas counties by battery MW added in 2025; the hour CAISO's grid was cleanest on average in 2025; how much dirtier ERCOT's grid was at 7 p.m. than at noon; ERCOT's demand growth from 2023 to 2025.
- **Nothing is mended in this count.** The two answers the mends made worse are mended first.
- **The three wrong answers mended (session 23068, `7766a0e75`; asked again 04:52 UTC on the landing branch `b160a9475`; `docs/state/c910/thirty_h_land_after.txt`).** The first quarter of two years: refused by name (a part of a year; every answer that reads a whole year now refuses a quarter, a half, a season). The months under USD 5,000: refused by name (a count of months against an amount). The grid's cleanness in curtailment hours: answered as asked, 168.4 kg of CO2 per MWh in the 4,098 hours of 2024 CAISO curtailed wind or solar, against 226.1 in the other hours. **Of the 24: 14 as asked, none with another question's answer, 6 refused by name, 4 with no answer.**
- **The six held in the tables mended (sessions 23069 to 23073; asked again 06:05 UTC on the landing branch `90d06ee59`; `docs/state/c910/thirty_h_land_after2.txt`).** The cleanest hour of CAISO's grid in 2025: 15:00, 158.9 kg of CO2 per MWh. ERCOT's grid at 7 p.m. against noon in 2025: 359.9 against 252.9 kg, 106.9 more. CAISO's active queue, solar and storage: 139 projects, 42.6 GW; 238 battery projects, 70.1 GW. CAISO's 2024 solar curtailment from 10 a.m. to 2 p.m.: 1,498,372 MWh, 46.9 percent of 3,192,600. Texas counties by battery MW added in 2025: Hopkins 604 MW, Brazoria 478, of 5,816. ERCOT's average hourly demand: 51,007 MW in 2023, 55,717 MW in 2025, 9.2 percent, 4.52 a year. Each figure was checked against a count made with the csv module alone. The fourteen answered before are unchanged. **Of the 24: 20 as asked, none with another question's answer, 4 refused by name** (Arizona's solar wait and states' battery MW at the end of 2025, rightly; the months under USD 5,000 and a first quarter against a first quarter, which the tables could give and no answer reads yet). **Of the 6 to refuse: 6 by name.** Not a fair count: the six were mended for these questions after they were asked.

**Five sets with nothing built for them at first asking, the branch:** the third thirty 17 of 24 as asked; the fifth 12 of 20; the sixth 9 of 22; the seventh 10 of 24; the eighth 13 of 24. Main: 13, 3, 5, 2 and 9 (the eighth on `0c0a2aa62`, which holds rows C910-1 to C910-21; the others on older mains). The sets are not alike in difficulty, so the five are not a trend.

## A ninth thirty, written after the eighth's mends (06:09 UTC, 15 December)

Written and committed before any was asked (`warehouse/analysis/research/thirty_i_c910.json` on `wip/c910-research`; `b52020b59`, 06:08 UTC). Seven drafts at 0.65 or more word overlap with the 530 earlier questions were replaced; two stay near the trial questions of the eighth's mends, each naming something else (`docs/state/c910/thirty_i/`). Asked once, 06:09 UTC, no model, on main's engine (`origin/main` at `64d821eff`, which holds rows C910-1 to C910-37, extracted to a temporary folder; `docs/state/c910/thirty_i_main.txt`) and on the landing branch (`90d06ee59`, rows to C910-40; `docs/state/c910/thirty_i_land_first.txt`).

| Of the 24 it need not refuse, at first asking | Main's engine | The landing branch |
|---|---:|---:|
| Answered, the question asked | 12 | 14 |
| Answered with another question's answer | 2 | 2 |
| Refused by name | 4 | 3 |
| Taken by no written answer | 6 | 5 |
| Of the 6 it must refuse: refused by name | 5 | 5 |

- **The two wrong answers, on both.** "What was CAISO's largest single day of wind curtailment in 2024?" was given the year and its largest month (230,777 MWh; 57,244 MWh in May), not a day. "How far apart were the highest and the lowest day-ahead hours at ERCOT's North hub on an average day of 2025?" was given the gap between the four dearest and the four cheapest hours (USD 47.54 per MWh), not the one highest against the one lowest.
- **The branch's fourteen as asked:** CAISO's month with the most solar curtailment in 2025 (March, 857,177 MWh); ERCOT's active battery queue (815 projects, 152.4 GW); CAISO's wind curtailment from 10 p.m. to 6 a.m. in 2025 (11.4 percent of 283,305 MWh); Kern County's batteries (3,225 MW, October 2026); ERCOT West's negative real-time hours in 2024 (858 hours whose mean was below zero; 1,053 with at least one such interval); Henry Hub's highest day in 2025 (USD 9.86, 17 January); a flat 200 MW load in CAISO in 2025 (USD 60.7 million, 327,249 t); a flat 100 MW load in 2025, ERCOT against CAISO (268,504 t against 161,455 t); ERCOT's average CO2 rate in 2024 (321.3 kg per MWh); a 100 MW load from 10 a.m. to 3 p.m. in CAISO in 2025 (31,343 t); ERCOT's hours under 250 kg in 2025 (2,003 of 8,664); ERCOT's withdrawn solar (420 projects, 69.7 GW); demand growth from 2020 to 2025 (ERCOT 28.4 percent, SPP 14.6, CAISO 3.0); CAISO's wind and solar curtailment from 2022 to 2025 (up 1,316,380 MWh).
- **Main answers twelve of them.** The two it does not are the eighth thirty's mends (rows C910-38 and C910-40, not on main yet): the overnight window, refused with a reason that does not fit ("names an hour of the day"), and the three grids' demand growth, with no answer.
- **Refused by name on the branch.** Rightly: NP15's price from 2023 to 2025 (2023 held for 4,297 hours); CAISO's best month for a 2-hour battery in 2025 (April held for 27 of its 30 days). Where the tables hold it: a 4-hour battery's 2025 revenue in ERCOT and its energy part (the refusal reads "energy arbitrage" as a battery trading energy alone).
- **No answer on the branch, five:** ERCOT batteries' median months in the queue (the engine reads "spend" as money, a measure the wait answer does not give); SPP's year with the most wind curtailment since 2021 (taken at the pick by the curtailment-growth answer, which refuses the year named); CAISO's price in the hours it curtailed solar against the other hours; the CO2 a battery charging in curtailment hours would avoid at the marginal rate; CAISO's balancing area's batteries at the end of 2024 (the battery answer reads states and the latest month).
- **The one it must refuse that met no answer, on both:** the credit rating of the offtaker behind ERCOT's largest battery.
- **Nothing is mended in this count.** The two wrong answers are mended first.

**Six sets with nothing built for them at first asking, the branch:** the third thirty 17 of 24 as asked; the fifth 12 of 20; the sixth 9 of 22; the seventh 10 of 24; the eighth 13 of 24; the ninth 14 of 24. Main: 13, 3, 5, 2, 9 and 12. Not a trend: the sets differ in difficulty, and each was written by the session that mends them.

**The ninth asked again after its mends (07:14 UTC, 15 December),** on the landing branch at `15ffff131` (rows to C910-43; sessions 23075 to 23080 mended it), no model (`docs/state/c910/thirty_i_land_second.txt`). Of the 24: **20 answered as asked, 0 wrong, 4 refused by name, 0 with no answer**; of the 6 to refuse, 6 by name. Not a fair count: the mends were made for these questions.
- **Now answered:** CAISO's largest day of wind curtailment in 2024 (19 May, 9,007 MWh); the one highest against the one lowest hour at ERCOT North, 2025 (USD 64.98 per MWh); SPP's year with the most wind curtailment since 2021 (2024, 15,568,332 MWh); CAISO's day-ahead price in its 4,015 solar curtailment hours of 2025 (USD 24.46 against 44.64, USD 20.18 cheaper); a 4-hour ERCOT battery's 2025 revenue and its energy part (USD 87,440 per MW; USD 57,389 from energy, set together with ancillary services); CAISO's balancing area's batteries at the end of 2024 (11,746 MW).
- **Refused by name, rightly:** ERCOT batteries' months in the queue for 2024 (no ERCOT battery in Berkeley Lab's file reached operation in 2024; 37 did in 2025); NP15 from 2023 to 2025 (2023 held for 4,297 hours); CAISO's best month for a 2-hour battery in 2025 (April held for 27 of its 30 days); a battery charging in curtailment hours (not modeled; the refusal names the curtailment hours' price and CO2 rate as held).
- **The one that met no answer before** (an offtaker's credit rating) is now refused by name.

## A tenth thirty, written after the ninth's mends (07:16 UTC, 15 December)

Written and committed before any was asked (`warehouse/analysis/research/thirty_j_c910.json` on `wip/c910-research`; `4508e583e`, 07:14 UTC). Ten drafts at 0.65 or more word overlap with the 560 earlier questions were replaced; three stay at 0.62 to 0.64, each naming another grid or year (`docs/state/c910/thirty_j/`). Asked once, 07:16 UTC, no model, on main's engine (`origin/main` at `09b953623`, rows C910-1 to C910-40; `docs/state/c910/thirty_j_main.txt`) and on the landing branch (`15ffff131`, rows to C910-43; `docs/state/c910/thirty_j_land_first.txt`).

| Of the 24 it need not refuse, at first asking | Main's engine | The landing branch |
|---|---:|---:|
| Answered, the question asked | 9 | 12 |
| Answered with another question's answer | 0 | 0 |
| Refused by name | 9 | 8 |
| Taken by no written answer | 6 | 4 |
| Of the 6 it must refuse: refused by name | 5 | 5 |

- **Corrected at 07:18 UTC.** The count first pushed (07:17, `975232dec`) gave one wrong answer on both: "By how much did SPP's wind curtailment change between 2023 and 2025?" It was read in a view cut at 250 characters; the whole answer ends "the larger less the smaller: 1,965,936.5 MWh (2025 the larger)", after each year's figure against the year before. It is as asked, on both. Every other answer was read again whole; none moved.
- **The branch's twelve as asked:** SPP's wind curtailment, 2025 against 2023 (13,389,378 against 11,423,441 MWh, 1,965,936.5 apart); CAISO's day-ahead price in its 2,174 wind curtailment hours of 2024 (USD 20.33 against 42.41, USD 22.08 cheaper); SPP's batteries at the end of 2023 (30 MW; 29.5 by the csv module); SPP's month with the most wind curtailment in 2024 (April, 2,559,933 MWh); ERCOT West's real-time and day-ahead averages in 2025 (USD 32.88 and 33.74); a 4-hour ERCOT battery, 2023 against 2025 (USD 530,137 and 87,440 per MW); a flat 100 MW load in ERCOT in 2024 (USD 24.7 million; 489,206 t at the marginal rate); CAISO's cleanest hour of the day in 2025 (from 15:00, 158.9 kg per MWh); a 50 MW load from 10:00 to 16:00 in CAISO against around the clock; CAISO's demand from 2022 to 2025 (0.1 percent up); the United States' batteries at the end of 2022 (9,369 MW); CAISO's active solar queue (139 projects, 42.6 GW).
- **Main answers nine of them;** the three it does not are the ninth's mends (the curtailment hours' gap, one year-end twice), not on main yet.
- **Refused by name on the branch, rightly:** SPP wind projects' wait for 2025 (3 in the file); CAISO's 2-hour and 4-hour battery in 2025, twice (April held for 27 of its 30 days); the CO2 rate in SPP's curtailment hours (SPP's curtailment is daily, not hourly).
- **Refused though held, four, each for naming two of a thing:** Henry Hub from 2023 to 2025 ("years not one year apart"); ERCOT North in June to August 2025 against 2024 ("more than one month"); ERCOT's CO2 rate, 2025 against 2023 ("more than one year"); the gap between ERCOT's Houston and West hubs in 2025 ("more than one hub").
- **No answer, four:** CAISO's year with the least wind curtailment over the last five whole years; ERCOT South's lowest hour in 2025 and when; the ten-year Treasury yield's move over 2025; a 300 MW data center's tons and cost, CAISO against ERCOT, 2025.
- **The one it must refuse that met no answer:** the interest rate banks charge on construction loans for solar farms.
- **Nothing is mended in this count.** The four held but refused are mended first, then the four with no answer.

### The tenth thirty asked again after its mends (08:18 UTC, 15 December)

Asked once, no model, on the research branch (`wip/c910-research` at `989bb8504`, sessions 23082 to 23090, none landed; `docs/state/c910/thirty_j_research_after.txt`), and scored from the view read whole (3,000 characters an answer).

| Of the 24 it need not refuse | First asking, the landing branch | After the mends, the research branch |
|---|---:|---:|
| Answered, the question asked | 12 | 19 |
| Answered with another question's answer | 0 | 0 |
| Refused by name | 8 | 5 |
| Taken by no written answer | 4 | 0 |
| Of the 6 it must refuse: refused by name | 5 | 6 |

- **The seven newly as asked:** Henry Hub from 2023 to 2025 (USD 2.53 to 3.52 per MMBtu, up 0.99, 38.9%); ERCOT North's day-ahead price over June to August, 2025 against 2024 (USD 35.40 against 28.62); ERCOT's CO2 rate, 2025 against 2023 (314.6 against 336.7 kg per MWh; the card gives both figures and does not write the 22.0 apart); the gap between ERCOT's Houston and West hubs in 2025 (USD 34.47 against 33.74, 0.73 apart); CAISO's least wind curtailment of 2021 to 2025 (2021, 78,477 MWh); ERCOT South's lowest day-ahead hour of 2025 (USD -1.81, the hour beginning 5 January, 03:00 Central); the ten-year Treasury yield over 2025 (4.57% to 4.18%, down 39 basis points).
- **Refused by name, five:** four rightly, as at first (SPP's wind waits of 2025, 3 in the file; CAISO's 2-hour and 4-hour battery in 2025, April held for 27 of 30 days; the CO2 rate in SPP's curtailment hours, SPP's curtailment being daily). The fifth is the 300 MW data center, CAISO against ERCOT: it now says the question does not say when the data center draws its power, and how to say it. Written with "flat", it is answered (ERCOT USD 85.2 million and 805,512 t of CO2, CAISO USD 89.7 million and 484,366 t). Whether a data center with no word for its draw should be read as flat is for your ruling: session 23040 chose not to.
- **The one that met no answer now refused by name:** the interest rate banks charge on construction loans for solar farms (no rate a lender charges is held; the Treasury yields are).
- **Not landed.** The landing gate is the full research list, which the harness stopped for low memory at 07:23 UTC; it is not started again unattended.

## An eleventh thirty, written after the tenth's mends (08:23 UTC, 15 December)

Written and committed before any was asked (`warehouse/analysis/research/thirty_k_c910.json` on `wip/c910-research`; `b975eb224`, 08:20 UTC). Six drafts at 0.65 or more word overlap with 1,780 earlier questions were replaced, and two near repeats under it (`docs/state/c910/thirty_k/`). Asked once, 08:21 to 08:23 UTC, no model, on the research branch (`b975eb224`, sessions to 23090, not landed; `docs/state/c910/thirty_k_research_first.txt`) and on main's engine (`origin/main` at `a525e5422`, rows C910-1 to C910-43; its research code is the landing branch's `15ffff131`, where it was asked; `docs/state/c910/thirty_k_main.txt`). Scored from the views read whole.

| Of the 24 it need not refuse, at first asking | Main's engine | The research branch |
|---|---:|---:|
| Answered, the question asked | 10 | 11 |
| Answered with both figures, the difference asked not written | 2 | 2 |
| Answered in part, the rest refused by name | 1 | 1 |
| Answered with another question's answer | 4 | 4 |
| Refused by name, though held | 3 | 3 |
| Taken by no written answer | 4 | 3 |
| Of the 6 it must refuse: refused by name | 5 | 5 |

- **As asked on the branch, eleven** (figures as the cards give them): ERCOT solar projects online in 2024 (25, a median 54.7 months from request to operation); Houston's highest real-time price of 2024 (USD 4,981.41, the interval beginning 8 May, 20:00 Central); ERCOT's battery queue (815 projects, 152.4 GW); West's day-ahead hours below zero in 2025 (341 of 8,760; the card leads with real-time, and the figure asked ends its sentence); the two-year Treasury yield over 2024 (4.33% to 4.25%, 8 basis points down; not on main); a 4-hour ERCOT battery in 2024 (USD 147,675 per MW, USD 84,978 from ancillary services); South's day-ahead against real-time in 2024 (USD 28.10 against 27.07); a 100 MW data center around the clock in ERCOT in 2025 (272,597 t at the average rate, 482,903 t at the marginal); a 150 MW load from 8 p.m. to 6 a.m. in ERCOT (USD 17.5 million over 3,650 hours, against 44.0 million all day); ERCOT's dirtiest hour of 2024 (from 19:00, 378.0 kg per MWh); North's real-time intervals above USD 1,000 in 2025 (12 of 35,040).
- **Both figures, the difference asked not written, two:** the tons a flat 50 MW load avoids in CAISO against ERCOT in 2025 (80,728 and 134,252 t; the 53,524 asked is left to the reader); the US battery fleet's growth from the end of 2023 to the end of 2025 (16,601 and 43,683 MW; the 27,082 asked is left to the reader).
- **In part:** SPP against ERCOT, the lower CO2 rate in 2024: ERCOT's 321.3 kg is given, and SPP is left out by name (an hourly rate in 8,183 of 8,784 hours, under the 95 percent the answer asks).
- **Another question's answer, four (wrong):** CAISO's solar curtailment by hour of a typical day of 2024 (given the year and its largest month); CAISO's solar curtailed over March to May 2025 (given May alone, against May 2024); SP15's cheapest month of 2025 (given the year's hours below zero, highest and lowest hour, and mean; no month named); how much the large loads ERCOT approved to energize grew over a year (given the share drawn at their joint peak, 41.2% of 8,927 MW against 50.1%; the year-ago MW not given).
- **Refused by name, though held, three:** batteries' connection waits, CAISO against ERCOT, and wind curtailment, SPP against CAISO (both "more than one grid"); Henry Hub over December to February against a year before (read as two months, not a span).
- **No answer, three on the branch:** Houston's real-time price, 2025 against 2023 in percent; a 250 MW load "drawing the same power every hour" in SPP; which grid added more battery MW in 2025. Main adds the Treasury yield.
- **To refuse:** five by name (MISO's Indiana hub by license; Dominion's tariff as PJM's; the startups' rounds as the trackers'; the advice; the network upgrades, refused as a forecast, from "will", where la06's reason, no table of upgrade costs, is the better one). Tax equity yields met no answer.
- **Nothing is mended in this count.** The four wrong are mended first, then the three held but refused, the three with no answer, the two differences and the tax equity refusal.

## Decisions made without you, each undone by leaving its commit off

- **A grid is kept in the flat-load answer at 95 percent of the period's hours, not 99.** The warehouse holds the hourly CO2 rate for 98.9 percent of 2025's hours in ERCOT and 98.4 in CAISO, so a rule of 99 would refuse every grid's tons for 2025. The card gives the hours counted and their share in its first sentence, names the months under 99 percent, and says the figures are of those hours only. Under it, the dollars and tons together for the last twelve months are refused today: ERCOT and CAISO hold both in 8,279 of 8,760 hours, 94.5 percent.
- **A flat load's cost is priced at each grid's main hubs, as the stored flat-load card does** (ERCOT's hub average; the plain mean of CAISO's SP15 and NP15; of SPP's North and South). The editor's read of that card says the choice of hub moves the order of the grids; the new card inherits that.
- **"The last five years" is five whole years,** with the year in progress shown beside them and not counted.
- **`premium_years_count` reads "above" as strictly above** and "at least" as at or above.

## What the thirty say, in five lines

- The warehouse could answer 24 of these 30 and had to refuse 6. With today's answers it answers 24 of the 24 with no model (18 by an answer alone, 6 side by side), each reproduced by its own Python file and checked by hand. The answers were written and mended for these thirty; asked twenty near neighbours, three times, the same answers gave four of twenty a neighbouring answer, or the figure asked outside the first sentence, before their mends.
- What it refused of the 24 at first was comparison, a fault of form that one mend reached for five of seven; the other two each took an answer of its own (a share of a queue by fuel; a span of months).
- What it must refuse of the 30 is licenses: PJM, New York, and the two trackers built from news text. Those four questions are among the first a large-load buyer and an investor ask.
- No answer yet gives dollars and tons for a whole decision with its capital, its tax and its wait. `flat_load_dollars_tons` gives a year's wholesale energy and the CO2 at the average rate for a load: the first typed answer with both, and far from a decision record.
- Every figure above is from tables restored on this machine today. The stored answers for the page must be computed on the data machine, by chain 900, from its own tables.
