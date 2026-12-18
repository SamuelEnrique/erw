# Thesis Builder mends for the paid run of 1 January 2027 (chain 950, 18 December 2026)

For Samuel. Internal. Branch `wip/c950-thesis` only: nothing landed, nothing deployed, no file under `site/` changed, no
model called (USD 0), no request to sec.gov or a paused publisher. Four mends of
`docs/reviews/thesis-diagnosis-2026-12-17.md`, in the order asked, and one check for after a run. Each is a row, C950-1 to C950-5, in
`docs/state/landing_request_window1.md` on this branch, not requested of any window. The full record, with the points
for your ruling under each part, is `docs/state/c950/mends.md`.

## What each mend changes

| Part | Mend | What changes | Measured on chain 930's stored reports | Its tests |
|---|---|---|---|---|
| A | 2, empty lines | `warehouse/thesis/empty_lines.py`, called when a report is assembled: takes out a line that only counts its table, a policy line with no link to the niche, and a second telling of one event | 59 of 517 lines taken out in 38 reports, none a reader called useful (two were named in a reader's praise; each was read in its verdict). 24 acts still told in two sections are left for a ruling | 29 |
| B | 5, the money section | `warehouse/thesis/money.py`, called when a report is assembled: classes every Capital row from its own words; new money of the twelve months leads; a refinancing, a grant or a project's cost is labelled and never leads; with no venture round found, the section says so and where the tool looked | 189 rows in 32 money sections: 90 new money, 64 not new money, 35 older; 0 rows and 0 sentences lost. Of chain 945's 95 coded money faults: 25 answered, 31 now said plainly, 4 not seen by the rule, 35 not the rule's to mend (the money is the store's to find) | 37 |
| C | 1, the company list | `warehouse/thesis/company_list.py` (schema, validator) and nine lists in `warehouse/thesis/lists/companies/`: status, owner, latest round with date and page, or "no round applies"; the owner of each plant a report counts. Filled only from the stored reports | 151 companies, 136 statuses, 34 owners, 23 rounds, 88 with no round applying, 48 plants. 113 cells empty and listed, never guessed. The last tries' tables lack 61 companies an earlier try had | 49 |
| D | 3, the year's events and laws | `warehouse/thesis/year_list.py` (schema, validator) and nine lists in `warehouse/thesis/lists/events/`, in the events store's own form, each event with its present state: final, followed, open or not known. LNG first, then the six niches that had no list. Each list's gaps are also a leads file for the events stage | 187 events, 82 laws, rules or orders (the six: 90 and 35). 145 final, 3 followed, 39 with no present state held. 100 of the 187 are absent from their niche's last try | 46 |

