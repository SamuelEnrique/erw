# curtailment_hours_price_co2: the builder's report

Chain 910, session 23029. Written 14 December 2026, about 22:10 UTC, in the worktree `erw-c910-research` on branch
`wip/c910-research`. Nothing is committed or pushed by this builder. No model was called and no web request was made
(spend USD 0); `RESEARCH_GENERAL=off` in every command, script and test. Tables were read only, from
`C:\Users\lossa\Documents\erw\runs\c910\in`.

## The files

| File | What it is |
|---|---|
| `warehouse/analysis/research/q_curtailment_hours_price_co2.py` | the module (new) |
| `tests/test_session23029_research_curtailment_hours_price_co2.py` | its tests (new, 14 tests) |
| `runs/c910/handcheck_curtailment_hours_price_co2.py` | the hand check (csv module only) |
| `runs/c910/chpc_prove.py`, `chpc_picks.py`, `chpc_explore.py` | the proof runs (`runs/` is not in git) |
| `docs/state/c910/modules/curtailment_hours_price_co2/` | every output named below |

No file this builder did not create was changed.

## What the module answers

For CAISO, over a calendar year named or the last twelve whole months, on Pacific standard time (UTC-8 all year, said
on the card):

1. The clock hours in which CAISO curtailed wind or solar. They are not defined a second time: the module calls
   `q_caiso_curtailment_hours.compute` with a question it builds in that answer's own words (the fuels, the period, and
   the threshold text of the question as typed), and takes its rows. A threshold in MWh or MW is read by that answer.
2. Those hours against the other hours: how many, the mean day-ahead price (through `q_flat_load_dollars_tons._prices`:
   the plain mean of SP15 and NP15, the history first), and the grid's average CO2 rate (through that answer's
   `_rates`: `carbon_intensity_hourly`, `eia930:CISO`, `intensity_demand`, kg per MWh).
3. With a load in MW named: what it paid for day-ahead energy and the tons of CO2 it carried in the curtailment hours,
   beside the same MW in every hour compared.
4. By hour of the day: 24 rows in the CSV (curtailed MWh, the count of curtailment hours, their mean price and mean
   rate, and the same for the other hours). When the question asks at which hours of the day curtailment falls, the
   first sentence leads with the three hours of the day that hold the most curtailed MWh.

Only hours that hold all three series are compared, the count is on the card, and nothing is filled. The price must be
held in 99 percent of the period's hours. The rate must be held in 99 percent, or, failing that, in the 95 percent the
flat-load answer uses for the same series (`q_flat_load_dollars_tons.FLOOR`); when the floor is what lets the period
through, the card says so in a sentence of its own.

## 1. Three wordings agree

`three_wordings.json`, `engine_log_three_wordings.txt`, and the stored files in the folder root, `wording_2/` and
`wording_3/`. All three were picked by `curtailment_hours_price_co2`, their numbers are equal, and
`python_all_matched` is true in each (30 of 30 numbers reprinted by the stored Python file).

- "In the hours CAISO curtailed solar or wind in 2025, what was the day-ahead price and the grid's CO2 rate, against the other hours?"
- "When CAISO was curtailing wind or solar in 2025, what did day-ahead power cost and how much CO2 did the grid emit per MWh, compared with the rest of the hours?"
- "For California's grid operator CAISO in 2025: the average day-ahead price and the carbon intensity of the grid in the hours with solar or wind curtailment, against the hours without."

The headline, 2025 on Pacific standard time, 8,614 of the year's 8,760 hours compared (98.3 percent; the price is held
in all 8,760 and the rate in 8,614, so the 95 percent floor is what applies, and the card says so):

| | Curtailment hours | Other hours | Apart | Every hour compared |
|---|---|---|---|---|
| Hours | 4,799 (55.7%) | 3,815 | | 8,614 |
| Day-ahead price, USD per MWh | 27.47 | 45.01 | 17.54 | 35.24 |
| Grid's average CO2 rate, kg per MWh | 171.6 | 213.0 | 41.4 | 189.9 |

