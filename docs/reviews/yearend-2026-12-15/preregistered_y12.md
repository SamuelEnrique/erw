# Round Y12, registered before any reader answers (chain 920, session 25001, 15 December 2026, 23:55 UTC)

The batch is `batch12.md`, twelve posts, from Part N's answers (`docs/state/c920/questions_n.md`, `answers/q221` to `q240`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch12.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q240, the month of the year new solar farms are switched on.
  - T3: q233, gas shipped abroad by sea against all homes' gas.
  - T4: q221, a year's household electricity bill, the South against New England.
  - T6: q226, Christmas Eve against Christmas Day on the grid.
  - T7: q227, coal on last winter's coldest day.
  - T8: q232, where imported crude oil comes from.
  - T10: q235, electricity sold for each American since 2001.
  - T11: q238, power plants' CO2 for each American.
  - T12: q225, the wholesale part of a Texas home's price.
- **Positive controls**, word for word as in rounds Y8 to Y11:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y11.

**Not sent.** See `candidates.md`, Part N. In short:
- q223 (gas 3.4 times cheaper than electricity per unit of energy bought): the tables hold no efficiency of furnaces or heat pumps, so a post could not say which heats a home for less; a reader would take it as the cost of heating.
- q229 (winter months no dirtier than summer ones in any of 2019 to 2025, 363 against 365 kg a MWh in 2025): a near tie, no finding a stranger would stop for.
- q222, q224, q228, q230, q231, q234, q236 and q237 are kept for Samuel or the trade.
- q239 was refused by name: no table holds any country's population.

**Scoring.** As in Y1 to Y11: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersN.json`, recounted by route 2 where it is a headline (`count_check_n.txt`, 127 figures, 0 differ), or a rounding of one. Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "solar capacity that began running", T1 | EIA-860M of October 2026, operating solar generators (utility-scale, 1 MW and up; rooftop panels not in it), nameplate MW by the month each began operating, 2023 to 2025: December 18,993 of 80,704 MW (23.5%), November 11.1%; December the top month in each year (38.1%, 18.4%, 19.2%); a unit since retired is not counted |
| "an even month's share (8%)" | one twelfth, 8.3% |
| "shipped ... abroad by sea, as liquefied natural gas", T3 | EIA, liquefied US natural gas exports (N9133US2), MMcf as gas, 2025: 5,508,984; natural gas delivered to residential consumers, US, 2025: 4,842,571 MMcf; ratio 1.14 (2024: 0.995, 2016: 0.043); 2025 the first year of 2016 to 2025 above 1 |
| "A kilowatt-hour cost ... homes", T4 | EIA-861M residential sales, customers and average price, the twelve months of 2025; the price over the year is sales times price over sales; the bill is sales times price over the mean of the months' customers (an account, most of them homes), before taxes EIA does not count |
| "the South", "New England" | the Census Bureau's South (DE, MD, DC, VA, WV, NC, SC, GA, FL, KY, TN, AL, MS, AR, LA, OK, TX); CT, ME, MA, NH, RI, VT; South 13.1 MWh a home, New England 7.4 |
| "the lower 48 states used", T6 | EIA-930 daily demand of EIA's US48, MWh over EIA's Eastern day; the ordinary December day is the median of 1 to 23 December 2025; Eve above Day in 2019, 2021, 2022, 2023, 2024 and 2025, not 2020 |
| "last winter's coldest day", T7 | the most heating degree days in NOAA CPC's population-weighted CONUS figure, 1 December 2025 to 28 February 2026: 25 January 2026, 41; the ordinary day is the median of the 90 (9 and 22 February 2026, 26) |
| "coal made 22% of the lower 48's electricity" | EIA-930 hourly net generation by fuel, 12 of its 13 lower-48 regions (the Carolinas have no rows on 25 January), summed over Eastern days: coal 22.06% against 17.56%; coal MWh +47.3%, all MWh +17.3% on the mean of the two ordinary days; gas 41.4% against 36.7% |
| "crude oil America imports", T8 | EIA US crude oil imports by country of origin, thousand barrels a day, January to September; shares of the sum of the months' rates; "Persian Gulf" is EIA's own group; Canada 63.5%, Persian Gulf 6.9%, Saudi Arabia 4.0%; 2001: Gulf 28.3%, Canada 14.4%; 6,321 thousand barrels a day |
| "sells ... electricity for each American", T10 | EIA-861M retail sales, all sectors and residential, US, the twelve months of each year, over EIA SEDS's resident population (including the armed forces); 2024 the newest year with a population held: 11.69 against 11.91 MWh (-1.8%), peak 12.50 in 2007; total +17.1%, population +19.3%; homes 4.36 against 4.22 (+3.4%) |
| "power plants put out ... CO2 for each American", T11 | EIA state electricity profiles, US power plants' CO2, all fuels, metric tons, 1990 to 2024, over EIA SEDS's resident population: 4.52 tons in 2024, 8.76 in 2000 (the most), -48.4%; 1,537,073,000 and 2,470,834,000 tons; population 340.0 million and 282.2 million |
| "Texas homes paid", T12 | EIA-861M Texas residential average price weighted by Texas homes' monthly sales, January to September: 160.1 USD per MWh in 2026; the whole state, about a tenth of it outside ERCOT |
| "wholesale power on ERCOT's grid ... weighted by demand" | ERCOT's real-time hub average (HB_BUSAVG), each day's mean, weighted by ERCOT's daily demand (EIA-930, ERCO): 33.0 USD per MWh in 2026; share 20.6% (2025: 21.2%, 2024: 18.7%) |
| "The rest pays for wires, retailers and charges" | the editor's words: the tables do not divide the rest of the price |
