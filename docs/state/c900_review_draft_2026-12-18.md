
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
  in the change touches that page. The second gate passed on `49b2aeaf9` (14,839 passed, 675 skipped). GitHub run
  50366132139.
- **AF5, Ask does not grade a claim (landing 8).** Rule 14 of Ask's prompt: an answer that checks a claim gives the
  figures and says whether they bear it out, with no word that grades it, and names a grid operator by its own name.
  Its first gate failed one test, a node test that counted thirteen rules; it counts fourteen now. Whether answers
  keep the rule can be read only once model calls resume (1 January 2027).

## 6. What is held, and why

- **AF14** (the note on testing Research) and **AF10, AF11, AF13 and AF15**: Part 2 of
  `docs/reviews/rulings-2026-12-17.md`, which takes effect on 21 December if Samuel says nothing ("If you say nothing,
  each takes effect on 21 December"). Steps 5 and 6 of the plan.
- **AF7 and AF8**: they need Samuel's yes, as the plan says.
- **The six questions of Part 1** of `docs/reviews/rulings-2026-12-17.md`: his to answer.
- **Chain 940's questions Q1 to Q7**: the large-load table stays internal until he answers them.
- **The stale IEA row of the live `sources` table**: on 18 December at 01:53 UTC only that row differed from
  `sources.csv`, so `load.py --prune` runs under the data lock after the data machine's run, as his word of 17
  December asks.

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
