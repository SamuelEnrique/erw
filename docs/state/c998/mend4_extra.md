# Beside `agent/aipower/mend4.md`: the editor's plan for version 4, the last (chain 998, session 42048)

Nine strangers have now read three versions and each gave 6.5, always for new reasons. The sums hold, the sources hold. What is asked for is not more facts but a clearer case, today's facts in the right place, and less to wade through. Version 4 is a rebuild of the argument on the same evidence, not a mend of sentences.
Where this file and the course's task differ, this file holds. No advice, no firm backed, no em dash.

## 1. The argument, in one line

**A plant beside a datacenter is a bet on the day the grid arrives: what the delay costs until then, who has to bear it, and what the plant is worth on that day.** Everything in the report answers one of the three questions, and the first page says so.

1. **What the delay costs, and for how long.** The landlord with no tenant: rent is only put off. The seller of computing with chips bought: time is lost. (Section 3.2 of version 3, kept, but one case in the table and the dear case in annex A.)
2. **Who bears it.** One clause in the lease decides: does the landlord's deadline move when the utility is late? `p4_leases` brings the clauses. Where it moves, the late grid is the tenant's loss and the tenant is the buyer of speed; where it does not, the landlord is.
3. **What the plant is worth when the grid comes.** The new figure, and the hinge. From `headline_sums.py` (last lines), for a landlord, months from the order: 25 to 50 if nothing comes back; 23 to 44 if a fifth does; **19 to 35 if half does**; 15 to 25 if four fifths do. What is known of that worth is thin and wide apart: `p4_leases` and the store (ReflowX's asking prices, USD 246 to 304 a kilowatt for sets of 1993 to 2020 and USD 1.50 to 1.64 million a megawatt for one in Europe; Fermi's USD 18 million for 116 MW of old turbines before repair).
   So the sum turns on a price nobody publishes. That is the thesis' hardest point, and it joins the open problem of used machines (section 8) to the first page.

**Title**, to be fitted to what the gatherers bring: "A gas plant beside an AI datacenter is a bet on the day the grid arrives: with nothing left of its value then, rent alone needs the grid two to four years away; with half left, a year and a half to three". Shorter if it can be, one reading, no "only".

## 2. The first page: six findings, not eight

1. The three questions and the sum, with **one** range for each: nothing back, half back. Oncor's median beside them.
2. The seller of computing: lost or put off. In a professional's words: revenue, adjusted EBITDA, adjusted operating income (after depreciation). No "wear of the chips".
3. The clause: how many of the leases read move the deadline, and what is owed where it does not move.
4. What a megawatt costs under a signed contract: Williams' fixed payments for Socrates South, beside the engine sum and Texas industry's price, each called what it is. The owner's returns in one sentence, the sample **with and without** its option years.
5. Texas: what may change, and that for the 98 loads needing no study the grid may come first. Two sentences.
6. What runs today, and what federal statistics do not show: EIA's list of November 2026 has no new gas unit in the counties of the largest sites (worded by EIA's own reporting rule, from `p4_running`). Promised against delivered in one sentence.
The open problems and the crowded ones go to one line under the findings.

## 3. The sections

- **2. What runs today** (new, from `p4_running`): one table by site, megawatts, machine, state (running, being built, permitted, planned), by whose word; then what EIA shows and does not. It replaces "Three campuses to watch", annex H's part on the same and COLOSSUS II's row under "how long power took" (that row measures computing, not power: out). xAI's temporary turbines, the suit and the agreed removal are told here, facts only.
- **3. The sum** (3.1 price ladder; 3.2 the three questions; 3.3 a megawatt-hour, with a second line at the prices the report's own contracts pay, USD 1,400 to 1,510 a kilowatt, and Socrates South's contract price; 3.4 returns, the option told both ways).
- **4. Who bears a late grid** (new, from `p4_leases`): the clauses, the tenants' rights, the insurance that exists and what it does not pay for.
- **5. The contracts** as in version 3 with Solaris' third contract, Neo and Socrates the Younger added; the lease of Fermi and TensorWave that ended after three months, told whole with the hyperscaler's letter of intent and its sum. "No tenant signed" never stands without it.
- **6. What can be ordered, and when it runs** (from `p4_orders`): one table for a buyer of 500 MW to 2 GW: machine, makers and their latest slot, days from order to full running **as signed orders show**, largest plant (Frontier and GW Ranch in their right places, by the best page there is), permit route, cost. "Small machines in about a year" is for small sites; the large orders say two to three years. The promises table follows, unchanged but for new words.
- **7. Texas**, half as long: the calendar, the 30 minutes, the permits with their medians (one table), the pause, the suit. Section 10 of version 3 folds in here.
- **8. The startups**, ordered by **how far each has got** and not by name (`p4_ladder.json`): runs at a datacenter; runs elsewhere; sold; reserved; prototype; plan. The rung and the paying customer are columns. A round the press tells and the firm does not: "a later round, by the press" in place of a dash, no sum. This is the judgement the seed reader asked for, made of facts: the report says how far each has got and names nobody to back.
  One paragraph under it: what the ladder shows (how many run at a datacenter, how many name a paying customer).
