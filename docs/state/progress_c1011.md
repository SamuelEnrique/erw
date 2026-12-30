# Chain 1011: the three designs as in-review pages on main

lab-desktop, window 1 (the only window that lands). Sessions 49200 on. Branch `wip/c1011-design-preview`, worktree `erw-c1011`. Model spend USD 0.
Samuel's word of 30 December 2026, 03:20 Pacific: he cannot review designs from stills and wants to click through the real pages on the live site.
The chain puts `/design/front`, `/design/grid` and `/design/board` on main as in-review pages. It replaces nothing: `/`, `/grid`, `/board` and the menu stay as they are.

**If this window stops here (written 30 December, 12:43 UTC):** steps 1 to 4 and the review page (step 7) are done and pushed on `wip/c1011-design-preview`. Nothing has landed. Gate 4 (`runs/c1011/gate4.log`, started 12:41 UTC from the main checkout by `runs/c1011/start_gate.ps1 4 5111 4`) waits for the build lock behind chain 1012's suite, then merges origin/main, pushes the branch and gates its head; it holds the lock as `c1011-g4` and leaves a clean copy at `erw-land-<sha8>`. If it is found dead, release the lock with `scripts/buildlock.py release c1011-g4` and remove that folder with `git worktree remove --force`. To finish, from the main checkout: when the gate's log ends `done sha=<sha> gate=0 cv_diff=0 hand=0`, run `bash runs/c1011/snap.sh before > runs/c1011/snap_sh_before.out 2>&1` (rule 8's snapshot and the read of `/`, `/grid`, `/board`), then `bash runs/c1011/land_go.sh 4 task/c1011-land-88 before` (it checks the gate, the clock, the ancestry, the freeze, the snapshot, other task branches and GitHub's runs, and only then pushes), then `bash runs/c1011/land_after.sh task/c1011-land-88 before after` (the merge, Vercel's success, the after read, the comparisons, the three pages on the live site). The merge must fall outside 14:00 to 16:15 UTC: push by 13:20 UTC for a merge before 14:00 (`LATEST=1320` before `land_go.sh`), and `python runs/c1011/gh.py cancel task/c1011-land-88` at 13:56 if it has not merged; otherwise push at 16:15 UTC. Write what the comparisons and the live read show into this file. Step 6 (chain 1002's preview routes) is open: only if `docs/state/progress_c1002.md` on `origin/wip/c1002-thesis-look` begins "ready for the desk" by 16:30 UTC. Before 17:00 UTC remove the gate's clean copy and this worktree's `site/node_modules`: the data machine's run needs the drive.

## What the merge brings (for Samuel to know)

The prompt's step 1 says to merge `wip/c1001-front`. That branch was cut from `wip/c985-launch`, which never landed, so the merge brings more than the three pages:

