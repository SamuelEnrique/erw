# Review, 18 December 2026: what landed after SCV, and what is held (chain 900, window 1, session 21037)

Samuel's word of 18 December 2026, 02:42 PST: "We were not selected to SCV. We do not need the freeze anymore. We can
land everything we've built. The links that we sent to the review committee should become obsolete (stop working)."

Chain 900 lands one change at a time, each through the gate (the suite, the build, check-values and the page checks)
and GitHub's checks, with a snapshot of the 29 pages a visitor reads before and after each deploy. This page is
brought up to date after each landing.

## 1. The reviewer links end (landing 1)

- **The change.** `EXPIRES` in `site/lib/reviewer.ts` moved from the end of 20 December to the end of 17 December
  (`2026-12-17T23:59:59Z`), a moment already past, so every `/r/` address answers the in-review page and a reviewer's
  cookie opens nothing from the deploy on. Samuel's words are the waiver row of `site/lib/reviewer.ts` in
  `docs/reviews/scv-freeze-waivers.md`. The reviewer node tests run their open-link cases on a clock one day before
  `EXPIRES`, and a new case reads the real clock: every token answers the in-review page now.
- **Landed.** Merge `7c2a00f40` at 12:52 UTC (gate on `4004cc9b0`: 14,471 tests passed, 673 skipped; build;
  check-values; routes, cross-checks, CSP; GitHub run 50295066002). Vercel deployed it at 12:55 UTC. The 29 pages:
  0 differences.
- **What reviewer-2's link answered on production** (the testing link of `scv-private\reviewer-links.txt`; no token
  printed or kept):
  - *Before the deploy (11:44 UTC):* HTTP 303 to `/start`, with the reviewer cookie set; `/start` answered the
    reviewer's start page ("Energy Research Warehouse").
  - *After the deploy (12:56 UTC):* HTTP 200 with the in-review page (title "In review | ERW", heading "In review");
    no cookie set; `/start` answers the in-review page.
  - *The cookie it had set that morning:* `/start` and `/grid` answer "In review", and `/api/reviewer` answers
    `{"reviewer":false}`.

## 2. Both freezes end (landing 2)

- **The change.** The SCV freeze (`scripts/scv_freeze.py`) and chain 825's freeze of files (`docs/state/after_freeze.md`)
  end on Samuel's word above. Each freeze's own record carries his words with the date: `END` in `scv_freeze.py` is
  now 17 December, `docs/reviews/scv-freeze-waivers.md` opens with the end, and `after_freeze.md` says its rows are
  made one landing at a time in the order of `docs/reviews/after-freeze-plan-2026-12-17.md`. The two freeze checks
  left the gate in the same landing, so no later landing stops on them.
- **Landed.** Merge `452b861b2` at 13:40 UTC (gate on `c40cd7672`: 14,472 tests passed, 675 skipped; build;
  check-values; routes, cross-checks, CSP; GitHub run 50302191633). Vercel deployed it at 13:44 UTC. The 29 pages:
  0 differences.

## 3. Chain 940's newest row, C940-104 (landing 3)

- **What landed.** Chain 940's branch (`wip/c940-large-load`, sessions 26000 to 26999) at `175f4117f7`: the work of
  its rows C940-1 to C940-104, each of which replaced the one before. C940-1 to C940-103 are marked "superseded by
  C940-104: not landed". The large-load table stays internal; chain 940's questions Q1 to Q7 wait for Samuel.
- **Two rows held before this one.** `held_public` found, in C940-102, a file of the internal table
  `large_load_statements` in a published path (`docs/state/c940/part_e_commission_facts.csv`, 78 rows); chain 940
  took it and its 15 copies out (C940-103). `held_public` does not walk `runs/`, which the repository also publishes:
  the same check run over `runs/c940` and `runs/c925` found three more (`runs/c940/parte/held_rows.csv`,
  `held_rows_next.csv`, `new_facts.csv`); chain 940 took them out (C940-104). Both checks then said "nothing new".
- **One commit.** The branch's earlier commits still carry those files. The landing is one commit made on main from
  the branch's tree (`695957bb4`), so main's history holds none of them. Rewriting the branch itself is Samuel's to
  decide.
- **Landed.** Merge `7056f6d9b` at 16:45 UTC (gate on `fd8463573`: 14,835 tests passed, 675 skipped; build;
  check-values; routes, cross-checks, CSP; GitHub run 50335726545). Vercel deployed it at 16:49 UTC. The 29 pages:
  0 differences.
- **Left tracked, for Samuel to judge.** `runs/c940/parte/held_rows_read.md` (notes on why some figures read in
  public commission documents were not kept, quoting a few) and the `.out` files of counts (rows by utility, no
  figure).

## 4. Row C945-1, Samuel's review made short (landing 4)

- **What landed.** Chain 945's 14 files under `docs/reviews/` and `docs/state/c945/` (the plan for the rows that
  waited, the rulings of 17 December, the thesis diagnosis, the year-end shortlist and their counts).
- **Gated before C940-104 landed.** Its gate passed on `c0517ed2e`. Both landings add rows to
  `docs/state/landing_request_window1.md`, and the one conflict there was resolved by keeping both sections; against
  C940-104's head the change was then exactly C945-1's files, and the tests that read landing files passed.
- **Landed.** Merge `70a695561` at 17:15 UTC (GitHub run 50342354587). Vercel deployed it at 17:18 UTC. The 29
  pages: 0 differences.

