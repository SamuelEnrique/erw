# Chain 950: the Thesis Builder mends for the run of 1 January 2027, as changes on `wip/c950-thesis`

Internal. From `docs/reviews/thesis-diagnosis-2026-12-17.md` (chain 945), in the order Samuel set on 18 December: mend 2,
mend 5, mend 1, mend 3. Each item: what the readers of chain 930 wrote, the change under `warehouse/thesis/`, its test
and what it measures on chain 930's stored reports (`docs/state/c930/reports/`, 38 reports, 32 read by two readers each).
No model call; every test runs with no key. None of it has run with the tool's own writer, whose key is shut until
1 January. Chain 930's changes C1 to C110 are on main and none is done twice here; where a mend here stands on one of
them, the line says which.

## Part A, mend 2: the check that takes out empty lines (session 28000)

**Seen.** A line that says nothing was named in 62 of the 64 verdicts and held the score down in 46. The three kinds the
diagnosis names: a line that only counts its table (LNG try 3, both readers: the Companies lead "only counts the table's
rows"), a policy line with no link to the niche (geothermal try 5, reader a: the Utah S.B. 132 line "never says how the
bill bears on geothermal"), a second telling of one event (time to connect try 4, reader b: "Five of seven Policy lines
reappear in the timeline").

**Change.** `warehouse/thesis/empty_lines.py`, called by `run.market_report` after the report is assembled and before
its references are read off it (so a source only a line taken out cited is not listed). Nothing is rewritten: a line
stays as written, or goes, and every line taken out is in the run's log with its rule and its reason.

| Rule | Goes | Stays |
|---|---|---|
| Counts its table | A sentence of the Companies lead or the Policy lead whose subject is the rows themselves, sorted or described in the present tense ("The companies are six listed owners ..."), whose subject is the table, or that points at the list under it. A long sentence that points only in its last clause loses that clause | A sentence with a sum of money, a share or a physical quantity; a sentence that says what companies did ("Two buyers ... signed the year's long contracts") |
| No link to the niche | A Policy line whose title and why name no word of the niche's name, of a sub-segment's name or of a term the report defines, and no company of the Companies table | A line that names any of them; a longer word may hold the niche's word (connect in interconnection). Words every niche shares (energy, power, plant, rule, federal) link nothing |
| Why is its title | A why line whose content words its own title already holds: the why is taken off | The line itself, with its title |
| Second telling | A Policy line for an act the last twelve months already tell, when it is a title alone or its why says what the twelve months' sentence already says; the second Policy line for one document; the shorter of two lines of the twelve months for one act of one day and page | Every event of the twelve months against Policy (a reader looks there for the year: LNG try 5, reader a, fault 5); a Policy line whose why says, in words of its own, what the act does |

One act is the same month and one of: the same page, the same document's number (a bill's, an order's, a docket's), or
the same day with most of the title's words.

**Not done by this check**, and why: the stage's word (C90 changed it; the page's badge is the site's), an out-of-scope
item, a term, a risk, an open question (no rule here can tell a needed one from a needless one), and the Capital lead
(Part B writes its rule). A procedural notice is not taken out as such: three of the four Policy lines of uranium try 3,
the one report that cleared, are notices and a proposed rule, and neither reader called them filler.

**Test.** `tests/test_session28000_empty_lines.py`, 29 tests. With the 28 test files that load `warehouse/thesis/`
(`docs/state/c950/thesis_test_files.txt`): 810 pass, 9 skipped, at 340dd6a18 on the portable laptop,
`OPENBLAS_NUM_THREADS=1`, `RESEARCH_GENERAL=off`.

**On the stored reports** (`python warehouse/thesis/eval/empty_on_stored.py --lines`; the table and every line:
`docs/state/c950/empty_lines_on_stored.md`). `warehouse/thesis/eval/stored.py` reads a stored report back into the shape
the tool builds; no line of the 38 is left unplaced.

