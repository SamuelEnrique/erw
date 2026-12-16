# Twenty more year-end questions (Part S), written before any table was opened for them (chain 920, session 25001)

Energy Research Warehouse (ERW), chain 920, lab-desktop window 3, 16 December 2026. Written from about 03:38 UTC. The brief says to do the next twenty questions "the same way" and to go on until the window is stopped.

No table of `warehouse/output` has been opened for these twenty. What is already known from the first 320 questions, listed so that it is not taken for new reading:
- the tables those questions read, and what they hold (Parts H to R);
- the retail electricity tables hold each state's sales, revenue, accounts and price by sector and month to September 2026; the utility-level table holds each utility's homes, sales and revenue for 2025, with its ownership (q246, q289, q309);
- the reliability table holds hours without power by utility (q110, q317);
- the generator inventory (EIA-860M) holds each unit's status, start date and planned start or close date (Parts K, P, Q and R);
- `eia930_daily_demand` holds the lower 48 and 13 regions by day; the EIA-930 tables also hold power by fuel and region by hour (q227, q302);
- the product supplied table holds each oil product by month (q107, q126, q319); the international tables hold each country's electricity by source and its oil and gas (q116, q314 to q316);
- the answer builder refuses any table whose ERW verdict in `docs/licenses.md` is not public.

Before these were written, the list of q1 to q320 was read in full (`runs/c920/all_q_titles.txt`, the bold line of each), so that none repeats one already asked.

