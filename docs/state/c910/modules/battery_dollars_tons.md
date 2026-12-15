# battery_dollars_tons: builder's report (chain 910, session 23030, 14 December 2026)

Module: `warehouse/analysis/research/q_battery_dollars_tons.py` (NAME `battery_dollars_tons`, already in `engine.MODULES`). Test: `tests/test_session23030_research_battery_dollars_tons.py`. Outputs beside this file, in `docs/state/c910/modules/battery_dollars_tons/`. Scripts, all under `runs/c910/` of the worktree: `bdt_prove.py`, `bdt_prove_more.py`, `handcheck_battery_dollars_tons.py`, `bdt_pick_regress.py`, `bdt_debug.py`, `bdt_show.py`. The last runs finished at 22:37 UTC on 14 December 2026.

Nothing was committed or pushed, no branch was switched. No model was called, no web request was made, spend USD 0. No table was written; the tables were read from `C:\Users\lossa\Documents\erw\runs\c910\in` and nothing was written there. No shared file was changed (`engine.py`, `research_common.py`, `engine_places.py`, `research_marginal.py`, everything under `warehouse/derived/`): the one change a shared file would be better for is a ready diff in "A diff for a shared file" below. One Python process ran at a time; none was stopped for memory.

## Read this first

1. **The marginal path has never run on the real EPA AVERT table.** `epa_avert_marginal_co2_hourly` is not on this machine, so fb02, fb03 and fd05 are refused here, naming the table, in `research_marginal.profile`'s words. The path has run on MADE-UP tables only (three tests, hand arithmetic to the third decimal of a ton). No marginal figure is estimated or borrowed anywhere.
2. **CAISO asked alone is refused on this machine**, honestly: the builder's own check fails, because this machine's `caiso_as_prices` was read on 5 November 2026 and ends on 6 November, while `battery_stack_monthly` rests November 2026 on 29 days. The builder's own command fails the same way. CAISO set against ERCOT is answered, over the twelve months both hold.
3. **This answer's twelve months are the battery tab's (November 2025 to October 2026 for ERCOT), not the strict whole months of `q_battery_month_revenue` (October 2025 to September 2026).** The two cards about the same model stand one month apart. The prompt's check figures fix this one to the tab's window; the card names the short month.

## What it answers

