# Round Y11, registered before any reader answers (chain 920, session 25001, 15 December 2026)

The batch is `batch11.md`, twelve posts, from Part M's answers (`docs/state/c920/questions_m.md`, `answers/q201` to `q220`).

**The readers.** Nine fresh readers: the three personas of `docs/reviews/kill-step-2026-12-11/prompts.md` (investor, engineer, outsider), word for word with its common tail, in three draws of three. Each reads only `batch11.md`.

**The key (not shown to the readers).**
- **Candidates:**
  - T1: q204, electricity sold per resident, by state.
  - T3: q205, what homes pay for natural gas against power plants and factories.
  - T4: q207, propane shipped abroad against propane used at home.
  - T6: q208, homes' spending on natural gas, January to July.
  - T7: q211, Texas's share of US crude oil.
  - T8: q212, the bill for imported crude, against 2022.
  - T10: q214, grid batteries against pumped storage.
  - T11: q217, the share of US coal shipped abroad.
  - T12: q219, household price rises against business growth, by state.
- **Positive controls**, word for word as in rounds Y8 to Y10:
  - T2, Thanksgiving.
  - T9, the queue.
- **Negative control:** T5, eleven weeks of falling gasoline, word for word as in rounds Y8 to Y10.

**Not sent.** See `candidates.md`, Part M. In short:
- q201 (homes' December 29% above November in 2025, December higher in all 25 years): the table cannot separate lights from heat and longer nights, so the post could not answer its own question.
- q202 (Thanksgiving in Texas 5% below its four Thursdays in real time, but above them day-ahead; cheaper in 8 of 12 years): too small and split by market.
- q203, q206, q209, q210, q213, q215, q216, q218 and q220 are kept for Samuel or the trade.
- None of the twenty was refused.

**Scoring.** As in Y1 to Y10: R0 on draw 1, and R4 over three draws, with every named fault checked against the tables. The round is valid for R4 when Thanksgiving passes at least two draws and the negative control at most one. The queue is reported, not required.

**Where the figures come from.** Every figure in the candidates is a figure of `answers/answersM.json`, recounted by route 2 where it is a headline (`count_check_m.txt`, 200 figures, 0 differ), or a rounding of one. Some words are the editor's, not the tables'.

| Words in the batch | What the table gives |
|---|---|
| "electricity sold in California ... for each resident", T1 | EIA-861M retail sales, all sectors, 2025, MWh, over the Census Bureau's county population estimates (vintage 2025, 1 July 2025) summed to the state; CA 6.17, US 11.94 (sum of the 50 states and DC), ND 37.88, ND over CA 6.13 |
| "less ... than people in any other state" | CA ranks 51 of 51 (states and DC) on all sectors; on homes alone (residential sales) 50 of 51, Hawaii last |
| "paid ... for a thousand cubic feet of natural gas", T3 | EIA natural gas prices, US, residential (PRS), electric power (PEU), industrial (PIN), USD per Mcf, the mean of the monthly prices January to July 2026, not weighted by volume; monthly ratio of homes' to power plants' price from 1.33 (January) to 7.60 (July) |
| "propane", T4 | EIA propane and propylene (EPLLPA): exports to all destinations (Z00) and US product supplied, thousand barrels, January to July of each year 2017 to 2026 |
| "spent about $47 billion on natural gas", T6 | each month, EIA's residential gas price (USD per Mcf) times residential consumption (MMcf, times 1,000), January to July; rank 1 of 26 years (2001 to 2026), before inflation; volume -7.3%, price per Mcf +11% against 2025 |
| "For electricity the same homes paid $162 billion" | EIA-861M residential sales times the residential average price, January to July 2026 (as q183) |
| "Texas pumped 42% of America's crude oil", T7 | EIA crude oil field production, thousand barrels, January to July 2026: Texas 1,220,902 of the US 2,917,106; New Mexico 16.9%; federal offshore Gulf of Mexico (R3FM) 14.7%; Alaska (MCRFPAK) 3.0%, and 16.6% in 2001 |
| "buys crude oil abroad ... at what refiners paid for imported crude", T8 | EIA crude imports into the US, all countries and grades, thousand barrels a month, times EIA's monthly average acquisition cost of imported crude to US refiners (R1300), January to July; an estimate of the bill; 1,330,315 thousand barrels in 2026 (6.28 million a day over 212 days), 1,341,292 in 2022 |
| "grid batteries can now deliver 56 gigawatts", T10 | EIA-860M of October 2026, operating generators (status OP), nameplate MW: batteries 56,264 (1,146 units), pumped-storage hydro 21,931 (145 units, first run 1927 to 2002) |
| "passed them in 2024" | the batteries still operating, added up by the year each first ran, first exceed pumped storage's total in 2024 |
| "155 gigawatt-hours" | EIA-860M energy capacity of the 1,144 operating batteries that carry one, MWh |
| "coal ... shipped abroad", T11 | EIA International Energy Statistics, United States, coal (product 7), exports over production, short tons; 2024 the newest year held; metallurgical coal (product 130) 52% of exports |
| "household electricity prices", T12 | EIA-861M residential average price by state, the mean of the months January to September, 2021 and 2026, before inflation; the group figures are plain means over the ten states |
| "businesses' electricity use" | EIA-861M commercial-sector retail sales, January to September; the table does not single out any kind of business |
| the ten states, T12 | most growth: NE, WY, OR, ND, VA, OH, OK, AZ, GA, SC; least: DC, MA, ME, DE, RI, MI, MD, CT, HI, IL; rank correlation over the 51, -0.37 |
