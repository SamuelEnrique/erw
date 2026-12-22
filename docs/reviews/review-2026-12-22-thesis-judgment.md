# The Thesis Builder: keep mending the pipeline, or let an agent write the report?

Chain 995, 22 December 2026. For Samuel. If you read one part, read the first: it is the answer. The evidence is in
`docs/state/c995/part_a_account.md`.

## What I would do

**Stop mending the assembly. Keep the store. Let an agent with tools write each report from it, have cold readers
read it, and sell the reports that pass, beginning with LNG export terminals.**

- **The store is the asset.** Readers marked 975 of its rows right and 38 wrong. The assembly is what holds the
  score at 6: it prints true rows in fixed boxes, and its rules forbid the sums that readers call analysis.
- **An agent writing from the same store is read at 7 to 8, where the tool is read at 5 to 6.5.** Six niches of six,
  each report read alone by fresh readers, as your bar asks. Thirty such readings: every one says show, none
  finds a blocking fault, seventeen are 7, two are 7.5, eleven are 8. In chain 975's 112 readings of the tool, 7 was
  the highest score; here it is the lowest.
- **One report meets your bar, and holds it: LNG export terminals, 8 from six fresh readers of six**, each alone,
  over its last two versions. The one to read is `docs/state/c995/agent/lng_agent4.md`.
- **No course tried here reaches 8 and 8 every time.** Mending a report from its readers' lists made it more
  correct each time and did not move its score, except once.

| Niche | The tool, alone (chain 975) | An agent, one pass, alone | After one editor's pass | After a second |
|---|---|---|---|---|
| LNG export terminals | 6.5, 6.5 | 7, 8 | 7, 7 | **8, 8, 8, 8**, and 8, 8 on a fourth version |
| Wood pellets | 6, 6 | 8, 7 | 7, 7 | 7, 7 |
| Renewable diesel (second brief) | 6, 6 | 8, 7.5 | 8, 7 | 7.5, 7 |
| Home solar (second brief) | 6, 6 | 8, 7 | 7, 7 | |
| EV fast charging | 6, 6 | 7, 7 | | |
| Geothermal | 5, 5 | 7, 7 | | |

- **How to read the table.** Leave LNG's last two versions aside and a single fresh reader gives an agent-written
  report an 8 about one time in five (5 of 24), whether it has been mended or not: four reports stood at 7 and 8,
  8 and 7, 8 and 7, 8 and 7.5 before their first editor's pass and at 7 and 7, 7 and 7, 7 and 7, 8 and 7 after.
  Each new reader, with thirty searches, finds about five new things, none of them blocking. One thing blurs
  this: by the chance of this session's search allowance, the readers after a pass had far more searches than
  the readers before it (28 on average against 11), so a better report met a harder reader. LNG's six of six is
  not noise: two of those six had 26 and 21 searches.
- **Why LNG, as far as I can tell (a guess, not a finding):** its facts sit in the filings of listed companies and
  in agency tables, so an editor who reads as the next reader can find nearly all of them (its second editor added
  about 40 facts and took the year's agreements from 11 to 18). Wood pellets and home solar are markets of private
  companies, where a thirtieth search always turns up one more financing.
- **Cost.** A writer is 160,000 to 350,000 tokens, a cold reader about 200,000, an editor 140,000 to 370,000. The
  LNG report cost about two million tokens and three hours to its third version, and the same course left pellets
  at 7. The pipeline's writing calls are far cheaper a run (USD 0.77 on 14 December) and reached 6.3 after six
  runs a niche with a mend of the code between.
- **For 4 January:** the LNG report can carry ERW's name. For the other niches the choice is yours and is the first
  ruling below: sell what every cold reader would show, at 7, or hold each until it has its own 8 and 8, which
  nothing tried here can promise by a date. I would not promise a button that writes any niche.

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

**Can an agent do it without me?** Yes, and better. I had read 112 verdicts before I wrote; that is not a method.
So two agents that had seen no verdict and no earlier report were each given one written brief
(`docs/state/c995/agent_writer_brief.md`), a niche's store and the tables, and wrote a report in one pass. The
brief holds what the first six readers taught: the sections they asked for and the seven faults they found in mine.
Two fresh readers then read each beside the tool's last try, unmarked.

| | Written by an agent under the brief | The tool's last try |
|---|---|---|
| EV fast charging, two readers | 8, 7.5 | 6, 5.5 |
| LNG export terminals, two readers | 8, 8 | 6.5, 6 |
| Would forward to a partner | 4 of 4 | 0 of 4 |

Their reason is the one given for mine: "does the sums an investor would do with the facts"; "tells a partner what
a plant costs, what it earns and when the capacity arrives". The agents checked themselves with a script (every sum
redone, every source id both ways), which the pipeline's writer cannot do. They were not faultless: one reader found
a false sentence on the LNG report's first page ("No loan's margin is published", when a cited filing gives one),
and both found a column wrongly named. A cold reader is still needed before a report is shown.

