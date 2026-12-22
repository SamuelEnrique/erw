# Part A: why the Thesis Builder stays at 6, and what a hand-written report does that the tool's cannot

Chain 995, 22 December 2026. Internal. The page for Samuel is `docs/reviews/review-2026-12-22-thesis-judgment.md`;
this is the evidence under it.

## 1. What 112 verdicts say

Twelve agents of this session read chain 975's 112 verdicts into one file a niche (`docs/state/c995/tally/`, brief
`docs/state/c995/tally_brief.md`); `docs/state/c995/tally_count.py` counts them (`tally_count.out`). The classes
are mine, and each fault was put in one class by an agent, so a count is good to a few points and no better.

| | Try 1 | Try 2 | Try 3 | Try 4 | Try 5 | Try 6 |
|---|---|---|---|---|---|---|
| Mean score | 4.67 | 5.17 | 5.83 | 5.98 | 6.11 | 6.30 |
| Faults a reading | 14.7 | 12.8 | 13.0 | 12.0 | 11.9 | 12.2 |
| Share of faults that repeat an earlier try's | 0% | 11% | 43% | 57% | 70% | 73% |

- 112 readings: lowest 4, highest 7, mean 5.79. Eleven at 7. None at 8.
- The score rose 1.6 points in six tries; the number of faults a reading barely moved. Each mend was matched by a
  new find.
- By try 6 nearly three faults in four were repeats of a kind already named.
- The rows are right. In each niche's last try the readers marked 975 company and capital rows right, 38 wrong and
  76 not verifiable: 3.5% wrong.
- The faults moved from the store to the writing. Tries 1 to 3: 48% of faults were of the store (a wrong fact, a
  fact left on a cited page, a fact missing from outside) and 49% of composition (a misreading, a contradiction, a
  repetition, stilted prose, structure, no synthesis, a chart). In each niche's last try: 35% store, 62% composition.
- What a principal still wanted, in the readers' own last lines (342 wants): economics 32%, size 19%, a map by
  position 17%, a missing fact 14%, a comparison 11%. Four in five are things no row can hold: they are sums and
  arrangements.

So after six tries the tool makes a dossier in which nearly every row is true, and a reader gives a true dossier a 6.

## 2. The experiment

From the same checked store and the same ERW tables I wrote two reports by hand, with every figure from the store or
a table and none of the tool's assembly rules: `docs/state/c995/hand/rng_hand.md` and
`docs/state/c995/hand/uranium_hand.md`. Each went to three fresh readers beside the tool's last try, as two unmarked
files in an order drawn by chance, under chain 975's reader brief (`docs/state/c995/blind_brief.md`; the blind
copies and which letter is which: `docs/state/c995/blind/`, key below). Each reader searched the web about thirty
times and wrote three files (`docs/state/c995/verdicts/`).

| Niche | Reader | Read first | Hand-written | The tool's last try |
|---|---|---|---|---|
| Renewable gas | 1 | tool | 7.5, show | 6, not yet |
| Renewable gas | 2 | hand | 7, show | 5, not yet |
| Renewable gas | 3 | tool | 7.5, show | 6, not yet |
| Uranium | 1 | hand | 7.5, show | 6, not yet |
| Uranium | 2 | tool | 8, show | 6, not yet |
| Uranium | 3 | hand | 7, show | 5.5, not yet |
| Mean | | | 7.4 | 5.8 |

Key: `rng_x` hand, `rng_y` tool; `uranium_x` tool, `uranium_y` hand.

What to take from the table, and what not to.

- All six readers forwarded the hand-written report and not the tool's. The gap is about a point and a half, the
  same size as six tries of mending bought.
- One reading of six reached 8, "a low 8". Samuel's bar is two readers at 8. A hand-written report from this store
  is a 7 to 7.5, not yet an 8.
- The tool's two reports had scored 7 and 7 (renewable gas) and 6 and 7 (uranium) with chain 975's readers, read
  alone. Beside a better report they scored 5 to 6. Part of that is contrast: a reader who has just seen the sum
  done marks its absence. A score is not an absolute.
- The author of the hand-written reports had read the verdicts first and knew what readers wanted. Section 5 tests
  whether a fresh agent with a brief does as well.

The one reason each reader gave, in their words:

- "It shows a partner how the money in this market is made, and the other leaves him to work it out from the same
  facts."