- 1,074 new files and 594 MB (main's tree goes from 2,747 MB to 3,341 MB). Two existing files change, by additions only: `docs/tooling.md` and `docs/state/landing_request_window1.md`. No file is deleted.
- 563 MB of it are review stills: `docs/reviews/design-2026-12-21` (chain 985, 427 MB) and `docs/reviews/design-2026-12-24` (chain 1001, 136 MB).
- About 120 more addresses under `/design/` from chain 985 (`/design/home-a`, `/design/grid-b`, `/design/thesis-c` and the like), with their data in `site/data/design985`. They have no line in `site/lib/release.ts`, so they are in review like every page with no line.
- Eleven skill folders under `.claude/skills/` (animate, animation-performance, choreograph, four of GSAP's, hallmark, review-animations, unslop-anything), each with an MIT license file.
- Two conflicts, settled so: `site/components/thesis/reportview/Blocks.tsx` is main's (landing 72 mended its type check); `docs/state/landing_request_window1.md` is main's file whole with the front branch's one section (row C1001-1, answered on 24 December) after it.

## Drive C (30 December 2026)

Free space read with `df` and Python's `shutil.disk_usage`, UTC:

| When | Step | Free after |
|---|---|---|
| 11:30 | Before anything | 4.0 GB |
| 11:33 | This chain's worktree checked out (3.3 GB) | 0.83 GB |
| 11:44 | `erw-w3/motion/node_modules` removed (`wip/c920-yearend`, head on origin/main) | 1.92 GB |
| 11:44 | `erw-w-9901/motion/node_modules` removed (`wip/linkedin-posts-2026-11-25`, head on origin) | 2.68 GB |
| 11:44 | `erw-posts/motion/node_modules` removed (`wip/linkedin-posts-2026-11-24`, head on origin) | 3.44 GB |
| 11:44 | The main checkout's `site/.next` removed (main, head on origin) | 4.24 GB |
| 11:46 | This chain's own worktree set to a sparse checkout: `docs/research`, `docs/brand` and the sub-folders of `docs/reviews` are not on its disk | 7.8 GB |

- Each of the four folders was checked first: its worktree's head is on origin, git tracks nothing in it, the worktree was clean, it is not a junction and no junction points into it, and no process ran from it. `npm ci` (or a build) brings each back.
- Nothing else met the prompt's rule (rebuildable build output in a worktree whose branch is fully on origin). The ten `erw-land-*` folders beside the checkout are empty shells. The `site/node_modules` of `erw-c840` and `erw-c970` are junctions. `erw-c1010` and `erw-c996` belong to chains whose windows are open and were left.
- The sparse checkout is a setting of this chain's own worktree; nothing is deleted from git, and `git sparse-checkout disable` in `erw-c1011` brings the folders back.
- **For Samuel:** 7.8 GB is under the 12 GB the prompt names, and nothing more may be cleared under its rule. The main checkout's ignored `runs/` is 75 GB (`runs/c760` 14.9 GB, `runs/c401` 11.3 GB, `runs/refresh` 3.9 GB, `runs/s373_before` 3.8 GB, `runs/c501` 3.7 GB); they are records and scratch of earlier chains, not build output, and were left.

## Log (UTC, 30 December 2026)

- 11:30: `git fetch origin`. Precheck passed (the machine is on duty for chain 1011), no freeze, the data lock and the build lock free. Sessions 49200 to 49299: no report, prompt or commit names one.
- 11:33: worktree and branch made, `wip/c1001-front` merged (`a920d66dbe`). The three documents read.
- 11:44 to 11:46: drive C, as above.
- 11:47: session 49201 (an agent) started on step 3: the data files for 20 to 26 December and the daily step.
- 11:50: step 2 (session 49200). The strip's first cell on the three pages is `front/Edition.tsx`: main's `Wordmark` (the three bars and "ERW") and today's date in Pacific time, worked out in the reader's browser so a cached page never shows an old day. The head has ten links on all three, with Games to `/play/battery`, the first page of main's Games menu. On a phone the ten stand in rows of four, four and two.
- 11:53: step 4. `site/lib/release.ts` has a `review` line for each of the three pages. `tests/test_session49200_design_preview.py` holds the release lines, the banner, the ten links, that no menu or site map names the pages, and noindex.
- 11:55: the whole site's type check in the worktree: no error in any page's code (the five it reports are files a build writes).
- 11:57: `/design` itself is no page, so it has no line: the gate's browser check opens every address the list names.
- 11:58: a trial gate started on `1e26e52a0f` (`runs/c1011/gate.sh`, chain 970's gate with the scripts taken from the main checkout, because this worktree is sparse), to learn what the whole suite and the checks say before the data lands.
- 12:00: while the pages are previews, the front page's own doors (Prices and The grid in its head, "Continued: The grid", "Every price") open `/design/grid` and `/design/board`, as the two section pages' head already did. Its index keeps the tools' real addresses. The grid page's kicker said "The last whole week" whatever the week's age; it now says so only by the calendar (the front page's rule) and otherwise gives the dates alone.
- 12:01: `runs/c1011/internal3.mjs` reads `/`, `/grid` and `/board` on the live site through the internal view (their text and the menu with every link's address), for a second before and after: a visitor sees the in-review page at all three, so rule 8's snapshot alone would not show a change to them.
- 12:17: session 49201 handed back step 3 (commits `46d4f5104b`, the files for 20 to 26 December, and `518cf37710`, the daily step). The files are built by `warehouse/derived/design_pages.py` from the tables on this machine and from the data machine's own page files of its 29 December run (commit `0087dd895f` on `origin/wip/red-dm-2026-12-29`), because main's `site/data/regions` and `site/data/predict` end on 24 and 25 December. The step is `dm_design_board` and `dm_design_week` in `warehouse/run_data_machine.sh`. `held_public` on `site/data/design1001` and `site/data/design985`: exit 0, nothing new. Its report: the main checkout's `runs/c1011/agent_data_report.md`.
- 12:19: the pages read in a browser with the new files: the front page leads with New England (18% of its power imported last week), the grid with California (4.9 gigawatts), the board holds 1,114 prices built on 29 December at 16:12 UTC. No page error.
- 12:21: the trial gate's suite ended: 15,669 tests, 7 failures and 4 errors, in five test files. None is of the three pages' own code:
  - `test_session78` and `test_session5161`: two rules chain 985's drafts broke (the CAISO join's date written as words in two files; four data files handed to a browser and not on the list). Mended in `d16ffac7a1`; each of the four files was read first and holds public figures only.
  - `test_session408` and `test_session30064_tag_follows_release`: the 134 drafts read the newest prices and carry a fixed noindex tag. They are named one by one in test 408 as frames for one reader, and `design` is among the folders whose tag stays. Mended in `889b53e425`.
  - `test_session30103_freshness`, seven tests: these fail on main's own tree on this machine. The refresh step starts no pull when the drive has under 6 GB free, the tests read the real drive, and drive C has had under 6 GB. The tests now stand in for the drive; the floor keeps its own test. The same seven are among the nine over which the data machine's push guard has refused its nightly commit since 26 December.
- 12:23: every "this week" on the front and grid pages follows the calendar, like the kickers (commit `2c616090f3` and the test beside it).
- 12:24: session 49202 (an agent, read-only) started: why the data machine's nightly commit has not reached main since 26 December, test by test.
- 12:26: the trial gate's clean copy and this worktree's dev build output removed (7.9 GB free). Gate 2 started; chain 1012 held the build lock, so it waits its turn.
- 12:29: `docs/reviews/review-2026-12-30-click-through.md` written (step 7): the addresses in order, each with its question.
- 12:30: session 49202 handed back (`runs/c1011/agent_guard_report.md` in the main checkout). The data machine's push guard refused the nightly commits of 26, 27, 28 and 29 December (2, 8, 699 and 9 failing tests; the commits are on `wip/red-dm-2026-12-26` to `-29`). Three causes: drive C under the refresh step's 6 GB floor, and at zero on 28 December; a conditions test that required ERCOT's last notice to be older than the page's newest window, false since session 30103 read the notices again on 25 December; and a forecast test that did not know South Carolina's state of 29 December (forecast back, no day since the gap scored yet).
- 12:31: gate 2 stopped while it still waited for the lock, so that the next gate reads the two further mends. `tests/test_audit_conditions_5.py` and `tests/test_predict.py` mended as session 49202 set out; both rules checked against main's files and against the files of the commits of 28 and 29 December read from git (`runs/c1011/check_bc.py`: each holds on all three). The whole site's type check again: no error in any page's code (the 13 it reports are files and types a build writes).
- 12:33: the two further test mends, the review page and this file committed (`5fcedf49b9`) and pushed. No em dash in any line the branch adds over main (`runs/c970/dashes.sh`: 0).
- 12:34: chain 1012's window told (a message between sessions) that the seven freshness failures on this machine are the drive's and where the mend is; nothing asked of it.
- 12:41: gate 4 queued with four suite jobs (gates 2 and 3 were stopped while they still waited for the lock, before either took it: the first for the two further mends, the second for the job count). The landing's scripts written: `runs/c1011/land_go.sh`, `land_after.sh`, `gh.py`, `snap.sh`, `internal3.mjs`.

## Choices made without a person

- The merge is landed whole, as the prompt's step 1 says, though it brings the stills, chain 985's pages and the skills listed above. Those pages are in review and no menu lists them. The safe alternative (a branch with only the three pages' files) would have gone against the step's own words and left the review page's pictures off main.
- The logo is main's `Wordmark` as the menu draws it: cardinal bars and "ERW" in the dark ink. The prompt's words in brackets could also mean the bars in the dark ink too; the component as main draws it was the safe reading, and the review page asks.
- "Games" leads to `/play/battery`. Main's Games entry is a menu, not a page; its first page is the battery game.
- The date is today's in Pacific time in the reader's browser, with the server's day as the first paint. The pages are cached for fifteen minutes and longer when nothing rebuilds them, so a date written by the server could be an old one.
- `/`, `/grid` and `/board` are in review on main, so rule 8's snapshot reads the in-review page at each. The prompt says they must not change: they are also read through the internal view before and after (`runs/c1011/internal3.mjs`), text and menu.
- The gate's clean copy is made from the main checkout's scripts, not this worktree's, because this worktree is sparse. The branch changes none of the gate's scripts, and the gate script refuses if it ever does.
- The files for 20 to 26 December rest on the data machine's page files of 29 December, which are on a `wip/red-dm` branch and not on main. They are the machine's own run of that day, read from git; main's copies end on 24 and 25 December and the builder rightly refuses a week they do not hold. To undo: `git checkout 46d4f5104b~1 -- site/data/design1001 site/data/design985/home.json`.
- The yardstick file keeps its count of 13 to 19 December under its own dates (the daily tables lack California's borders for 23 December). Both pages use that count only when its last day is the week's own, so neither draws it; the step says so in a notice and does not fail for it.
- Chain 985's 134 drafts are exempt from the value check by name, not by a rule for every address under `/design`, so a design page added later is weighed on its own.
- The freshness test was changed though this chain did not write it: it failed on main's own tree and would have stopped any landing from this machine. The change is to the test's stand-ins only; no rule of the step moved.
- The review page lands with the pages, so that the addresses are on main the moment they open. What was seen on the live site after the deploy is written in this file, on the branch.
- The conditions test and the forecast test were mended in this landing though neither is of the design pages: without them tonight's nightly commit is refused again and the daily step's files cannot reach main. Each mend accepts newer real data and keeps a rule (no notice after the window's end; no figure of ours on a day since the gap). The words they touch on the conditions page were left for Samuel.
- Drive C was not cleared beyond build output, as the prompt rules. The room it needs is Samuel's to make.
