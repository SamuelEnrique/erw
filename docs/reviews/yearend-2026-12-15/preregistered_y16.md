# Round Y16, registered before any reader answers (chain 920, session 25001, 16 December 2026, 03:07 UTC)

The batch is `batch16.md`: twelve posts from Part R's answers (`docs/state/c920/questions_r.md`, `answers/q301` to `q320`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch16.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q301, the shortest day against the longest.
  - T3: q319, jet fuel in December against the other months.
  - T4: q318, each home's electricity against 2010.
  - T6: q306, the number of homes buying natural gas.
  - T7: q305, New England's oil in January 2026.
  - T8: q310, gas power plants planned for 2027 to 2030 against those switched on from 2021 to 2026.
  - T10: q315, the US against Russia in natural gas.
  - T11: q320, small solar panels against what homes buy, by state.
  - T12: q309, the co-op home's bill against its price.
- **Positive controls**, word for word as in rounds Y8 to Y15:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y15.

**Not sent.** In short (`candidates.md`, Part R, will give each):
- q302 (the sun on last winter's coldest days) and q312 (Texas's batteries against its coal) are for the trade.
- q303 answers by the day a question asked by the hour.
- q304 (summer's cooling degree days) holds three summers only.
- q307, q308, q311, q313, q314, q316 and q317 are kept for Samuel or the trade; q308 is Part Q's homes-against-businesses again, for gas.

**Scoring.** As in Y1 to Y15: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersR.json`, or a rounding of one. Where it is a headline, route 2 recounted it (`count_check_r.txt`: 120 figures, 0 differ). Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "12.17 million", "12.94 million", "6% less", "6 of the 7 years from 2019", "3% above the year's average day", T1 | EIA-930 daily demand, US48, Eastern-time days, MWh. Mean of 15 to 21 December 2025: 12,166,431; of 15 to 21 June 2025: 12,941,058 (-5.99%). December week below June week in 6 of 7 years 2019 to 2025 (median -5.99%). 2025's mean day 11,776,186: the December week +3.31% |
| "1.73 million barrels", "7% less than in July (1.87 million)", "about the same as the year's average month", "8 of 9 years", "January 2020", T3 | EIA, US product supplied of kerosene-type jet fuel, thousand barrels a day. December 2025 1,729; July 2025 1,867 (-7.39%); 2025's average month 1,736.2 (-0.41%). Busiest month each year 2017 to 2025: June, August, July, January (2020), August, June, June, July, July |
| "10.5 megawatt-hours", "9% less", "11.5", "46 states and DC", "Maine, Montana, New Hampshire and Vermont", "5% more", T4 | EIA-861M residential sales over the year's average accounts. US 2010 11.50 MWh, 2025 10.49 (-8.77%). Per home lower in 47 of 51 (46 states and DC); higher in ME, MT, NH, VT. All homes' sales +5.08% |
| "73.7 million homes", "9.7% more than in 2014", "6.5 million more", "every year since 2005", "Mississippi, Hawaii and West Virginia", "+59%", T6 | EIA, residential natural gas consumers. US 2024 73,719,064; 2014 67,196,751 (+9.71%, +6,522,313). The US count rose in every year 2005 to 2024. Fell 2014 to 2024 in MS (-3.45%), HI (-1.0%), WV (-0.6%); ME +58.9% |
| "11%", "0.37%", "January and February 2026", "48%", T7 | EIA monthly net generation by state (EIA-923), CT, MA, ME, NH, RI and VT summed. January 2026: oil (PET) 1,154,290 MWh of 10,512,578, 10.98%; natural gas 47.58%. Median month of 2025: 0.366%. Highest months since January 2024: 2026-01 (10.98%), 2026-02 (9.01%), 2025-01 (5.16%) |
| "64.3 gigawatts", "37.0 gigawatts", "9.7 gigawatts ... under construction", "19.4 gigawatts", T8 | EIA-860M of October 2026, energy source natural gas, nameplate MW. Operating units that began 2021 to 2026: 37,040. Planned units with a planned start in 2027 to 2030: 64,324 (2027 10,743; 2028 19,699; 2029 15,748; 2030 18,134); status under construction 9,708. Texas 19,434 |
| "37.8 trillion cubic feet", "a quarter of the world's", "1.67 times Russia's 22.7 trillion", "In 2005 Russia produced more", "Iran and China", T10 | EIA International Energy Statistics, dry natural gas production, billion cubic feet, 2024: US 37,766.6, Russia 22,673.5, world 148,969.6 (US 25.4%); then Iran, China. 2005: US 18,050.6, Russia 21,224.3 |
| "59%", "40%", "28%", "6.1%", "eleven states and DC", T11 | EIA small-scale solar generation by state (DPV), 2025, over EIA-861M residential sales, 2025. HI 59.19%, CA 40.42%, ME 27.94%, US 6.13% (93.0 million MWh). Above 10%: 12 (HI, CA, ME, MA, NV, DC, AZ, CT, NJ, NM, VT, CO: eleven states and DC) |
| "14.1 cents", "17.8", "13.5 megawatt-hours", "9.8", "$159", "$146", "30 of the 43 states", T12 | EIA-861, 2025, residential, bundled service (part A), co-ops and investor-owned utilities. Revenue over sales: 14.10 and 17.78 cents. Sales over customers: 13.55 and 9.83 MWh. Revenue over customers over 12: $159.23 and $145.62. States with both: 43; co-op bill larger in 30 |
| "is not the day", "do not make", "are not leaving", "no longer small", "more ... than it has built in years" | the editor's words |

