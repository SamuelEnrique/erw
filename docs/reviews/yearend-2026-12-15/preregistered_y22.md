# Round Y22, registered before any reader answers (chain 920, session 25001, 16 December 2026, 05:29 UTC)

The batch is `batch22.md`: twelve posts from Part X's answers (`docs/state/c920/questions_x.md`, `answers/q421` to `q440`).

**Every claim of the batch was checked, not only its figures** (rounds Y20 and Y21; `runs/c920/check_batch22.py`, kept in the window's run folder: 13 checks, 0 differ). Every superlative was taken over the whole table, with its bound in the words: "since 1999", "any full year since 2015", "of the four big holidays", "in 2024, the newest year held". Two faults were found by reading and checking, and both were mended before this file was written:
- **T11** set January to July 2026 against the whole of 2025. It now gives the same months of 2025 (69% and 18%).
- **T4** said "nine-tenths" of the curtailment was solar. That figure is not in the answers, so the post now gives 2025's answered share, 92%. (2026's share, from the table, is 91%.)

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch22.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q421, France's winter evenings.
  - T3: q431, the wait to connect.
  - T4: q425, California's curtailment.
  - T6: q424, New Zealand's summer Christmas.
  - T7: q436, the forecasts on holidays.
  - T8: q429, the largest coal mine.
  - T10: q440, the outlook to 2050.
  - T11: q432, where the LNG goes.
  - T12: q428, Denmark's wind hours.
- **Positive controls**, word for word as in rounds Y8 to Y21:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y21.

**Not sent.** `candidates.md`, Part X, will give each:
- q426 (the sun's share) and q433 (2021 on) are refused.
- q438 (no Flex Alert this year) and q439 (its years not fully alike) are for Samuel.
- q422 (Norway), q423 (Ontario), q427 (Portugal: 1 day in 2026), q430 (wind's cost), q434 (Cushing), q435 (money managers) and q437 (the LCFS credit) are for the trade or for Samuel.

**Scoring.** As in Y1 to Y21: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersX.json`, or a rounding of one. Where it is a headline, route 2 recounted it (`count_check_x.txt`: 481 figures, 0 differ; route 2 was written from the questions before route 1's code).

| Words in the batch | What the table gives |
|---|---|
| "37% more", "76 gigawatts", "60", "between 6 and 7:30", T1 | RTE eco2mix, consumption, the four half hours from 18:00 to 19:30 local of every December 2025 day: mean 65,199 MW; of July 2025: 47,444 MW (+37.4%); highest half hour December 2025 75,944 MW, July 2025 59,733 |
| "more than five years", "65 months", "the longest of any year since 1999", "38", "22", T3 | Berkeley Lab Queued Up, via the ERW's durations summary, US median months from request to operation by year of operation: 2025 65.3 (163 projects), the most of 1999 to 2025; 2015 37.85; 2008 21.5 |
| "half as much again", "5.7 billion kilowatt-hours", "51% more", "any full year since 2015", "92%", T4 | CAISO curtailed solar and wind, 1 January to 12 December 2026: 5,663,404 MWh; the same days of 2025 3,745,477 (+51.2%); all of 2025 3,765,628, the most of the full years 2015 to 2025 (the table begins May 2014); solar 92.5% of 2025's |
| "10% less power a day", "every year from 2015 to 2025", "August", T6 | EMI, New Zealand's grid demand: December 2025 108,053 MWh a day, June 2025 120,671 (-10.5%); December below June a day for a day in 11 of 11 years; the most of 2025's months, August |
| "3.9%", "3.8%", "3.2%", "the most" of four, T7 | EIA-930 day-ahead demand forecast against demand, the 13 regions, mean absolute percent miss of each region-day, July 2018 to 14 December 2026: Christmas 3.895 (98 region-days), Thanksgiving 3.769, July 4 3.646, New Year 3.583; other days 3.177 (37,158) |
| "one in every nine", "60 million", "11.7%", "513 million", "39%", "524", T8 | EIA coal production by mine, 2024 (the newest year held): North Antelope Rochelle (WY) 59,793,304 short tons of 512,540,324 (11.67%; 8.6 to 1); the ten largest 39.1%; 524 mines with production |
| "11 cases", "between 27% and 51%", "high electricity demand", T10 | EIA AEO2026 table 8, total electricity use, 2050 against 2025: +26.5% (Alternative Transportation) to +50.5% (High Electricity Demand); 2025 4,298 billion kWh; EIA names no reference case |
| "68%", "18%", "56%", "28%", "69% and 18%", "the Netherlands", T11 | EIA LNG exports by vessel by destination, re-exports out: Europe (15 countries, Turkiye and the UK among them) 68.4% of 2025, Asia and the Middle East 17.5%; January to July 2026 56.0% and 27.9%; January to July 2025 69.3% and 18.1%; the Netherlands 11.7% of 2025 |
| "575 hours", "429 hours", "47%", T12 | Energinet, DK1 and DK2: hours with wind (four sizes) at or above gross consumption, 2026 to 13 October 575; 2025 to 13 October 429 (588 of 8,760 in all of 2025); wind 47.1% of 2025's gross consumption |
| "America's grid operators", "guess", "the government does not expect", "a quiet month", "turned away", "hold back", "digs" | the editor's words (the forecast table is EIA-930's regions; AEO projections are cases, not an expectation; curtailment is CAISO's dispatch down of solar and wind) |