| | Count |
|---|---:|
| Lines of the kinds the check reads (the two leads' sentences, Policy lines, lines of the twelve months), 38 reports | 517 |
| Taken out (57 in the 32 reports a reader judged, 2 in first tries no reader saw) | 59 |
| of them: counts its table (30 Companies leads, 1 clause of a Policy lead) | 31 |
| of them: no link to the niche | 10 |
| of them: why is its title | 2 |
| of them: second telling (all 16 under Policy; none from the twelve months) | 16 |
| Reports a reader judged that lose no line | 0 of 32 |
| Lines taken out that a reader called useful | 0 |
| Acts still told under Policy and in the twelve months, each in words of its own | 24 |

- **How "called useful" was read.** Each verdict's section "What is strong", whole, and every sentence elsewhere with a
  word of praise, is searched for the line's own marks (a document's number, a name with the line's words beside it, the
  name of its section). Two lines taken out are named there, and each was read in its verdict:
  - Curtailment try 3, the CPUC's Decision 26-02-057. Reader a lists "the D.26-02-057 orders" under "Every figure I could
    check traces exactly"; the same reader's fault 7 says the decision "is new resource procurement, which the report's
    Scope puts out of bounds" and "mentions curtailment once in its 4,854 lines". Accurate, and outside the niche.
  - Time to connect try 5, the list's line for H.R. 2347. Reader a praises "The Policy paragraph on H.R. 2347", the
    section's lead, which stays whole; the line under it says what the twelve months' line of 3 December says, and
    reader b writes that Policy "repeats the timeline".
  The script exits 1 if a line taken out is named in a reader's praise and has not been read (`READ` in the script).
- **The Companies leads.** 30 of the 32 reports that have one open "The companies are ..." or "The companies make ...",
  and all 30 go. 22 of those reports have a reader who named that sentence as filler; in the other 8 no reader named it
  as filler or as useful (uranium try 3, the report that cleared, among them). The two leads that stay (curtailment
  try 4, EV try 5) say what companies did, and no reader called them filler.

**For Samuel's ruling.**
- **One act in two sections, each in words of its own: 24 pairs are left.** Chain 930 asked this on 15 December (keep
  the design, one section only, or the second line pointing to the first) and the diagnosis says a second telling goes.
  This check takes out the telling that adds nothing and keeps a Policy line that says what the act does. Taking the
  other 24 out as well is one line of code (`take_out` returns them as `left`), but in the verdicts a missing event held
  the score down in 32 of 64 and a missing law in 16, against 4 for a repeat: I left them, and count them in every run's
  log.
- **A Policy section can come out empty of lines.** Curtailment try 5 keeps its Policy paragraph and none of its four
  lines (two name no word of the niche, two say again what the twelve months say). The rule is the same for every niche;
  whether a paragraph alone may stand as Policy is yours.
- **The call that writes the Companies lead still asks for it** ("who the companies are and what kinds they fall into",
  `docs/state/c930/report_format.md`). The check takes the sentence out when it is only that. Changing the instruction
  so the writer says what the companies did in the year is a writer's-instruction change, to be tried with the key.

## Part B, mend 5: the rule for the money section (session 28001)

**Seen.** The money section was named thin or holding the wrong things in 57 of the 64 verdicts and held the score down
in 29 (chain 945 coded 95 such faults, 46 of them holding a score down). The diagnosis's two examples: renewable gas
try 4, reader b, "Montauk's facility is a refinancing presented as the largest sum"; EV charging try 4, reader b, "No
equity in the window and the report does not say so".

**Already on main, not done twice.** Chain 930 told the writer most of this and mended single cases: C18 (a refinancing
said in its kind), C27 and C43 (a decision's or a construction start's sum is a "(project cost)"), C33 (a sale of tax
credits is its own kind), C45 (a project-cost row leaves the table for the twelve months), C53 (a public offering is not
private money), C62 and C83 ("among the sums found", the year's capital), C98 (a "none found" sentence names the
companies read). Each is an instruction to the writer or a mend of one wording. What was missing is the rule itself, kept
by the assembly whatever the writer wrote.

**Change.** `warehouse/thesis/money.py`, called by `run.market_report` after the empty lines are out and before the
references are read. Nothing is taken out: every row and every sentence of the section is still in it.

| Rule | What the code does |
|---|---|
| 1. Every row has a class | Read from the first clause of the row's own kind: new money (an equity round, a public offering, an investment, debt) or not new money (a refinancing, a part refinancing, a grant or award, a project's cost, a sale of tax credits, a change of owner, a guarantee). The whole kind says whether the proceeds repaid earlier debt; "may include repaying" is not a refinancing. In a run, a debt row whose kind does not say is checked against its own cited passages: a sentence that holds the row's amount and says the proceeds repay, refinance or redeem earlier debt makes it a refinancing |
| 2. New money leads | The rows of new money of the twelve months come first in the table, in the order they stood. The lead's first sentence is one whose first-named row is new money of the twelve months: the lead's own sentence is moved, never rewritten. When none of its sentences can open it (the one on new money leans on the sentence before it), one is written from the largest such row, in chain 930's "Among the ... found" form. When no row is new money of the twelve months the lead opens by saying so, and what the sums are |
| 3. Labelled as such | A row that is a refinancing, a grant or a project's cost and whose kind does not say the word gains it before its own words ("Part refinancing: senior secured notes ..."). A lead that names such a row without the word gains one sentence that says it |
| 4. Where the tool looked | With rows and no venture or growth round of the twelve months among them or told in the lead, the lead says none was found, then where the tool looked: how many sources the report cites, which private companies' own pages and how many SEC filings are among them, and whether any is a venture database. A lead that already says none was found gains only the second sentence, and not even that when it names where it looked |

