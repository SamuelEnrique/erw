# The hours with a day-ahead price below zero, with curtailment (chain 910, session 23038)

Builder's report, written 14 December 2026, 23:24 UTC (the clock at the last test run). Worktree `erw-c910-research`, branch `wip/c910-research`. Nothing
committed, pushed or switched. No model call, no web request, spend USD 0 (`RESEARCH_GENERAL=off` in every run).

The question (the fourth thirty's fd06): "How many hours of 2025 had a negative day-ahead price at CAISO's SP15, and in
how many of them was CAISO curtailing solar?"

## 1. Files

| File | What |
|---|---|
| `warehouse/analysis/research/q_curtailment_hours_price_co2.py` | The one existing file changed (`git diff --stat`: 248 insertions, 15 deletions) |
| `tests/test_session23038_research_curtailment_negative_prices.py` | New: 15 tests, made-up tables in a temporary folder |
| `docs/state/c910/modules/curtailment_negative_prices/` | fd06's stored answer (CSV, Python file, do-file, card), eight more cards, the proofs' outputs |
| `runs/c910/handcheck_curtailment_negative.py` | The hand check, `csv` only |
| `runs/c910/cnp_prove.py`, `cnp_picks.py`, `cnp_probe.txt`, `cnp_engine_diff_trial.py` | The proofs' scripts (runs/ is not in git) |

Not touched: `engine.py`, `engine_places.py`, `research_common.py`, the other answers, the older tests, the method note.

## 2. What was added

When the question holds a price below zero ("negative", "below zero", "under zero", "less than zero", or zero written as
a figure: "below $0", "under 0 dollars") and asks for a count ("how many", "number of", "share of", "percent of"), the
answer gives, over the same hours it compares (the hours that hold the price and the CO2 rate, same period rules, same
floors, Pacific standard time, no new table):

1. the hours with a day-ahead price below zero, of the hours compared, and their share;
2. how many of those were curtailment hours (the fuel asked, the threshold if one is named), and the share;
3. the other way round: the share of the curtailment hours that had a price below zero, beside the share of the other hours;
4. the hours at exactly zero, counted apart ("A price of exactly zero is not below zero" is on the card, in "what this
   answers" and in the paragraph, with the count);
5. the hours that hold a price and no CO2 rate (not compared), with their own counts, so that the paragraph also gives
   the counts over every hour of the period with a price.

The CSV keeps its 24 rows and gains six columns, only when the question asks: `price_below_zero_hours`,
`price_below_zero_curtailment_hours`, `price_zero_hours`, `price_zero_curtailment_hours`,
`price_below_zero_hours_not_compared`, `price_below_zero_curtailment_hours_not_compared`. `numbers()` computes every new
figure from the rows alone (14 new keys); the Python file reprints them; the do-file follows (Stata is not on this
machine: written, not run). The chart in this mode is two bar series by hour of the day (hours below zero with
curtailment, hours below zero without). The paragraph adds one caveat: the two are counted in the same clock hours and no
cause is shown.

With no hub named the price is the plain mean of SP15 and NP15, as the answer already read it, and the card says an hour
in which one hub alone was below zero is counted only if the mean was.

## 3. Reaching the module

The module's `AVOID` held "how many hours" and "in how many", which kept fd06 away (`none (measure)` before). `engine.pick`
drops a module for any one AVOID word, so "a count word, unless a price below zero" cannot be said from inside a module.
The smallest change inside the module: those two words are narrowed to the curtailment-hours answer's own wordings ("in
how many hours", "how many hours did", "how many hours was", "how many hours were"); every other word of AVOID is kept.
`read_question` then refuses by name a count that reaches the module with no price below zero.

What this keeps, checked (section 7):

- a plain count of curtailment hours stays with `caiso_curtailment_hours` (every such question in the sets, the stored
  answers and the probes);
- a plain count of hours below zero with no curtailment word stays where it went (`hub_price_year`, `spp_hub_year`,
  `ercot_hub_price`): the module's MATCH needs a curtailment word;
- "In how many hours of 2025 was CAISO curtailing solar while prices were negative?" stays `none (measure)`, as
  `tests/test_session23012...` and `tests/test_session23029...` pin it.

What it does not close (4 probe questions, none in a question set, the stored answers or an EXAMPLE):

- three counts worded "How many hours of 2025 was/had ..." with a CO2 or clock word and no price below zero (probes 79,
  80, 81: "... was CAISO curtailing solar, and how many tons of CO2 did the grid emit in those hours?", "... had solar
  curtailment in CAISO, and what was the grid's CO2 rate in them?", "... had solar curtailment in CAISO overnight?").
  Before, `caiso_curtailment_hours` took them and gave the count alone; now this module is picked (five MATCH groups
  against four) and refuses by name, pointing at the curtailment-hours answer's wording. The diff of section 4 returns
  all three;
- probe 49, "How many hours of 2025 had a negative day-ahead price at ERCOT's West hub, and in how many of them was ERCOT
  curtailing wind?": before, `ercot_hub_price` took it; now this module refuses it by name (no curtailment table is
  held for ERCOT, the module's own text from session 23029). The diff does not change this one. For the main session's
  ruling: the refusal says what is not held, where the earlier pick answered half the question.

## 4. A ready diff for `engine.py` (not applied; tried in memory)

It lets a module name, for an AVOID word, the words that lift it. A module without `AVOID_UNLESS` picks as before.

```diff
+def _avoided(m, w):
+    """Chain 910 (session 23038): an AVOID word keeps a module from a question unless the question also holds one of the words the
+    module names for it in AVOID_UNLESS ({avoid word: (words that lift it)}); a module without AVOID_UNLESS is as before."""
+    unless = getattr(m, "AVOID_UNLESS", {})
+    return any(k in w and not any(u in w for u in unless.get(k, ())) for k in getattr(m, "AVOID", ()))
+
+
 def _best(w):
@@ in _best (line 86) and in pick (line 151), the same expression twice
-        if all(any(k in w for k in grp) for grp in m.MATCH) and len(m.MATCH) > best_n and not any(k in w for k in getattr(m, "AVOID", ())):
+        if all(any(k in w for k in grp) for grp in m.MATCH) and len(m.MATCH) > best_n and not _avoided(m, w):
```

and then, in this module (two lines, not applied either):

```python
AVOID = AVOID + ("how many hours", "in how many")
AVOID_UNLESS = {"how many hours": (" negative ", " below zero ", " under zero ", " less than zero "),
                "in how many": (" negative ", " below zero ", " under zero ", " less than zero ")}
```

Trial (`runs/c910/cnp_engine_diff_trial.py`, output `curtailment_negative_prices/engine_diff_trial.txt`): engine.py's text
patched in memory and run as a second module over 595 questions. With the diff and no `AVOID_UNLESS` anywhere, 595 of
595 picks equal the engine's today. With the two lines above, 19 picks move from the committed state against 23 without
the diff: probes 79, 80 and 81 stay with `caiso_curtailment_hours`; probe 49 still moves. The trial did not run the
engine's own tests on the patched text. One caution for whoever applies it: with those two lines the pinned question "In
how many hours of 2025 was CAISO curtailing solar while prices were negative?" would reach this module and be answered,
so the two older tests' pins would need a ruling first (section 9, decision 4).

## 5. fd06, answered as typed

Stored: `curtailment_negative_prices/` (the folder itself). Period 2025, hub SP15 (`TH_SP15_GEN-APND`), solar, Pacific
standard time. Tables: `caiso_curtailment_intervals` (read 2026-10-04), `iso_hub_prices_history` (read 2026-10-19, CAISO's
rows only), `carbon_intensity_hourly` (read 2026-12-04).

> In 2025 CAISO's day-ahead price at SP15 was below zero in 951 of the hours compared (Pacific standard time), and CAISO
> was curtailing solar in 951 of them (100.0%)

| Figure | Value |
|---|---|
| Hours compared (hold a price and a CO2 rate) | 8,614 of 8,760 (price in 8,760, rate in 8,614; the 95 percent floor applies) |
| Hours below zero, of the hours compared | 951 (11.0%) |
| Of them, curtailment hours (solar above zero) | 951 (100.0%); 0 were not |
| Curtailment hours compared with a price below zero | 951 of 4,015 (23.7%) |
| Other hours compared with a price below zero | 0 of 4,599 (0.0%) |
| Hours at exactly zero (in none of the counts) | 2, both curtailment hours |
| Hours with a price and no rate (not compared) | 146: 25 below zero, 25 of those curtailment hours |
| Over every hour with a price (8,760) | 976 below zero, 976 of those curtailment hours |

44 of 44 numbers reprinted by the stored Python file (`python_all_matched` true).

Three wordings (`three_wordings.json`, `engine_log_three_wordings.txt`): fd06 as typed; "How many hours of 2025 had a
day-ahead price below zero at SP15, and how many of those were hours in which CAISO curtailed solar?"; "Of the hours in
2025 with a negative day-ahead price at SP15, how many were hours in which CAISO curtailed solar?". All three picked by
this module, numbers equal, 44 of 44 reprinted in each.

Further cards (each 44 of 44 reprinted; folders under `curtailment_negative_prices/`, log `engine_log_more.txt`):

| Folder | Question's shape | Below zero | Of them curtailing |
|---|---|---|---|
| `no_hub` | 2025, no hub (mean of SP15 and NP15), solar | 482 | 482 (100.0%) |
| `wind_or_solar` | 2025, no hub, wind or solar | 482 | 482 (100.0%) |
| `wind_np15` | 2025, NP15, wind | 269 | 264 (98.1%) |
| `threshold` | 2025, SP15, more than 500 MWh of solar | 951 | 814 (85.6%) |
| `last12` | December 2025 to November 2026, no hub, solar | 593 | 593 (100.0%) |
| `y2024` | 2024, SP15, solar | 1,134 | 1,130 (99.6%) |

## 6. Existing questions: before and after

`before_after.txt`. The module's EXAMPLE and the third thirty's fa03, fa04 and fc03 were asked on the real tables before
any edit and again on the final module. Differences in the four answers (numbers, words, chart, rows, CSV): 0. Numbers
equal: 30 of 30, 30 of 30, 30 of 30, 37 of 37. Subtitle, paragraph, "what this answers", chart, callouts, rows,
footnote and the CSV's text (its "Computed" line aside) are equal. The Python file's and the do-file's text changed: each
gains the block that prints the new figures when the file holds their columns. `python_all_matched` true before and after.

## 7. The pick

`picks_old_and_now.txt` (`runs/c910/cnp_picks.py compare`): 595 questions (every question set, the stored answers, every
EXAMPLE, and the probe list `runs/c910/cnp_probe.txt`), asked under the AVOID as committed, the AVOID now without the part-of-day words, and the AVOID now.

- Record of 22:57 UTC (before any edit) against the old AVOID today: 1 difference, not this module's
  (`thirty_c_c910:z08`, `large_load_waits_stated` to `none (place)`, another session's file).
- Moved with this session's AVOID: 23. In a question set, the stored answers or an EXAMPLE: one, `thirty_d_c910:fd06`
  (`none (measure)` to this module). Taken from another written answer: the four probes of section 3. One probe (fd06
  with "June 2025") moved from `none (measure)` to `none (period)`. The other 17 are probes that were `none (measure)`
  and now reach this module, answered or refused by name.
- **The part-of-day words** ("solar hours", "sunlight hours", "daylight hours", "daytime hours", "evening hours",
  "morning hours", "afternoon hours", "nighttime hours", "midday hours"): added to AVOID in a line of their own with the
  comment the main session gave. Picks moved because of them: 0 of 595.

The shared regression (`C:\Users\lossa\Documents\erw-c910-notes\runs\c910\pick_regress.py`, output `pick_regress.txt`): 192
questions, 1 pick moved, `sixty_c840:c05` (`none (place)` to `grid_co2_rate`). Not this module's: the question holds no
curtailment word, and `q_grid_co2_rate.py` is modified in the worktree by another session.

## 8. Refusals, on the real tables

`refusals.txt` (38 questions, none answered by this module). Refused by name by this module: a real-time price ("reads
no real-time price"); SPP (its curtailment table is daily); ERCOT (no curtailment table held); 2026 (28 days not in the
curtailment table); 2022 (the SP15 price is held for 0 of 8,760 hours); 2018 (before the curtailment table); why prices
were negative, two wordings; a level other than zero ("below USD 10", and "below 5 dollars" beside "negative"); at or
below zero; SP15 against NP15; how far below zero; at which hours of the day; a load in the hours below zero; the CO2
rate of the hours below zero; below zero asked without a count ("how often was the day-ahead price negative"); a count
with no price below zero. Refused by the engine before any table: New York, MISO, New England (`none (held)`), and a
month (`none (period)`). Left where they were: the curtailment-hours answer's wordings with a price (`none (measure)`),
the plain counts (`caiso_curtailment_hours`, `hub_price_year`, `spp_hub_year`, `ercot_hub_price`).

## 9. Decisions made without a person

1. **The headline is over the hours compared**, as the brief said (951 of 8,614), and the paragraph gives the count over
   every hour with a price beside it (976 of 8,760). A reader who counts the price table alone gets 976; the card says
   why the two differ (146 hours hold a price and no CO2 rate).
2. **A level other than zero is refused by name**, with the level quoted. Zero written as a figure is read as zero.
3. **"At or below zero" is refused by name**, since the count asked is not the count given; the hours at exactly zero are
   in the paragraph of the below-zero answer.
4. **"How often was the price negative" and the "In how many hours ..." wordings stay refused**, because
   `tests/test_session23029...` and `tests/test_session23012...` pin them and the main session said not to edit those
   tests. Lifting the first is one line in the module (drop the `COUNT_ASKED` check) and one line in the older test;
   lifting the second needs the diff of section 4 and the two pins changed.
5. **A small fix beside the extension**: "had a day-ahead price" held the words " a day ", which the curtailment-hours
   answer's list reads as "hours a day", and was refused. The check now reads "a day ahead" as one word. "How many hours
   a day ..." is still refused (pinned in the new test).
6. **The new columns are in the CSV only when the question asks**, so the four existing answers' files are unchanged.
7. `ASKS` gained one sentence for the new question; the docstring gained a third paragraph (the footnote reads the
   second, so existing footnotes are unchanged).

## 10. The hand check

`runs/c910/handcheck_curtailment_negative.py`, output `curtailment_negative_prices/handcheck.txt`. The `csv` module only,
no code of the answer imported. Part 1, from `caiso_curtailment_intervals.csv` and the price table alone, 2025 at SP15:
8,760 hours with a day-ahead price, 976 below zero, 976 of those with solar curtailment above zero; the card's
`hours_with_price`, `price_below_zero_hours_with_price` and `price_below_zero_curtailment_hours_with_price` are the same
three numbers. 2 hours at exactly zero. Part 2, with the rate table, for each of the nine stored cards: every new figure
and the 24 rows match. Figures that differ from the card: 0.

## 11. Tests

Each run alone, unpiped, exit code read, `RESEARCH_GENERAL=off`.

| File | Result |
|---|---|
| `tests/test_session23038_research_curtailment_negative_prices.py` (new) | 15 passed |
| `tests/test_session23029_research_curtailment_hours_price_co2.py` (unchanged) | 14 passed |
| `tests/test_session23012_research_caiso_curtailment_hours.py` (unchanged) | 9 passed |
| `tests/test_session15210_research.py` | 15 passed |
| `tests/test_session23000_research_read_day.py` | 7 passed |
| `tests/test_session23035_research_two_thirties_mends.py` (names this module) | 9 passed |

The three tests the main session named at 23:10 UTC pass: they failed on the half-way edit, which had taken every count
word out of AVOID. The whole suite was not run.

The new file's made-up year: solar curtailed in two hours a day, wind in one hour on ten days a month, a price below
zero in three patterns (one with curtailment, two without), exactly zero in 60 curtailment hours, the last 100 hours
without a rate. Expected by arithmetic in the file: 409 below zero of 8,660 compared, 361 of them curtailing, 50.0
percent of the 722 curtailment hours, 4 below zero not compared, 413 and 365 over every priced hour.

## 12. The method line

A sentence to add to this answer's bullet in `docs/methods/research_typed_questions.md` (line 123; the note is not edited
here):

> Since session 23038 the answer also counts, when the question asks how many hours had a day-ahead price below zero
> together with curtailment: the hours of the period with a price below zero among the hours compared, how many of them
> were curtailment hours, and the share of the curtailment hours that had a price below zero; a price of exactly zero is
> not below zero and is counted apart, the hours that hold a price and no CO2 rate are counted apart, a level other than
> zero and a real-time price are refused by name, and the card shows no cause between a curtailment and a price.

## 13. What could not be done

- Stata is not on this machine: the do-file is written and not run.
- The exact rule ("a count word, unless a price below zero") is not reachable from inside the module; section 4 holds
  the diff. Until it lands, probes 79, 80 and 81 are refused by name where the curtailment-hours answer gave a count.
- The whole test suite was not run (the brief's limit).
