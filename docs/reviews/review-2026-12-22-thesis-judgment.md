# The Thesis Builder: keep mending the pipeline, or let an agent write the report?

Chain 995, 22 December 2026. For Samuel. One page; the evidence is in `docs/state/c995/part_a_account.md`.

## What I would do

**Stop mending the assembly. Keep the store. Let an agent with tools write the report from it, and check what it
writes.** The store is the asset: readers marked 975 of its rows right and 38 wrong. The assembly is what holds the
score at 6: it prints true rows in fixed boxes, and its rules forbid the sums that readers call analysis. The same
store, written from by hand, scored a point and a half higher with the same kind of reader, and all six readers
forwarded it. It is still not two readers at 8. The rest of the distance is in the store's search, not in the
writing.

## A. Why it stays at 6

- **Six tries bought 1.6 points and then stopped.** 112 readings: mean 4.67 at the first try, 6.30 at the sixth,
  none at 8. A reading found 14.7 faults at try 1 and 12.2 at try 6. By try 6, 73% of faults were of a kind already
  named in an earlier try.
- **The facts are no longer the trouble.** In each niche's last try 62% of faults are of composition (a misreading,
  a repeat, a contradiction between sections, no synthesis) and 35% of the store.
- **What readers still ask for cannot be put in a row.** Economics of one unit (32% of their wants), size (19%), a
  map by position (17%), a comparison (11%).

**The experiment.** I wrote the renewable gas and the uranium reports by hand from the same store and tables, every
figure from one or the other. Three fresh readers each, the tool's last try beside it, unmarked, order by chance,
about thirty web searches a reader.

| | Hand-written | The tool's last try |
|---|---|---|
| Renewable gas, three readers | 7.5, 7, 7.5 | 6, 5, 6 |
| Uranium, three readers | 7.5, 8, 7 | 6, 6, 5.5 |
| Would forward to a partner | 6 of 6 | 0 of 6 |

Their reason, five times in nearly the same words: "it does the sums a partner would otherwise have to do alone".

**What the hand-written report does that the tool's cannot, and the rule that forbids it** (thirteen lines in the
evidence file; the five that matter):

1. It opens with a page of findings. The tool's schema has no field for one, and "say a fact once" forbids it.
2. It works out what a unit earns, what the fleet pays, what is missing by 2028. The tool's rule is "every number
   must be written exactly as the cited source gives it", and its check cuts any sentence with a number no source
   holds. That one rule, written to stop invented figures, also stops arithmetic. It accounts for five of the
   thirteen lines.
3. It says what the market is worth to its buyers. "Never write a market size."
4. It reads a series over its whole length and picks the series that decide the argument. The tool draws the last
   240 values of each listed series, writes one trend a series, and may not state a number from the list.
5. It arranges companies by their place in the chain. The tool prints one row a company in no order, and "never
   ranks".

**What the hand-written reports got wrong**, none of it a false fact: a first-page claim stronger than its section,
a count that differs from its table, a total that takes in money from before the year, the words "the store" eleven
times. Each is a thing a script or a second reader finds. **What neither can mend:** both reports of each pair miss
the same rounds and the same companies, which every reader found with thirty searches. That is the store's search.

**Can an agent do it without me?** The test is running as this is written (11:50 UTC): two agents that have seen no verdict are
writing an LNG and an EV charging report from the store under a brief. This paragraph is filled when they end.

## What each costs for one report

| Way | Tokens for the writing, measured | Note |
|---|---|---|
| The pipeline's writing calls (4 to 7 calls) | about 73,000 to 154,000 in and 6,000 to 14,000 out, ten niches' last tries, counted at four characters a token | The paid runs of 14 December cost USD 0.77 each on average; the plan with the store is USD 1.00 |
| An agent with the store and the tables | being measured (see above) | One pass. No second try was needed to reach a 7 |
| One cold reader with thirty searches, as a gate | about 110,000 | Half of the 209,000 to 231,000 a reader used for a pair |

Both ways need the store first, and its cost is the same for both. The pipeline's low price a run is not its price
a report: chain 975 ran each niche six times, with a mend of the code between, to reach 6.3.