**Read alone, the 8s shrink.** A score moves with what is read beside it, and your bar is a report read alone. So
fresh readers each read one agent-written report with nothing beside it: the two above, and two more niches written
the same way afterwards, the tool's lowest (geothermal) and its smallest store (wood pellets).

| Written by an agent, one pass | Beside the tool's | Alone | The tool's own, alone (chain 975) |
|---|---|---|---|
| EV fast charging | 8, 7.5 | 7, 7 | 6, 6 |
| LNG export terminals | 8, 8 | 7, 8 | 6.5, 6.5 |
| Wood pellets | not read so | 8, 7 | 6, 6 |
| Geothermal | not read so | 7, 7 | 5, 5 (its second try, an older store) |
| Mean | | 7.25 | 5.9 |

- **Eight of eight say show. None found a blocking fault.** In 112 readings the tool's best was 7; here 7 is the
  floor. Every figure the readers traced to its page stood, and the sums held (one reader redid about sixty).
- **It holds on the weak niches.** Geothermal gains two points.
- **One fault recurs in all four reports**, in three of them found by both readers: the report says the pages do
  not give something that a page it cites gives. A buyer list in a prospectus, a loan and a bond of the largest company, a
  contract's price and date, a success rate. The writer's own script cannot see it. A check that tests every "not
  given" and every "none" against the store's passages can, and it is cheap.
- **The rest is the store's search**: Tesla's share, a supply that has partly returned, Lynemouth's fuel, a
  company's first plant.

(Web search was cut off part of the way for six of the eight by this session's allowance: they had between 1 and
13 searches and read 35 to 48 pages directly. The two pellets readers had about 20 each.)

**One mending pass does not make an 8.** The two reports nearest the bar were each given to an agent as editor,
with their readers' verdicts: mend every fault named, and add a fact from outside only after opening its page. Two
new readers then read each mended report alone (`docs/state/c995/mend_brief.md`, the notes beside the reports).

| Report | Faults named, mended in full or in part | Facts added from pages opened | Alone before | Alone after |
|---|---|---|---|---|
| Wood pellets | 23, 21 | about 33 | 8, 7 | 7, 7 |
| LNG export terminals | 37, 31 | 30 | 7, 8 | 7, 7 |

- **The new readers did not find the old faults. They found new ones**, and again none that blocks. Each had 16 to
  30 searches and brought back things no earlier reader had: a July issue of the price report where the mender
  had January's; the coupon of a bond the report called unpriced; a repair time of April overtaken by the
  company's own statement of December; four to six agreements of the year the list lacks.
- **They are of one kind: the report is behind the day it is read on**, or says "not given" of what one search
  gives. A store gathered once and a writer held to it cannot see this. A reader with thirty searches always can.
- **The scale itself matters.** The readers' brief says "7 or more means SHOW" and says nothing of what an 8 is.
  Ten of these twelve fresh readers gave exactly 7: show, with a list. Each of the two 8s sat beside a 7 from the
  other reader of the same report, and neither report kept its 8 at the next reading. One 8 is within the noise.

**A second pass of another kind made one.** The next editor was told to be the next reader first
(`docs/state/c995/mend_brief2.md`): put every first-page finding against anything later from its own publisher,
find the latest issue of every dated source, read the five main companies' last ninety days, search for the deals
the year's list lacks, test every "not given" that is left, and read what each divided figure's top and bottom
include. Then mend. Two new readers read each result alone.

