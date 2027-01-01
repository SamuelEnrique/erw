# Chain 1015, session 49402: chain 1010's method fixes that may land, in five batches

Written 2027-01-01T14:17Z (UTC, read from the clock) on lab-desktop. Nothing is landed: every push went to a `wip/`
branch. The gate and the landing are the orchestrator's.

- Source: `origin/wip/c1010-methods`, 164 commits ahead of main, cut at f6e758a518.
- Worktree: `C:/Users/Shared/Documents/erw-c1015m`, branch `wip/c1015-methods`, cut from origin/main 6efb17e842
  (origin/main still stood there at 14:17Z, by `git ls-remote`).
- The branch: 109 commits on origin/main, linear: 104 picks of chain 1010 (`git cherry-pick -x`, oldest first) and 5
  mends of this session. 422 files changed against origin/main.
- Working files: `C:/Users/Shared/Documents/erw/runs/c1015/methods/` (`inventory.tsv`, `commits.tsv`, `landed.tsv`,
  `batches.tsv`, `decisions.tsv`, `conflicts.tsv`, `skip.tsv`, the scripts, and every test output).

## 1. At the top: what the orchestrator must know before gating

1. **Batch 5 touches a live page** (two files the four live pages share). See section 6. Batches 1 to 4 change no file
   in the live pages' import closure.