- "It puts the facts together, where the other lists the same facts and leaves the reader to do it."
- "It says what the market is and proves it from figures a reader can redo."
- "It does the sums a partner would otherwise have to do alone." (twice, in nearly the same words)
- "It works the facts into the sums a partner would do."

## 3. Line by line: what the hand-written report does, and the rule of the tool that forbids it

The tool's rules are quoted from its own prompt (the rule paragraph of `01_structure-scope-trends-timing.md`, whose
sentences are numbered here from 0, and the system text above it) and from `warehouse/thesis/run.py`.

| # | What the hand-written report does | The words that show it | What the tool does in that place | The rule or mechanism that forbids it |
|---|---|---|---|---|
| 1 | Opens with a page of findings, each setting one fact against another | "Buyers pay yesterday's prices; the market quotes today's" (uranium, finding 2) | Opens on "Scope and definitions". No section says what the report found. All three investors of part B stopped before the tool's best section | The schema has no field for a finding or a summary. Rule 10: "Say a fact once, in the place it belongs; do not repeat a sentence across places" |
| 2 | Works out what a unit earns and costs | Landfill "about 33" against dairy "about 99" per MMBtu; break-even RIN "about USD 1.11" | The same inputs are spread over Timing and the company rows | System text: "Every number must be written exactly as the cited source gives it." `run.py` line 5552: a sentence "holding a number no source holds" is cut |
| 3 | States what the market is worth to its buyers | "What they bought in 2025 cost them about USD 4.1 billion; the same amounts at the market prices of late 2026 come to about USD 6.8 billion" | Nothing | Rule 19: "Never write a market size, a growth rate to a future year or any forecast of a market's value, whoever published it" |
| 4 | Reads a series over its whole length | D3 price by year from 2013; LCFS from 2019 with its high of February 2020; US output by quarter and by facility | Reads the last 240 values and calls the window's first week a high: "29% below the USD 128.17 of the week beginning 9 May 2022" | `run.py` lines 1959, 2720 and 4103 (the 240 values drawn). Rule 33: "Never state a number from this list ... say in words where the latest value stands against them" |
| 5 | Chooses the series that decide the argument, as many as it needs | Generation against the requirement; stations as the limit on demand; stocks; output by mill | Three or four trends, one for each series the code lists, each alone | Rule 24: "Write 4 trends, each about a subject that one of the series listed below measures"; rule 32: "Use each id once"; "a development no listed series measures belongs in timing's changed events or in the capital rows, not in a trend" |
| 6 | Gives a section a title that says what was found | "US mining is small, late and one mill" | "The average enrichment price paid rose in 2025 from its 2024 low" | Rule 28: a trend's title "states no figure". Rule 23: "a title gives no cause and no comparison its series cannot show" |
| 7 | Does the sum that decides the market | "For 2028 the dated US additions are 700,000 SWU. That leaves about 2.6 million SWU of the 2025 Russian volume to come from somewhere else" | Each plant's date sits in its own row. Readers asked for this sum in five tries and never got it | No field holds a comparison across rows. The number check (row 2). Rule 15: "A forecast is never set against a later count of the same thing" |
| 8 | Reads across facts to say what a series means | "So 2026 is a year of growth. But the growth is one mill's" | "US uranium output rose in 2025, before a third-quarter fall in 2026": the reader who scored it 6 called this the blocking fault | Rule 1: "the claim in one or two sentences as the sources state it". Rule 23: a Fact says "what its series measures and nothing more" |
| 9 | Arranges the companies by their place in the chain, with status, what each has and its latest money, and a list of where private money can enter | Four tables in renewable gas, four in uranium, then "Where a private investor can enter" | One table of 35 to 45 rows of prose in no order. Two investors of part B stopped at its seventh row | Rule 16: the report "never ranks companies". The Companies section is printed by code from the store's rows, one row a company |
| 10 | Uses what stands on a cited page beside the fact first taken from it | Tax credits sold at "about 91 cents on the dollar" where the tool wrote "at face value"; OPAL's owner buying at USD 0.69; Ur-Energy putting off 600,000 pounds | A quarter of all faults in 112 readings were facts left on a cited page | Rule 8: "the tool prints the checked events of the year itself". The writer never composes the events, so what an event line omits is never looked for |
| 11 | Says a thing once | The Russian share is given in section 3.1 and referred to after | "Executive Order 14436 three times"; "the requirement is stated three times" | Rule 10 asks for it, and the assembly defeats it: Trends, Timing, Risks, the key figures and the twelve months are each filled or printed apart and none sees the others |
| 12 | Writes a computed figure as a figure | "1,268.7 million" | "about twelve hundred and sixty-nine million" | The number check cuts a figure that no cited passage holds, so a sum was spelled in words to pass it (`run.py` line 6782 records readers taking this for "a program avoiding its own number check") |
| 13 | Says what it leaves out and why | "The store holds no long-term SWU price ... its absence is a gap of this report" | "not disclosed" in a cell | No field |