3,653,024 MWh were curtailed in the 4,799 hours compared. 69 more curtailment hours (112,603 MWh) lack a rate and are
in neither mean. The year's total, 3,765,628 MWh, is the figure the yearly curtailment answer gives for 2025 from
another table (`iso_curtailment_monthly`). Source line: caiso_curtailment_intervals read 2026-10-04,
iso_hub_prices_history read 2026-10-19, carbon_intensity_hourly read 2026-12-04.

The 146 hours of 2025 without a rate: 72 in March, 1 in July, 25 in October, 47 in November, 1 in December
(`runs/c910/chpc_explore_2025.out`).

## 2. The three questions as typed

`engine_log_asked.txt`, `q2_load/`, `q3_hours_of_day/`. All three are answered by this module.

- Q1 (the example above): answered. "In the hours of 2025 in which CAISO curtailed wind or solar (Pacific standard
  time), the day-ahead price averaged USD 27.47 per MWh, against USD 45.01 in the other hours, and the grid's average
  CO2 rate 171.6 kg per MWh, against 213.0".
- Q2, "What would a 50 MW load that ran only in the hours CAISO curtailed in 2025 have paid for day-ahead energy, and
  how many tons of CO2 would it have carried, against the same load in every hour?": answered, 37 of 37 numbers
  reprinted. "A 50 MW load taken only in the hours CAISO curtailed wind or solar in 2025, at day-ahead prices and at
  the grid's average CO2 rate: USD 6.59 million and 41,178 t of CO2; the same 50 MW in every hour compared: USD 15.18
  million and 81,802 t of CO2". In full: 239,950 MWh, USD 6,590,893.13 and 41,177.541 t, against 430,700 MWh, USD
  15,175,810.03 and 81,802.257 t. The card says these are the figures of the 8,614 hours compared, not of the whole
  year.
- Q3, "At which hours of the day did CAISO curtail the most wind and solar in 2025, and what was the day-ahead price in
  those hours?": answered, 30 of 30 reprinted. "In 2025 CAISO curtailed the most wind or solar in the hours of the day
  beginning 14:00, 13:00 and 12:00 (Pacific standard time): 40.1% of the 3,765,628 MWh curtailed; in the curtailment
  hours at those hours of the day the day-ahead price averaged USD 17.28 per MWh". (1,508,202 MWh in those three hours
  of the day; 1,048 curtailment hours compared there, at 167.3 kg per MWh.)

More questions, each answered and each reprinted in full (`engine_log_more.txt`, a folder each):

| Folder | Question | First sentence's figures |
|---|---|---|
| `last12/` | the same over the last twelve months | December 2025 to November 2026: USD 30.75 against 36.88; 122.8 kg against 174.0; 8,423 of 8,760 hours compared, 6,613 of them curtailment hours |
| `threshold/` | more than 500 MWh, 2025 | 1,503 hours: USD 9.48 against 40.68; 158.6 kg against 196.5 |
| `solar_price/` | solar alone, the price alone | 4,015 hours: USD 24.46 against 44.64 |
| `fa04_sp15/` | the fourth thirty's fa04, the price at SP15 | 4,799 hours: USD 22.61 at SP15 against 44.30 |
| `fa03/` | the fourth thirty's fa03, hours of the day, solar | 14:00, 13:00 and 12:00: 40.7% of 3,482,323 MWh |
| `fc03/` | the fourth thirty's fc03, a 50 MW load, solar hours | USD 4.91 million against USD 15.18 million |
| `by_hour_plain/` | hours of the day with no price word | 14:00, 13:00 and 12:00: 40.1% of 3,765,628 MWh |

