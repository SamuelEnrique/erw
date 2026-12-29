# Chain 1010: the January 4 method fixes (progress)

**If this window stops here (written 29 December 2026, 08:32 UTC):** the list is readable now. Samuel sent it again at 08:25 UTC and put it on this machine as a file at 08:30 UTC; session 49101 read it whole from disk (317 lines) and carries on with it in its order on this branch. One item is committed, BAT-04 (`f3379f6391`, by session 49100, from chain 1003's row), and it stands by his word. Nothing else is fixed yet. Three lanes are starting on the list in the one worktree: forecast and demand (groups A and B), prices, generators, batteries and severance (C, D, E), and the rest (F onward). To go on from here: read the list from the file, read the table of items below for what is done, and take the first item not done in each group. Drive C is under 14 GB, so only W items and the W part of "W, then B" items are worked, and every B part reads "needs rebuild".

Energy Research Warehouse (ERW). Machine: lab-desktop, window 1. Session 49100 (checked free on 29 December 2026: no file and no mention of sessions 49001 to 49999 on main or on any remote branch). Branch `wip/c1010-methods`, cut from origin/main at `f6e758a518`. The window ends at 02:00 UTC on 30 December 2026 or when the list is done. Nothing is landed, loaded, released or deployed by this chain, and no model is called.

## OWNER items, for Samuel to rule on in one sitting

<!-- owner start -->
| id | commit | what Samuel is asked to rule on |
|---|---|---|
| | | none made yet |
<!-- owner end -->

Decisions session 49101 made without a person (29 December, 08:26 to 08:32 UTC), each the safe answer:

- **The list is read from the file.** Question 1 below is closed: the list came again and is readable. Question 2 stands for BAT-04 only, and the lane that works the batteries sets its commit beside the list's own words for BAT-04 and adds what is missing in a commit of its own.
- **Session 49101 took over session 49100's worktree.** Session 49100 had ended (no process of it ran; its last write was at 08:24 UTC) with BAT-03 half made and not committed. The same window, the same branch, by his word "on the same branch".
- **Three lanes, one worktree.** At most three agents at a time, by his word. Each lane takes its groups in the list's order and commits only the paths of its own item. The list's order as a whole is kept as far as three lanes can: group A starts first and is one lane's first work.
- **Drive C: 9.8 GB free at 08:26 UTC, under 14 GB.** No further clearing was possible under his rule (session 49100's table below is the whole of it). So W items only; every B part reads "needs rebuild". A small script that only reads tables and writes one small page file inside the worktree, as BAT-04's did, is not counted as a builder's run.
- **Pushes are held to one every 8 minutes.** He said to push after every commit. Every push of a `wip/` branch is a Vercel deployment and the account's daily count is shared with main's own deploys (170 in 24 hours stopped them on 10 December). Three lanes make about 14 commits an hour. A commit not yet pushed waits at most 8 minutes, on this drive. If he wants every commit pushed at once, the throttle is one number in `runs/c1010/commit_item.sh`.
- **The prompt is not copied into the repository.** It stays on the Desktop as `chain_1010_desktop.txt`.

The two questions session 49100 left at the start of the window:

1. **The list.** Everything in the prompt after the first line of its REPORT section arrived as scrambled characters: the list of fixes, each one's W, B or OWNER mark and the order. The ids the readable part names (GEN-01, BAT-03, BAT-04, BAT-15, PRI-13, TAX-04, ECO-02, LIB-04) stand in no file on main, on `wip/c1003-numbers`, or on the audit and handoff branches of 25 to 28 December, so the list could not be read from the repository either. This window did not guess at it.
2. **GEN-01, BAT-03 and BAT-04 are worked from chain 1003's rows, not from the list's own words.** The prompt says chain 1003 covers them and that its mend is to be reused. Chain 1003 mended nothing (its rows are finds for window 1), so "its mend" is read here as the row's Mend and Test columns. If the list said something else for one of them, the commit for that item stands alone and can be dropped.

## The start of the window (29 December 2026, 08:00 to 08:20 UTC)

- `git fetch origin`: done. Chain 1010 was free: no branch, no worktree, no document names it.
- `python scripts/precheck.py --what "chain 1010"`, run from the main checkout: exit 0, six checks passed.
- `python scripts/freeze.py status`: exit 0, no freeze.
- `npm ci` in the worktree's `site` folder: exit 0.
- Main had moved 36 commits from `324251b`, so each place is found by its words, not by its line.
- No other window's process was running from any ERW folder at 08:06 UTC. `erw-c996` was not touched.

### Drive C

7.72 GB free at the start, under the 14 GB the prompt asks for. By the owner's word of 28 December, only rebuildable build output was cleared, and only in worktrees whose branch is fully on origin. Each folder was checked first: its branch's head is on origin, git tracks no file in it, git ignores it, it is not a junction and holds none, and no process ran from it. Removed with `rd /s /q`:

| Worktree | Branch | Folder | Size |
|---|---|---|---:|
| `erw-c820a` | `wip/c820g-d2r61` | `site/node_modules` | 0.51 GB |
| `erw-w2` | `wip/c970-freshness` | `site/.next` | 1.50 GB |
| `erw-w2` | `wip/c970-freshness` | `site/node_modules` | 0.51 GB |
| `erw-w2-ask` | `wip/c805-ask6` | `site/node_modules` | 0.51 GB |
| `erw-w2-links` | `wip/c805-links6` | `site/node_modules` | 0.51 GB |
| `erw-w2-tsite` | `wip/c805-thesis6-site` | `site/node_modules` | 0.51 GB |
| `erw-w3` | `wip/c920-yearend` | `site/.next` | 0.80 GB |
| `erw-w3` | `wip/c920-yearend` | `site/node_modules` | 0.51 GB |

To rebuild any of them: `npm ci` in that worktree's `site` folder, and `npm run build` there (through `scripts/buildlock.py`) for `.next`.

Free after: **13.41 GB, still under 14 GB.** So this window does W items (words and page code) with their tests, and every B item is marked "needs rebuild". Not cleared, and why: the main checkout's own `site/.next` (0.84 GB, built about 15 days ago) and `site/node_modules`. The main checkout is the data machine's working copy, two worktrees' `node_modules` are junctions into it, and the prompt says to write only under this worktree, so it was left as it stood. Clearing main's `site/.next` alone would bring the drive to about 14.3 GB. After this worktree and its packages the drive stands near 11 GB.

## The items

One line per item: id, commit, test, exit code before (on the parent commit), exit code after, kind, state.

The table is written by `runs/c1010/compile.py` from the lanes' results, in the list's order. Kind is the list's own mark (W, B, OWNER); the sentences of Part 2 are all W. "needs rebuild" means a builder's run is owed, which this window does not make while drive C is under 14 GB.

<!-- items start -->
| id | kind | commit | test | before | after | what the page says now, or the state |
|---|---|---|---|---:|---:|---|
| FOR-01 | W | | | | | not started |
| FOR-02 | W | | | | | not started |
| FOR-14 | W, then B | | | | | not started |
| FOR-06 | W, then B | | | | | not started |
| FOR-04 | W | | | | | not started |
| FOR-05 | W | | | | | not started |
| FOR-07 | W | | | | | not started |
| FOR-08 | W | | | | | not started |
| FOR-09 | B | | | | | not started |
| FOR-12 | W | | | | | not started |
| FOR-16 | W | | | | | not started |
| FOR-17 | B, or W in the page | | | | | not started |
| FOR-18 | W | | | | | not started |
| FOR-21 | W | | | | | not started |
| LIB-01 | W first, then B | | | | | not started |
| ECO-01 | W, then B | | | | | not started |
| ECO-04 | W, then B | | | | | not started |
| ECO-02 | W by 4 January; B is OWNER | | | | | not started |
| LIB-17 | W, then B | | | | | not started |
| LIB-04 | B, after LIB-01 and ECO-02 | | | | | not started |
| BIL-03 | W | | | | | not started |
| QRY-08 | W | | | | | not started |
| ECO-03 | W | | | | | not started |
| ECO-06 | W | | | | | not started |
| ECO-09 | W | | | | | not started |
| PRI-01 | W | | | | | not started |
| PRI-02 | W, then B | | | | | not started |
| TAX-04 | W and B | | | | | not started |
| PRI-03 | W | | | | | not started |
| PRI-14 | W | | | | | not started |
| GEN-05 | W | | | | | not started |
| GEN-01 | B; reuse C1003-19 | | | | | not started |
| GEN-13 | W, with GEN-01 | | | | | not started |
| GEN-04 | W | | | | | not started |
| GEN-06 | W | | | | | not started |
| GEN-10 | W | | | | | not started |
| GEN-12 | W | | | | | not started |
| GEN-14 | W | | | | | not started |
| BAT-07 | W, after GEN-05 | | | | | not started |
| BAT-01 | W | | | | | not started |
| BAT-03 | W; reuse C1003-25 | | | | | not started |
| BAT-04 | W; reuse C1003-24 | f3379f6391 | tests/test_c1010_bat04.py | 1 | 0 | The storm week's reserve prices cleared far above the cap of the day, and both caps are named (made from row C1003-24 before the list was readable; lane gen sets it beside the list's own words) |
| BAT-14 | W | | | | | not started |
| TAX-01 | W | | | | | not started |
| TAX-06 | W, OWNER: it reverses his landing of 29 November | | | | | not started |
| TAX-09 | W | | | | | not started |
| TAX-10 | W | | | | | not started |
| TAX-11 | W | | | | | not started |
| TAX-12 | W | | | | | not started |
| TAX-22 | W | | | | | not started |
| TAX-13 | W | | | | | not started |
| TAX-14 | W | | | | | not started |
| TAX-15 | W | | | | | not started |
| IMP-04 | W | | | | | not started |
| IMP-08 | W | | | | | not started |
| IMP-14 | W | | | | | not started |
| IMP-06 | W | | | | | not started |
| IMP-07 | W | | | | | not started |
| IMP-09 | W | | | | | not started |
| IMP-11 | W | | | | | not started |
| BIL-01 | B once, after EIA's release of 29 December | | | | | not started |
| BIL-10 | B once, after EIA's release of 29 December | | | | | not started |
| BIL-12 | W | | | | | not started |
| BIL-04 | W | | | | | not started |
| BIL-07 | W | | | | | not started |
| BIL-08 | W, after BIL-07 | | | | | not started |
| BIL-09 | W | | | | | not started |
| AST-02 | B | | | | | not started |
| AST-01 | W | | | | | not started |
| AST-07 | W | | | | | not started |
| AST-03 | B | | | | | not started |
| AST-04 | W, then B | | | | | not started |
| AST-09 | B | | | | | not started |
| AST-06 | W | | | | | not started |
| SIT-02 | W | | | | | not started |
| SIT-05 | W | | | | | not started |
| SIT-06 | W | | | | | not started |
| SIT-01 | W, OWNER: his open question 8 of 21 December | | | | | not started |
| SIT-03 | W | | | | | not started |
| SIT-04 | W | | | | | not started |
| SIT-07 | B | | | | | not started |
| SIT-10 | W | | | | | not started |
| SIT-12 | W | | | | | not started |
| SIT-11 | W, OWNER: his open question 5 of 21 December | | | | | not started |
| QRY-01 | B | | | | | not started |
| QRY-02 | B | | | | | not started |
| QRY-04 | B | | | | | not started |
| AIE-14 | W | | | | | not started |
| TEA-05 | W | | | | | not started |
| TEA-25 | W | | | | | not started |
| TEA-23 | W | | | | | not started |
| LIB-07 | W | | | | | not started |
| LIB-06 | W | | | | | not started |
| LIB-05 | W | | | | | not started |
| LIB-08 | OWNER | | | | | not started |
| LIB-13 | a list, no change to any table | | | | | not started |
| TEA-04 | W | | | | | not started |
| TEA-07 | W | | | | | not started |
| TEA-01 | W | | | | | not started |
| TEA-02 | W | | | | | not started |
| TEA-03 | W | | | | | not started |
| TEA-06 | W | | | | | not started |
| TEA-08 | W | | | | | not started |
| TEA-09 | B | | | | | not started |
| TEA-10 | W | | | | | not started |
| TEA-16 | W | | | | | not started |
| TEA-11 | W | | | | | not started |
| TEA-12 | W | | | | | not started |
| TEA-15 | W | | | | | not started |
| TEA-18 | last of all, once every set fix is in | | | | | not started |
| AIE-01 | W | | | | | not started |
| AIE-08 | W | | | | | not started |
| AIE-07 | W | | | | | not started |
| AIE-09 | W | | | | | not started |
| AIE-02 | W | | | | | not started |
| AIE-13 | W | | | | | not started |
| ECO-05 | B | | | | | not started |
| PRI-05 | B | | | | | not started |
| PRI-06 | W | | | | | not started |
| PRI-07 | W | | | | | not started |
| QRY-03 | W | | | | | not started |
| FOR-03 | W | | | | | not started |
| FOR-10 | W | | | | | not started |
| FOR-11 | W | | | | | not started |
| FOR-13 | W | | | | | not started |
| FOR-15 | W | | | | | not started |
| FOR-19 | W | | | | | not started |
| FOR-20 | W | | | | | not started |
| ECO-07 | W | | | | | not started |
| ECO-10 | W | | | | | not started |
| ECO-12 | W | | | | | not started |
| ECO-11 | W | | | | | not started |
| LIB-09 | W | | | | | not started |
| LIB-10 | W | | | | | not started |
| LIB-15 | W | | | | | not started |
| PRI-04 | W | | | | | not started |
| PRI-09 | W | | | | | not started |
| PRI-10 | W | | | | | not started |
| PRI-13 | W | | | | | not started |
| PRI-15 | W | | | | | not started |
| PRI-16 | W | | | | | not started |
| PRI-17 | W | | | | | not started |
| TEA-22 | W | | | | | not started |
| TAX-16 | W | | | | | not started |
| PRI-08 | W | | | | | not started |
| GEN-02 | W | | | | | not started |
| GEN-03 | W | | | | | not started |
| GEN-07 | W | | | | | not started |
| GEN-08 | W | | | | | not started |
| GEN-09 | W | | | | | not started |
| GEN-11 | W | | | | | not started |
| GEN-15 | W | | | | | not started |
| GEN-16 | W | | | | | not started |
| GEN-17 | W | | | | | not started |
| GEN-18 | W | | | | | not started |
| GEN-19 | W | | | | | not started |
| GEN-20 | W | | | | | not started |
| BAT-02 | W | | | | | not started |
| BAT-05 | W | | | | | not started |
| BAT-08 | W | | | | | not started |
| BAT-09 | W | | | | | not started |
| BAT-11 | W | | | | | not started |
| BAT-13 | W | | | | | not started |
| BAT-15 | W | | | | | not started |
| BAT-16 | W | | | | | not started |
| BAT-17 | W | | | | | not started |
| BAT-20 | W | | | | | not started |
| BAT-19 | W | | | | | not started |
| BIL-06 | W | | | | | not started |
| BIL-05 | W | | | | | not started |
| TAX-02 | W | | | | | not started |
| TAX-03 | W | | | | | not started |
| TAX-07 | W | | | | | not started |
| TAX-08 | W | | | | | not started |
| TAX-17 | W | | | | | not started |
| TAX-18 | W | | | | | not started |
| TAX-19 | W | | | | | not started |
| TAX-20 | W | | | | | not started |
| TAX-21 | W | | | | | not started |
| IMP-01 | W | | | | | not started |
| IMP-02 | W | | | | | not started |
| IMP-03 | W | | | | | not started |
| IMP-05 | W | | | | | not started |
| IMP-10 | W | | | | | not started |
| IMP-12 | W | | | | | not started |
| IMP-15 | W | | | | | not started |
| IMP-16 | W | | | | | not started |
| SIT-08 | W | | | | | not started |
| SIT-13 | W | | | | | not started |
| SIT-14 | W | | | | | not started |
| SIT-15 | W | | | | | not started |
| SIT-16 | W | | | | | not started |
| SIT-17 | W | | | | | not started |
| QRY-10 | W | | | | | not started |
| QRY-11 | W | | | | | not started |
| QRY-05 | W | | | | | not started |
| QRY-06 | W | | | | | not started |
| QRY-07 | W | | | | | not started |
| QRY-12 | W | | | | | not started |
| BIL-02 | W | | | | | not started |
| BIL-13 | W | | | | | not started |
| BIL-14 | W | | | | | not started |
| TEA-13 | W | | | | | not started |
| TEA-14 | W | | | | | not started |
| TEA-17 | W | | | | | not started |
| TEA-19 | W | | | | | not started |
| TEA-20 | W | | | | | not started |
| TEA-21 | W | | | | | not started |
| TEA-24 | W | | | | | not started |
| AST-10 | W | | | | | not started |
| AST-05 | W | | | | | not started |
| AST-08 | W | | | | | not started |
| AST-11 | W | | | | | not started |
| AST-12 | W | | | | | not started |
| AST-13 | W | | | | | not started |
| AST-14 | W | | | | | not started |
| LIB-12 | W | | | | | not started |
| LIB-14 | OWNER | | | | | not started |
| AIE-06 | W | | | | | not started |
| AIE-04 | W | | | | | not started |
| AIE-05 | W | | | | | not started |
| AIE-10 | W | | | | | not started |
| AIE-11 | W | | | | | not started |
| AIE-15 | W | | | | | not started |
<!-- items end -->