## What I would do, in order

1. **Now, at no model spend:** an agent writes each of the twelve niches from its store under one brief
   (`docs/state/c995/agent_writer_brief.md`), with one hard rule, every figure from the store or a table, sums
   marked and redone by a script.
2. **A check of the writing, in code, kept from the pipeline:** every figure traced to a passage, a table or a
   recorded sum; page one against the body; a count against its rows; a total against the twelve months; the words
   a report may not use. These are the faults the hand-written reports had.
3. **One cold reader with web search before any report is shown.** What it finds missing goes back into the store,
   not into the prose.
4. **Spend the mending on the store's search**: latest rounds, the companies a search finds in a minute, deal
   prices of earlier years. This is what stands between 7.5 and 8 in every verdict.
5. **On 4 January, sell reports, not a button.** A report on a niche whose store is built and whose cold reader
   said 8 can be sold that day. A box that writes any niche in minutes cannot be promised by then: no paid run can
   be tested before 1 January, and the launch audit already holds the tool back.

What this gives up: a fixed price near a dollar a run, and the same layout every time. What I am not sure of: one
reading of six reached 8, and three readers are three opinions; a score moves a point with what is read beside it.

## B. The investor's five minutes

Six reads: an early-stage climate partner, a growth infrastructure investor and an analyst who builds market maps,
each on the tool's best report (renewable gas) and three more of the same kinds on the hand-written one. One
question: would you forward this to your partner? No web. Files: `docs/state/c995/investors/`.

| | The tool's report | The hand-written report |
|---|---|---|
| Early-stage partner | No | Yes, with a note: "read the first page only" |
| Growth infrastructure investor | To the vice president, not the partner | Yes, to the partner: "the best short statement I have seen of why we passed in 2024" |
| Market-map analyst | "As source material, not as a map" | Yes, to the co-head: "fresher than anything we ship", but "a brief with a company list attached, not a map" |

**What they do first** (all six, in the first ten seconds): look under the title for who wrote it, a firm, and a
summary. None is there. "ERW" is not explained. Then they look for a first page. On the tool's report there is
none, so they skim the definitions and go to the company table.

**Where they stop.** All three readers of the tool's report stopped at the same line: the seventh row of the
company table, a list of four holding companies and their percentages; two of them gave the time, between minute
four and minute five, and said they never reached Timing, its best section. The readers of the hand-written report read page one whole and stopped later, each
where the report left their own business: the debt table (the seed investor), "What is a plant worth?" (the growth
investor), "A count of all US RNG plants ... No page read gives one" (the analyst).

**What a paid market map has that this lacks, ranked by how many of the six asked:**

1. **A view** (6 of 6): what the writer thinks happens next, a size and a forecast. The tool forbids it; the
   hand-written report sets facts against each other and stops there.
2. **An author and a house** (6): a name, what ERW is, a method, an analyst to call.
3. **A picture** (6): drawn charts and one page with the companies in boxes by segment, "the thing that actually
   gets forwarded". A line that begins "Chart:" and a list of values read as a dump.
4. **Valuation marks** (6): priced deals of earlier years, dollars per unit of yearly capacity, multiples.
5. **What a plant costs to build** (5): capital cost per unit of capacity and returns by kind of plant. The
   hand-written report's table of what a unit earns was the thing most praised, and they asked for this beside it.
6. **The asset base in one unit** (4, both growth investors and both analysts): every plant with owner, capacity
   and start date, totals and shares, so that companies can be ranked.
7. **Prices forward** (3): assessed daily prices and forward quotes, which are a price agency's product and not
   ours to match.
8. **For the seed investor** (2 of 2): the young technology companies, their rounds and who led them. Both reports
   are written for a buyer of plants.

What they said this has that the paid product lacks: it is of this week, every line has its source, the sums are
shown and hold, and "it says what it does not know". Five named a price: from USD 500 to 1,000 a report (the seed
investor, hand-written) to USD 1,500 to 4,000 an issue (the growth investor, with items 4 and 6 added).