The count of curtailment hours is much higher in the last twelve months than in 2025 because CAISO's source changed
on 1 January 2026 (five-minute workbooks before, the daily report's hourly figures after). The card says, when no
threshold is named, that the count depends on how small an amount the source lists and that a threshold can be named.

## 3. Refusals

`refusals.txt` (28 questions on the real tables; none answered by this module). Each is refused by name:

| Asked | Refused by | The refusal says |
|---|---|---|
| ERCOT, Texas, or ERCOT beside CAISO | the module | no curtailment table is held for ERCOT; curtailment is held for CAISO by hour and for the Southwest Power Pool by day |
| SPP, the Southwest Power Pool | the module | `spp_curtailment_daily` is daily, by balancing authority area: no hour to set beside an hourly price; names the yearly curtailment answer's question |
| a county, a zone (ZP26), a node, Los Angeles, SP15 against NP15 | the module | a place inside California; CAISO's record is one figure for its whole system |
| real-time prices | the module | reads no real-time price |
| New York, New England, MISO | the engine | held under a license the ERW does not have |
| PJM | the engine | not in the tables the ERW answers from |
| 2026 (in progress) | the module | 28 of its days are not in the table; whole years held 2019 to 2025 |
| 2022 | the module | a price at both hubs in 0 of 8,760 hours |
| 2018 | the module | 365 of its days are not in the table |
| June 2025 (a month) | the engine | a period the answer does not cover |
| a named clock hour (5 pm) | the module | gives the 24 hours of the day, not one named hour |
| how often the price was negative | the module | does not count hours by their price |
| a reason (system oversupply) | the module | counts every reason together |
| a marginal CO2 rate | the module, through `research_marginal.profile` | names `epa_avert_marginal_co2_hourly` as not on this machine; no figure is borrowed |
| revenue earned (a neighbouring measure) | the engine | measure |
| a count of hours with a price beside it | the engine | measure, by the curtailment-hours answer, as before this module |

Also refused by the module and pinned in the tests: a threshold below ("less than 100 MWh"), a median price, two
years, the last six months, "so far this year", "last summer", an MW with no load, and two load sizes.

The three older answers keep their own questions (shown at the end of `refusals.txt`): the curtailment-hours answer
its count of hours, the yearly answer its MWh, the rise answer its ranking.

## 4. The hand check

`runs/c910/handcheck_curtailment_hours_price_co2.py`, output in `handcheck.txt`. The csv module only for the tables
(json reads the stored card); no pandas and no code shared with this module, the curtailment-hours answer or the
flat-load answer. The three tables are streamed once and eight stored cards are recomputed: Q1, Q2, Q3, fa04 at SP15,
solar alone, fc03, the 500 MWh threshold, and the last twelve months.

Result: 237 figures printed beside the cards', 237 match at the card's rounding, 0 differ. The load's dollars are
within USD 0.0025 of the card's and its tons within 0.0002 t.

## 5. It takes no other answer's question

`pick_regress.txt`: 192 questions, 54 modules, 1 pick moved, and it is not this module's (`sixty_c840:c05` now goes to
`grid_co2_rate`, another builder's module). The script is not at the brief's path
(`C:\Users\lossa\Documents\erw\runs\c910\pick_regress.py`); it was run from
`C:\Users\lossa\Documents\erw-c910-notes\runs\c910\pick_regress.py`, without `--record`.

That script does not cover this chain's own sets, so `runs/c910/chpc_picks.py` puts all 440 questions of the 18 sets
to `engine.pick` with and without this module in the list (in memory; `engine.py` is not edited). Output:
`picks_every_set.txt`. Four picks differ, all in the fourth thirty, written for this module's subject:

| Question | Before | Now |
|---|---|---|
| fa03, hours of the day CAISO curtailed the most solar | none (period) | this module, answered |
| fa04, the day-ahead price at SP15 in the curtailment hours | `hub_price_year` | this module, answered |
| fa05, ERCOT's solar by hour of the day (expected: refuse) | none | this module, refused by name (ERCOT) |
| fc03, a 50 MW load in the solar curtailment hours | none (measure) | this module, answered |

fa04 is the one taken from a written answer. At the first asking `hub_price_year` answered it with SP15's mean over
all 8,760 hours of 2025 (USD 32.22), which leaves out the condition the question sets. This module gives USD 22.61 in
the curtailment hours against USD 44.30 in the others, at SP15 as asked.

How the pick is kept apart: MATCH needs curtailment, a grid, a word of time and a price, cost, CO2 or hour-of-the-day
word, and writes `("curtail",)` twice. The curtailment-hours answer comes earlier in the engine's list with four
groups; the fifth group is what gives this module "In the hours when CAISO curtailed solar, what was the price?".
AVOID leaves every count of hours ("how many hours", "in how many", "share of hours") with that answer, which keeps
the measure refusal pinned in `tests/test_session23012_research_caiso_curtailment_hours.py`.

## 6. The tests

`tests/test_session23029_research_curtailment_hours_price_co2.py`: 14 tests. Without tables: the pick for the three
wordings, Q2, Q3 and four more; the older answers keeping theirs; New York, New England, MISO and PJM; a month; 22
refusals by name; the hours answer asked in its own words. On tables made up in a temporary folder, with comment
lines above the header as the real tables have: every number against arithmetic done in the test file, the three
wordings equal, the 95 percent floor, a curtailment hour not compared, the load, the hours of the day leading, a
threshold, one fuel, one hub, the whole-period refusals, the last twelve whole months, the do-file's rules, and the
stored Python file reprinting every figure. `RESEARCH_GENERAL` is set to off for each test by `mock.patch.dict` and put
back; nothing is set at import.

| Test file | Result |
|---|---|
| `tests/test_session23029_research_curtailment_hours_price_co2.py` | 14 passed |
| `tests/test_session15210_research.py` | 15 passed |
| `tests/test_session23000_research_read_day.py` | 7 passed |
| `tests/test_session23012_research_caiso_curtailment_hours.py` | 9 passed |
| `tests/test_session23013_research_flat_load_dollars_tons.py` | 11 passed |

Each was run alone, unpiped, its exit code read (0 for all five). Outputs: `runs/c910/chpc_test_*.out`.

## The marginal rate

When `research_marginal.asked(question)` is true the module calls `research_marginal.profile("CAISO", in_dir)` before
any large table is read and `research_marginal.rates("CAISO", hours, in_dir)` for the hours compared. The card then
carries EPA AVERT's marginal rate beside the average rate (the two means, and the load's tons at each),
`research_marginal.CAVEAT`, and this module's own sentence: "In an hour with curtailed wind or solar the true marginal
rate is near zero wherever a load can reach the curtailed energy, and AVERT's fossil-only rate does not see it, so the
marginal tons of the curtailment hours are an upper reading."