Rows 2, 3, 4, 7 and 12 are one rule seen five times: a number must stand in a cited passage. It was written to stop
invented figures, and it does. It also stops arithmetic, and arithmetic is what the readers call analysis.

## 4. What the tool's report does better, and what the hand-written ones got wrong

A mend must keep the first list and stop the second.

The tool's reports, in the readers' words:

- name the investors of every round and date every company row;
- keep done apart from planned in each entry ("The license is issued, but the plant is not certain");
- keep status words exact ("agreed and not closed");
- give each risk its mechanism and what is not known;
- never speak of their own workings.

The hand-written reports' faults, none of them a false fact:

- a first-page claim stronger than its section ("bought RNG businesses, in deals of up to USD 2.97 billion", of a
  sale agreed and not closed);
- a heading its rows contradict ("Listed producers, mostly RNG" with an ethanol company under it; "three" on page
  one, six rows in the table);
- a run-rate set in a table of counts;
- a total that takes in money from before the year (Uranium Energy Corp's year begins in August 2025) or from a
  buyer of fuel (X-energy's listing);
- a licence's ceiling counted as a plan; one plant's cost offered as the market's;
- the words "the store", eleven times, and two lines that only state a rule.

Every one of these is a thing a check can find: page one against the body, a count against its rows, a period
against the window, a forbidden word. They are the faults of a writer with no editor, and they are fewer and
cheaper than the faults of an assembly.

What neither can mend. Both reports of each pair share the store's gaps, and every reader found the same ones with
thirty searches: Uranium Digital's round given as not disclosed (USD 16.5 million, reported 5 November 2026);
Nusano given no round; General Matter with no amount; a fourth conversion developer missing; the split of one
closing payment in renewable gas. The distance from 7.5 to 8 is mostly here, in search, not in writing.

## 5. A fresh agent with a brief

The hand-written reports were written by a reader of 112 verdicts. To see whether that knowledge can be handed
over, two agents that had seen no verdict and no earlier report on their niche were given
`docs/state/c995/agent_writer_brief.md`, a niche's store (cut from the tool's own first prompt without its rules,
by `runs/c995/store_cut.py`, outside git) and the ERW tables. Each wrote one report in one pass:
`docs/state/c995/agent/ev_agent.md` and `lng_agent.md`, with a note beside each. Two fresh readers read each beside
the tool's last try, unmarked, as before.

| Niche | Reader | Read first | Written by an agent | The tool's last try |
|---|---|---|---|---|
| EV fast charging | 1 | tool | 8, show | 6, not yet |
| EV fast charging | 2 | agent | 7.5, show | 5.5, not yet |
| LNG export terminals | 1 | tool | 8, show | 6.5, not yet |
| LNG export terminals | 2 | agent | 8, show | 6, not yet |
| Mean | | | 7.9 | 6.0 |

Key: `ev_x` agent, `ev_y` tool; `lng_x` agent, `lng_y` tool. Chain 975's own readers had given the same two tool
reports 6 and 6 (EV) and 6.5 and 6.5 (LNG), read alone.

- All four readers forward the agent's report only. Over the four pairs, ten readers of ten.
- The LNG report had two readers at 8 beside the tool's. Read alone it has 7 and 8 (section 6): pairing lifts a
  score, and the bar is of a report read alone.
- The agents' reports scored above the hand-written ones (7.9 against 7.4). The brief lists the faults the first
  six readers found in the hand-written reports, and the agents ran a script against them. None of the four
  verdicts reports the words "the store" or a count that differs from its rows. One still found three headings
  firmer than their footing.
- What the readers still found in the agents' reports: a false sentence on a first page (LNG: "No loan's margin is
  published", when a cited filing gives one); a series column wrongly named; a heading firmer than its footing; a
  bound where a count exists outside the store (Tesla's share); facts missing from the store (the January price
  spike, a plant's completion, a company's reported raise).
- What the tool's reports still do better, again: lenders and investors named row by row, a Risks table with a
  "Not known" column, monthly values shown.
- Tokens, as this session counts an agent's: 353,133 for the EV report (48 tool calls, 21 minutes) and 157,896 for
  the LNG report (98 tool calls, 43 minutes). A reader of a pair used 208,819 to 238,924.
- One fault of the brief: it listed "session" among the words a report may not use, meaning this project's
  sessions, and the EV writer replaced "charging session" with "a charge" throughout.

## 6. The same two reports, read alone

A reader who has just seen a weaker report marks the better one up, and one who has just seen a better report marks
the weaker one down: the tool's renewable gas report had 7 and 7 from chain 975's readers alone, and 6, 5 and 6
beside the hand-written one. Samuel's bar is two fresh readers at 8 for a report read alone. So four more fresh
readers each read one agent-written report alone, under chain 975's reader brief with `docs/state/c995/solo_brief.md`
(verdicts `docs/state/c995/verdicts/ev_solo1.md`, `ev_solo2.md`, `lng_solo1.md`, `lng_solo2.md`).

| Report | Beside the tool's | Alone | The tool's own last try, alone (chain 975) |
|---|---|---|---|
| EV fast charging, agent | 8, 7.5 | 7, 7 | 6, 6 |
| LNG export terminals, agent | 8, 8 | 7, 8 | 6.5, 6.5 |
| Mean | 7.9 | 7.25 | 6.25 |

- Read alone the gain is one point, not two. Pairing added about 0.6 to the better report.
- All four say show; none marks a blocking fault; every figure traced to its page stood (about forty in one verdict).
- No report has two readers at 8 who read it alone. LNG has 7 and 8.
- Both EV readers, apart, found the same sum at fault: "USD 167.5 million of cash" is cash and restricted cash
  (free cash USD 98.7 million), and the per-stall bound adds one loan of USD 229.4 million where long-term debt is
  USD 316.6 million. Corrected, the stall falls inside the laboratory's cost range, where the report has it below.
  The writer's own script redid the sum from the inputs it chose; it could not know an input was the wrong line of
  the balance sheet. A check of a figure's name against its source's line would.
- Both LNG readers, apart, found the lost Qatari supply carried at its first size ("over 10 Bcf/d ... still on
  21 December 2026") when cargoes have partly resumed: a fact the store lacks.
- Each also found a statement that the pages do not give something which a cited page gives (EV: a first-attempt
  success rate, the charging credits left; LNG: Train 7's contract and completion date). The brief's checks do not
  test "the pages read do not say" against the passages, and should.
- Limits of this reading: the session's web search allowance ran out, and the four readers had 13, 12, 5 and 1
  searches; they read 35 to 45 pages each directly, and marked what they could not open "could not verify".

## 7. Two weak niches, written by an agent and read alone

To see whether the result holds where the tool is weakest, two more agents wrote under the same brief (with its
word list mended): geothermal, the tool's lowest at 5 and 5, from its third try's store, and wood pellets, the
smallest store. `docs/state/c995/agent/geo_agent.md` (208,420 tokens, 34 minutes) and `pellets_agent.md` (345,684
tokens, 21 minutes). Two fresh readers read each alone (`geo_solo1.md`, `geo_solo2.md`, `pellets_solo1.md`,
`pellets_solo2.md` under `docs/state/c995/verdicts/`).

| Report, written by an agent | Alone | The tool's own, alone (chain 975) |
|---|---|---|
| EV fast charging | 7, 7 | 6, 6 |
| LNG export terminals | 7, 8 | 6.5, 6.5 |
| Wood pellets | 8, 7 | 6, 6 |
| Geothermal | 7, 7 | 5, 5 (second try; the report read here is from the third try's store) |
| Mean of eight | 7.25 | 5.9 |

- Eight readings of eight say show; none marks a blocking fault. The lowest is 7, which was the highest of chain
  975's 112.
- Two readings of eight are 8, on two different reports. No report has two.
- The fault that recurs in all four, and in EV, pellets and geothermal was found by both readers apart: a statement
  that the pages read do not give something which a cited page gives. EV: a first-attempt success rate, the credits left. LNG: Train 7's
  contract and date. Pellets: "No pellet maker raised priced capital", when a cited page reports the largest
  maker's term loan and bond; a share count "not given" that its page gives. Geothermal: the buyers of Fervo's
  first 658 MW "not on the pages read", when the cited prospectus lists them. The pipeline's last step ("last read
  the report against its pages") was built for this kind of fault; the agent's brief has no such step. It should.
- A second recurring kind: a computed figure whose inputs are the wrong lines (EV: restricted cash as cash, one
  loan for all debt; geothermal: a purchase price divided by one plant's earnings when it also buys two battery
  projects). The arithmetic is right and the reading is wrong; only a reader of the source page catches it.
- Searches each solo reader had before the allowance ran out: EV 13 and 12, LNG 5 and 1, pellets 19 and 21,
  geothermal 11 and 8. Each then read 30 to 48 pages directly.

## 8. One mending pass on the two nearest reports

An agent as editor, under `docs/state/c995/mend_brief.md`, was given each report, its writer's note, the store and
the verdicts on it (pellets: the two solo verdicts; LNG: the two solo and the two paired verdicts on the agent's
report). Rule: mend every fault named or answer it; a fact from outside the store enters only from a page the
editor opened. Results: `docs/state/c995/agent/pellets_agent2.md` with `pellets_mend_notes.md` (203,822 tokens, 31
minutes; 23 faults named, 15 mended in full and 6 in part; about 33 facts added, 20 of them from 8 new pages) and
`lng_agent2.md` with `lng_mend_notes.md` (196,450 tokens, 50 minutes; 37 named, 26 in full and 5 in part; 30 facts
added, 11 of them from 6 new pages). Two new readers read each alone (`pellets_solo3.md`, `pellets_solo4.md`,
`lng_solo3.md`, `lng_solo4.md`).

| Report | Alone before the pass | Alone after | Searches the new readers had |
|---|---|---|---|
| Wood pellets | 8, 7 | 7, 7 | 27, 30 |
| LNG export terminals | 7, 8 | 7, 7 | 21, 16 |

- All four say show; none marks a blocking fault; no company or capital row was found wrong in either report.
- What the new readers put between the report and an 8 was new each time. Pellets: a later open issue of the Argus
  price report (one reader opened the issue of 1 July 2026: spot USD 230.72 a tonne against the report's 205.43, so
  the contract's premium over spot is about 15%, not 25%); the coupon of Drax's November bond (5.875%, read in the
  company's announcement) where the report says none is given; the FCA closing its Drax investigation on 18 June
  2026; three makers' status "not found" that are private. LNG: QatarEnergy's statement of 5 December 2026 that the
  repair looks like three years where the report carries five from an April outlook; four to six agreements of the
  year missing from a list of eleven; bank margins for a second company on a cited filing, where the report says
  only one company's are given; a cost a tonne that includes a transfer between phases.
- Both pellets readers found the later price issue and the FCA closing, apart. Both LNG readers found the
  agreements list short. So the finds are not endless, but one pass does not exhaust them.
- Over the twelve solo readings of agent-written reports: 7 ten times, 8 twice. The reader brief
  (`docs/state/c975/reader_brief.md`, line 52) defines one point of the scale: "7 or more means SHOW".
- The mended reports are longer (pellets 7,495 words by the plain count; LNG 8,621 by the plain count and 7,495
  without table bars), and the pellets editor cut the fourth series for room. Neither new reader of pellets named
  the missing series; both passed the trends line on the three that remain.

## 9. A second pass: the editor reads as the next reader first

Brief: `docs/state/c995/mend_brief2.md` (half one, six things to search and read before mending; half two, mend
from the two newest verdicts and from half one). Results: `docs/state/c995/agent/pellets_agent3.md` with
`pellets_mend2_notes.md` (232,249 tokens, 30 minutes, 21 searches before refusal) and `lng_agent3.md` with
`lng_mend2_notes.md` (368,187 tokens, 40 minutes, 8 searches before refusal, about 40 pages read directly). Two new
readers read each alone (`pellets_solo5.md`, `pellets_solo6.md`, `lng_solo5.md`, `lng_solo6.md`).

| Report | Version 1 | Version 2 | Version 3 | Searches the last two readers had |
|---|---|---|---|---|
| LNG export terminals | 7, 8 | 7, 7 | 8, 8 | 13, 1 |
| Wood pellets | 8, 7 | 7, 7 | 7, 7 | 24, 22 |

- What half one found that no reader had named. LNG: lenders' margins published for three companies where the
  report said one; a second published fee; three agreements no reader had listed (the list went from 11 rows and
  16.6 Mt/y to 18 and 23.8); the three-year repair figure dating from 22 September. Pellets: the December edition
  of the UK generation table (plant biomass level with a year earlier in January to September 2026); new buyers in
  US customs (Poland, Italy, France); the July price issue opened by the editor itself; the bond's coupon.
- LNG version 3: both readers pass all seven lines, find no figure, date, status or row wrong, and put what remains
  "between this and a 9". One reader listed the names of the files in the verdicts folder while checking that it
  existed and says it opened none.
- Pellets version 3: both pass all seven lines and find no fact wrong (about 40 and 45 checked). What remains is
  the reasoning of first-page findings 2, 5 and 7, and a seller silent since December 2024.
- All sixteen solo readings of agent-written reports say show; twelve are 7 and four are 8.
- Searches and score, the sixteen: the four 8s came from readers with 19, 1, 13 and 1 searches; the twelve 7s
  from readers with 13, 12, 5, 21, 11, 8, 27, 30, 21, 16, 24 and 22. Three of four 8s at 13 searches or fewer;
  five of twelve 7s at 13 or fewer. The numbers are too few to settle it and enough to say it.
- Tokens for the whole course. LNG: writer 157,896, first editor 196,450, second editor 368,187, and six solo
  readers at 177,827 to 245,185 each: about 2.0 million with six readers. Pellets: 345,684, 203,822, 232,249 and
  six readers summing to 1,214,540: 1,996,295.
- The check of the searches doubt: two more fresh readers of LNG version 3 (`lng_solo7.md`, `lng_solo8.md`), started
  at 15:38 UTC when the allowance had come back, with 26 and 21 searches answered: 8 and 8. Version 3 has four
  readings alone, all 8. Both check readers found, apart, that Golden Pass Train 2 slipped to the first quarter of
  2027 (Reuters, 30 November 2026), which the report does not have. Eighteen solo readings in all: twelve 7s, six
  8s. The 8s by searches: 19, 1, 13, 1, 26, 21.

## 10. The second writer's brief, one pass, two untried niches

`docs/state/c995/agent_writer_brief2.md`: the first brief, with the hard rule widened by one door (a page the
writer opened and read may add to the store under a new id), an order of work (draft, be the next reader, rewrite),
the six things the next reader looks for, and eight faults of reasoning taken from the verdicts. Stores cut from
chain 975's prompts `biodiesel_t6` and `homesolar_t5`. Reports: `docs/state/c995/agent/homesolar_agent.md` (229,110
tokens, 32 minutes, 21 searches, 10 pages added) and `biodiesel_agent.md` (246,742 tokens, 33 minutes, 3 searches,
5 pages added; two of the six checks not done, and one request sent by mistake to a disallowed address of
sec.gov). Verdicts: `homesolar_solo1.md` (8; 26 searches), `homesolar_solo2.md` (7, "narrowly"; 10 searches),
`biodiesel_solo1.md` (8; 7 searches), `biodiesel_solo2.md` (7.5; no search, 63 pages read).

- The tool's own, read alone in chain 975: home solar 6 and 6 at its fifth and last try; renewable diesel 6 and 6
  at its sixth.
- No reader marks a blocking fault. Both home solar readers mark line 7 failed "by the letter" for a first-page
  title about the battery, and neither blocks on it.
- Both renewable diesel readers, apart, name October's imports (USDA, 8 December), year-round E15 in the Farm Bill
  of 18 December, and LanzaJet carrying a headline outside the niche's own definition.
- Twenty-two solo readings of agent-written reports in all: thirteen 7s, one 7.5, eight 8s; every one says show.

## 11. The LNG report's fourth version

A narrow mend under `docs/state/c995/mend_brief.md` from the four verdicts on version 3, with the instruction to
restructure nothing: `docs/state/c995/agent/lng_agent4.md` and `lng_mend3_notes.md` (211,830 tokens, 50 minutes, 7
searches; 40 faults named, 33 mended, 5 stay with reasons, 2 not settled; six pages added; the agreements table
now 20 rows and 25.25 Mt/y). Two fresh readers alone: `lng_solo9.md` (8; 8 searches, 27 pages read) and
`lng_solo10.md` (8; 3 searches, 54 pages read). Neither finds a blocking fault or a wrong row. The LNG report's
solo readings by version: 7, 8; 7, 7; 8, 8, 8, 8; 8, 8. Twenty-four solo readings of agent-written reports in all:
thirteen 7s, one 7.5, ten 8s; every one says show.

## 12. An editor's pass on the two reports written under the second brief

Under `docs/state/c995/mend_brief2.md` with each report's two verdicts. `docs/state/c995/agent/homesolar_agent2.md`
with `homesolar_mend_notes.md` (294,978 tokens, 36 minutes, 6 searches; 32 faults named, 24 mended in full, 6 in
part, 2 not; 13 facts added; the battery title reworded and a battery sold without solar put outside the niche)
and `biodiesel_agent2.md` with `biodiesel_mend_notes.md` (140,979 tokens, 42 minutes, 18 searches; 21 named, 19
mended in full and 2 in part; about 48 facts added). Two new readers of each, alone, all with their searches
answered:

| Report | Alone before | Alone after | The readers after | Searches |
|---|---|---|---|---|
| Home solar | 8, 7 | 7, 7 | `homesolar_solo3.md`, `homesolar_solo4.md` | 30, 39 |
| Renewable diesel | 8, 7.5 | 8, 7 | `biodiesel_solo4.md`, `biodiesel_solo3.md` | 31, 30 |

- No blocking fault; no company or capital row found wrong in either.
- Home solar, both readers apart: TIP Solar's note sale of USD 179.7 million is missing, and Tesla has no row. One
  found two more financings (Terra Energy, SolSource); the other a first-page sentence its own table contradicts
  for two of five months, and Sunrun's sales of systems to a third party on a cited page.
- Renewable diesel, both readers apart: NXTClean's distress reported on 8 October 2026. One found a table that
  counts a plant's rise in one product as new capacity and a derivative loss said to be wholly offset; the other
  a surplus corrected for 2026 and not for 2025.
- Twenty-eight solo readings of agent-written reports in all: sixteen 7s, one 7.5, eleven 8s; every one says show.
  Leaving out the six readings of the LNG report's third and fourth versions: five 8s in twenty-two.
- Before and after a first editor's pass, four reports: LNG 7, 8 to 7, 7; pellets 8, 7 to 7, 7; home solar 8, 7 to
  7, 7; renewable diesel 8, 7.5 to 8, 7. Mean 7.6 before and 7.1 after. The eight readers before had 5, 1, 19, 21, 26, 10, 7
  and 0 searches (11 on average); the eight after had 21, 16, 27, 30, 30, 39, 30 and 31 (28 on average). So the
  comparison is of a first version before lightly searching readers with a mended one before fully searching
  readers, and it cannot say that mending does nothing.

## 13. A second editor's pass on renewable diesel

Under `docs/state/c995/mend_brief2.md` with the two newest verdicts, weight on the report's own sums:
`docs/state/c995/agent/biodiesel_agent3.md` with `biodiesel_mend2_notes.md` (147,034 tokens, 41 minutes, 27
searches; 21 faults named, 19 mended, 1 stays, 1 not settled; about 20 facts added from 8 new pages). Two new
readers alone, each with 30 searches answered: `biodiesel_solo5.md` 7.5 and `biodiesel_solo6.md` 7. Neither finds a
blocking fault or a false fact; one cell is wrong in the rows checked (Hawaii Renewables' "latest money"). Both,
apart: the requirement binds as a percentage of each refiner's fuel (a trade publisher puts the diesel line at
8.686 billion against the report's 9.07 billion), and Hawaii Renewables' USD 100 million for 36.5 percent, on the
report's own source S139.

The renewable diesel report's solo readings by version: 8, 7.5; 8, 7; 7.5, 7. Thirty solo readings of
agent-written reports in all: seventeen 7s, two 7.5s, eleven 8s; every one says show. Leaving out the six readings
of the LNG report's third and fourth versions: five 8s in twenty-four. Three reports have had two editors' passes:
LNG reached 8 from every reader after the second; wood pellets and renewable diesel did not.

