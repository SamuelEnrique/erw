# Round Y13, registered before any reader answers (chain 920, session 25001, 16 December 2026, 00:44 UTC)

The batch is `batch13.md`, twelve posts, from Part O's answers (`docs/state/c920/questions_o.md`, `answers/q241` to `q260`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch13.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q258, how many of the country's power plants are solar farms.
  - T3: q260, the capacity switched on since 2021 against the capacity 50 years old.
  - T4: q251, Hawaii's oil, 2016 against 2026.
  - T6: q256, the largest plant by size against the largest by electricity made.
  - T7: q245, the years the household price of electricity fell.
  - T8: q254, the states that made no electricity from coal.
  - T10: q242, homes' natural gas, January against July.
  - T11: q246, the dearest and cheapest utilities.
  - T12: q248, gasoline in 2026 against 2019.
- **Positive controls**, word for word as in rounds Y8 to Y12:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y12.

**Not sent.** In short (`candidates.md`, Part O, will give each):
- q241 was refused by name: no table holds weekly gasoline sold.
- q243 answers how many homes buy gas at all, not how they heat (the heating fuel by state is not held); a post would be read as heating.
- q253 (the sun beat coal in 20 of the 50 states and DC) is the same story as q254 from the other side; one was sent.
- q244, q247, q249, q250, q252, q255, q257 and q259 are kept for Samuel or the trade.

**Scoring.** As in Y1 to Y12: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersO.json`, recounted by route 2 where it is a headline (`count_check_o.txt`, 118 figures, 0 differ), or a rounding of one. Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "power plants ... running in October 2026", T1 | EIA-860M of October 2026 (its 2026-10 edition), generators in operation (status OP) in the 50 states and DC, 1 MW and up; a plant is one EIA plant number with at least one such generator: 14,340 |
| "solar farms", "gas plants" | each plant classed by the kind of generator holding most of its nameplate MW (on a tie, the kind that is not storage): solar 7,598 (52.98%), natural gas 1,907; solar 13.63% of the 1,395,178 MW, gas 41.17% |
| "switched on in 2021 or later", T3 | the same generators by the year each began operating: 2021 to October 2026, 270,862 MW (19.41%); 1976 or before, 273,520 MW (19.60%); solar 46.6% of the new, storage (all of it batteries) 20.2%, wind 18.3%, gas 13.6% |
| "the electricity from Hawaii's power plants", T4 | EIA-923 net generation by state and source, all sectors, January to September: Hawaii petroleum 75.81% of all sources in 2026, 67.36% in 2016; coal 15.02% in 2016, no row in 2026; US petroleum 0.56%; oil's MWh +6.5% |
| "Counting rooftop panels too, the sun" | EIA's estimate of small-scale solar added to all sources: sun (utility-scale and small-scale) 24.61% in 2026, 8.16% in 2016; oil with rooftops counted 63.5% and 62.4% |
| "holds 6,809 megawatts", T6 | EIA-860M of October 2026, Grand Coulee's generators in operation, nameplate MW summed (conventional hydro and pumped storage units); next Vogtle 4,658, West County Energy Center 4,263 |
| "the plant that made the most", "enough for ... homes" | EIA-923 annual net generation by plant, all fuels, 2024 (the newest full year held): Vogtle 33,871,811 MWh, Palo Verde 32,388,118; the average home's 2024 use, EIA-861M residential sales over customers, 10.36 MWh: 3.27 million |
| "the household price fell", T7 | EIA-861M residential price, US, each whole year 2001 to 2025, the months weighted by sales, dollars of each year (no price index held): falls in 2002, 2016 and 2018; 2018 12.869 against 12.887 cents (-0.14%); 2025 17.24; January to September 2026 18.19 |
| "made no electricity from coal", T8 | EIA-923 net generation from all coal, January to September of 2010 and 2026, each state and DC: no row in any month (DC, HI, OR, VT in 2026) or zero in every month; 2010: DC, RI, VT; US coal 15.08% and 44.86% of all sources |
| "American homes burn ... natural gas", T10 | EIA natural gas delivered to residential consumers, US, MMcf: January 2026 974,032, July 2026 110,798 (8.79 times); 2025, January 21.4% of the year; per home over EIA's 73.7 million residential gas consumers of 2024 (the newest count held): 13.2 and 1.5 thousand cubic feet |
| "homes paid", "the cheapest large utility", T11 | EIA-861, 2025, utilities selling bundled service to at least 100,000 homes in a state (176), retail power marketers, community choice aggregators and behind-the-meter sellers left out: residential revenue over residential sales; SDG&E 45.77, SMUD 18.93, Magic Valley Electric Coop 10.51 cents |
| "Americans ... used ... gasoline", T12 | EIA product supplied of finished motor gasoline, US, thousand barrels a day, the mean of January to July: 2026 8,766, 2019 9,311 (-5.85%), 2020 7,910; the most of 2017 to 2026, 2018 |
| "younger than you might think", "depends on which company sells it", "still buy less" | the editor's words |
