# Round Y23, registered before any reader answers (chain 920, session 25001, 16 December 2026, 05:48 UTC)

The batch is `batch23.md`: twelve posts. Eight come from Part Y's answers (`docs/state/c920/questions_y.md`, `answers/q441` to `q460`). One is Part W's Blue Mesa line, in the stronger words round Y21 offered for a later round.

**Every claim of the batch was checked, not only its figures** (`runs/c920/check_batch23.py`, kept in the window's run folder: 10 checks, 0 differ).
- Every superlative was taken over the whole table, and its bound is in the words: "the lowest of any year held, from 2018"; "any of the 58 years held, from 1969 to 2026"; "the warmest of the seven Christmases held".
- Round Y22's three faults of wording were kept out:
  - no fraction in words;
  - no "since" for a table's first year;
  - no "expect" for a projection.
- **Each partial refusal is named in the post where it changes the meaning:**
  - T3 names its one report (December 2025).
  - T8 gives quarters only.
  - T10 says that 22 October is the newest day held.
- **T7 says that the scarcity charge ended**, on the table's own header ("1 June 2014 to 4 December 2025, when the ORDC adders ended"). It names the different charge that runs in 2026, so that a reader is not told Texas has no such charge.

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch23.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q446, Texas's reserve prices.
  - T3: q448, ERCOT's reserve margin in its December 2025 report.
  - T4: q444, coal plants ran harder.
  - T6: q459, Christmas Day's weather.
  - T7: q450, Texas's scarcity charge.
  - T8: q456, America's uranium.
  - T10: q401 (Part W), Blue Mesa, the stronger line.
  - T11: q454, who reports the batteries.
  - T12: q442, the fastest-growing sub-region.
- **Positive controls**, word for word as in rounds Y8 to Y22:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y22.

**Not sent.** `candidates.md`, Part Y, will give each:
- q441 (the lights' CO2): a small gap, 2023 only, two regions.
- q443 (refused for the world).
- q445 (Treasury yields): not energy.
- q447 (batteries' awards): refused against last year.
- q449 (forecast misses): from 27 September 2026 only.
- q451 (SPP's wind, flat on 2025).
- q452 (hybrid contracts): few recent contracts.
- q453 (orders to 2016): refused.
- q455 (revisions, not growth): refused in part.
- q457 (uranium's price).
- q458 (the world outlook of 2023).
- q460 (Alberta, from 2025 only).

**Scoring.** As in Y1 to Y22:
- R0 is scored on draw 1. R4 is scored over three draws, and every named fault is checked against the tables.
- The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one.
- The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersY.json` (or `answersW.json` for T10), or a rounding of one. Where it is a headline, route 2 recounted it:
- `count_check_y.txt`: 447 figures, 0 differ;
- `count_check_w.txt`: 106 figures, 0 differ.

Route 2 was written from the questions before route 1's code. The ranking of Blue Mesa's 22 October is recounted from the table by `check_batch23.py` (58 years, 1969 to 2026, 2026 the least).

| Words in the batch | What the table gives |
|---|---|
| "$1.61", "$24.50", "93% less", "the lowest of any year held, from 2018", "$31.03 to $2.08", T1 | ERCOT day-ahead clearing prices for capacity, the ERW's monthly roll-up, January to October, monthly means weighted by hours with a price: responsive reserve 2026 1.6101, 2023 24.4985 (-93.4%), 2019 31.65, 2025 2.79 (2026 the least of 2018 to 2026); regulation up 2023 31.0262, 2026 2.0811 |
| "18%", "11%", "-1%", "89 to 115 gigawatts", "December 2025", T3 | ERCOT CDR of December 2025 (posted 19 December 2025, the only report held): reserve margin at the summer peak load hour 2026 18.29%, 2027 11.43%, 2028 -1.33% (2030 -12.66%); firm peak load summer 2026 88,639 MW, 2028 115,225 MW |
| "every one of the twelve months", "48.8%", "42.6%", "42.4%", "58.7%", "60.5%", T4 | EIA Electric Power Annual table 4.8.A, capacity factor a month: coal, the plain mean of the twelve months, 2025 48.77%, 2024 42.57%, 2023 42.43%; higher in 12 of 12 months of 2025; gas combined cycle 2025 58.67%, 2024 60.50% |
| "five of the seven grids", "58 F", "38 F", "the warmest of the seven Christmases held", "70 F", "53 F", "New England and New York", "from the Dakotas to Oklahoma", T6 | NOAA airport stations, five a grid, the ERW's weighted daily mean temperature: Christmas Day 2025 against the mean of 2019 to 2024: SPP 57.71 against 37.74 (the warmest of 2019 to 2025); ERCOT 69.87 against 53.43; ISO-NE 30.55 against 35.10; NYISO 36.70 against 37.20; five of seven above their mean; SPP's row spans ND, SD and OK among 14 states |
| "1,468", "429", "193", "each counted to 4 December", "ended on 4 December 2025", "1,685 hours of 2026", T7 | ERCOT RTORPA (the ORDC's on-line reserve price adder), hours with a mean above zero, 1 January to 4 December 23:00 Central of each year: 2023 1,468; 2024 429; 2025 193 (8,114 hours held in that span of 2025); the table's header: ORDC adders "1 June 2014 to 4 December 2025, when the ORDC adders ended"; RTRDPA (from 5 December 2025) above zero in 1,685 of 8,306 hours held of 2026 |
| "1.09 million pounds", "more than twice the 0.48 million", "2.13 million", "Six facilities", T8 | EIA Domestic Uranium Production Report, U3O8 concentrate, EIA's total: the quarter from April 2026 1,087,504 lb; from April 2025 477,501 lb (2.28 times); the first half of 2026 2,126,579 lb; facilities producing in the second quarter of 2026: 6 |
| "less water on 22 October than on that day in any of the 58 years held, from 1969 to 2026", "140 thousand acre-feet", "65% less than a year before", T10 | Bureau of Reclamation hydrodata, Blue Mesa (site 913), storage on 22 October: 2026 139,818 acre-feet, the least of the 58 years with that day (1969 to 2026); 2025 396,160 (-64.7%) |
| "Engie North America", "2.0 gigawatts", "3.5%", "56.8 gigawatts", "12%", "669 companies", T11 | The ERW's battery owners table, EIA-860M inventory of October 2026: operating MW by reporting company: Engie North America 1,988.5 (3.50% of 56,772.2); the five largest 11.85%; 669 companies with operating batteries |
| "ERCOT's North region", "16.3%", "Far West, 12.2%", "79", "63", "1.8%", T12 | The ERW's derived EIA-930 sub-region table: growth of average demand, 2025 on 2024: ERCOT North 16.31%, ERCOT Far West 12.24%; 79 sub-regions with at least 95% of hours in both years; 63 grew; median 1.84% |
| "far less", "faded", "spare power ran thin", "no single company holds much", "was in Texas", "a warm one" | the editor's words (the ORDC adder rises as reserves fall toward its curve's floor; the battery table names the company that reports to EIA) |
