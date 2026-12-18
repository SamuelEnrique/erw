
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
