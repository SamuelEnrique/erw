# Chain 1010: the January 4 method fixes (progress)

**If this window stops here:** the worktree, the branch `wip/c1010-methods` and this file exist and nothing else. No fix is made yet. The list of fixes in the chain's prompt reached this window unreadable (see "The list" below), so the only items this window can work are the three the prompt's readable part ties to chain 1003's rows: GEN-01 (row C1003-19), BAT-03 (C1003-25) and BAT-04 (C1003-24). To go on: send the list again, then take the items in its order on this branch.

Energy Research Warehouse (ERW). Machine: lab-desktop, window 1. Session 49100 (checked free on 29 December 2026: no file and no mention of sessions 49001 to 49999 on main or on any remote branch). Branch `wip/c1010-methods`, cut from origin/main at `f6e758a518`. The window ends at 02:00 UTC on 30 December 2026 or when the list is done. Nothing is landed, loaded, released or deployed by this chain, and no model is called.

## OWNER items, for Samuel to rule on in one sitting

None made yet. Two questions stand already, both from the start of the window:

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

| id | commit | test | before | after | kind | state |
|---|---|---|---:|---:|---|---|
| GEN-01 (C1003-19) | | | | | B | not started |
| BAT-04 (C1003-24) | | | | | W | not started |
| BAT-03 (C1003-25) | | | | | W | not started |
| BAT-15, PRI-13, TAX-04, ECO-02, LIB-04 | | | | | not known | the item's words were unreadable; not started |
| every other item of the list | | | | | not known | unreadable; not started |