## 5. The rows of `docs/state/after_freeze.md`, in the plan's order

Each in its own landing, each gate on the branch with main merged, each pushed with a before and after snapshot.

- **AF4, chart labels that ran together (landing 5).** Both category axes of the finding cards
  (`site/lib/findingchart.ts`, `site/lib/discoverychart.ts`) print about twelve labels past 60 categories and let
  ECharts hide any that would still overlap; up to 60 categories the axis is as it was, and no figure or tooltip
  changes. Merge `e5c15fea0` at 17:58 UTC (gate on `f9561a59f`: 14,476 tests passed, 675 skipped; GitHub run
  50347920405). Vercel 18:01 UTC. The 29 pages: 0 differences.
- **AF1, AF2, AF3 and AF6, the Thesis Builder page (landing 6).** The three reports under the bar leave the internal
  list too, so no reader's "Finished reports" lists any. The table of runs loses its PitchBook column (no run holds an
  answer) and counts the report's own Companies tab (migration 043, `thesis_list`, applied after the deploy: of 63
  finished runs 1 now counts 0, against 55 before; its rollback is in `warehouse/supabase/rollbacks/`). A drawn
  series' source line names its table's license when the run recorded it (no stored run has yet). A listed company or
  a subsidiary with no round in a cited source has an empty "Latest round" cell; any other reads "none in a cited
  source". Read on the gate's server: the enrichment report of 6 December shows Centrus and its three subsidiaries
  with empty cells and Global Laser Enrichment with "none in a cited source"; a report of 6 October draws as before.
  Merge `02ad7fd77` at 18:53 UTC (gate on `2011349dd`: 14,476 passed, 675 skipped; GitHub run 50355919553, whose
  merge job ran the suite again after the daily run's push). Vercel 18:57 UTC. The 29 pages: 0 differences.
- **AF12, the Thesis Builder's two method notes (landing 7).** The 4 and 26 lines of `f62fded6d` on the year's events
  stage. Its first gate failed check-values only: the California carbon intensity of 15 December changed in Supabase
  (153.9698 to 153.9697) between the gate's build and its check, while GitHub's daily run loaded the live set; nothing
  in the change touches that page. The second gate passed on `49b2aeaf9` (14,839 passed, 675 skipped). Merge `7d15909fa` at
  19:26 UTC (GitHub run 50366132139). Vercel 19:29 UTC. The 29 pages: 0 differences.
- **AF5, Ask does not grade a claim (landing 8).** Rule 14 of Ask's prompt: an answer that checks a claim gives the
  figures and says whether they bear it out, with no word that grades it, and names a grid operator by its own name.
  Its first gate failed one test, a node test that counted thirteen rules; it counts fourteen now. The second gate
  passed on `c14e2fbd9` (14,841 passed, 675 skipped). GitHub's checks passed; its merge job failed twice at checkout
  (20:02 and 20:04 UTC: the runner's git fetch from github.com broke off) and merged on the third try: merge
  `593888a38` at 20:15 UTC (GitHub run 50371979044). Vercel 20:18 UTC. The 29 pages: 0 differences. Whether answers
  keep the rule can be read only once model calls resume (1 January 2027).

## 6. What is held, and why

- **AF14** (the note on testing Research) and **AF10, AF11, AF13 and AF15**: Part 2 of
  `docs/reviews/rulings-2026-12-17.md`, which takes effect on 21 December if Samuel says nothing ("If you say nothing,
  each takes effect on 21 December"). Steps 5 and 6 of the plan.
- **AF7 and AF8**: they need Samuel's yes, as the plan says.
- **The six questions of Part 1** of `docs/reviews/rulings-2026-12-17.md`: his to answer.
- **Chain 940's questions Q1 to Q7**: the large-load table stays internal until he answers them.
- **The stale IEA row of the live `sources` table**: on 18 December at 01:53 UTC only that row differed from
  `sources.csv`. His word of 17 December has `load.py --prune` run under the data lock after the data machine's run,
  then the live-set load, if that is still the only difference. The data machine's run of 18 December took the lock at
  17:44 UTC and still held it when this page was written; the prune follows it, and its result goes in the progress
  file of chain 900 (`docs/state/progress_c900.md` on `wip/c900-notes2`).

## 7. For Samuel

- `held_public` walks `site/public`, `site/data`, `docs`, `package` and `exports`, not `runs/`, which the repository
  also publishes. Today's same check over `runs/c940` and `runs/c925` found three files of an internal table. Every
  landing before today went without that check.
- The branch `wip/c940-large-load` still carries the internal file in its earlier commits (first in `4564bf9824`),
  on the remote. Main does not. Rewriting the branch is his to decide.
- A gate's check-values can fail when a daily run loads the live set between the gate's build and its check (AF12's
  first gate). The gate was run again; no rule was changed.
- GitHub's daily run held the data lock from 14:34 to after 17:40 on 18 December; the data machine's run waited and
  took the lock at 17:44, inside its 60-minute wait. On 17 December it missed.
- Claude Code stopped one of this window's background waits at about 19:35 UTC because the machine ran short of
  memory while the data machine's run loaded the live set (4.1 GB free a minute later). Nothing of a landing was lost.

## 8. This page (landing 9)

The ledger rows C940-104 and C945-1 of `docs/state/landing_request_window1.md` are marked landed in the same landing.
After it, nothing waits on chain 900's list of 18 December but what section 6 names.