2. **One test of this branch fails on a copy that has `site/node_modules`, and skips on a copy that has none**:
   `tests/test_c1010_export.py`, `TheRecord.test_the_sentences_are_drawn_from_the_kept_reads` (batches 3, 4, 5). It asks
   for TEA-24's sentence "Its exports are about the output of the Palo Verde nuclear plant ...", which
   `site/lib/problems.ts` draws only when Salt River Project is the network's biggest exporter within 25 percent of Palo
   Verde's megawatts. Main's network snapshot moved after chain 1010 wrote the test (27 to 29 December 2026) and the
   page now draws its other sentence. The page is right; the test is bound to a date. Not mended here (the mend would be
   a choice about chain 1010's test). On the suite gate's clean copy (no `site/node_modules`) it skips.
3. **Main's own failures**: on origin/main, in this worktree with `site/node_modules` and no keys, 16 modules have
   failing tests that read live tables or date-bound figures (list in section 7). Every batch's failures were run again
   on origin/main in the same worktree: they fail the same way there.
4. **The TAX tests load only from the repository's root**: `tests/test_c1010_tax01.py`, `tax09`, `tax10`, `tax11`,
   `tax12`, `tax14`, `tax15`, `test_c1010_p2_severance.py` and `test_c1010_taxfig.py` import `tests.c1010_sev`. From the
   root (`python -m unittest discover -s tests`, as the gate runs) they pass; `ten.sh`, which runs inside `tests/`,
   cannot import them ("No module named 'tests'").
5. **`npx tsc --noEmit` needs two generated things on a fresh worktree**: `node scripts/build-waits.mjs` (writes
   `site/content/waits.json`) and `npx next typegen` (the route types `PageProps` and `LayoutProps`). Without them tsc
   prints 13 errors on origin/main itself. With them tsc exits 0 at every batch head. `npm run build` was not run.
6. **Batch 3 holds 48 items, not thirty**: the problem sets' items (TEA) share one kept record (9e2f216e06) and the
   /severance items (TAX) one set of kept figures (74de76fc49); a batch cut between an item and its record fails
   `tests/test_session7534_problem_sets.py`. Batch 2 stops before TEA-04 for the same reason.
7. **Three kept files differ from chain 1010's** because an OWNER item is not on the branch (section 4, mends 1 and 2):
   the /severance figures hold the figures without TAX-06, and the problem sets' record holds 150 checks, not 152.
   Whoever lands TAX-06, TEA-11, TEA-13 or TEA-14 later must write those files again with the repository's scripts.
8. Twenty-nine landed rows still owe a rebuild of a table or a stored file (section 8). Their words are committed; the
   builders were not run here (no data lock was taken, nothing under `warehouse/output` was touched).

## 2. The batches

| batch | branch (pushed) | head | picks | mends | items | tests of the batch | tsc | live page |
|---|---|---|---|---|---|---|---|---|
| 1 | `wip/c1015-methods-b1` | 4b5b7d7524 | 30 | 0 | 32 | 763 modules, 6,753 tests: 14 failures, all main's own | 0 | no |
| 2 | `wip/c1015-methods-b2` | 66e323169b | 22 | 0 | 24 | 347 modules, 3,889 tests: 12 failures, all main's own; 1 error of the one-process run | 0 | no |
| 3 | `wip/c1015-methods-b3` | c33b6f01f9 | 37 | 3 | 48 | 481 modules, 4,984 tests: 15 failures, 14 main's own, 1 the date-bound test of item 2 above | 0 | no |
| 4 | `wip/c1015-methods-b4` | 315aca3f88 | 8 | 2 | 15 | 363 modules, 3,636 tests: 8 failures, 7 main's own, 1 the same date-bound test | 0 | no |
| 5 | `wip/c1015-methods-b5` | 00b85786bd | 7 | 0 | 7 | 241 modules, 3,111 tests: 9 failures, 8 main's own, 1 a stale generated file of this worktree | 0 | **yes** |

Each batch's branch holds the batches before it. The ids of each batch are in `batches.tsv` and, commit by commit, in
`landed.tsv`. Each item's own test (the `tests/test_...` its row names) printed exit=0 after its pick.

How a batch's tests were chosen (`select_tests.py`): every module under `tests/` whose text names the base name of a
file the batch changed (for a base name more than 40 modules name, such as `page.tsx`, only the modules that also name
the file's folder), every test file the batch itself changed, and the site-wide modules 408, 5161, 177, 5153, 469,
5171, 147, 78 and 103 with 3701 and 241c. They ran in two processes side by side, never more, from the repository's
root, with no keys and `ERW_LOCK_EXEMPT=1` (`batch_tests.sh`, `run_mods.py`); a failing module was then run on
origin/main in the same worktree (`baseline.sh`).

At the tip, with `site/node_modules` moved aside as the suite gate's clean copy has none: the 132 test files the
branch adds or changes, 842 tests, exit 0, 198 skipped (`bt_nonode.log`). The whole suite was not run here.

## 3. Counts by class

Rows of the items table (220) and ids (224):

| class | rows | ids |
|---|---|---|
| LAND | 124 | 126 |
| OWNER | 48 | 48 |
| LEFT | 33 | 33 |
| REBUILD (no commit) | 11 | 13 |
| NOTDONE (no commit) | 4 | 4 |

The OWNER table holds 50 ids; two of them, GEN-05 and IMP-16, have no commit and are counted under NOTDONE.

The 164 commits (`commits.tsv`): 102 LAND picked as they are; 2 fix-ups picked and then mended (74de76fc49,
9e2f216e06); 1 fix-up split by item (2a5ea514e9, brought in part by two mends); 35 OWNER; 7 that join LAND-able ids
with an OWNER id (LEFT); 7 LEFT for a reason of their own; 10 not carried (nine that write only the progress file, the
report or `runs/`, and a66313298b, whose one other hunk swapped two comments on lines mend 2 removes). No merge commit.

## 4. The mends (five commits of this session, each named "Chain 1015 (session 49402): ...")

1. ce327241dd, batch 3, **the /severance kept figures without TAX-06**. 74de76fc49 wrote
   `replication/severance/page_figures.csv` and `.json` with TAX-06 on the branch. They were written again by the
   repository's own `replication/severance/replicate.py --tables <main checkout's warehouse/output, read only> --now
   2026-12-29T11:35:24Z --write`: 648 of 648 inside the tolerance, 0 differ, exit 0. Twelve keys of the sample lease's
   Louisiana condensate lines differ from chain 1010's file (207.97 and 207.23 where it had 204.07 and 203.53, and the
   sums that hold them). No figure was typed by hand.
2. e936883d09, batch 3, **the problem sets' kept record without TEA-11, TEA-13 and TEA-14**. 9e2f216e06 was carried
   because without it TEA-02 and TEA-08 break `tests/test_session7534_problem_sets.py`. Then:
   `replication/problem_sets/page_figures.json` questions c3, c5 and e4 (question, answer, steps, words: 8 fields, no
   figure moved) were replaced from the replay of the pages on this branch; the count "152 checks, 152 pass" became
   "150 checks, 150 pass" in `tests/test_session7534_problem_sets.py` and `docs/methods/problem_sets.md` (replicate.py
   on this branch: 150 checks, 150 pass, 0 differ); the drawn list of `tests/test_c1010_export.py` lost the three
   items' sentences. Questions e1 and e2 were left as chain 1010 kept them (they follow main's network snapshot: item 2
   of section 1).
3. c33b6f01f9, batch 3, **`data/forecast/gas.json` in CLIENT_DATA** of `tests/test_session5161.py`: the pick of
   620b8e4c74 makes the browser-side calculator of /severance import it. The entry and its words are chain 1010's
   (from 2a5ea514e9). The file was read whole first: published figures with their sources, no held grid's id.
4. 9e85d22e9e, batch 4, **`site/scripts/c1010-cop-draw.mjs`**, brought alone and byte for byte from cfec95b493: the
   test of QRY-05, QRY-06 and QRY-07 (`tests/test_c1010_p2_aienergy.py`) runs it. The rest of cfec95b493 holds OWNER
   items and is not brought.
5. 315aca3f88, batch 4, **2a5ea514e9 split by item**: brought, BIL-12's skip of its drawn test on a copy with no
   `site/node_modules` and IMP-02's `data/forecast/jedi_wind_property_tax.json` in CLIENT_DATA (read whole first: the
   public JEDI model's cells by state). Not brought: the CLIENT_DATA entries of BAT-04 (two storm files) and ECO-12
   (the tie file), `tests/test_session241c.py` (BIL-03), and `replication/analysis/page_figures` (SIT-01 and ECO-11).
   The split was clean: `tests/test_session5161.py`, `3701`, `241c` and `test_c1010_bil12.py` exit 0 without those parts.

## 5. The conflicts

Settled inside the pick (six). In each, the other side was a line of an OWNER item, and that line was not brought:

| commit | ids | file | how it was settled |
|---|---|---|---|
| d8b8c535a6 | SIT-05 | `tests/test_c1010_sit02.py` | SIT-05 changed one line of the test SIT-02 (OWNER) added; the file is not on the branch, the change is dropped |
| 5aff777b7a | SIT-10 | `docs/methods/siting.md` | SIT-10's decision kept with its own number (40); the decision 39 of SIT-01 (OWNER) and its two bullets not brought, so the list runs 38, 40 |
| 27c94fba34 | TAX-09 | `site/data/severance_rules.json` | the "changes" list: TAX-09's line kept, TAX-06's (OWNER) not brought |
| 185d59cc82 | TAX-10 | `site/data/severance_rules.json` | the same list: TAX-10's line kept, TAX-06's not brought |
| c65ed5630e | TAX-12, TAX-22 | `docs/methods/severance.md`, `site/app/severance/page.tsx` | two lines side by side: the branch's first line kept (without TAX-06's "and condensate"), TAX-12's second line taken |
| 620b8e4c74 | TAX-02, 03, 07, 08, 17, 18, 19, 20 | `site/app/severance/page.tsx` | `<MarketingCosts />` added to the branch's line; TAX-06's two words not brought |

No conflict was settled by choosing a figure. Aborted or undone (six commits, eight ids, all LEFT): see the next section.

One pick was put off and not lost: GEN-13 first conflicted in the one-line generated `site/data/data_faults.json`
because FOR-17, which writes the file before it, was held for batch 5. GEN-13, LIB-01, LIB-17 and LIB-09 were then
picked after FOR-17, in the branch's order, and each was clean.

## 6. What touches a live page

The live pages are `/demos`, `/demos/battery`, `/demos/network` and `/demos/datacenter` (`site/lib/release.ts`, not
edited). Their import closure was computed from the pages' own imports (`closure.py`: 36 files; the data paths five of
them name as plain strings are listed beside them) and set against every batch's changed files (`live_check.sh`;
`closure_all.txt`, `changed_all.txt`). The films' own data, `site/data/demos`, is not changed.

Across the whole branch (422 files) two files of the closure change, both in batch 5:

- **AIE-02** (38e9011083): `site/lib/pages.ts`, the `line` of the `/ask` entry in `GROUPS`. `components/Nav.tsx`
  imports the list and draws the labels, not `line`; `app/demos/page.tsx` draws `line` from `lib/demos.ts`, another
  list. By reading, no live page shows a changed word. The snapshot comparison will say.
- **FOR-05** (ddefe492ce) and **FOR-17** (d13c9e93bd): `site/next.config.ts`, three added file-tracing entries
  (`/demand`; `/forecast`, `/forecast/rows`, `/forecast/net`). No entry of a live page changes; the file is the build's
  configuration, so it is named here.

No file under `site/app/demos`, `site/data/demos` or `site/public/demos`, not `site/lib/demos.ts`, no style file and
no shared component changes anywhere on the branch. SIT-11, which does change the demos, is OWNER and is not here.
GEN-13, LIB-01, LIB-17 and LIB-09 ride in batch 5 only for the generated file's order.

## 7. Test findings that are not the branch's

Modules that failed in a batch's run and fail the same way on origin/main in this worktree (with `site/node_modules`,
no keys): `test_audit_allgrids_3`, `test_session1137`, `14101_generator`, `143`, `148`, `15210_research`, `15806`, `161`,
`168_ask`, `17030`, `1880`, `7534_problem_sets` (the kept figures with node), `7601_map`, `8410_events_regions` (2),
`8430_supply_regions` (2), `8901_problem_sets_country`: 16 modules. Not every batch's run held every one of them (a
module is run when the batch changes a file it names), so a batch's line lists only those its own run met.

- `test_audit_policy_4` gave one error in batch 2's one-process run (`module 'fields' has no attribute 'status'`: two
  modules named `fields` in one process). Alone it exits 0. The batch changes no `fields.py`.
- `test_session1011` failed once at batch 5 on this worktree's stale generated `site/content/llms.json` (AIE-02 changes
  `package/llms.txt`). After `node scripts/build-content.mjs` it exits 0. A copy without the generated file skips it.
- `tests/test_session8901_problem_sets_country.py` writes `replication/problem_sets/country_answers.csv` and
  `country_inputs.csv` again when it runs with node (on main too). The two files were put back each time
  (`git checkout --`), and no commit of this branch holds that change.

## 8. Landed rows that still owe a rebuild

Their words are committed and their tests pass; the table or stored file named in each row's state is written by a
builder that was not run. A "W, then B" row landed for its W part, as the brief says.

FOR-14, FOR-06, FOR-17, LIB-01, ECO-01, ECO-04, LIB-17 (the B part of each); PRI-01 (the board file's hover words);
PRI-02 and TAX-04 (the labels and hovers in the board file: the method note names the new label before the board
file carries it); GEN-01 (the words version; the mend is owed); TAX-01, TAX-09, TAX-12, TAX-15 (`impact_tax_rules`);
TAX-11, TAX-14 (the refund finder's table); IMP-07 (`forecast_tool_parameters`); AST-04 (the monitor's builder part);
TEA-05 (stored weeks and `docs/analysis/templates.json`); LIB-07 (`STATUS.md`, at the next daily run); LIB-13 (the
comparison on the machine that ran the writers); TEA-09 (kind B, words part only: 85 authority files and the region
files keep "net summer capacity" in "basis" until `authority_facts.py` runs); PRI-06, PRI-07 (the cards' pictures);
QRY-03 (the review page and the finding's still); LIB-09 (turning PJM's days back); QRY-06, QRY-07 (the table).

None of these rows says its committed words are true only after the rebuild; PRI-02, TAX-04 and TEA-09 come closest
and are named so that the owner can hold them if he reads them otherwise.

## 9. LEFT: 33 ids, with reasons

In one commit with an OWNER id (25 ids, 7 commits; the brief's rule):

| commit | ids left | the OWNER ids it also holds |
|---|---|---|
| 326056285f | FOR-03, FOR-10, FOR-11, FOR-13, FOR-15, FOR-20 | FOR-19 |
| 14bd1f332e | PRI-15 | TAX-16 |
| a7a6128f69 | GEN-02, GEN-07, GEN-09, GEN-11, GEN-15, GEN-17, GEN-18, GEN-19, GEN-20 | GEN-03, GEN-08 |
| de9d7dc1cc | BAT-08, BAT-15, BAT-16, BAT-17 | BAT-02, BAT-05, BAT-09, BAT-11, BAT-13 |
| ae281a216a | BIL-05, BIL-06 | BAT-19 |
| cfec95b493 | SIT-15, QRY-11 | SIT-13, SIT-14, SIT-16, SIT-17 |
| bea76b58f2 | BIL-13 | BIL-14 |

Needs a change a left-out commit made (8 ids, 7 commits):

| id | commit | needs | what happened |
|---|---|---|---|
| GEN-16 | 8b0aaeef34 | GEN-11 (a7a6128f69) | it is only the pin of the paragraph that commit draws; not picked |
| SIT-04 | 498dcd44dc | SIT-03 (7ac75bf70a, OWNER) | conflict in `site/lib/datacenter.ts`, `site/app/cost-of-power/model.ts`, `docs/methods/datacenter_cost.md`; its test forbids words only SIT-03 removes; pick aborted |
| TEA-11 | c20703e991 | BAT-14 (d2e66163b8, OWNER) | conflict in `site/lib/problems.ts` over BAT-14's words; pick aborted |
| TEA-13 | ec6e6b427c | BAT-04 (f3379f6391, OWNER) | picked clean, then its own test failed: it reads the offer-cap sentences BAT-04 wrote into `docs/methods/battery_stack.md`; pick undone |
| TEA-14 | ec6e6b427c | BAT-04, through TEA-13 | one commit with TEA-13 |
| BIL-07 | af6c670db5 | BIL-04 (8e6e1ba680, OWNER) | conflict in five files, the kept figures of the bill among them (computed on the San Diego bill BIL-04 changed); pick aborted |
| QRY-10 | 436e3390fb | cfec95b493 (holds OWNER SIT-13, 14, 16, 17) | picked clean, then its own test failed: `RATED_MAX_WORDS` in `site/lib/datacenter.ts` is made there; pick undone |
| TAX-13 | 2462a001b4 | TEA-18 (5e5721d2e7, OWNER) | it rebuilds the edition of 29 December 2026 (`site/data/problem_editions/2026-12-29.json` and its downloads), which only TEA-18 makes, and conflicts in `replication/problem_sets/replicate.py`; pick aborted |

## 10. For Samuel: the ids that do not land

OWNER, the 50 ids of the owner's table (none landed, whatever its commit): AIE-06, AST-05, AST-10, AST-13, BAT-02,
BAT-04, BAT-05, BAT-07, BAT-09, BAT-11, BAT-13, BAT-14, BAT-19, BIL-02, BIL-03, BIL-04, BIL-08, BIL-09, BIL-14,
ECO-02, ECO-07, ECO-11, ECO-12, FOR-19, GEN-03, GEN-04, GEN-05, GEN-08, GEN-14, IMP-16, LIB-08, LIB-10, LIB-12,
LIB-14, LIB-15, PRI-08, PRI-16, QRY-08, QRY-12, SIT-01, SIT-02, SIT-03, SIT-11, SIT-13, SIT-14, SIT-16, SIT-17,
TAX-06, TAX-16, TEA-18. (GEN-05 and IMP-16 have no commit either.)

REBUILD, 13 ids with no commit (a builder's run is owed): FOR-09, LIB-04, BIL-01, BIL-10, AST-02, AST-03, AST-09,
SIT-07, QRY-01, QRY-02, QRY-04, ECO-05, PRI-05.

NOTDONE, 4 ids with no commit: GEN-05, IMP-12, IMP-15, IMP-16.

LEFT, 33 ids that could land once the owner rules on the OWNER item each hangs on: section 9.

## 11. What was not done, and what was left as it is

- Nothing was pushed to main or to a `task/` branch; no push was forced. Five pushes, all `wip/c1015-methods-b<k>`.
  The branch `wip/c1015-methods` itself is local (its tip is batch 5's head).
- `npm run build`, the whole suite, the validator, the loader and every builder: not run. No web request, no model call.
- Nothing under `warehouse/output` or `warehouse/raw` was written; the severance replication read the main checkout's
  tables and wrote only inside the worktree.
- The worktree `C:/Users/Shared/Documents/erw-c1015m` is left in place, clean, on `wip/c1015-methods`, with
  `site/node_modules`, `site/content` and the route types generated in it (all ignored by git).
- `done.tsv` was written as the picks were made; the new shas of its last nine picks changed when mend 3 was put under
  them (the commits after it were replayed, none had been pushed). `landed.tsv` is the map that holds.