The rule's own sentences are of the money and the sources, never of the rows or of the tool's reading: chain 905's reader
called "The rows hold no public money" a machine's sentence, and C56 keeps a report to "the sources cited". A test runs
each through `no_rows_talk` and `no_search_talk` and both leave it as written.

**Test.** `tests/test_session28001_money_section.py`, 37 tests. With the 28 thesis test files and session 28000's:
847 pass, 9 skipped, at dfcabea37 on the portable laptop.

**On the stored reports** (`python warehouse/thesis/eval/money_on_stored.py --lines`; the table, every action and every
fault: `docs/state/c950/money_on_stored.md`). 32 of the 38 stored reports have a money section (the six first tries have
none).

| | Count |
|---|---:|
| Rows in the 32 sections | 189 |
| of them: new money of the twelve months / not new money / older than the twelve months | 90 / 64 / 35 |
| Rows that gain their label (6 part refinancings and 1 project's cost the kind did not name, 1 grant) | 8 |
| Tables put in order (new money above the rest) | 13 |
| Leads whose own sentence on new money is moved to the front | 7 |
| Lead sentences written (7 "No ... money of the twelve months was found", 2 "Among the new money found", 1 on a project's cost) | 10 |
| "No venture or growth round of the twelve months was found", with where the tool looked | 17 |
| Where the tool looked, added to a lead that already said none was found | 2 |
| Reports the rule leaves as they are (curtailment try 5, time to connect tries 2, 3 and 5) | 4 |
| Rows lost / sentences lost | 0 / 0 |
| Reports a second pass of the rule changes | 0 |

Against the readers, fault by fault (the family of each fault is this chain's reading of chain 945's line, kept in
`docs/state/c950/money_faults_c945.json`):

| Family | Faults | Held a score down | What the rule does on the stored reports |
|---|---:|---:|---|
| Not new money shown as money raised (a refinancing, grant, project's cost, sale of tax credits, change of owner) | 29 | 11 | 25: the row is classed not new money and neither the table nor the lead opens with it. 4 not seen: the row's own words do not say it (Montauk's facility in renewable gas try 4, NextDecade's and Cheniere Partners' notes in LNG try 1, Ormat's notes in geothermal try 2) |
| No round: no venture or equity money, only debt, only old rows, thin | 40 | 25 | 31: the lead now says none was found or that no sum is new, and where the tool looked. A rule cannot add money. 9 are reports whose rows do hold a round of the twelve months and are called thin: the store's to fill |
| A row or a sum is missing | 23 | 10 | None: the company list of mend 1 |
| Other (a public offering called private, underwriters as investors) | 3 | 0 | None (C53 covers the first) |

Of the 29 verdicts in which a money fault held the score down, the rule answers or says at least one such fault in 23,
and every one in 16. "Answers" is no promise of a score: the row is still in the table, under the new money.

- **Nothing a reader called useful is gone.** 26 lines of the readers' "What is strong" in 23 verdicts speak of the money
  section. They praise rows that match their filings and rows that say which money refinances (LNG tries 2, 4 and 5,
  wood pellets try 2, renewable gas try 3); none praises an order. Every such row and sentence stands, and the rows of
  LNG try 5 are word for word as they were.
- **Uranium try 3, the report that cleared:** its six rows as they stood; its lead's two sentences change places, so
  that Centrus's offering and the one seed round come before DOE's task orders.

**For Samuel's ruling.**
- **What is not new money stays in the table, under the new money.** Readers called a table "padded" with sales of tax
  credits, an acquisition, old debt (renewable gas tries 3 and 4, LNG try 4). The mend's words are "labelled as such and
  never leads", so the rule labels and orders and takes nothing out. Taking the classes out of the table as C45 took the
  project's cost (to the twelve months) is a small change to `by_rule`, and yours to order.
- **Debt is new money.** A federal loan or one project's financing may open the lead (time to connect try 4, reader a:
  "Capital leads with transmission loans"; curtailment try 3: "all money is one battery project's financing"). The rule
  does not judge whether the money is the niche's; it says no venture round was found.
- **A section with no row at all is left as the writer wrote it.** `tests/test_session169.py` (line 420) holds such a
  lead to the writer's exact words, and that file is outside this chain's. Extending rule 4 to an empty table is one
  condition in `by_rule` and that test's line.
- **No venture database is among the sources of any of the 32 reports**, and the lead now says so each time no round
  was found. Whether the tool should read one is a question of sources, not of this rule.
- **The reading of a row's cited passages for a refinancing has run only on passages written for its test.** A stored
  report does not hold its pages' passages; the first run with the key shows whether Montauk's facility is caught.

## Part C, mend 1: the company list of each niche, in the store (session 28002)

**Seen.** The diagnosis's first mend: a company the niche turns on is missing from the table (named in 62 of the 64
verdicts, holding the score down in 32), an owner or a status is blank or wrong (58, 44), a latest round is missing or
wrong (54, 33); at least one of the three held the score down in 50 of the 64. Chain 945 coded 324 such faults (OWNER
119, ROUND 114, PLAYERS 91; `docs/state/c950/company_faults_c945.json`). Each try found its companies again from
nothing, so a company one try had was gone from the next: the nine last tries' tables hold 90 rows, and 61 companies an
earlier try of the same niche named are absent from them.

**Already on main, not done twice.** Chain 930 mended the table's cells one case at a time, among them C54 (Sage
Geosystems' status and round, Zanskar's round written as a credit facility), C78 (Black Hills under its old name and
ticker) and C98 (the companies read named in a "none found" sentence), and chain 905 gave three niches an events store.
No niche had a list of its companies that outlives a run. That is what this part adds.

