# Round Y14, registered before any reader answers (chain 920, session 25001, 16 December 2026, 01:48 UTC)

The batch is `batch14.md`: twelve posts from Part P's answers (`docs/state/c920/questions_p.md`, `answers/q261` to `q280`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch14.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q267, the months in which a home's electricity bill passed $200.
  - T3: q263, the most gas drawn from storage in one week.
  - T4: q261, the week between Christmas and New Year against the quietest week.
  - T6: q266, the states where homes pay more than 20 cents a kWh.
  - T7: q268 with q270, electricity's share of what homes spend on energy.
  - T8: q276, the states that run most on natural gas.
  - T10: q277, the largest plant planned for 2027.
  - T11: q279, batteries planned for 2027 against those running.
  - T12: q280, the states where one kind of plant makes more than half.
- **Positive controls**, word for word as in rounds Y8 to Y13:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y13.

**Not sent.** In short (`candidates.md`, Part P, will give each):
- q273 was refused by name: no table holds the ethanol blended into gasoline.
- q264 (the windiest day) covers only the 151 days of 2026 on which every region reported every hour, so a windier day may be missing.
- q262 (New Year's Eve against Christmas Eve) goes both ways: 3 of 7 years, and the weather decides it (Christmas Eve 2022, -30%).
- q269 is item 10 of the review page again, with whole years.
- q272 is q137 again, for crude oil alone.
- q265, q271, q274, q275 and q278 are kept for Samuel or the trade.

**Scoring.** As in Y1 to Y13: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersP.json`, or a rounding of one. Where it is a headline, route 2 recounted it (`count_check_p.txt`: 162 figures, 0 differ). Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "the average American home paid $202 for a month of electricity", T1 | EIA-861M, residential, US: July 2025's sales over its customers (MWh an account) times its average price (USD/MWh, which carries the fixed charges spread over the kWh): $202.10. The average account, not any one home |
| "In 25 states ... passed $200", "New Jersey's July", "34 states and DC", "$212" | The same, each state and DC: 25 states have at least one month of 2025 over $200 (64 state-months; DC not among them). Highest: New Jersey, July, $287.53. January to September 2026: 35 (DC among them; 34 states and DC). US July 2026: $212.43 |
| "fell by 359 billion cubic feet", T3 | EIA weekly working gas in underground storage, lower 48, Bcf; a week's change from the week before. Weeks to 2018-01-05 (3,126 to 2,767) and 2026-01-30: -359 each, the largest of the weeks held (from 2010). Median winter week (weeks ending December to February): -129.5 |
| "11.2 million megawatt-hours a day", T4 | EIA-930 daily demand, US48, Eastern-time days, MWh. 25 to 31 December 2025: 11,235,290 a day. 2025's average day: 11,776,186 (-4.6%). Quietest seven days, 14 to 20 April: 10,166,276 (+10.5%). The quietest week began in April in 2019, 2020, 2021, 2023, 2024 and 2025, and in October in 2022 |
| "12 states and DC paid more than 20 cents", T6 | EIA-861M, residential, each year's months weighted by sales, cents per kWh. 2025: AK, CA, CT, DC, HI, MA, ME, MI, NH, NJ, NY, RI, VT. 2020: AK, CA, CT, HI, MA, RI. January to September 2026: the 2025 list with MD and PA (MD 2025 19.53) |
| "electricity took 73%", T7 | EIA SEDS, residential expenditures, 2024 (the newest year held): electricity 73.3%, natural gas 19.1%, petroleum products 7.1% of the total (wood the rest). Florida 96.2%, Vermont 48.9%. No state's gas spending above its electricity spending in 2024; the nearest, Utah, 67% |
| "gas made 88% of Rhode Island's electricity", T8 | EIA net generation by state and fuel, utility-scale plants, 2025: natural gas over all sources. RI 88.3%, DE 86.1%, MA 78.8%; TX 48.3%, 15th of 50 states and DC; US 40.9% |
| "Coastal Virginia Offshore Wind ... 2,640 megawatts, under construction", T10 | EIA-860M of October 2026, the Planned sheet: units with a planned operation date in 2027, summed by plant. CVOW 2,640 MW, status U (under construction). Sunstone Solar, OR, 2,400 MW, batteries and solar, status L. Kingston, TN, 1,831 MW, gas combined cycle and combustion turbine, status P |
| "27.4 gigawatts of batteries in 2027", T11 | The same, technology Batteries: 27,392 MW in 226 units planned for 2027, 15,687 MW of it in statuses U, V and TS. Running (status OP): 56,264 MW (48.7%). Began operating January to October 2026: 13,099 MW. 2027 by state: TX 9,580, CA 4,152 |
| "made more than half in 12 states and DC", T12 | EIA net generation by state and fuel, 2025, the leading fuel's share of all sources: over 50% in 25 of 50 states and DC. Gas: AK, CT, DC, DE, FL, LA, MA, MS, NV, OH, PA, RI, VA. Coal: KY, MO, ND, WV, WY. Nuclear: IL, NH, SC. Wind: IA, SD. Oil: HI. Hydro: WA. US: gas 40.9% |
| "has spread", "not the quietest", "not Texas" | the editor's words |