| New | Nearest earlier | How it differs |
|---|---|---|
| q321 | q41 (the first hard cold) and q127 (last winter's busiest day) | asks for the biggest jump from one day to the next, all year |
| q322 | q127 and q299 (2026's busiest day, a summer day) | asks whether last winter's busiest day was the busiest winter day held |
| q323 | q16 (the sun against coal over the year) and q253 (by state) | asks on how many days |
| q324 | q125 and q271 (gasoline) | asks for every oil product together, against every year held |
| q325 | none | asphalt, by month |
| q326 and q327 | q110 (hours without power, by state) and q317 (by utility) | ask how much comes from big storms, and how many times the power goes out |
| q328 | q289 and q309 (co-ops' price and bill) and q317 | asks whether co-op homes lose power for longer |
| q329 | q287 (the largest utility) | asks how many there are, and how small the smallest |
| q330 | q66 (each state's homes' use) | asks it by utility |
| q331 | q87 (factories' price) and q184 (businesses' use) | asks for factories' use in 2026 |
| q332 | q206 (where the country's gas goes) | asks what the pipelines burn |
| q333 | q69 and q242 (homes' gas, January against July) | asks for all the country's gas, winter against summer, and how that changed |
| q334 | q191 and q252 (nuclear's share by state) | asks it by country |
| q335 | q117 (the US's share of the world's oil pumped) | asks who burns the most |
| q336 | q116, q140 and q239 (the US against China, per person) | asks whose use grew most |
| q337 | q14 (this year's rise), q88 and q245 (the years it fell) | asks whether 2026's rise is the largest held |
| q338 | q53 (reactors switched off) and q172 (old capacity) | asks how much capacity stands idle on standby or out of service |
| q339 | q150 (winter against summer price) | asks whether the price jumps in January, when new rates start |
| q340 | q188 (the quietest day of the week) | asks whether the weekday and weekend gap has narrowed since 2019 |

The lessons of rounds Y1 to Y16 are kept in view:
- A reader outside energy stops for a record, a sum of money from their own life, or a belief they hold.
- A race between two measures must hold from more than one start year (rounds Y10 and Y16).
- A price set against another must be weighted alike (round Y11).
- Two bills set side by side must be of the same group of homes, or say plainly that they are not (round Y15).
- Every reader asks why: a finding whose cause the tables cannot give must say what they do give (rounds Y15 and Y16).
- A count is not a share: a number that grows with the population must be set against the population (round Y16).
- A comparison is with the whole record the table holds, not a cut of the editor's (round Y16).

As before, each question is in the words of a curious person outside energy, at the turn of the year. Under each are three things:
- who asks it;
- the comparison from the reader's own world;
- the belief it could move.

A question the tables cannot answer is refused by name in its answer; none is dropped here. No model was called.

## BR. The year's jumps and records

321. **What was the biggest jump in the lower 48's electricity use from one day to the next in 2026, and when was it?** Who: someone who felt a cold front come through. Against: the average day-to-day change. Belief: that the grid's load changes slowly, day by day.
322. **Was last winter's busiest day the busiest winter day the lower 48 has had?** Who: someone who reads that summer is when the grid is stretched. Against: every winter held, and the summer peak. Belief: that winter demand is flat and only summer sets records.
323. **On how many days of 2026 did the sun make more electricity than coal across the lower 48, against 2025?** Who: someone who reads that coal is coming back. Against: 2025. Belief: that coal still beats solar on most days.
324. **Did Americans burn more oil in 2026 than in any year before?** Who: someone who drives an electric car. Against: every year held, the peak among them. Belief: that the country's oil use is falling.
325. **Does road work stop in winter: how much less asphalt does the country use in December than in summer?** Who: someone stuck behind summer road works. Against: the busiest month. Belief: that roads are paved all year.

## BS. When the power goes out

326. **Of the hours a home spends without power in a year, how many come from big storms?** Who: someone whose power went out in an ice storm. Against: the hours on ordinary days. Belief: that most outages are storms.
327. **How many times a year does the average customer's power go out, state by state?** Who: someone who resets the clock on the stove. Against: the US. Belief: that the power goes out about the same everywhere.
328. **Do homes of a co-op spend longer without power than homes of investor-owned utilities?** Who: someone at the end of a long rural line. Against: investor-owned utilities in the same states. Belief: that rural co-op lines go down more.

## BT. Who sells the power, and who buys it

329. **How many different companies sell electricity to American homes, and how many of them serve fewer than 1,000 homes?** Who: someone who thinks of one big utility for each state. Against: the largest. Belief: that a few giants sell all the power.
330. **Which utility's homes use the most electricity each, and which the least?** Who: someone with a big house in the South. Against: the US. Belief: that use follows the weather and nothing else.
331. **Did American factories buy more electricity in 2026 than in 2025, and in which states most?** Who: someone who reads about factories coming home. Against: 2025, and homes and businesses. Belief: that new factories are pushing up the country's power use.
332. **How much natural gas do the pipelines burn just to move the country's gas?** Who: someone who sees a pipeline compressor station by the road. Against: what homes burn. Belief: that gas travels for free.
333. **Does the country now burn more natural gas in summer than in winter, and has that changed since 2010?** Who: someone who thinks of gas as a heating fuel. Against: 2010. Belief: that gas is a winter fuel.

## BU. The world at the turn of the year

334. **Which country gets the largest share of its electricity from nuclear plants, and is it still France?** Who: someone who reads that France runs on nuclear. Against: the US. Belief: that France leads on nuclear.
335. **Does the US burn more oil than any other country, and how close is China?** Who: someone who reads about China's cars. Against: China and the next users. Belief: that China now burns the most oil.
336. **Whose electricity use has grown most since 2015: the US, China or India?** Who: someone who reads that data centers are swallowing America's power. Against: 2015. Belief: that the US is where electricity use is growing.

## BV. Prices and plants at the turn of the year

337. **Is 2026's rise in what homes pay for a kilowatt-hour the largest of any year held?** Who: someone opening a bill that went up again. Against: every year since 2001. Belief: that prices have never risen like this.
338. **How much of the country's power plant capacity stands idle, on standby or out of service?** Who: someone who reads that the grid is short of power plants. Against: all the capacity running. Belief: that every plant built is running.
339. **Does the price homes pay for a kilowatt-hour jump in January, when new rates start?** Who: someone who got a letter about a new rate from 1 January. Against: the other months' changes. Belief: that prices go up with the new year.
340. **Has working from home narrowed the gap between weekdays and weekends on the grid since 2019?** Who: someone who has worked from home since 2020. Against: 2019. Belief: that the working week no longer shows on the grid.
