# Chain 1007 progress (personal-laptop, third window, sessions 48000 to 48999): the words of every page

Times UTC. Model spend USD 0 (no model API called; the helpers and the readers are this window's own). Branch `wip/c1007-words`, worktree `erw-c1007`, a sparse checkout of `docs/` and `site/` without `site/public`. Nothing under `site/` is changed and nothing lands from here. For Samuel: `docs/reviews/review-2026-12-25-words.md`.

## If this window stops here (kept current)

- Everything done is on GitHub on `wip/c1007-words`. The new words of each page are `docs/state/c1007/pages/<file>.json`; `check.py` there says which pages are missing or faulty (`docs/state/c1007/pages.csv` is the list), and `brief_helpers.md` says how a page is written.
- The order: (A) every page of `pages.csv` written by six helpers; (C) three fresh readers a page, each alone, seeing only the new words, answers in `docs/state/c1007/readers/`, a page mended and read again until none gets it wrong; (D) one meaning a word, in `terms.csv`; (E) the review page, built from the files. Go on with the first of these that is not finished.
- Each step is sent with `send.py "<subject>" "<log line>"`: it runs main's `held_public` over `docs/` (`held.py`), commits and pushes this branch only.

## Chosen without a person

- The worktree reads the site as `origin/main` had it at `324251bda6` (25 December 2026): "words today" are that commit's.
- Data files under `site/public` are not checked out, as asked. They are the pages' own data files, so they are read one at a time from git (`git show origin/main:site/public/...`); no warehouse table is read.
- Pages that stay shut by the lists of 21 and 22 December (Thesis Builder, Deals, Equities, Contracts, Shoulder, Digest, Roundup, Email, method notes, Licenses, Data standard) get no new words. The four that wait on Samuel (Research, Datacenters, Ask, About) do, so that they are ready.
- Many pages read the live set and have no data file here. Where a committed file holds the same figure it is named; where none does, the sentence has no figure and says so in its row.
- This laptop runs on its battery and sleeps after three minutes idle when unplugged. Its power settings are the owner's and were left alone; a notice was sent.
- `held_public` here sees 7 of the 167 tables it compares with (the rest are not on this laptop), so it is a weaker test than on the data machine. No figure of a grid that waits on a license is used at all.

## Steps

- 21:51 UTC 25 December: start. No branch, worktree, file or note named c1007 before it; no commit, branch or queue file names a session from 48000 to 48999.
- 22:00 UTC 25 December: `held.py` runs main's own `held_public` over this worktree's `docs/` in three parts side by side (20 seconds, 87 in one piece): exit 0, nothing new.
- 22:13 UTC 25 December: the brief for the six helpers, 57 settled words (terms.csv), the page list (pages.csv), the checker, and /industry finished as the example.
- 22:19 UTC 25 December: six helpers at work since 22:15; the readers' setup tried on /industry (three readers, each alone, seeing only the new words).
- 22:29 UTC 25 December: ten pages written by the helpers; nine readers on /industry and /storage: six of the last six would click; five settled definitions mended from the engineer's faults (a megawatt is not a rate of power); homes.py gives the megawatt a scale from the site's own file.
- 22:46 UTC 25 December: 36 of 85 page files written; round 2: 21 readers on 7 pages, all 21 would click, 88 phrases not understood, 101 called wrong, 40 that do not sound like a person: lessons.md holds what they taught and what is settled since; /industry mended a second time, its line now answers its title; rounds 3 and 4 (78 readers, 26 pages) are out.
- 22:57 UTC 25 December: review.py builds docs/reviews/review-2026-12-25-words.md and one list of labels a page under docs/reviews/words-2026-12-25/; clashes_settled.csv: 43 words with more than one meaning, 88 lines of code named and found; the five pages that gain most are chosen (home, the films, the battery page, the network page, prices); helper A's fifteen pages are done; 78 readers are at work on 26 pages.
- 23:04 UTC 25 December: Rounds 3, 4 and 5: 42 of the first 46 readers would click; terms.csv has 79 definitions; labels.csv and unify.py give one label to one button; the numbers review is read to row C1003-111 (forecast and supply: do not open).
- 23:06 UTC 25 December: Rounds 3, 4 and 5; terms.csv has 79 definitions; labels.csv and unify.py give one label to one button; the numbers review is read to row C1003-111 (forecast and supply: do not open). The first try at 23:05 was refused: a file came or went while held.py counted (3,126 handed out, 3,125 in docs/); nothing was found in any file.
- 23:19 UTC 25 December: Rounds 5 to 7 so far; needs.csv lists 28 pages whose new words are true only after a change in code or data; SPP and battery unit defined again.
- 23:29 UTC 25 December: All 85 pages written. Rounds 5, 6 and 7 kept (120 readers). Definitions and label rules settled from their remarks; the review page is built from a finished copy.
- 23:43 UTC 25 December: Round 9: 30 of 33 would click (forecast: 1 of 3, being rewritten). The numbers review is read to row C1003-152: conditions and curtailment_where_when must not open as they stand. onelines.py puts one sentence under every title; held_words.py finds today's words that tests hold. Rounds 10 and 11 (84 second readings) are out.
- 23:53 UTC 25 December: Round 8 kept: 37 of 39 would click. The page of every grid side by side is written (86 pages). The numbers review is read to row C1003-181: nine of our pages should not open as they stand. review_top.md now holds ten questions, what landing needs and what the readers taught; changed.py says what changed on a page since its last readers. Rounds 10 and 11 run.
- 00:09 UTC 26 December: Rounds 10 and 11: 73 of 84 would click (not: board, demos, shared, supply, tour, caiso_alerts, conditions, data, in_review). Helpers B, C, D, E and F are through. Ten openings rewritten from those answers: supply, board, demos, shared, caiso_alerts, conditions, data, in_review, home (one label), event_cold_2025 (one clause taken out: its price stood in a warehouse table and not in a file of the page). Rounds 12 and 13 run.
- 00:15 UTC 26 December: All six helpers are through: 86 pages, 0 faults. A cold proofreader read the fixed parts: the review now says that its readers were an AI model playing three people, two states no longer share one wording (what we may not show, and what a publisher only sells), eight definitions are mended, five references to code corrected, and every grid operator a page names is defined there. Rounds 12, 13 and 14 run (126 readings).