**Change.**

- `warehouse/thesis/company_list.py`: the schema (version 1, in its docstring) and the validator. A list is one JSON
  file a niche, `warehouse/thesis/lists/companies/<key>.json`. A company has three cells: `status` (Public with its
  ticker, Private, Subsidiary, Nonprofit, State-owned, Government), `owner`, and `round` (the latest: its date, kind,
  amount and the class the money rule gives its kind). A filled cell carries its value, the pages it rests on, the held
  document it was read in (`from`) and that document's words (`said`). "No round applies" is written for a listed
  company, a subsidiary, a nonprofit, a state-owned company and a government body, and "no owner applies" for a listed
  company, a nonprofit and a government body. An empty cell is `null` and must be in the company's `gaps` with its
  reason, or the list does not validate. A reader's line is a `lead`: it fills nothing. A plant has the company whose it
  is and a `role`: owner, developer or operator, by the document's own verb; with a role other than owner the plant's
  owner stays a gap. With `held`, the validator opens the document each cell names and refuses a cell whose words do not
  stand there or whose page the document does not cite. No pitchbook.com page is accepted.
- `warehouse/thesis/eval/company_lists.py`: the builder. It reads every stored try of a niche
  (`docs/state/c930/reports/<key>_try<N>.md`) and nothing else: the newest try that states a cell fills it ("Not stated"
  and "not disclosed" fill nothing); an owner is read only from a form that says it ("a subsidiary of", "owned by",
  "Joint venture of", "its owners are", "its sole member is", or shares given by percentages), in the row's own words;
  a round only from a cell with a date, its day and pages from the Capital row of the same company and month. Rows that
  name one company under two names are one company (Golden Pass LNG and Golden Pass LNG Terminal), unless one try lists
  both (Cheniere Energy and Cheniere Energy Partners) or the longer name adds more than a word of the trade (Urenco USA
  is not Urenco). A cell is emptied, and the reader's words kept as its gap and a lead, when a reader of the very try
  the cell comes from wrote that it is wrong or blank: 11 cells. A reader's own correction is never written into a cell,
  because no held page gives it.
- `warehouse/thesis/lists/companies/plants.json`, written by hand: the 48 plants the stored reports count by name, each
  with the words of a held report that say whose it is. LNG's 19 terminals first.
- `company_list.lines_for_writer` (the list as notes for the writer's call) and `company_list.check_report` (a finished
  report against the list: the companies its table lacks, the blank cells the list fills, the plants whose owner its
  table lacks). Both are pure and tested. **Neither is called by a run yet**: see the first point for Samuel below.

**What the nine lists hold** (`python warehouse/thesis/eval/company_lists.py`; the gaps line by line, by niche, in
`docs/state/c950/company_gaps.md`):

