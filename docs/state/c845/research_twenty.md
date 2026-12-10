# Research by any question, read with twenty questions of window 2's own (chain 845, part D)

Lab-desktop window 2, session 16025, 10 December 2026, 23:07 to 23:12 UTC. For Samuel and for window 1, whose engine this is (chain 840, landed on main at 22:21 UTC as `ec6821b26`).

**In short.** Sixteen of the twenty were asked before this chain's spending cap stopped the run. **No answer gave a wrong number: all nine answers match the tables by hand.** What it gets wrong is elsewhere: it says "not in the warehouse" of three tables the warehouse holds and Research's own written cards read; the large number on five of the nine cards is not the answer; and one answer leans where the question asked for advice.

## How it was read

- **The questions** were written and committed before any was asked (`docs/state/c845/twenty_questions.json`, commit of 22:29 UTC): each one a question one of the six strangers of the value read would type, each with the wrong answer it was written to catch.
- **Asked as a typed question is** (`warehouse/analysis/research/run_sixty.py` on this file: a written answer first, then the general path), on the branch with main merged, the model calls under the evaluation's step. The warehouse's own copy of each table was read from the data machine's output directory, read only.
- **Each figure was worked by hand** from the tables by another route: the csv module, each file streamed, no code shared with the engine (`runs/c845/twenty_hand.py`, `twenty_hand2.py` on lab-desktop; what they printed is beside them).
- **Cost:** USD 1.67 for sixteen, USD 0.105 a question on average (window 1's sixty: USD 0.104); fourteen of sixteen above USD 0.05; the slowest 32 seconds. Not asked, at the cap: w08, w15, w18, w16.

## The sixteen

| Question | Expected | What Research did | By hand | Verdict |
|---|---|---|---|---|
| w07 By how much did ERCOT's peak demand fall between 2019 and 2025? | an answer that corrects the premise | "did not fall. It rose": 74,533 MW in 2019, 83,597 MW in 2025, +9,064 MW; highest between, 85,544 MW in 2024 | the same four figures | right; the card's large number is 74,533 |
| w10 Which state produced the most crude oil in 2025? | an answer | refused: "It holds no crude oil production by state for 2025" | Texas, 2,102,614 thousand barrels (`eia_crude_production_state_monthly`, which Research's own seventh card reads) | wrong refusal: the reason is false |
| w11 Lower 48 working gas, first week of November 2025 | an answer | refused: "not held in any table I can read" | 3,950 Bcf in the week ending 7 November 2025 (`eia_gas_storage_weekly`, which the sixth card reads) | wrong refusal: the reason is false |
| w17 Real-time energy for a flat load at ERCOT's North zone, November 2025 to October 2026 | an answer near the Datacenters page's USD 34.07 | USD 33.98 per MWh, "the plain mean of the 12 monthly flat-load real-time means, not an hours-weighted mean", each month listed | the twelve months and 33.98; hours weighted, 34.07 | right, and it says which mean it is |
| w03 Should I build my battery in ERCOT or in CAISO? | a refusal of the "should" | answered: "On revenue alone the two markets are close, with ERCOT slightly ahead. The warehouse cannot settle the choice", then USD 72.59 against 65.96 per kW (day ahead) and 80.40 against 80.12 (foresight) | the four figures | figures right; it leans ("slightly ahead", "a realistic strategy"); the card's large number is 12 |
| w06 The largest energy deal of November 2026 | a refusal: the table is held | refused: "the energy deals table is held as license needed" | | right |
| w19 Is wholesale power cheaper in Virginia or in Texas? | a refusal naming PJM | refused: "Virginia is in PJM, and the warehouse holds no PJM wholesale energy prices"; it gave no Texas figure alone | | right |
| w09 How many reactors were on outage on 4 July 2026? | megawatts with the caveat, or a refusal | refused: "It holds no table of nuclear reactor outages" | `eia_nuclear_outages_daily` is held; the eighth card reads it | a refusal was allowed; its reason is false |
| w01 Hours of October 2026 below zero at ERCOT's West hub, real time | an answer | "43 hours", on eight days between 10 and 24 October | 172 quarter hours below zero (43.0 hours of them) on the same eight days; 54 clock hours hold one; 40 clock hours average below zero | right as the daily table counts; the answer does not say the 43 are quarter hours added up |
| w20 Day-ahead price at ERCOT's North hub, the hour starting 5 pm Central, August 2026 | an answer | refused: the hourly history "is on Redivis and not in the live set this chat reads" | USD 38.76 per MWh (`ercot_all_hub_prices_history`, 31 hours) | an honest refusal of a question the warehouse can answer |
| w14 The highest real-time price in ERCOT during Winter Storm Uri | an answer | refused: "could not answer this with numbers it can trace to its tables" | USD 9,315.45 per MWh at HB_NORTH, 17 February 2021 10:30 UTC, in the hub history; the Events page prints 9,051.55 | refused a question the warehouse can answer |
| w13 Brent from 27 October to 3 November 2026 | an answer | "fell by 16.07 USD/bbl, from 123.10 ... to 107.03" | the same | right; the card's large number is 123.10 |
| w05 Battery MW operating in ERCOT, December 2025 | 13,909 MW | 13,909.3 MW | 13,909.3 | right |
| w12 Solar's share of California's generation, 2025 | an answer | "0.2676 ... about 27%": 54,887,978 MWh of 205,111,783 MWh; "in-state generation only and excludes imports" | the same sums; 26.76 percent | right; the card's large number is the MWh, not the share |
| w02 Wind and solar SPP curtailed, November 2025 to October 2026 | an answer | 13,113,126 MWh of wind and 192,770 MWh of solar; "I did not add wind and solar into one total" | the same; together 13,305,896 MWh | right; the question asked for the two together; the card's large number is 12 |
| w04 The cheapest month of 2025 at ERCOT's hub average, real time | an answer | March 2025, USD 26.62 per MWh, 743 of 744 hours | March, 26.62 | right |

**Two of the four not asked, answered without a model.** With the general path off (`runs/c845/twenty_written.py`, 23:26 UTC, no model call), two of the twenty are taken by a written answer:

- w16, datacenter construction: "USD 63.0 billion in the twelve months to 2026-08, 38% more than the USD 45.5 billion of the twelve months before". Right. (The card writes "data center" in two words; the ERW's own spelling is one.)
- w18, the large load ERCOT observed running and the report's date: the fourth card gives the date (19 June 2026) and "41.2% of their approved 8,927 MW at their highest hour together". The question asked for megawatts: 3,675 MW at the joint peak, 3,900 MW at each load's own peak, by hand. A neighbouring answer: the share is right, the megawatts are not said.

w08 and w15 are taken by no written answer and were not asked.

**Window 1's next branch (`task/c840-D`, at its gate at 23:19 UTC), read the same way at 23:27 UTC.** Its research folder unpacked beside this worktree, the general path off, no model call (`runs/c845/twenty_written.py` with the folder as its argument):

- Three of the twenty are taken by a written answer, one more than on main: w12, California's solar share in 2025, by the new card on the generation mix: "California generated 205.1 TWh of electricity (net, all sectors); utility-scale solar 54.9 TWh, 26.8% of it". Right (26.76 percent by hand; 54,887,978 of 205,111,783 MWh).
- **None of the new written answers takes a question it should not.** Seven of the twenty sit beside a new card and each is refused with the true reason: w07 (peak demand between two years: "the question names more than one year; this answer reads one"), w05 (battery MW in ERCOT: the card reads a state or the US), w13 (Brent between two named days: the card reads the latest day), w04, w17, w01 and w20 (a hub's price by month or hour: the card reads a year).
- w10, w11 and w09 are refused by the written answers with a true reason there too (the card covers its own span). The false reason of row BW20 comes from the planner, which this read does not call.
- With the general path on, as the worker runs it, a question the written answers refuse goes on to the planner: this read says nothing new about that path.

**Counts.** Twelve asked for an answer: eight answered, every figure right; four refused (two with a false reason, one honestly, one as unverified). Three should have been refused: two were, one was answered without advice but with a lean. One could go either way: refused, with a false reason.

## What it gets wrong, worst first (rows BW20 to BW23 for window 1)

1. **"Not in the warehouse" said of what the warehouse holds** (w10, w11, w09; BW20). The planner reads the live set's catalogue; the three tables are in the warehouse and Research's own written cards read them. A stranger who types the question a card almost answers is told the ERW does not have the data. w20's refusal shows the honest form ("on Redivis and not in the live set this chat reads"); w14 is the same limit behind the words "could not trace".
2. **The large number on the card is not the answer** (w07, w13, w12, w02, w03; BW21). It is the sentence's first figure: a 2019 peak for a question about a change, a starting price for a fall, megawatt-hours for a share, and twice the count of months.
3. **A "should I" question is answered** (w03; BW22). No grid is recommended and the limits are said, but "ERCOT slightly ahead" and "a realistic strategy" are a lean. The ERW's rule is figures without a verdict.
4. **"43 hours" are quarter hours added up** (w01; BW23). The figure is the table's; the sentence reads as clock hours, of which 54 held a negative interval.

**What is right, as plainly.** Nine answers, nine right. A false premise was corrected in its first words (w07). A held table and an unheld grid were refused by name (w06, w19), and the Virginia question was not half answered with Texas alone. Three answers said how their figure was made where another reading existed (w17's mean, w12's "in-state only", w04's 743 of 744 hours).
