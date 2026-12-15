# battery_fleet_years: builder 2's report (chain 910, session 23011, 14 December 2026)

Module: `warehouse/analysis/research/q_battery_fleet_years.py` (NAME `battery_fleet_years`). Test: `tests/test_session23011_research_battery_fleet_years.py`. Outputs beside this file, in `docs/state/c910/modules/battery_fleet_years/`. Scripts: `runs/c910/b2_prove.py`, `runs/c910/handcheck_battery_fleet_years.py`, `runs/c910/b2_thirty.py`. Nothing was committed or pushed. No model was called, no web request made, no table written.

## Can the table give the United States at each year-end honestly? Yes, with what the card says

The module answers from `storage_buildout_monthly` (public; `docs/methods/storage_buildout.md`), variable `battery_operating_mw`, entity `us:total`, December of each year. It does not open `eia860m_operating_generators` and rebuilds nothing itself.

Why this is not "the survivors only": the table's builder counts a unit from its first operating month to the month before it retired, and reads retired batteries from EIA's retired lists (the retired table's window and, since session 11408, every retired battery EIA lists). The method note gives the effect on the United States' year-ends (2021: 5,020.8 MW becomes 5,116.3 with the retired units in), and the table's Decembers are those figures.

What it still is not, said on every card: EIA's inventory as published at that year-end. The table is rebuilt from one inventory (October 2026): a unit's MW is its present MW in every month it operated, and a unit reported late to EIA is dated back to its first month when it appears, so the newest months can grow. The card's paragraph says this in those words, and the sentence it answers ("This card answers") ends "rebuilt from EIA-860M's October 2026 inventory".

- **Area:** the United States (when no grid is named), or the balancing area of ERCOT, CAISO or SPP as EIA-860M codes it (`iso:ercot`, `iso:caiso`, `iso:spp`). Only these four entities are read.
- **A state is refused.** The table holds no state. Texas is not ERCOT's balancing area (EIA-860M's latest month: 19,805 MW in Texas, from `battery_capacity`, against 19,605 MW in ERCOT's area), so "Texas" and "California" are not read as the grids: the engine refuses the place and names the areas the answer covers.
- **Years:** "the last five years" reads the five latest Decembers the table holds (a count from two to twelve is read; none named is five, said); years named are read as named ("from 2015 to 2019"); "since 2020" reads each December from 2020. A December not held is refused and named, never filled from a neighbouring month.
- **The year in progress** is given as the latest month held and said to be no year-end, when the run reaches the latest December held: a sixth row of kind "latest month held", a bar labeled "October 2026 (not a year-end)".
- **Refused in the module, by name:** MWh (the table holds it; the answer gives MW only, and the MWh of batteries retired before the retired table's window is not reported), what was added or retired in a year, states, "outside" a grid, more than one grid, pumped hydro and other storage, a count of years it cannot read ("the last twenty years").

## 1. Three wordings agree

`three_wordings.json`, `engine.log`, `prove.out`. All three picked by the module, numbers equal, `python_all_matched` true (14 numbers reprinted each time).

1. How many MW of battery storage were operating in the United States at the end of each of the last five years?
2. At each of the past five year ends, how much battery storage capacity was operating in the US, in MW?
3. Year by year, how many megawatts of batteries were in operation across the United States at the end of the last 5 years?

The card: "Battery storage operating in the United States rose from 5,116 MW at the end of 2021 to 43,683 MW at the end of 2025; in October 2026, the latest month held, it was 56,772 MW". Each year-end, in the paragraph, the chart and `numbers`: 2021 5,116; 2022 9,369; 2023 16,601; 2024 27,634; 2025 43,683 MW.

## 2. The question of the thirty (i01)

Answered as typed (the writer had marked it "unsure"). "The last five years" is read as the five latest year-ends held, 2021 to 2025: 2026 has not ended, and December 2026 is not in the table. October 2026 is shown beside them and said to be the latest month, not a year-end.

Before this module the question was taken by `battery_capacity`, which read no year in it and would have given the latest month alone.

## 3. Refusals

`refusals.json`.

| Question | Outcome |
|---|---|
| ... in New York ..., ... in MISO ... | refused, held, before any module |
| ... in PJM ... | refused by the engine (its "not held" list names PJM before any module; the table does hold `iso:pjm`, EIA's public data, and the module does not read it) |
| ... in Texas ..., ... in Arizona ... | refused by the engine, place: the answer covers the United States and three grids' areas |
| each year from 2012 to 2016 | refused by the module: "the Decembers of 2012, 2013, 2014 are not held" (the table begins in January 2015) |
| each year from 2024 to 2026 | refused: "December 2026 is not held ..., so that year-end is not given; ... its latest month is October 2026" |
| How many MWh ... | refused: the answer gives nameplate MW |
| ... were added ... in each of the last five years | refused: year-end totals, not additions; the change between two year-ends is net of retirements |
| ... in each state ... | refused: the table holds no state |
| the last twenty years | refused: a count it does not read is not taken as five |
| ... will be operating ... to 2030 | refused by the engine, a forecast |
| ... operating in the United States at the end of 2025? | still `battery_capacity`'s, which refuses it as before (one year-end named; this module takes a run of year-ends) |
| ... operating in Texas in the latest month held? | still `battery_capacity`'s, answered as before |

Answered, shown for range (`also`, each reprinted): ERCOT's area over five years (830 MW at the end of 2021 to 13,909 MW at the end of 2025); CAISO's area since 2020; SPP's area over three years; the United States from 2015 to 2019 (no latest month beside years that stop before the latest December).

## 4. Hand check by another route

`runs/c910/handcheck_battery_fleet_years.py`, output `handcheck.out`: 20 figures, 0 different. The csv module only. The route does not use the `us:total` row of `battery_operating_mw`: for each December and for October 2026 it adds the table's eight parts (the seven grids' areas and `us:outside_isos`) in whole ten-thousandths of a MW, and, as a second sum, the five duration buckets of the United States. Only the sums are printed, no part's own figure. All five year-ends, the latest month, the change and the multiple match.

This checks the card against the table by other rows. It does not check the table against EIA: that is the table's own method and tests (`docs/methods/storage_buildout.md`).

## 5. It steals no question

`pick_regress.out`: 192 questions, 45 modules, 0 picks moved. `thirty_picks.out`: of the thirty, the module takes i01 and no other (v06, "began operating in Texas in 2025, against California", stays with `battery_capacity`).

`battery_capacity` keeps every question it had, pinned in the test: the year-end of 2025 for the United States, Texas in the latest month, California added in 2025, California's capacity, Puerto Rico; `battery_states` keeps "Which states added the most battery storage in 2025?"; `premium_batteries_texas` keeps both of its "year by year" wordings. The module wins only when the question holds a run of year-ends in words ("end of each", "each year", "each of the last", "year by year", "year ends" and the like): three word groups to `battery_capacity`'s two.

**`q_battery_capacity.py` needs no AVOID word for i01 or for any question above.** One is offered, for the main session to apply or not (this builder did not edit the file). Without it, a run-of-year-ends question that this module's own AVOID turns away and `battery_capacity`'s does not ("at the evening peak ... at the end of each of the last five years", "were discharging ... at the end of each of the last five years") falls to `battery_capacity`, which reads no year in it and gives the latest month alone. With it, those are refused. Tried in memory, the file untouched (`runs/c910/b2_trial_avoid.py`, output `trial_avoid_battery_capacity.out`): of the 192 earlier questions 0 picks differ from the record, the two probes go from `battery_capacity` to a refusal, and i01, the 2025 year-end and Texas's latest month keep their picks. The ready diff, appended at the end of `warehouse/analysis/research/q_battery_capacity.py`:

```diff
@@ end of file @@
 AVOID = tuple(globals().get("AVOID", ())) + ("rank the states", "states ranked", "ranking of states", "the states by ", "each state", "every state", "state by state")
+
+
+# chain 910 (session 23011): a run of year-ends ("at the end of each of the last five years") is battery_fleet_years';
+# one that answer turns away is refused here too, not given the latest month alone
+AVOID = tuple(globals().get("AVOID", ())) + ("end of each", "each year", "each of the last", "each of the past", "year by year", "year-by-year", "end of every",
+                                             "every year", "by year", "at the end of the last", "at the end of the past", "each december", "year-ends", "year ends")
```

## 6. Tests

`tests/test_session23011_research_battery_fleet_years.py`: 11 passed, 0 failed (`tests.out`). With the two files the brief names: 55 passed, 0 failed, in one process (`tests_with_15210_and_23000.out`). `tests/test_session15806.py -k Bw60to64`: 5 passed.

`RESEARCH_GENERAL` is set to off in `setUp` with `mock.patch.dict` and put back after each test, not at import. The made-up table (the real table's header lines, a first line saying the rows are made up) runs to October 2025, so the test proves the years come from the table and not from today's date (the five year-ends are 2020 to 2024). It holds another variable and a made-up `iso:nyiso` entity with an absurd value, neither of which may appear in the card's CSV. A December removed inside a run is a refusal, not a neighbouring month.

## 7. The method line (for `docs/methods/research_typed_questions.md`; not written there)

- **Battery storage operating at each year's end** (`q_battery_fleet_years`): `storage_buildout_monthly` (`docs/methods/storage_buildout.md`), `battery_operating_mw`, nameplate MW, the United States or the balancing area of ERCOT, CAISO or SPP (a state is refused: the table holds none); December of each of the last five years held (or the count or the years named, or each year since one named), a December not held refused, and the year in progress given as the latest month held and said to be no year-end. The table rebuilds every month from EIA-860M's latest inventory, retired batteries included from EIA's retired lists, so these are not the survivors alone and still not EIA's inventories as published at each year-end (a unit's MW is its present one; late reports are dated back), said on the card; MWh, additions and storage other than batteries are left out. `battery_capacity` still gives the latest month for a state or the United States and still refuses a single year-end.

## 8. The stored files

In `docs/state/c910/modules/battery_fleet_years/`, written by the engine for the EXAMPLE (i01 as typed): `erw_2026_research_battery_fleet_years.csv` (6 rows: five year-ends and the latest month), `battery_fleet_years.py`, `battery_fleet_years.do`, and the card `battery_fleet_years.json`. The Python file was run by the engine and matched every number. Stata is not on this machine: the do-file is written and not run.

## For the main session

- **No diff is needed in a shared file** (`engine.py`, `research_common.py`, `engine_places.py`). One optional diff for `q_battery_capacity.py` is in section 5, tried in memory and not applied.
- **For a ruling, not done here:** PJM's area is in the table (EIA's public generator data) and the engine refuses any question naming PJM before a module is asked. Answering it would need a change in `engine_places.NOT_HELD`, which this builder does not propose: the refusal is safe.
- **For a ruling:** "the last five years" asked in December 2026 is read as 2021 to 2025 with October 2026 beside them. The other reading (2022 to 2026, with 2026 standing for its latest month) would call a month a year-end; it was not taken.
- **The read day on the card is 2026-12-04**: the newest `retrieved_at` of the six rows read.
- **Removed:** this builder's own scratch dumps of the three tables under `runs/c910/` (`b2_inspect_*.out`), which listed rows of every entity of the build-out table; nothing of them is in a report or an output.