| Niche | Companies | Status | Owner | Round | No round applies | Plants (owner, developer or operator) | Gaps: status | owner | round | plant | Missing (leads) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 LNG export terminals | 24 | 23 | 10 | 2 | 14 | 19 (11, 7) | 1 | 4 | 8 | 8 | 4 |
| 02 Leaving the queue | 12 | 9 | 2 | 3 | 6 | 0 | 3 | 3 | 3 | 0 | 2 |
| 03 EV fast charging | 15 | 14 | 2 | 1 | 10 | 0 | 1 | 6 | 4 | 0 | 2 |
| 04 Renewable natural gas | 19 | 17 | 5 | 1 | 12 | 3 (3, 0) | 2 | 3 | 6 | 0 | 2 |
| 05 Geothermal | 21 | 21 | 5 | 5 | 13 | 6 (2, 4) | 0 | 4 | 3 | 4 | 5 |
| 06 Time to connect | 19 | 16 | 2 | 4 | 6 | 0 | 3 | 9 | 9 | 0 | 2 |
| 07 Curtailment | 19 | 15 | 3 | 5 | 11 | 3 (3, 0) | 4 | 4 | 3 | 0 | 5 |
| 08 Wood pellets | 3 | 2 | 0 | 1 | 1 | 3 (1, 1) | 1 | 1 | 1 | 2 | 4 |
| 09 Uranium and enrichment | 19 | 19 | 5 | 1 | 15 | 14 (6, 8) | 0 | 2 | 3 | 8 | 4 |
| **All nine** | **151** | **136** | **34** | **23** | **88** | **48 (26, 20)** | **15** | **36** | **40** | **22** | **30** |