A MODELED battery (the battery tab's own model), per MW of rated power, in ERCOT (hub average, `ercot:HB_HUBAVG`) and in CAISO (SP15, `caiso:TH_SP15_GEN-APND`), one against the other or one alone, over the battery tab's last twelve months.

- **Dollars:** `battery_stack_monthly`, variable `<strategy>_<N>h_revenue_total_usd_per_mw`, with the table's energy and ancillary parts, read as `q_battery_month_revenue.py` reads it (`research_common.read_table`, the two entities only).
- **Tons at the grid's average rate:** by calling `warehouse/derived/battery_carbon.py` (`build_case`, `day_kg`, `read_intensity`) for the one duration, the one strategy and the default cell (round trip 86 percent, one cycle a day). No second dispatch and no second carbon rule are written in the module. The builder's own check stands: no figure unless the run reproduces `battery_stack_monthly` month by month (USD 0.005, the same days held).
- **Tons at EPA AVERT's marginal rate, when `research_marginal.asked(question)`:** the same `build_case` given `battery_carbon_marginal.read_marginal` as the reader, the way `battery_carbon_marginal.py` gives it, so the dispatch and the days are the same. `research_marginal.profile` is asked before any large table is read, so a machine without the table refuses in 0.1 s.
- **Duration:** 2, 4 or 8 hours; 4 when none is named, said. **Strategy:** perfect foresight (said as an upper bound) or the day-ahead schedule; perfect foresight when none is named, said. **No grid named:** both grids, said.
- **The card:** the first sentence holds only what was asked (dollars only when the question asks for them; one rate or both). The sign is in words, "avoided" or "added", always with "at the grid's average rate" or "at EPA AVERT's marginal rate", and the sentence begins "A modeled N-hour battery". No "saves", no "cleaner" (a test holds this). The paragraph gives the model and its limits, the days solved and the days left out of the tons with their dates, that the months of the dollars and of the tons are the same twelve, what the average rate is (EIA-930, consumed, `intensity_demand`), that an average rate is not what a battery changes on the grid, and `research_marginal.CAVEAT` when the marginal rate is on the card.
- **If the months cannot be made the same, it refuses:** three checks in `compute` (the builder's months against the dollars' months; each month's dollars against the month the model was checked on; the months' tons against the builder's own sum to 0.00011 t).

## Decisions made without a person

1. **One cell of the builder.** `build_case` takes no duration and no step: it loops the lists `battery_stack.DURATIONS`, `battery_scenario_steps.RTE_STEPS` and `CYCLE_STEPS`, read when it is called. Asked whole it solves 36 cells a grid (about 26 to 40 s a duration on this machine, 12 cells each). The module narrows the three lists to the one cell for the length of the call, inside `try`/`finally`, under a lock, and puts them back (a test holds that they are back after a failure too). This is the house's own way (`battery_scenario_steps.solve` sets `battery_stack.structure`; `battery_carbon_marginal` sets `battery_carbon.read_intensity`), and the dispatch, the carbon rule and the check are the builder's, untouched. The cleaner form is the diff below.
2. **The period is the page's.** The builder takes its months from `battery_dispatch_export.last_twelve` (a month counts at 90 percent of its days; a month that is not whole counts only when a whole month follows it). The module uses the same function, so the card's months are the builder's by construction. For ERCOT that is November 2025 to October 2026, where October 2026 is held for 30 of 31 days; the card says "October 2026 is held for 30 of its 31 days; a month's revenue is the sum over its solved days and is not scaled up".
3. **Two grids, one window.** ERCOT's own window ends October 2026; CAISO's own is December 2025 to November 2026. Set side by side, both are read over the twelve months ending at the earlier last month (the monthly rows handed to the builder are cut there, by argument), and the card says so twice: in "answers" and in the paragraph ("its figures are not the tab's own for that grid"). If the two windows were still unlike, the card is refused.
4. **Five MATCH groups.** With three, fb01 went to `battery_half_revenue_texas` (four groups), which refused it as a place. The groups: a battery; a CO2, carbon, tons or emissions word; a grid; an amount or a direction; a model word. A battery question with no CO2 word cannot reach the module (the second group is needed for the count; a test holds three such questions).
5. **Refused beyond the five the prompt names,** each by name, because the card would otherwise answer something else: a stated size other than 1 MW (the model is one price-taking MW; not scaled), another step of round-trip efficiency or cycles (the default cell only), two durations or two strategies in one question, a ratio (dollars per ton, per MWh, per kW), another gas, another hub or a node.
6. **SPP is in PLACES** so that the module gets the question and refuses it by name with the review table's sentence. New York, New England and MISO never reach it: the engine refuses them as held.
7. **`carbon_intensity_hourly` is named as read on a marginal-only card:** the marginal rate is given only in the hours the average is held, so the days counted are that table's days.

## 1. Three wordings agree

`three_wordings.json` (the three cards' numbers, sentences, paragraphs and the engine's log lines), `prove.out`. All three picked by the module, the numbers equal, `python_all_matched` true (40 numbers reprinted each time). Seconds: 24.9, 24.8, 24.2 in the last run (21.4 to 26.8 over three runs).

1. What did a modeled 4-hour battery earn per MW in ERCOT against CAISO over the last twelve months, and how many tons of CO2 did it avoid or add at the average rate? (the EXAMPLE and fb01)
2. Over the past 12 months, what revenue per MW did a modeled four-hour battery make in Texas compared with California, and how much carbon did its dispatch avoid or add at each grid's average rate?
3. ERCOT versus CAISO, a modeled 4-hour battery over the last twelve months: dollars earned per MW and tons of CO2 avoided or added at the grid's average rate?

The card: "A modeled 4-hour battery, per MW of rated power, with perfect foresight, an upper bound, over the twelve months from November 2025 to October 2026: in ERCOT it earned USD 80,402 and its modeled dispatch avoided 47.2 t of CO2 at the grid's average rate; in CAISO it earned USD 80,116 and its modeled dispatch avoided 24.3 t of CO2 at the grid's average rate".

| | ERCOT | CAISO |
|---|---|---|
| USD per MW, twelve months | 80,401.6133 (energy 53,510.3340, ancillary 26,891.2794) | 80,116.3001 (energy 43,736.8438, ancillary 36,379.4563) |
| days solved of days in the months | 364 of 365 | 365 of 365 |
| t CO2 avoided per MW, average rate | 47.2056 | 24.2648 |
| days in the tons of days solved | 359 of 364 (out: 2 to 6 December 2025) | 344 of 365 (21 out, each named in the CSV) |
| t discharged, t charged, t left stored | 444.4197, 399.3982, 2.1842 | 180.5327, 156.7731, 0.5052 |
| MWh charged, discharged per MW | 1,528.6246, 1,307.7938 | 1,398.6024, 1,196.5980 |

Apart: USD 285.3132 per MW and 22.9408 t per MW, ERCOT the higher in both. The paragraph ends that comparison with "A difference is a difference: neither figure says which grid a battery belongs on."

Read days on the card: `battery_stack_monthly` 2026-11-26, `carbon_intensity_hourly` 2026-12-04, `ercot_as_prices` 2026-10-30, `caiso_as_prices` 2026-11-05, `iso_rtm_hub_prices` 2026-11-13, `ercot_all_hub_prices_history` 2026-12-12, `iso_hub_prices_history` 2026-12-13.

## 2. The four of the fourth thirty, as typed

`thirty_four.json`.

| id | What it got on this machine | With the table |
|---|---|---|
| fb01 | ANSWERED, the card above, 24.9 s, 40 of 40 numbers reprinted | the same |
| fb02 (CAISO, 2 hours, marginal) | REFUSED in 0.1 s: "the marginal rate is read from EPA AVERT's hourly table (epa_avert_marginal_co2_hourly), and that table is not on this machine; the same figure at the grid's average rate can be asked for without it." | one sentence, CAISO alone over CAISO's own window, "its modeled dispatch avoided (or added) X t of CO2 at EPA AVERT's marginal rate", no dollars and no average figure because neither was asked; the caveat in the paragraph. It also needs price tables as new as the monthly table (see "CAISO alone") |
| fb03 (ERCOT, 4 hours, both rates, the sign) | REFUSED in 0.1 s, the same words | "in ERCOT its modeled dispatch avoided 47.2 t of CO2 at the grid's average rate and avoided (or added) X t of CO2 at EPA AVERT's marginal rate", and in the paragraph the marginal figure less the average figure. The reader sees whether the sign changes from the two words |
| fd05 (California, 4 hours, larger at the marginal rate) | REFUSED in 0.1 s, the same words | CAISO alone, both figures in the sentence and their difference in the paragraph |

Not this module's output and not checked here, for the main session's orientation only: the site's own file for the battery page (`site/public/battery/erw_2026_battery_carbon_marginal.csv`, built on the data machine on 10 December 2026 by `battery_carbon_marginal.py`) states for ERCOT, 4 hours, perfect foresight, a marginal figure of -99.4235 t per MW over 359 days. The module calls the same reader over the same days, so with the table fb03's card should say "added" at the marginal rate; that has to be seen on a machine that holds the table before it is said anywhere.

## 3. Refusals

`refusals.json` (each with the engine's pick and the words), `prove.out`.

| Question | Outcome |
|---|---|
| a modeled 4-hour battery in SPP | by the module: "the question names SPP: the battery model is public for ERCOT and CAISO only (battery_stack_monthly); SPP and NYISO are modeled in a review table (battery_stack_review_monthly) that is not public, and no CO2 figure is computed for them." |
| in New York, in New England, in MISO | by the engine, held, before any module |
| on the grid in Arizona | by the engine, place |
| a 6-hour battery | "a 6-hour battery is not modeled; the table holds 2, 4 and 8 hours." |
| in 2024 | "the question names a period this answer does not read (2024); it reads one period only, the battery tab's last twelve months, because the battery's CO2 is computed for those months and no other. Today those are November 2025 to October 2026 for ERCOT." |
| over the last 36 months | the same, "(36 months)" |
| ERCOT's battery fleet | "the question asks about batteries that operate (its words: "fleet"); this answer is of a modeled battery (the battery tab's model: one price-taking MW at the hub's price), not of a real battery or a fleet. ..." |
| will ... avoid next year | by the engine: "the ERW answers from what was published, not forecasts." |
| is ... projected to avoid | by the module, the same sentence and "this answer reads the last twelve months the battery tab holds and says nothing of a year to come." |
| a 100 MW 4-hour battery | "the question names a size (100 mw); the model is of one price-taking MW ... not scaled here to a battery of a stated size: one that large would move prices, which the model leaves out." |
| at two cycles a day | "this answer gives the battery tab's default step only, round trip 86 percent and one cycle a day ..." |
| dollars per ton of CO2 avoided | "no ratio of the two (dollars per ton) and no figure per MWh or per kW is computed: the revenue is not a cost of avoiding CO2." |
| the CO2 of manufacturing a battery | no module picks it |
| the revenue answer's own question (2-hour, each of the last twelve months) | stays with `battery_month_revenue`, answered by it |

## 4. Hand check

`runs/c910/handcheck_battery_dollars_tons.py` (the `csv`, `json` and `re` modules only; no pandas, no numpy, no code shared with the module or with the builder), output `handcheck.out`: exit 0, 156 lines compared, every one agrees, none differs.

- **A. The dollars,** from this machine's `battery_stack_monthly.csv`, with the window rule written out again: both windows, the common window, and for both grids the twelve months' total, energy, ancillary and days: equal to the card to the fourth decimal (ERCOT 80,401.6133; CAISO 80,116.3001; apart 285.3132). ERCOT alone at 2, 4 and 8 hours and on the day-ahead schedule: 57,895.6843; 80,401.6133; 97,785.1240; 72,587.7314, each equal.
- **B. ERCOT's tons, 4 hours, perfect foresight,** by a route that does not pass through the builder's carbon code: the battery tab's published hours (`site/public/battery/erw_2026_battery_carbon.csv`, 8,736 hours, 364 local days) times each hour's rate, with the day's rule written out again, once with the rate printed in that file and once with the rate read from this machine's `carbon_intensity_hourly.csv` (8,640 hours of `eia930:ERCO` `intensity_demand`; no hour differs between the two). Both give 47.2056 t over 359 of 364 days, the same five days left out, t discharged 444.4196 against the card's 444.4197 (the file's MW are rounded to six places), and every one of the twelve months equal to the card's to the fourth decimal (for example September 2026, -2.0892: added in that month). What this route does not redo is the dispatch itself, a linear program a day.
- **C. The builder's own figures.** The builder at 21:32 UTC on this machine's tables, every cell: ERCOT 2 h 21.5344 over 360 of 364; 4 h 47.2056 over 359 of 364; 8 h 48.3897 over 359 of 364. The card of ERCOT asked alone gives the same three, with the same days and window. So narrowing the lists to one cell changes no figure. CAISO over the common window, the builder's own command line on the monthly table cut at October 2026 (22:11 UTC; `runs/c910/bdt_builder_caiso_cut.out`): 2 h 5.4836, 4 h 24.2648, 8 h 47.2549, each over 344 of 365 days; the card's CAISO figure and each of its twelve months equal the builder's.
- **D. Two grids at the other cells** (`two_grids_more.json`, `prove_more.out`): 2 hours (ERCOT USD 57,896 and 21.5 t avoided; CAISO USD 62,746 and 5.5 t avoided), 8 hours (ERCOT USD 97,785 and 48.4 t; CAISO USD 97,462 and 47.3 t), and 4 hours on the day-ahead schedule (ERCOT USD 72,588 and 42.7 t; CAISO USD 65,962 and 29.6 t over 345 of 365 days). Dollars equal to the table; tons equal to the builder's printed lines at 2 and 8 hours.

**Against `site/data/battery_carbon.json` (built 2026-12-10T10:27:25Z on the data machine):**

- ERCOT, perfect foresight, 2, 4 and 8 hours, and 4 hours day-ahead: tons (21.5344, 47.2056, 48.3897, 42.7361), dollars, days and window all equal to the cards. No difference.
- CAISO, 4 hours: the site says 34.3723 t over 340 of 364 days and USD 81,178.4744; the card says 24.2648 t over 344 of 365 days and USD 80,116.3001. The whole difference is the window: the site's is CAISO's own, December 2025 to November 2026; the card's, set against ERCOT, is November 2025 to October 2026. The eleven months they share are equal month by month, in dollars and in tons (28.0184 t together). The card adds November 2025 (-3.7536 t, added in that month); the site adds November 2026 (6.3538 t): 28.0184 - 3.7536 = 24.2648 and 28.0184 + 6.3538 = 34.3723 (to the rounding of the months).
- CAISO, 4 hours, day-ahead: the eleven shared months sum to 33.9719 t on both; the card's twelfth month (November 2025) has no second figure, because no builder run of that cell over the card's window was made.
- CAISO has no published hours file, so its tons have no route that does not pass through the builder. Said plainly: for CAISO the check is "the module equals the builder asked whole", not an independent recomputation.

## 5. It steals no question

`runs/c910/bdt_pick_regress.py`, output `pick_regress.out`. The brief names `C:\Users\lossa\Documents\erw\runs\c910\pick_regress.py`, which is not on this machine (only its output `pick_regress_a.out` is), so the comparison is made the way session 23028's `its_pick_regress.py` makes it: every "question" of every JSON file in `warehouse/analysis/research` and `site/data/research` is given to `engine.pick` with the module in `engine.MODULES` and with it taken out.

445 questions (each wording once), 54 modules. **4 picks differ, all four from no answer to this one, none taken from another answer:** fb01 (before: refused as a place by `battery_half_revenue_texas`), fb02 and fb03 (before: no module), fd05 (before: refused as a measure by the California carbon allowance answer). The examples of `q_battery_month_revenue`, `q_battery_half_revenue`, `q_battery_spread_hubs`, `q_battery_fleet_years`, `q_battery_capacity` and `q_battery_counties` keep their own module (a test holds each).

## 6. Tests

| File | Result |
|---|---|
| `tests/test_session23030_research_battery_dollars_tons.py` (mine) | 17 passed, 0 failed, 30.9 s (`test_own.out`) |
| `tests/test_session15210_research.py` | 15 passed, 0 failed |
| `tests/test_session23000_research_read_day.py` | 7 passed, 0 failed |
| `tests/test_session23011_research_battery_month_revenue.py` | 11 passed, 0 failed |
| `tests/test_session23027_research_marginal.py` | 7 passed, 0 failed |
| also run, because they walk every module of the engine: `test_session23024_research_year_sides.py`, `test_session23014_research_sides.py`, `test_session23018_research_fourth_twenty.py`, `test_session15806.py` | 9, 12, 11 and 98 passed, 0 failed |

Each was run alone, unpiped, exit code read (`runs/c910/bdt_test_*.out`). The whole suite was not run (the laptop's memory, two other builders).

What my file holds: the picks without tables (three wordings, the thirty's four, the neighbours' questions, held grids, forecasts, a battery's manufacture); the question's reading and each refusal by name; and a MADE-UP year (2030, every figure invented, written into a temporary folder with header lines like the real tables') built so that the dispatch can be worked out by hand: five cheap hours and four dear ones, every ancillary price 0, so a 4-hour battery charges 1 MW in four hours and 4/eta - 4 in the fifth, discharges 1 MW in three and 4 x eta - 3 in the fourth, and ends each day empty. The WHOLE model runs on it, the builder's check against the made-up monthly table included, and the card is held against the arithmetic: dollars, tons at the average rate on both grids (the made-up Texas avoided, the made-up California added, each said as it falls), three days left out for a missing rate, a month one day short, two grids with unlike windows read over the common one, the newest read day of the rates, the Python file reprinting every number, the lists and `ip.OUT_DIR` put back after a failure, a wrong monthly revenue refused ("does not reproduce"), the marginal rate refused by the table's name when the table is absent, and the marginal path whole when a made-up AVERT table is present (below). `RESEARCH_GENERAL` is set to off around each test with `mock.patch.dict`; nothing is set at import; no real table, network or live database is read.

## 7. The method line

For `docs/methods/research_typed_questions.md` (not written there; the method note is the main session's):

- **A modeled battery on two grids: dollars and tons of CO2** (`q_battery_dollars_tons`): the dollars are `battery_stack_monthly`'s revenue (`<strategy>_<N>h_revenue_total_usd_per_mw`; ERCOT's hub average and CAISO's SP15; 2, 4 or 8 hours, 4 when none is named; perfect foresight, an upper bound, when no strategy is named; each said), summed over the battery tab's last twelve months by the page's own rule (a month counts at 90 percent of its days, and a short month is named); two grids are read over the latest twelve months both hold, said. The tons are the battery tab's own figure, computed by calling `warehouse/derived/battery_carbon.py` for the one duration, the one strategy and the default step (round trip 86 percent, one cycle a day) on the same rows: each hour's MWh discharged less MWh charged, times `carbon_intensity_hourly`'s `intensity_demand` (EIA-930, the CO2 of the electricity consumed over demand), the charge still stored at a day's end left out of that day, a day on which the battery moves in an hour with no rate left out whole and named, nothing scaled up, and no figure at all unless the run reproduces the table's revenue month by month. A positive sum is said as avoided and a negative one as added, always "at the grid's average rate", and the battery is always "modeled"; an average rate is not what a battery changes on the grid, and the card says so. When the marginal rate is asked for, the same dispatch over the same days at EPA AVERT's rate (`epa_avert_marginal_co2_hourly`, as `battery_carbon_marginal.py` reads it), with its caveat, and a refusal naming the table where it is not held. Refused by name: SPP and NYISO (a review table that is not public), a duration other than 2, 4 or 8 hours, a period other than the last twelve months, another step of efficiency or cycles, a battery of a stated size, a ratio of dollars to tons, a real battery or a fleet, a forecast.

## 8. The stored files

Written by the engine for the EXAMPLE into `docs/state/c910/modules/battery_dollars_tons/`: `erw_2026_research_battery_dollars_tons.csv` (48 rows: a grid, a measure and a month; 14 header lines naming each table, its publisher, license and read day), `battery_dollars_tons.py` (pandas; run by the engine on the CSV, 40 of 40 numbers reprinted and equal), `battery_dollars_tons.do` and the card `battery_dollars_tons.json`. **Stata is not on this machine: the do-file is written and was not run.** It has no line continuation; whether Stata accepts it is not known.

## CAISO alone on this machine

Asked alone, CAISO is read over its own window, December 2025 to November 2026, and the builder's check then fails: "caiso foresight 4h: the default cell is not battery_stack_monthly: 2026-11: this run 1066.8131, the table 6011.0472; 2026-11 days: 5 here, 29.0 in the table". The module turns that into a refusal after 8 to 12 s and names the price tables' read days (`caiso_as_prices` read 2026-11-05, `iso_rtm_hub_prices` 2026-11-13, `iso_hub_prices_history` 2026-12-13). The builder's own command (`battery_carbon.py --in-dir ... --only caiso:foresight:4`, 22:10 UTC) exits 1 with the same message, so this is the machine's tables and not the module. With `caiso_as_prices` as new as the monthly table the refusal goes away; no code change is needed. I judged a refusal better than quietly moving a lone CAISO question to an older window: the question says "the last twelve months" and the tab's are the ones that cannot be reproduced here.

## A diff for a shared file

`warehouse/derived/battery_carbon.py`, so that a caller asks for one cell by argument and no module list is narrowed. Defaults keep today's behaviour for the builder's own `main` and for `battery_carbon_marginal.py`.

```diff
-def build_case(grid, strat, energy, reserve, monthly, ci, log, keep_hours=False):
-    """{duration: case} for one grid and strategy over the page's last twelve months, every cell."""
+def build_case(grid, strat, energy, reserve, monthly, ci, log, keep_hours=False, durations=None, rte_steps=None, cycle_steps=None):
+    """{duration: case} for one grid and strategy over the page's last twelve months, every cell.
+
+    durations, rte_steps, cycle_steps: None for every duration and every step (what the page's file needs), or the lists a
+    caller wants. The default cell (bs.RTE, one cycle a day) must be among them: the check against the table is made on it."""
+    durations = bs.DURATIONS if durations is None else durations
+    rte_steps = st.RTE_STEPS if rte_steps is None else rte_steps
+    cycle_steps = st.CYCLE_STEPS if cycle_steps is None else cycle_steps
     m = bs.MARKETS[grid]
@@
-    for dur in bs.DURATIONS:
+    for dur in durations:
@@
-        keys = [st.cell_key(r, c) for r in st.RTE_STEPS for c in st.CYCLE_STEPS]
+        keys = [st.cell_key(r, c) for r in rte_steps for c in cycle_steps]
@@
-            for r in st.RTE_STEPS:
-                for c in st.CYCLE_STEPS:
+            for r in rte_steps:
+                for c in cycle_steps:
```

Then, in `q_battery_dollars_tons._model`, the three lists leave the narrowing and the call becomes `bc.build_case(grid, strat, energy, reserve, frame, ci, log, durations=[dur], rte_steps=[bs.RTE], cycle_steps=[float(CYCLES)])`. `ip.OUT_DIR = in_dir` stays for the length of the call: `battery_stack.as_prices` and `energy_prices` read their folder from it, and the builder's own `main` sets it the same way; changing that would reach `battery_stack.py` and the connectors, which is more than this answer needs. The last assertion of my test `test_a_dispatch_that_is_not_the_tables_gives_no_tons_and_the_model_is_left_as_it_was` still holds after the diff.

## What has never run on real data

- **The marginal path, on the real EPA AVERT table: never.** On this machine every marginal question is refused before the model runs. On MADE-UP tables it runs whole, in three tests: CAISO at both rates (fd05's form), CAISO at the marginal rate alone (fb02's form, at 4 hours), ERCOT at both rates with three days left out and a month one day short (fb03's form). In each the card's tons equal hand arithmetic to the third decimal, the made-up rates differ by month and by standard hour (so a reader an hour or a month off would fail), the sign words follow the sign, the caveat is in the paragraph and the Python file reprints every number. The made-up AVERT table is constant inside each month and standard hour, so the reader's averaging over 2023's hours is not put under strain. First run on a machine with the table: ask fb03 and set the ERCOT figure beside the site's file named in section 2.
- **CAISO asked alone, on real tables: never a card** (refused here, see above). CAISO's real figures were produced only set against ERCOT, over the common window.
- **Not asked of the module on real tables:** ERCOT alone on the day-ahead schedule at 2 and 8 hours; two grids on the day-ahead schedule at 2 and 8 hours. The cells that were asked are in sections 1 and 4.
- **The do-file: never run.**

## Notes for the main session

- **The engine's source line names READS' publishers whatever the grids asked.** A card of ERCOT alone still says "CAISO; ERCOT, ERW table iso_rtm_hub_prices", because `READS` is fixed per module. The rows read are right; the line is wider than the read. A change would be in `engine.py` or the contract (READS by question), not in this module.
- **Seconds.** Two grids: 21.4 to 28.1 s over twelve runs. One grid (ERCOT): 13.4 to 19.2 s over thirteen runs. Almost all of it is reading the price tables (`ercot_all_hub_prices_history` is 725 MB); the dispatch of one cell over a year is 2 to 3 s. A refusal by name: 0.0 to 0.1 s. CAISO alone, refused after the model has run: 8 to 12 s. Under the minute the prompt allows; on a page a visitor would wait about 25 s for the two-grid card.
- **The two battery cards' windows differ by a month** (first section, point 3). If the owner wants one rule, it is a ruling: the strict whole months would make this card's ERCOT figures differ from the battery tab's and from the builder's check figures.
- **Thirty-file expectation.** fb01, fb02, fb03 and fd05 are marked `"expect": "unsure"` in `thirty_d_c910.json`; on this machine they are now answered, refused, refused, refused.
- `runs/c910/bdt_cut_in/battery_stack_monthly.csv` (my cut copy of the monthly table, 3 MB, for the builder's run over the common window) is kept under the ignored `runs/` folder; the three price tables I copied beside it for that run were deleted after it, and the originals in the read-only folder were checked untouched.