| Report | First version | After one pass | After the second | The second pass |
|---|---|---|---|---|
| LNG export terminals | 7, 8 | 7, 7 | **8, 8** | 368,000 tokens, 40 minutes; 26 faults named, 24 mended in full or part; about 40 facts added; the year's agreements from 11 to 18 |
| Wood pellets | 8, 7 | 7, 7 | 7, 7 | 232,000 tokens, 30 minutes; 20 named, 17 mended; about 24 facts added |

- **LNG at 8 and 8:** one reader put about 45 facts against their pages and the other read 44 pages; neither found
  a figure, a date, a status or a row wrong, or a blocking fault. What they put between it and a 9 is the writer's, and small: a published return and a spot
  fee on cited pages left unused, one key point that undercounts the owners' money against the report's own
  tables, two events outside the events list.
- **Pellets at 7 and 7, with no fact found wrong** in about 45 checked at source. Its faults moved, from missing
  facts, to stale ones, to the reasoning of three first-page findings (a delivered price set against a price at the
  port; a rise measured from a trough year; a bond that was shelved counted as priced). The market itself is thin:
  the largest seller has published nothing since December 2024, and no editor can find what is not there.
- **A doubt about the 8s, tested and removed.** This session's allowance of web searches was spent when those two
  LNG readers ran: they had 13 searches and 1, and read 22 and 44 pages directly. A reader who searches less finds
  less that is missing. So two more fresh readers read the same version when the allowance had come back, with 26
  and 21 searches: **8 and 8 again. Four fresh readers of four, each alone, give the LNG report's third version
  8**, with no blocking fault, no row wrong, and every sum they rebuilt right. What the two with fuller search
  added is small and named: a second train's start slipped to 2027 (Reuters, 30 November), two more sales in the
  year's list, November's record exports.
- **Mended once more from those four lists, and read again: 8 and 8.** A narrow fourth version
  (`docs/state/c995/agent/lng_agent4.md`: 40 faults named by the four, 33 mended, six pages added, nothing
  restructured; 212,000 tokens) went to two more fresh readers alone. Both gave 8, found no row wrong and no
  blocking fault, and one confirmed every one of 18 dated events. **Six fresh readers of six have now given this
  report 8, over two versions. The fourth version is the one to show.** What they still list is short: a first-page
  cost range that leaves two table rows out without saying so, a lenders' share that partly rests on an assumed
  cost, no freight figure.

**Written into the writer's brief, the same reading gives 7.5 to 8 in one pass.** The second brief
(`docs/state/c995/agent_writer_brief2.md`) tells the writer to draft, then be the next reader with 30 to 40
searches, then rewrite; a page the writer opens and reads may add to the store. Two niches no agent had written,
each then read alone by two fresh readers:

| Report, one pass | Tokens, minutes | Alone | The tool's own, alone (chain 975, last tries) |
|---|---|---|---|
| Home solar after the tax credit | 229,000, 32 | 8, 7 | 6, 6 |
| Renewable diesel and biodiesel | 247,000, 33 | 8, 7.5 | 6, 6 |

- Under the first brief one pass gave 7, 7, 7, 8, 8, 7, 7, 7 on four niches (mean 7.25). Under the second, 8, 7,
  8, 7.5 on two (mean 7.6). All four say show; none finds a blocking fault; about 60 and 70 figures were set
  against their sources by two of the readers and all matched.
- **It is not yet two 8s.** Each report has one reader at 8 and one below. What the lower readers name is again the
  first page's reasoning (a title resting on one month; a cost read as a part when the filing gives it as a
  change), and events of the last three weeks.
- The renewable diesel writer had 3 searches before the allowance ran out and skipped two of the six checks; it
  still drew an 8 and a 7.5.
- One rule of the readers' brief met its niche: "a trend or title about batteries or storage" is barred, and home
  solar's income now runs partly through the battery. Both readers marked one first-page title against the rule
  and neither blocked on it. The editor has been told to reword the title. Whether the rule should bend for this
  niche is yours.
- **An editor's pass on each did not bring either to 8 and 8.** Same course as before
  (`docs/state/c995/mend_brief2.md`, the two verdicts, then two new readers alone, all four with their full
  searches). Home solar: 32 faults named, 30 mended in full or part, 295,000 tokens; read 7 and 7. Renewable
  diesel: 21 named, all mended in full or part, about 48 facts added, 141,000 tokens; read 8 and 7. No reader
  found a blocking fault or a wrong row. Both home solar readers found, apart, the same financing the report lacks;
  both renewable diesel readers found the same company's distress reported in October.