- **9. Seven problems**: with Marsh's and any other cover; used machines first, since the thesis turns on it.
- **10. The capital**: one paragraph and the twenty-one rounds counted again if a round is added; the press's later rounds told beside the count without a sum ("the count leaves out ...").
- **11. For and against, 12. what is not known and the dates**: as in version 3, brought into line with the three questions. GW Ranch's customer is told as whoever bears it tells.
- **Annexes**: A the sums (the note on logarithms once); B investors in three or more only, the rest in the data file; C the reactors in one short table; D founders, people, founded, raised, place, for all; E state laws; F permits by plant; references.

## 4. Length and words

Body 7,500 words or fewer, the whole 10,500 or fewer. Cut hard: annex B's second list, annex C's prose, the dear case out of every table but annex A, brackets inside ranges, notes repeated under tables ("The clocks start in different places").
Use a professional's terms once explained: EBITDA, depreciation, behind the meter. No sentence that needs two readings. No heading that claims more than its text. No figure without what it is: signed, filed, asked, sampled, targeted, permitted, running.

## 5. What stays as it is

The contract table with what leaving costs; promised against delivered; the Texas dates and the 30 minutes; every sum with its working; the form of section 8 (who names the problem, who sells today, what would argue against a company). Readers of all three seats named these as the strong parts.

## 6. Socrates South's price: two measures, both told

`mwh_sums.py` (last lines) gives the fixed payments a megawatt-hour on both measures of the plant: the 200 MW the state approved, and half of the 556 MW Williams files for the two plants. The report prints both, says that the filing does not give this plant's megawatts by itself, that the payments cover the pipeline too, and that fuel comes on top.
It never sets one of them alone beside the engine sum. The 556 MW and the 200 MW never stand in two tables without a word on why they differ. Socrates the Younger the same: what the state approved, and what the filing says.

## 7. What the gatherers found, and what it does to the argument (13:26 UTC)

- **The clause** (`fills/p4_leases.md`, tables 1 and 2; only cells marked right may be used). In terms, the landlord's date moves for a late utility on one campus (SB Energy's PORTS-Pike, one form of lease) and does not on another (Milam). In four more the utility is not named, only force majeure. The rest do not tell, or black it out. So: **who bears a late grid is mostly not public, and where it is, the same landlord signed it both ways.**
  Never "leases say"; always how many were read, and that filed leases are not a sample of all leases.
- **The worth.** Whoever **owns** the plant keeps what is left; whoever **rents** it gets nothing back and owes 50 to 100 percent of the revenue left if he leaves (Solaris). The finding on the plant's worth therefore holds for an owner only. Say so in the finding itself.
  What the pages bear: one plant cut short left about 0.78 of its book value; used or resold turbines cost Solaris about USD 0.8 to 1.7 million a megawatt, machines alone, which is about 40 to 85 percent of the store's sample cost of a whole plant, before taking down and moving, which no page prices. These are prices of a year in which makers are sold out. No owner states a value at the end.
  So the row "half back" is a case, not a forecast, and the report says which facts stand above and below it.
- **What runs** (`p4_running`): few plants are shown running as a datacenter's main power, by an owner's own word or a filing. Say "shown running on the pages read", never "only these run". EIA's monthly list of November 2026 lacks Socrates South, which its owner's filing says is in service: that is the finding, and it is about the list, not about the plant. EIA's instructions could not be read, so why it is missing is not told.
- **The ladder** (`agent/aipower/ladder.md`): rungs marked right only. Head the section with the count.
- **Press facts to tell plainly, paper and month, no figure:** the permit board upheld Southaven's permit in November; the pause at Monarch; Frontier's permit; Mainspring's later round. Everything else in the `p4_*_press.md` files only where a sentence needs it.
- **The one signed price** (all marked): in March 2024 New Fortress sold 14 used mobile turbines where they stood, with their water plants, switchgear, pipes and stocks, to Puerto Rico's power authority for USD 306.6 million, about USD 0.75 million a megawatt at the contract's own ratings (410 MW): 38 percent of the sample cost of a new plant. `headline_sums.py` (last line) gives the wait at that price: 20 to 39 months from the order.
  Lead the finding with **nothing back, and that price**; "half back" goes to annex A with the other shares. Why it is not a market price: one public buyer in need, federal money for most of it, no move to pay, prices of 2024. And what the buyer got: by August 2026, 4 of the 14 ran and 8 were in forced outage, the energy bureau writes. `fills/p4_leases.md` still tells the price on both counts (0.75 and 0.88): the store's words hold.