`epa_avert_marginal_co2_hourly` is not on this machine. So:

- The marginal path is tested only on a made-up table written by the test file (entity `avert:california`, variable
  `co2_rate_marginal`, hourly over 2023). No marginal figure for the real grid exists anywhere in this work.
- On the real tables a marginal question is refused, naming the table (`refusals.txt`, the entry "the marginal rate").
  The test file pins the same refusal on a folder without the table.

## 7. The method line

For `docs/methods/research_typed_questions.md`, in that file's style (not written into the note by this builder):

- **The hours CAISO curtailed, with their price and CO2 rate** (`q_curtailment_hours_price_co2`, session 23029): the curtailment hours are the curtailment-hours answer's own (`caiso_curtailment_intervals` summed into clock hours of Pacific standard time, UTC-8 all year; above zero, or above a threshold in MWh or MW the question names), set beside CAISO's day-ahead price as the flat load reads it (the plain mean of SP15 and NP15, or one of the two when the question names it for the price) and the grid's average CO2 rate (`carbon_intensity_hourly`, `eia930:CISO`, `intensity_demand`). A calendar year named, or the twelve whole months to the latest whole month all three hold. Only hours holding all three are compared and their count is given; the price at 99 percent of the period's hours, the rate at 99 percent or, said on the card, at the flat load's 95 percent floor; a curtailment hour without a price or a rate is counted apart and is in neither mean. Each mean is the plain mean over hours. A load in MW named: its day-ahead dollars and its tons in the curtailment hours beside the same MW in every hour compared. The file holds one row for each hour of the day; asked at which hours curtailment falls, the answer leads with the three that hold the most MWh. At the marginal rate too when asked, by the reader above (made-up tables only so far), with the note that AVERT's fossil-only rate is an upper reading in a curtailment hour. Not shown: that a load running in those hours uses the curtailed energy; CAISO gives one figure for its whole system. ERCOT (no curtailment table), SPP by hour (its table is daily), a place inside California, real-time prices, a month, a named clock hour and a count of hours by price are refused by name.

