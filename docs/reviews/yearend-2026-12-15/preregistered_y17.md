# Round Y17, registered before any reader answers (chain 920, session 25001, 16 December 2026, 03:53 UTC)

The batch is `batch17.md`: twelve posts from Part S's answers (`docs/state/c920/questions_s.md`, `answers/q321` to `q340`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch17.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q339, the home price from December to January.
  - T3: q328, co-op customers' hours without power.
  - T4: q324, the country's oil use against its record year.
  - T6: q326, the hours without power that fall on major event days.
  - T7: q325, asphalt in December against August.
  - T8: q335, the US against China in oil use.
  - T10: q337, 2026's rise in the home price against every year held.
  - T11: q330, the electricity each home buys, by utility.
  - T12: q327, outages per customer, by state.
- **Positive controls**, word for word as in rounds Y8 to Y16:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y16.

**Not sent.** In short (`candidates.md`, Part S, will give each):
- q321 (the biggest day-to-day jump) is a Sunday to a Monday: the week as much as the weather.
- q322 (last winter's busiest day, rank 2 of 7) and q338 (idle capacity, 1.9%) are for the trade.
- q323 (the sun never beat coal on a whole day) counts only the days every region holds in full (151 of 2026's, 285 of 2025's) and big solar farms only: for the trade, with that said.
- q329 (companies selling to homes) is a floor, EIA's imputed small utilities not held.
- q331 (factories +0.4%, Oregon +30%) cannot say which buyers are new.
- q332 is refused in part. q333 (summer's gas 74% of winter's), q334 (France still first in nuclear), q336 (China's growth) and q340 (the weekend gap, not steady from year to year: 6.9% in 2019, 5.0% in 2024, 5.8% in 2025) are kept for Samuel or the trade.

**Scoring.** As in Y1 to Y16: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersS.json`, or a rounding of one. Where it is a headline, route 2 recounted it (`count_check_s.txt`: 87 figures, 0 differ). Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "8 of the last 25 years", "fell 0.7%", "February to May, about 2% a month", T1 | EIA-861M, US residential price, each month 2001-01 to 2026-09. December to January change rose in 8 of 25 Januaries 2002 to 2026; median -0.70%. Medians: February +1.78%, March +2.31%, April +1.92%, May +2.06%; into December -3.44% |
| "5.8 hours", "4.4 hours", "2.7 against 2.1", "25 of the 37 states", "40.8 hours against 8.3", T3 | EIA-861 reliability, 2025, IEEE SAIDI weighted by customers. Co-ops 5.79 h with major event days, 2.69 without; investor-owned 4.41 and 2.08. States with both: 37; co-op longer in 25. MI co-ops 40.81 h, investor-owned 8.29 |
| "20.74 million barrels a day", "0.3% less than in 2005", "since 1973", "20.80 million", "to within 0.1%", T4 | EIA International Energy Statistics, US consumption of petroleum and other liquids, thousand barrels a day, 1973 to 2025: 2005 20,802.2 (the most), 2025 20,736.1 (-0.32%). Product supplied (MTTUPUS1), January to July: 2026 20,619.6, 2025 20,628.0 (-0.04%) |
| "4.5 hours", "2.4 of those hours (53%)", "2.1 hours", "84%", T6 | EIA-861 reliability, 2025, IEEE SAIDI weighted by customers, utilities reporting both (736): with major event days 4.48 h, without 2.09; the difference 2.39 h, 53.3%. NE 84.1% |
| "224 thousand", "56% less", "506 thousand", "211 thousand", T7 | EIA product supplied of asphalt and road oil (MAPUPUS1), 2017 to 2025, each calendar month's barrels over its days: December 223.7, August 506.2 (-55.8%), January 210.7 |
| "20.5 million", "a fifth of the world's", "1.25 times China's 16.4 million", "three times", T8 | EIA International Energy Statistics, consumption of petroleum and other liquids, 2024: US 20,463.7, China 16,370.5 (1.250); US 19.86% of the countries' sum. 2005: 2.98 times |
| "18.19 cents", "6.1% more", "17.14 cents", "second-largest ... in cents", "in percent the fourth, after 2006, 2022 and 2023", T10 | EIA-861M, US residential price weighted by residential sales. January to September 2026 18.186 cents; same months of 2025 17.139 (+6.11%, +1.047 cents). Yearly rises 2002 to 2025: in cents 2022 +1.381 is the only one larger; in percent 2006 +10.11%, 2022 +10.11%, 2023 +6.38% |
| "27,600", "3,600", "4,500", "923 utilities with at least 10,000 homes", "10,400", "almost eight times", T11 | EIA-861, 2025, residential, bundled service: sales over customers by utility and state, at least 10,000 homes (923). Douglas County PUD (WA) 27.59 MWh, Bear Valley Electric Service (CA) 3.57, Consolidated Edison (NY) 4.48; all 923 10.43; top over bottom 7.73 |
| "1.3 times", "3.5", "3.1", "3.0", "0.3", "0.8", T12 | EIA-861 reliability, 2025, IEEE SAIFI with major event days, weighted by customers: US 1.34; HI 3.45, WV 3.08, AK 3.02, DC 0.32, FL 0.84 |
| "sit in the dark longer", "about as much oil as ever", "a bad day for the whole grid", "mostly big storms", "really do stop", "China has not caught up", "pricier again" | the editor's words |