The five sessions' tests: 176 (the four mends 161, the check for after a run 15). With the 28 thesis test files:
**957 passed, 9 skipped, exit 0** on the portable laptop.
The whole suite was not run (the chain's rule); the gate runs it.

## What is live in a run, and what is not

- **Parts A and B act in every run** once the branch lands: `run.market_report` calls both. Neither calls a model.
- **Parts C and D are in the store and no run reads them yet.** Wiring is yours to rule on (`mends.md`, Part C point 1
  and Part D point 1). For Part D the free path (`run.py --events-from` a list) is second-hand for the six niches: a
  stored report's sentence with a page's address and no passage, and by the code I expect its figures to fail the
  run's number check. The first-hand path is the leads file (`events.py --leads-file`), which is paid.
- **One command works on 1 January whatever you rule.** `python warehouse/thesis/eval/after_run.py --key lng --report
  <the report>` holds a finished report against both lists, with no model: the companies its table lacks, the events
  of the year it does not tell, each with its present state, and its lines the store does not hold yet. On the nine
  last stored tries it finds 61 of 151 companies absent and 94 of 187 events not told. A match is by rule: it is a
  reader's work list, not a verdict.

## The gaps still open, by niche

A gap is a cell or a state no held page gives. A lead is a reader's line: it fills nothing. Line by line:
`docs/state/c950/company_gaps.md` and `docs/state/c950/year_gaps.md`.

| Niche | Companies | Empty: status | owner | round | plant owner | Companies readers named missing | Events | No present state held | Readers' leads on events | Lines left out |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 LNG export terminals | 24 | 1 | 4 | 8 | 8 of 19 | 4 | 40 | 12 | 11 | 6 |
| 02 Leaving the queue | 12 | 3 | 3 | 3 | 0 of 0 | 2 | 9 | 2 | 5 | 7 |
| 03 EV fast charging | 15 | 1 | 6 | 4 | 0 of 0 | 2 | 19 | 6 | 19 | 9 |
| 04 Renewable natural gas | 19 | 2 | 3 | 6 | 0 of 3 | 2 | 18 | 3 | 10 | 5 |
| 05 Geothermal | 21 | 0 | 4 | 3 | 4 of 6 | 5 | 22 | 0 | 20 | 7 |
| 06 Time to connect | 19 | 3 | 9 | 9 | 0 of 0 | 2 | 25 | 4 | 4 | 12 |
| 07 Curtailment | 19 | 4 | 4 | 3 | 0 of 3 | 5 | 32 | 6 | 14 | 4 |
| 08 Wood pellets | 3 | 1 | 1 | 1 | 2 of 3 | 4 | 4 | 1 | 16 | 3 |
| 09 Uranium and enrichment | 19 | 0 | 2 | 3 | 8 of 14 | 4 | 18 | 5 | 11 | 7 |
| **All nine** | **151** | **15** | **36** | **40** | **22 of 48** | **30** | **187** | **39** | **110** | **60** |

Three things the table does not show:

- **Geothermal's zero is not a clean bill.** Every held line of its year tells a done act, but its readers left 20
  leads: the story they missed (Fervo after its listing, a law of 3 December) is in no held page.
- **Wood pellets is thin everywhere**: 3 companies, 4 events, 16 readers' leads. Two tries only.
- **The queue and time-to-connect lists lack the held grids' events.** 15 lines name a held grid beside a figure and
  are not written down in this public repository.

## Which niche to run first on 1 January

**LNG export terminals.**

- It is the nearest to the bar of the six niches that did not pass (best 6 and 7, last 6 and 6), and each of the three
  things the diagnosis says held it down now has a mend that bites: filler (Part A takes 2 of its last try's 24
  lines), owners of plants (19 terminals listed: 11 with an owner, 7 with a developer or operator, 8 owners still a
  gap), and the year's main event told only to March (in the year list as open: the force majeure of 4 March and the
  attack on Ras Laffan of 18 March, with the readers' leads on where Hormuz stands in December).
- It has an events store: 28 of its 40 events carry the store's own passages and ranks. A leads run adds to a
  first-hand store and does not start from nothing. Its leads file is 26 lines.
- Its company list holds 23 of 24 statuses, and Part B found 7 rows of new money among the 10 of its last try, so
  its money section has new money to lead with.

What the LNG run needs before the writer is called: the leads file through the events stage
(`warehouse/thesis/lists/events/lng_leads.txt`), then the 8 plant owners and 8 rounds the company list names as gaps.

Not first: time to connect (21 company cells empty for 19 companies, and its held grids' events are not in the
list), EV fast charging (no row of new money in any of its four read tries), and wood pellets (two tries, too thin to
judge a mend on).

## Still open after this chain

- The rulings under each part in `docs/state/c950/mends.md` (Part B five points, Part C six, Part D eight).
- Mend 4 of the diagnosis (the missing tables for a niche's own question) was not part of this chain.
- The year lists' states are read by rule, and the one reader's pass over them is mine
  (`warehouse/thesis/lists/events/by_hand.json`: 7 pairs of lines joined as one event, 5 "followed" pairs undone, each
  with its reason). A second reader should go over it.