Every one of the 239 filled cells (136, 34, 23 and 46 plants) was read in a stored report and cites a page that report
cites; the validator, run against the reports themselves, finds nothing wrong (`--check`, exit 0). 113 cells are empty
and listed (15 statuses, 36 owners, 40 rounds, 22 plants' owners). Of chain 945's 233 faults on an owner, a status or a
round, 216 are kept as a lead on the company they name; the 30 companies readers of the nine last tries named as missing
are gaps of their niche.

**Against the last tries.** Read against its niche's list (`check_report`), a last try's table lacks 61 companies in
all that an earlier try had (LNG 8, among them Sempra Infrastructure Partners, which both readers of LNG try 5 named as
missing; geothermal 11, time to connect 11, curtailment 15) and 3 plants' owners, and leaves blank 4 cells the list
fills. The lists do not make a table right by themselves: they are what a run would start from.

**Tests.** `tests/test_session28002_company_list.py`, 49: the schema (21: each rule of a cell, a gap, a round, a plant),
the validator against a held document (5), what the builder reads off a row and what it leaves alone (6), the nine lists
(14: each is sound against the reports it names, is what the builder builds today, holds the counts above, holds no
"Not stated", no cell from a reader's verdict; the LNG terminals; the emptied cells) and the two helpers (3). With the
28 thesis test files and sessions 28000 and 28001: 896 passed, 9 skipped, exit 0, on the portable laptop. The whole
suite was not run (the chain's rule).

**For Samuel's ruling.**

- **Ruled yes on 21 December 2026, and built (chain 970, session 30003).** Every run whose niche has a list now gives it to
  the writer after the year's events, and to the search pass that asks after the companies; the run's log ends with what
  the list holds that the report does not tell. `--companies-from none` leaves it out. See `warehouse/thesis/run_lists.py`.
  What stood here before:
- **No run reads the lists yet.** The prompt asked for the list, its schema, its validator and its tests. The step that
  makes 1 January's run use it is small and is not taken here: a `--companies-from` beside `--events-from` in `run.py`
  that puts `lines_for_writer` into the writer's notes, and `check_report` in the run's log. It changes what the writer
  is told, so it should be a decision, not a side effect of this row.
- **The lists live in git, not in the evidence bucket.** The events stores of chain 905 are on the desktop only
  (`runs/c905/events/`), which is why this laptop could not read them. A list in the repository is read by every
  machine and its history is the commit log. If the store should be the bucket `erw-thesis`, `company_list.load` and
  `save` are the two functions to point there.
- **A held page here is a stored report.** The laptop holds no fetched page of chain 930 (they are in the bucket and in
  `runs/`). A cell therefore rests on the report that read the page, cites the page's address, and quotes the report's
  words, not the page's. The first run with the bucket can check each cell's page against the stored passage.
- **Readers' corrections are leads, never cells.** Where a reader wrote the right owner or round (Kimmeridge for
  Caturus, USD 5 billion for Delfin), the list keeps the sentence as a lead and the cell empty, because a verdict is a
  reader's word and cites no held page. 11 cells were emptied this way.
- **A developer or an operator is not written as an owner.** For 20 plants the held words say who develops or runs
  the plant (NextDecade and Rio Grande LNG, Calpine and The Geysers, Centrus and the American Centrifuge Plant). The
  list holds that with its role and still lists the plant's owner as a gap. Counting those as owned would close 20 gaps
  on a verb.
- **One row is a project, not a company** (Plaquemines Expansion in LNG), because an early try's table listed it. It is
  kept, with every cell a gap, so that nothing a try named is dropped silently; a person may strike it. 14 companies in
  all have all three cells empty.

## Part D, mend 3: the year's events and laws of each niche, in the store (session 28003)

**Seen.** The diagnosis's third mend: a list of the year's events and laws for the six niches that have none, each
event followed to its present state and not to its first headline (its faults 3 and 8, which held the score down in 35
of the 64 verdicts). Only LNG, time to connect and curtailment have an events store. Chain 945 coded 395 such faults
(EVENT, LAW, STALE); 13 of them name a held grid beside a number and are not copied, 382 are kept
(`docs/state/c950/event_faults_c945.json`: EVENT 212, LAW 113, STALE 57). As with the companies, each try found its
events again from nothing: of the 187 events the nine lists now hold, 100 are absent from the niche's last try.

**Already on main, not done twice.** Chain 905's events stage (`warehouse/thesis/events.py`) and its three stores, read
by a run with `run.py --events-from`; its leads file (`events.py --leads-file`). Chain 930 tells each regulatory event
both in the twelve months and under Policy (chain 875's design). No niche outside the three had a list, and no list
said where an event stands today. This part adds both, and changes no line of the stage.

**Change.**

- `warehouse/thesis/year_list.py`: the schema (version 1, in its docstring) and the validator. A list is one JSON file
  a niche, `warehouse/thesis/lists/events/<key>.json`, in the events store's own form (same version, same thirteen
  kinds, same fields), so `events.load_store` reads it as it is. Each event adds: `law` (a law, a rule or an order),
  the held document it was read in (`from`), that document's words (`said`), every held document that tells it
  (`told_in`), and its present `state`: `final` (its own words tell a done act; the word is kept), `followed` (a later
  held line on the same matter: its date, sentence, document and pages), `open` (its own words leave it open; the word
  is kept) or `not known`. An open or not known event must be in the list's `gaps`, or the list does not validate.
  With `held`, the validator opens the document an event names and refuses an event whose words do not stand there or
  whose page no document that tells it cites; the same for a later line. No pitchbook.com page is accepted.
- `warehouse/thesis/eval/year_lists.py`: the builder. It reads, newest first, the final packet of a store where there
  is one (`docs/state/c930/packets/final/<key>.md`: the store's events with their ranks and the passages it held), then
  each stored try's twelve months and Policy rows. One event told twice is one: by the stage's own rule
  (`events.same_event`), by an order or notice number in common, by the same agency and a name in common on the same
  day, or by the same written date and three plain words in common where neither side names a project of its own.
  A line is left out with its reason as the stage leaves one out: no page, no primary page, a date outside the twelve
  months. A report's sentence is never put down as a page's passage: a page a report cites carries
  `passages: []` and "cited by <report>; its passage is not held here". Only the three packets give passages.
- The present state is read off held words only, by rule: the list of words is in the builder, the word each state was
  read off is kept beside it. A law, a rule or an order is open where it is proposed, in draft, under appeal or only
  applied for, and final where its words say it was made.
- `warehouse/thesis/lists/events/by_hand.json`: one reader's pass over the nine lists, mine, written by hand, each
  entry with its reason. Seven pairs of held lines no rule was sure of are one event (a judgment told by a sentence
  and by its order's title, a proposal told by the day it was made and the day it was published, and five more). Five
  pairs the rule of one matter made do not hold on reading and are undone (a notice on the proposed CP2 expansion
  paired with a court's ruling on the first CP2 terminal; Cluster 15 paired with Cluster 16). Of the rule's 7 followed
  pairs the reading kept 2. An entry adds no fact, and the builder stops when one no longer names exactly one event.
- The day a page was read (`retrieved`) is the day a held document gives: a stored report's "read 15 December 2026",
  or the day a packet says the stage found its events. 265 of the 295 pages carry one. The other 30 are a Policy row's
  own address, which no report's source list dates: empty, never the day the list was built.
- `warehouse/thesis/lists/events/<key>_leads.txt`: each list's gaps as a leads file the stage reads
  (`events.py --leads-file`): one line for each open or not known event ("What became, by today, of this event of
  ..."), one for each event a report tells from a page the stage does not count as primary, and the readers' lines.
  183 lines over the nine niches. A lead is not a fact: an event joins a store only from a page the stage reads.

**What the nine lists hold** (`python warehouse/thesis/eval/year_lists.py`; line by line in
`docs/state/c950/year_gaps.md`). LNG first, then the six with no store, then the two that have one:

| Niche | Events | Laws, rules, orders | With the page's passages | Final | Followed | Gap: open | Gap: not known | Readers' leads | Left out | Not in the last try |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 LNG export terminals (store) | 40 | 20 | 28 | 27 | 1 | 12 | 0 | 11 | 6 | 19 |
| 02 Leaving the queue | 9 | 4 | 0 | 7 | 0 | 2 | 0 | 5 | 7 | 3 |
| 03 EV fast charging | 19 | 7 | 0 | 13 | 0 | 5 | 1 | 19 | 9 | 9 |
| 04 Renewable natural gas | 18 | 6 | 0 | 15 | 0 | 3 | 0 | 10 | 5 | 9 |
| 05 Geothermal | 22 | 8 | 0 | 22 | 0 | 0 | 0 | 20 | 7 | 13 |
| 08 Wood pellets | 4 | 0 | 0 | 3 | 0 | 1 | 0 | 16 | 3 | 0 |
| 09 Uranium and enrichment | 18 | 10 | 0 | 12 | 1 | 4 | 1 | 11 | 7 | 8 |
| 06 Time to connect (store) | 25 | 14 | 16 | 20 | 1 | 4 | 0 | 4 | 12 | 17 |
| 07 Curtailment (store) | 32 | 13 | 18 | 26 | 0 | 6 | 0 | 14 | 4 | 22 |
| **All nine** | **187** | **82** | **62** | **145** | **3** | **37** | **2** | **110** | **60** | **100** |

The six niches that had no list now hold 90 events, 35 of them laws, rules or orders. Every event's words stand in the
held document it names, and every page is one a document that tells the event cites (`--check`, exit 0). The 60 lines
left out: 34 with no primary page by the stage's rule, 15 that name a held grid beside a figure (queue 3, time to
connect 11, curtailment 1; their sentences are not written down), 7 that cite no page, 4 dated outside the twelve months.

**LNG.** 40 events: the store's 28, with its ranks and passages, and 12 more from the five stored tries. Gaps: 12 left
open by their own words and followed by nothing held, among them the force majeure of 4 March and the attack on Ras
Laffan of 18 March (the diagnosis: "the year's main event told only to March"), four final investment decisions (SPL
Expansion, Delfin, Commonwealth, CP2 Phase 2), FERC's proposed blanket authorization, XRG's purchase at Rio Grande,
the Delfin pipeline rupture and the review of the proposed CP2 expansion. The readers' 11 leads name the same matter
(where Hormuz and Ras Laffan stand in December, the Lake Charles suspension, QatarEnergy's agreements). Left out, and
a lead: the EU's regulation on Russian gas, which the reports tell from EU pages the stage does not count as primary.

**Tests.** `tests/test_session28003_year_list.py`, 46 tests: the schema (13), against a held document (5), the
builder's rules (8), the nine lists (15: sound against the held documents, equal to what the builder makes, the
counts, the stage's loader keeps every event in order, every date inside the twelve months, every page's primary kind
as the stage gives it, a passage only from a packet, a read day only one a held document gives, the hand-written
entries each applied and a stale entry stopping the build, no held grid's figure in a list, a leads file or the gaps
page, LNG's own cases), for the run (5: each leads file is what `leads_lines` makes and parses with the stage's
reader; the stage's `register` offers a writer the events of a list with no model call and keeps each page's read
day). With the 28 thesis test files and sessions 28000 to 28002: 942 passed, 9 skipped, exit 0. The whole suite was
not run (the chain's rule).

**For Samuel's ruling.**

0. **Ruled yes on 21 December 2026: the recommendation at the end of point 1 (chain 970, session 30003).** The leads file
   goes to the paid events stage, whose store the run takes; the list is the check afterwards, which a run now writes in
   its own log. For the run of 1 January 2027, both paid:
   `python warehouse/thesis/events.py --niche "US LNG export terminals" --geography "United States" --store-dir <DIR> --leads-file warehouse/thesis/lists/events/lng_leads.txt`,
   then `python warehouse/thesis/run.py --niche "US LNG export terminals" --geography "United States" --events-from <the store it wrote>`.
1. **No run reads the lists yet, and there are two ways it could.** `run.py --events-from
   warehouse/thesis/lists/events/<key>.json` costs nothing and works on the loader today: on 1 January the stage's
   `register` would offer 184 of the 187 events (three fall outside the twelve months by then). For the six niches that
   path is second-hand: each sentence is a stored report's, with a page's address and no passage. I read the code and
   did not run a report from it: `run.py` checks a figure against a source's cited passages and its title, and a page
   from these lists has no passage, so I expect a sentence's figures to fail that check; and the 30 pages with no read
   day would be stamped with the run's own day. `events.py --leads-file <key>_leads.txt` is the first-hand path: the
   stage searches and reads each lead and keeps only what a page says. It is paid. My recommendation: the leads file
   for the paid run, and the list afterwards as the check of what the new store lacks.
2. **"Final" means the sentence tells a done act, not that the matter is closed.** An issued order, a signed contract
   and a closed round are final; a final investment decision is open, because building follows it. The state is a
   reading by rule, and the word it was read off is kept.
3. **The rule of one matter is weak, and a hand pass stands in for it.** It made 7 "followed" pairs; on reading, 2
   hold (Orano's application and the NRC's draft statement; SunZia delivering and SunZia fully operational). The 5
   undone are in `by_hand.json` with their reasons. After the pass 3 events are followed (the third: the CP2
   expansion's export application, followed by the notice that opens its review, itself open). A second reader
   should go over `by_hand.json`: it is one reader's judgment, mine.
4. **Rank 3 where no stage ranked.** An event read from a report has rank 3; only the three packets carry the
   stage's ranks. The six niches' lists are therefore all rank 3.
5. **Two sentences of one agreement are left as two** where each gives its own facts (IONNA and Circle K on 14 April:
   the stores, and the portfolio taken over). The seven pairs joined by hand were the same fact told twice.
6. **The held grids thin two lists.** 15 lines and 13 readers' lines name a held grid beside a figure and are not
   written down in this public repository, nor is any such title or passage. The queue and time-to-connect lists
   lack exactly those events. The stage's own store, in the bucket, is where they belong.
7. **34 lines have no primary page by the stage's rule** (trade press, a company's page not matched to a party, EU
   pages). Each is a lead line asking for a primary page. Whether an EU institution's page should count as primary
   for the EU's own law is a question for `events.primary_kind`, which this chain did not change.
8. **51 of the 295 page addresses are sec.gov's**, as the stored reports cite them. This chain requested none.

## After a run: a report held against the two lists (session 28004)

Not one of the diagnosis's mends: the check that makes Parts C and D usable on 1 January whatever is ruled on wiring.

- `warehouse/thesis/eval/after_run.py --key <key> --report <PATH>` takes a finished report (a stored `.md`, or the
  tool's own `.json`) and prints, with no model and nothing written: the list's companies the report's table lacks,
  the blank cells the list fills and the plants whose owner the table lacks (`company_list.check_report`); which of the
  year list's events the report tells and which it does not, each with its present state; the events it tells that
  have no present state in the list ("read what the report now says of each"); and the report's lines the list does
  not hold, which are new to the store and are read into it by the events stage, not by this script.
- A report's line tells one event: the same sentence, a sentence the reader's pass joined to it, or one event by the
  builder's rules. A match is by rule, so a line the rule misses is printed as not told: the page is a reader's work
  list, not a verdict. A line that names a held grid beside a figure is counted and not printed.
- With no argument it prints the nine last stored tries as a table:

| Niche | Last try | Companies in the list | Absent from its table | Blank cells the list fills | Plants' owners its table lacks | Events in the list | Told | Not told | Its lines the list does not hold |
|---|---|---|---|---|---|---|---|---|---|
| 01 LNG export terminals | lng_try5 | 24 | 8 | 0 | 1 | 40 | 21 | 19 | 0 |
| 02 Leaving the queue | queue_try3 | 12 | 2 | 0 | 0 | 9 | 6 | 3 | 0 |
| 03 EV fast charging | ev_try5 | 15 | 3 | 0 | 0 | 19 | 10 | 9 | 0 |
| 04 Renewable natural gas | rng_try5 | 19 | 8 | 2 | 0 | 18 | 9 | 9 | 0 |
| 05 Geothermal | geo_try5 | 21 | 11 | 0 | 0 | 22 | 9 | 13 | 0 |
| 08 Wood pellets | pellets_try2 | 3 | 0 | 0 | 0 | 4 | 4 | 0 | 0 |
| 09 Uranium and enrichment | uranium_try3 | 19 | 3 | 0 | 0 | 18 | 11 | 7 | 0 |
| 06 Time to connect | tc_try5 | 19 | 11 | 0 | 0 | 25 | 12 | 13 | 0 |
| 07 Curtailment | curt_try5 | 19 | 15 | 2 | 2 | 32 | 11 | 21 | 0 |
| **All nine** | | **151** | **61** | **4** | **3** | **187** | **93** | **94** | **0** |

The companies are Part C's counts. For the year, 94 not told against Part D's 100 "not in the last try": 6 events are
told by a line of the last try that the list left out, 5 of them because the line names a held grid beside a figure.
No stored try has a line the lists do not account for.

**Tests.** `tests/test_session28004_after_run.py`, 15 tests: the nine last tries (6), a report written for the test (5:
a line word for word is told and a line the list lacks is new, a joined sentence tells the event kept, a line tells
one event, a held grid's figure is counted and not printed, the page), the command (4). With the 28 thesis test files
and sessions 28000 to 28003: 957 passed, 9 skipped, exit 0.

**For Samuel's ruling.** One point: the shape of the report file a paid run leaves on 1 January. The check reads the
tool's report as JSON (alone, or under `report`) and chain 930's stored markdown; if the run keeps its report
elsewhere or in another shape, `read_report` is the one function to change.
