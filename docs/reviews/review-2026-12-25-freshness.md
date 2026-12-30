# Is every public table level with its publisher?: review for Samuel, 25 December 2026

**193 of our 566 public tables were behind their publishers, and for 188 of them the reason is the same: a session built the table once, mostly in October, and nothing asked its publisher again.** Only five had a broken feed. **On 26 December 182 of them are level.** Nine are stopped by a rule, one series has ended, and Texas's December file is still to come.

The tables behind the labs test's five questions are among them: state gas production, state crude production and power plants' fuel stocks stopped at July 2026, and Lakes Mead and Powell at 22 October.

| | Tables |
|---|---|
| Behind: no schedule of ours asked often enough | 188 |
| Behind: our feed was broken | 5 |
| Level, though the publisher itself is late | 22 |
| Level with their inputs, which are behind | 13 |
| Level | 302 |
| Not asked that day: a rule we keep, or a server that was down | 27 |
| Could not tell | 9 |

Another 50 tables are held for a license and were not judged. Six helpers read the publishers' own pages and files, terms and robots files first.

## The worst, and where they stand now

| Table | We held to | The publisher had | Why |
|---|---|---|---|
| Shale gas reserves (EIA) | 2021 | 2024 | Broken: EIA's data interface stopped there, its report goes on |
| CO2 by state (EIA) | 2022 | 2024 | Broken: the same |
| Drilling rigs and wells (EIA) | February 2026 | October 2026 | Broken: the same |
| Toxic releases by energy plants (EPA) | 2023 | 2025 | Never asked again |
| Suriname's power | 2023 | 2025 | Never asked again |
| Data centers' revenue (Census) | end of 2024 | third quarter of 2026 | Never asked again |
| Where coal is shipped (EIA) | end of 2024 | second quarter of 2026 | Never asked again |
| Prices on California's alert days | August 2025 | October 2026 | Never asked again |
| Solar projects and contract prices (Berkeley Lab, three tables) | 2025 edition | 2026 edition | Never asked again |
| Plants' fuel and fuel deliveries by month (EIA-923) | December 2025 | October 2026 | Never asked again |
| Yearly tables of EIA, Eurostat, Canada, Austria, Luxembourg and the U.K. | 2024 | 2025 | Never asked again |

## What was wrong

- **No schedule asked.** Some 340 public tables were on no clock at all.
- **For many, asking again would not have helped.** A second run read the file saved in October and reported success. About 97 readers also named one edition's file, or a last year.
- **Five publishers had moved a page or a file:** the Nuclear Regulatory Commission, the Energy Department's LNG list, NOAA's climate files, the Census survey and Berkeley Lab.
- **Our own list of certificate authorities was short.** We thought some hosts had stopped answering. We were the ones who could not read them.
- **EIA stopped four of its data interfaces** while its reports went on. Three tables now read the reports. The fourth, dry gas reserves, stays at 2021: the report gives 2024 alone, so there is no year in both to prove the two agree.
- **EIA renamed a heading** in its fuel receipts, and one field was landing in a second column.

42 connectors and derived scripts are mended, with 154 new tests. The refresh brought 181 newer tables, about a million rows more than before.

## What keeps it from happening again

- **A list of every publisher's rhythm:** `warehouse/metadata/rhythms.csv`, one line a table, with who asks and when the publisher was last read.
- **A nightly step** on the data machine asks for whatever is due, for an hour at most, the furthest behind first. A new copy replaces the held one only if it is no thinner, no shorter and passes the validator. The first take showed one fault in the step itself: it called a night without a table of the live set a failure. That is mended. It also showed one page file that no schedule built: each grid's capacity, on two pages in review, still drew August. The night now keeps it level.
- **The health gate fails when a table is behind by more than its rhythm allows:** 4 days for a daily table, 7 for a weekly one, 31 for a monthly one, 45 for the rest. A closed gate stops no page and no run. It tells the next session to mend before it builds.

On 25 December, before anything was taken, the gate named 105 tables. Left alone, it would have named 209 on 4 January. After the refresh of 26 December it names six.

