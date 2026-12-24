# Three short editions from the one store (chain 998, session 42110)

Samuel's word, 24 December 2026: three short editions, each under eight pages, for one reader each. The long report lost points because each reader skipped the parts written for the other two. An edition is not a summary of the report:
it is the report its reader would have ordered. It stands alone; nobody who holds it has the long one.

| File | Reader | The one question it answers |
|---|---|---|
| `seed.md` | a partner of a USD 150 million seed fund, cheques of USD 1 to 4 million | which problem is still open to a new firm, who is already on it, and what would leave no company in it |
| `infra.md` | a principal at a fund that puts USD 50 to 300 million into companies and projects with contracts | when does a plant bought for speed earn its cost, who carries the loss when the grid is late or early, and what do the signed terms say |
| `lab.md` | the person at an AI lab who must find 500 MW to 2 GW for the next site and answer for the date | what can I order, by when does it run, what may I lawfully build where, and whose promises have held |

## What you write from

1. `docs/state/c998/agent/aipower/aipower_v4_after.md`: the checked report. Its figures, words and source ids stand; so do its cautions. What its last readers praised: the clauses on a late utility, twelve promises against dates, seven open problems with what would leave no company.
2. `docs/state/c998/agent/aipower/store5.md`: the fifth pass (a national count, federal air rules, more states, who led the rounds, a few sites), each line marked by a second reader. Print from its `right` lines and tables.
3. Behind them, when you need a fact: `store4.md`, `startups4.md`, `funders4.md` in the same folder, `docs/state/c998/ladder.py`, `docs/state/c998/charts/*.csv`. The addresses of every id: `sources5.json`.
4. What three fresh strangers said of the long report: `docs/state/c998/agent/aipower/aipower_v4_after_a.md` (seed), `_b.md` (infrastructure), `_c.md` (lab). Yours is the first thing to answer.

Open no web page. A fact that is in none of these is not in the edition. A sum of your own is allowed: mark it [a], and give it in the file `NAME_sums.md` with each input's id, so that it can be done again.

## The form

- Title: one sentence with the finding for this reader, at most 25 words, no word about batteries. Second line: `United States | 24 December 2026 | N sources | [a] marks a sum worked out here`.
- **The first half page is the answer**: three to five numbered findings, the figure first, each at most 45 words. Then, in one line each: what a backer (or a buyer) must believe, and the opposite belief. The edition holds neither.
- Then four to six parts. **Every heading is a claim.** Prose carries the argument; a table carries what is compared. At most five tables, none with a cell over 14 words or mostly empty. One of them is the thing the reader will copy out and keep.
- Then what is not known, and the dates on which it will be. Then `## Sources`: one line an id, `S65 Williams, 10-Q, third quarter 2026. https://...`, only ids used.
- **Under eight pages in all, sources counted**: `python docs/state/c998/editions/pages.py NAME.md` prints it and counts the pages; seven or fewer passes. That is about 2,600 to 3,100 words before the sources, and 35 to 60 sources. Say less, better: cut what this reader would skip.

## The rules that do not bend

- Every figure stands beside its id, as in the report: [S65], [T5], [a]. Whose word a fact is stands in the sentence when it is a seller's.
- Four states of a megawatt: announced, contracted, being built, running. Never added across. A price a megawatt says what it buys.
- What only the press tells has no figure and no id: the paper and the month.
- No figure of the grid operators PJM, MISO, NYISO, ISO-NE or SPP. No address on a host in `docs/state/c998/closed_hosts.txt`.
- No advice, no ranking of firms, no "we", no "you should". "A buyer who..." is fine. A reading of a law says that it is a reading and not legal advice.
- No em dash. Plain words; a term of the trade is explained once, in half a line. Short sentences with a verb in them. Read it aloud: a sentence no person would write goes. No clipped phrases without a verb, no "it is not X but Y", no rule of three for its sound.
  The strangers quoted these as machine-made: "He can pay well for speed once", "'Runs' is not 'powers'", "the machines turn to backup and power on call", "Two to seven web searches on each turned up...".
- Money as "USD 500 million". Dates as "3 August 2026".

## Before you finish

`python docs/state/c998/editions/check.py NAME.md` (every id known and listed, every listed id used, every figure of a cited sentence found in the store, the report or your sums, no closed host, no em dash, table cells) and `pages.py` both pass. Then read page one again as its reader, with ten minutes and
three other things to read. Write only `docs/state/c998/editions/NAME.md` and `NAME_sums.md`; scratch under `runs/c998/ed_NAME/`. No commit, no push, never rm with a wildcard. Nobody answers questions: take the safe answer and write it in your reply. Reply in at most 12 lines: the title, words, pages, sources,
what you left out on purpose, what the store lacked.
