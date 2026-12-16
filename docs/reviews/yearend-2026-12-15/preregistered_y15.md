# Round Y15, registered before any reader answers (chain 920, session 25001, 16 December 2026, 02:22 UTC)

The batch is `batch15.md`: twelve posts from Part Q's answers (`docs/state/c920/questions_q.md`, `answers/q281` to `q300`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch15.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q282, the new capacity still due in November and December 2026.
  - T3: q285, grid batteries for each resident, by state.
  - T4: q290, January's gas bill against January's electricity bill.
  - T6: q296, Texas's share of the country's electricity.
  - T7: q297, the states where a business pays more than a home (none).
  - T8: q299, 2026's busiest day against 2025's.
  - T10: q281, the capacity set to close in December 2026.
  - T11: q300, the first working day after New Year.
  - T12: q289, co-ops and town utilities against investor-owned utilities.
- **Positive controls**, word for word as in rounds Y8 to Y14:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y14.

**Not sent.** In short (`candidates.md`, Part Q, will give each):
- q293 repeats q89 and q106 (West Coast gasoline), found after the questions were committed.
- q292 (commercial crude against the emergency reserve) is the reserve of rounds Y8 and Y9 again.
- q283 (January 2027's plants) leads with the offshore wind farm of Y14's T10.
- q298 (a home's electricity CO2) describes a state by its own plants, not the power it buys: Vermont's 0.0 tons would mislead.
- q284, q286, q287, q288, q291, q294 and q295 are kept for Samuel or the trade.

**Scoring.** As in Y1 to Y14: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersQ.json`, or a rounding of one. Where it is a headline, route 2 recounted it (`count_check_q.txt`: 161 figures, 0 differ). Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "47.0 gigawatts ... switched on", "Another 31.4 gigawatts", "31.1 of it is under construction", "solar panels (20.0) and batteries (7.9)", "40%", T1 | EIA-860M of October 2026. Operating sheet, units that began operating January to October 2026: 47,033 MW in 656 units. Planned sheet, planned operation date November or December 2026: 31,431 MW in 414 units; status under construction 31,109 MW; solar photovoltaic 20,034, batteries 7,892. 31.4 over 47.0 plus 31.4: 40.1% (with the 0.4 GW whose planned month had passed, 40.4%) |
| "902 watts for each resident", "711", "641", "618", "413", "165", "19.6 and 16.3 gigawatts", "Nine states and DC", T3 | EIA-860M of October 2026, technology Batteries, status OP, nameplate MW by state, times a million over the Census Bureau's population estimate of 1 July 2025 (sum of counties). AZ 902.1, NM 710.5, NV 641.0, TX 618.3 (19,605 MW), CA 413.3 (16,267 MW); US 56,264 MW over 341.8 million, 164.6. None running: DC, DE, KS, KY, LA, MO, MT, ND, TN, WY |
| "$184", "$175", "24 states and DC", "$402", "$223", "$144", "$170", T4 | January 2026. Gas: EIA residential deliveries (MMcf times 1,000) times the residential price (USD per Mcf) over 2024's residential gas customers (the newest year held). Electricity: EIA-861M residential sales over accounts times the price. US $184.45 and $175.10; MA $402.14 and $223.37; TX $144.07 and $170.27. Gas larger in 25 of 48 areas with figures (47 states and DC; FL, LA and NM lack a January gas figure): AK, AR, CT, DC, DE, GA, IL, KS, MA, ME, MI, MN, MO, NC, NE, NH, NJ, NY, OH, PA, RI, UT, VA, VT, WI |
| "13.6%", "9.3%", "6.1%", "5.6%", "11.5%", "4.6%", "14.0%", T6 | EIA net generation by state, all sources, 2025: TX 600,981,980 MWh of 4,425,028,526, 13.58%; FL 6.06%, PA 5.55%, CA 4.64% (fourth). January to September 2026: TX 13.95%. Census population of 1 July 2025: TX 9.28%, CA 11.51% |
| "In all 50 states and DC", "17.2", "13.4", "30.4", "23.1", T7 | EIA-861M, 2025, residential and commercial prices, each state's months weighted by its sales, cents per kWh. Commercial above residential in 0 of 51. US 17.24 and 13.37; MA 30.41 and 23.10, the widest gap |
| "2 July, used 15.29 million", "29 July 2025, at 15.35 million", "0.4%", "2021, 2022, 2024 and 2025", T8 | EIA-930 daily demand, US48, Eastern-time days, MWh, 2019-01-01 to 2026-12-13. 2026's highest: 2026-07-02, 15,289,292. 2025's: 2025-07-29, 15,349,589 (-0.39%). Each year's highest above every earlier year's held: 2021 (14,192,700), 2022, 2024, 2025 |
| "3.9 gigawatts at 10 plants", "coal (2.6 gigawatts) and gas (1.3)", "2.2 gigawatts closed", "17%", "twice an even share", T10 | EIA-860M of October 2026, operating units with a planned retirement date in December 2026: 3,894 MW, 15 units, 10 plants; subbituminous coal 1,608, bituminous coal 951, natural gas 1,333. Retired sheet, retirement date in 2026: 2,234 MW in 56 units. The table of all retirements (vintage 2026-08), each year 2012 to 2025: December's share of the year's retired MW, median 17.4% (an even month 8.3%) |
| "a median 8% more", "5% less", "1% more", "10% less", "Friday 2 January", T11 | EIA-930 daily demand, US48. First working day: 2 January, or the Monday after if it falls on a weekend. Ordinary January weekday: the mean of the weekdays 8 to 31 January, Martin Luther King Day left out. Medians 2019 to 2026: +8.08% and -5.48%. 2026: +0.97% and -9.76% |
| "14.1 cents", "14.1", "17.8", "29 of the 43 states", "0.7 cents", "35 of the 39", T12 | EIA-861, 2025, residential, bundled service (part A), revenue over sales: co-ops 14.10, municipal 14.09, investor-owned 17.78 cents. States with both a co-op and an investor-owned utility: 43; co-op lower in 29; median of the 43 states' gaps (co-op minus investor-owned) -0.72 cents. Of the 43, 39 also have a municipal utility; lower than investor-owned in 35 |
| "pile up", "slowly", "can be bigger", "the usual month" | the editor's words |