**One allowance is a judgment.** California's queue file is rewritten daily and we ask on Mondays, so I let it stand a week.

## Still behind, and why

Six tables still close the gate, and the nightly step asks for all six:

| Table | Why |
|---|---|
| Five on Europe's hourly power (Belgium, central Europe, Italy, Portugal, the southeast) | The German server they come from, Energy-Charts, answers "unavailable", even for its robots file |
| Texas oil and gas production by county | The Railroad Commission posts one file a month, and December's was due on the 26th |

These stand still by a rule or a clock, and do not close the gate:

- **26 tables a rule stops.** ERCOT's closed list is the largest group (ruling 1 below). The others are hosts that bar robots, one license that waits for an answer, and four of our own steps that cost model money.
- **Dry gas reserves** stay at 2021.
- **California's and SPP's queues** are asked again on Monday, 28 December.

**These will close the gate later unless someone looks.** Seventeen European tables name their next edition by hand: Czechia's in January, Austria's monthly table in March, nine U.K. tables at the end of July. 22 tables can only be checked by a person reading the publisher's page. The gate closes on 20 of them on 26 March 2027 if nobody has.

## Findings whose figures move

I recomputed all 183 written findings that rest on a refreshed table. 162 hold. **21 move by more than their own tolerance. None of the 21 has been posted.** The largest:

| Draft | Was | Now |
|---|---|---|
| Nebraska, power plants' gas price against the city gate, 2025 | 2.34 | 1.23 USD |
| West Virginia, the same, 2024 | -3.20 | -3.98 USD |
| Data centers' revenue, 2024 | 374.9 | 395.1 billion USD |
| China's oil use, 2024 | 16,371 | 16,948 thousand barrels a day |
| China and world totals of EIA's yearly tables, and three CO2 shares | | small moves, listed in `docs/state/progress_c970.md` |

**Three of chain 1006's twenty findings, which wait for your yes, need a new figure first:**

- **No. 1:** homes burned 4.77 trillion cubic feet of gas in 2025, not 4.84. "13% more" becomes 15%.
- **No. 2:** China added 4,287 billion kilowatt-hours, not 4,375. The U.S. made 4,393, so "about as much" holds.
- **No. 14:** "$45 billion against $103 billion" becomes $46 billion against $104 billion. The 44 cents stands.

No. 9 (Irish homes) moves by 0.2%, too little to change a word.

## For your ruling

1. **An ERCOT key?** It is free, and only you can register. Nine tables stand still without it: the four summer peaks, reserve prices and quantities, and what batteries bid. Recommended: yes.
2. **The daily step `ercot_storage_dam`.** You approved it in session 116, and it still asks the list you closed in November. It has written nothing since 21 November and takes 15 minutes of every run. Recommended: stop it until there is a key.
3. **Highway motor fuel (FHWA).** Its old address is gone. The new one bars every robot, and the old host still answers a side door. Recommended: do not use the side door; ask FHWA.
4. **ERCOT's price premium by node.** November 2026 lacks the repeated hour of the clock change, and our rule would drop the whole month. Recommended: keep the month and note the missing hour.
5. **Berkeley Lab's solar contracts.** The price is part of each contract's id, so every edition renames all of them. Recommended: take the price out of the id before the site opens.
6. **Tracking the Sun, 2026 edition.** Berkeley Lab now puts it on Google Drive, which bars machines from the download. We hold the 2024 edition. Recommended: you download it once (https://bit.ly/trackingthesun2026) and I read the file.

## What I decided without you

- **I took the publishers' revisions as they are.** EIA restated CO2 by state back to 1970, our table's first year, by up to 0.5% for the country and 2.7% for industry. The Federal Reserve's utility output now counts 2022 as 100. The archive keeps the older figures.
- **Four tables stay still because they cost model money:** two on news attention, one on friction, and the readings of federal rules.
- **I thinned eleven finished work folders** on the data machine under your ruling of 17 December, to make room. Nothing was deleted, and one command a folder brings them back (`docs/state/progress_c970.md`).
- **The Texas production dump is 3.5 GB a month.** It is on the list. The nightly step starts nothing new when the drive has under 6 GB free.