- **A second editor's pass on renewable diesel did not either: 7.5 and 7** (147,000 tokens; 21 faults named, 19
  mended; both readers with 30 searches). No fact found wrong; one cell wrong in 41 rows. Both readers, apart,
  found the same two things: the requirement is owed as a share of the fuel refiners sell, so the report's fixed
  count overstates the gap by about as much as the gap; and the one arm's-length price paid for a plant in the
  period (USD 100 million for 36.5 percent) is on a page the report cites and is listed as not given. So two
  passes brought LNG to the bar and did not bring wood pellets or renewable diesel.

## What each costs for one report

| Way | Tokens for the writing, measured | Note |
|---|---|---|
| The pipeline's writing calls (4 to 7 calls) | about 73,000 to 154,000 in and 6,000 to 14,000 out, ten niches' last tries, counted at four characters a token | The paid runs of 14 December cost USD 0.77 each on average; the plan with the store is USD 1.00 |
| An agent with the store and the tables | 158,000 to 353,000, four reports (LNG 158,000; geothermal 208,000; pellets 346,000; EV 353,000), 21 to 43 minutes each, as this session counts an agent's tokens | One pass, no second try: 7 to 8 alone, mean 7.25 |
| The same under the second brief (the writer reads as the next reader before it finishes) | 229,000 and 247,000, 32 and 33 minutes | One pass: 8 and 7, 8 and 7.5 alone |
| One mending pass by an agent, from two to four verdicts | 196,000 and 204,000, 50 and 31 minutes | Did not raise the score |
| A second pass, the editor reading as the next reader first | 368,000, 232,000 and 147,000; 40, 30 and 41 minutes | LNG to 8 and 8; pellets stayed at 7 and 7; renewable diesel 7.5 and 7 |
| One cold reader with thirty searches | 172,000 to 273,000 | Thirty readers of one report each |
| **The whole course for one report: writer, two readers, editor, two readers, second editor, two readers** | **about 2.0 million each (LNG and pellets)** | Three versions; about three hours end to end when the steps run one after another |

Both ways need the store first, and its cost is the same for both. The pipeline's low price a run is not its price
a report: chain 975 ran each niche six times, with a mend of the code between, to reach 6.3.

## What I would do, in order

1. **Now, at no model spend:** an agent writes each niche from its store under the second brief
   (`docs/state/c995/agent_writer_brief2.md`): every figure from the store, a table, or a page the writer opened;
   sums marked and redone by a script; and before it finishes, the writer reads its own draft as the next reader
   will.
2. **A check of the writing, in code, kept from the pipeline:** every figure traced to a passage, a table or a
   recorded sum; page one against the body; a count against its rows; a total against the twelve months; the words
   a report may not use; and every "not given" and "none" against the store's passages. These are the faults the
   hand-written and the agent-written reports had.
3. **Two cold readers with web search before any report is shown**, each alone. One is not enough: a single 8 came
   and went four times.
4. **One editor's pass from their lists, then two new readers.** It makes the report more correct, which is worth
   having whatever the score. Stop there unless the report is one you mean to put first.
5. **Spend the pipeline's mending on the store's search**, not the assembly: latest rounds, the companies a search
   finds in a minute, the last ninety days of the main companies. This is what every reader found missing, in the
   tool's reports and in the agents'.
6. **On 4 January, sell reports, not a button.** No paid run can be tested before 1 January, and the launch audit
   already holds the tool back. The LNG report's fourth version is ready to be read by you.
7. **Rule on the bar** (the first ruling in `docs/state/c995/report.md`): "two fresh readers at 8" is met by one
   report of six. "Every cold reader shows it, no blocking fault, no fact found wrong" is met by all six. The
   readers' brief defines 7 ("7 or more means SHOW") and does not say what an 8 is; if the bar stays at 8, it
   should.

What this gives up: a fixed price near a dollar a run, and the same layout every time. What I am not sure of: why
LNG reached the bar and three others did not (my guess is above, and it is a guess); whether the six niches not
tried behave like LNG or like pellets; and how a person scores these reports, since every reader here was a model.
An agent's cost also varies more than a pipeline's: the first drafts differ by more than two to one.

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