## 8. The stored files

In `docs/state/c910/modules/curtailment_hours_price_co2/`, written by the engine for the example's answer:
`erw_2026_research_curtailment_hours_price_co2.csv` (nine comment lines, the header, 24 rows),
`curtailment_hours_price_co2.py` (run by the engine: 30 of 30 numbers matched), `curtailment_hours_price_co2.do` and
`curtailment_hours_price_co2.json`. Stata is not on this machine: the do-file is written and was not run. It keeps the
house rules (no `///`, `destring ... replace force`, `varnames(10) rowrange(11)`), which a test pins.

## Decisions made without a person

1. **The period is on Pacific standard time**, because the curtailment hours are; the flat-load answer's own periods
   are on UTC. The module passes it UTC bounds eight hours later.
2. **Four numbers in the default first sentence** (two prices, two rates) and four in the load's, over the brief's "at
   most three": the questions ask two measures for two groups of hours. A question that asks one measure gets two.
3. **The top hours of the day are ranked on every curtailment hour's MWh**, compared or not, so the share is of the
   period's whole curtailment; the price and rate beside them are of the hours compared.
4. **One hub named for the price is answered at that hub** (fa04). The brief lists "SP15 against NP15" among the
   refusals, and that stays refused, as do a zone, a county and a node. A hub named is where the price is read, not
   where the curtailment was, and the card says the curtailment is CAISO's whole system.
5. **A question about the hours of the day with no price or CO2 word** gets a first sentence with the hours alone.
6. **`research_marginal.TABLE` is in TABLES.** While this module was being written the branch registered the table in
   `warehouse/metadata/coverage.csv` and `license_tables.csv`, and the flat-load answer lists it the same way. It is
   read only when the question asks for a marginal rate.
7. **"batter" and "storage" are in AVOID**, leaving battery questions to the battery answers.
8. **The card's table lines list only the tables whose rows were used** (in 2025 and the last twelve months
   `iso_dam_hub_prices` supplied no hour: the history held every one).

## Found beside the work, not changed

"What would a battery have paid to charge only in the hours CAISO curtailed solar in 2025?" is answered by
`curtailment_year` with 2025's curtailed MWh (it matches on "curtail", "caiso" and "in 20"), which is not what is
asked. The pick is the same without this module. A ready diff for `q_curtailment_year.py`, not applied here; no
question of the 18 sets that goes to `curtailment_year` holds one of the added words:

```diff
-AVOID = ("rise fastest", "fastest", "price", "forecast", "hour of", "which hour", "share", "percent") + HOUR_OF_DAY      # chain 840 (BW33): an hour of the day is not the period's figure
+AVOID = ("rise fastest", "fastest", "price", "forecast", "hour of", "which hour", "share", "percent", "batter", " paid", " pay ", " cost", "dollar") + HOUR_OF_DAY      # chain 840 (BW33): an hour of the day is not the period's figure; chain 910: a battery's or a load's bill is not the period's MWh
```

## Diffs needed in a shared file

None for this module to work: its name is already in `engine.MODULES`. The method line of item 7 is for the session
that owns the method note.

## Not done

- No marginal figure on real data: the table is not on this machine (see above).
- Stata was not run.
- The whole test suite was not run, only the five files the task names.
- While this was written other sessions committed to the branch (it stood at ffb61b2dc at 22:08 UTC). The proof runs
  and the hand check reported here were made after the flat-load answer's marginal change (d991e43a6), on the branch
  as it then stood; the five test files were run again at 22:08 UTC on ffb61b2dc, with the results in the table above.
