# Progress, chain 990: the launch audit (portable laptop, 22 December 2026)

Energy Research Warehouse (ERW). Branch `wip/c990-launch-audit`, worktree `erw-c990`, cut from `origin/main` at
`578d7259fe`. Started 10:51 UTC, unattended, to about 20:51 UTC. Model spend USD 0. Nothing lands; production is not touched.

**If this window stops here:** the audit is `docs/reviews/launch-audit-2026-12-22.md` and its mends are rows C990-1 to
C990-57 in `docs/state/landing_request_window1.md`. Both are on this branch. Every page a visitor could open has been read by a stranger. To
go on: fetch origin/main, see what landed of the rows, change `docs/state/c990/verdicts.mjs` (or `patch_verdicts.mjs` with a
file of changes) and `audit_words.md`, and run `bash docs/state/c990/tools/refresh.sh`, which keeps the reads and rebuilds the audit.
Do not edit the audit itself. Push with `bash docs/state/c990/tools/push.sh`, which runs held_public first.

**Next, in order:** (1) As window 1's landings 21 to 59 reach main, set each row to "on main" and its pages' verdicts: `docs/state/c990/tools/after_landings.mjs`
says which row is in which landing and what each page still needs. (2) The morning after landing 40, open `/board`: the Texas rows
should have left 29 November (row C990-7). (3) Rows with no landing: C990-2, 15, 26, 30, 39 and 4; each waits for Samuel's word or for
1 January, as its state says. (4) To read a page again: `build.sh`, then `recheck.mjs`, both in `docs/state/c990/tools/`. `site/lib/release.ts` in this worktree
opens every page for local reading and is hidden from git (skip-worktree): never commit it.

## What was done, by the clock (UTC)

- 10:51 precheck and freeze read (no freeze); worktree, branch.
- 10:57 the local production build with every page's release line opened. That change to `site/lib/release.ts` is not
  committed and must not be (skip-worktree is set on it).
- 11:09 first push: the tools and the readers' brief.
- to 11:14 106 addresses opened at 1280 and 390 px; `check-values` over 192 addresses; 531 links followed.
- 11:19 to 11:25 the reads of strangers, 72 pages; the verdicts; the rows; the audit's first version.

- 11:24 the first version pushed (`796bd5766a`).
- 11:25 to 11:32 the other 26 reads; the game replayed at a phone's true width; four faults that no check sees (rows C990-32,
  33, 25 and 1); rows C990-31 to C990-39.
- 11:33 pushed (`5f6ba7f33d`). Then the pages behind the lists: 40 companies, 42 problem-set pages, 16 tour stops, 108 method
  notes, 24 prices, all answer; one read of each kind; rows C990-40 and C990-41. The EV game answers a finger.
- The cold second reader refuted the first version in parts; each claim checked, then taken: Storage and six pages down to
  "with mends" (111 refused downloads, not 4), the map (278 rows of a held table, row C990-43), Curtailment (this audit's
  picture was wrong: every full desk picture was taken again), seven mends rewritten.
- 12:05 a second cold reader on rows C990-31 to 45: the event pages were wrongly put off (Samuel's answer 4 of 30 November
  allows EIA's figures); the mend was written, built here and read: 1,014 of 1,014 figures match. Three more mends tried in
  the same build. All four are patches in `docs/state/c990/patches/`, the site's files are back as main has them.
- The build in `site/.next` is the one WITH the four patches: build again before measuring main.
- 12:52 main read at `a8fe77a3a0` (chain 970, landings 16 and 17). One site file changed since the audit's base
  `578d7259fe`: `SellerProfile.tsx` now sends the site's sign-in with its price request. That mends the own-plant tool for a
  signed-in reader; `proxy.ts` still refuses a visitor every file under `/seller/`, so Generators' verdict stands.
- 13:25 main unmoved at `a8fe77a3a0`. Read the other windows' branches: chain 995's four agent-written reports (question 4
  now names them), chain 985's design directions (question 7, new), chain 970's landing 18 (an empty queue's words on a grid
  page; no verdict moves). None of rows C990-1 to 48 is taken yet.
- 13:28 chain 995's three strangers (their page is on its branch) checked item by item on the running pages: rows C990-49 to
  52 and questions 8 and 9 are new; one item refuted. (The Research card was first called sound, wrongly: row C990-54.)
- 13:53 main unmoved. Chain 985 added directions for Policy, the map and Companies: question 7 names them. The watch now also
  covers the other windows' review pages.
- 14:43 window 1 (chain 970) has written mends for 28 rows in landings 21 to 30, to land one by one after 16:15. The whole stack
  (`wip/c970-land30`) was built here and 47 pages read again: every mend holds, 9,415 of 9,415 figures match. The site's files
  in this worktree are that branch's, uncommitted: `git restore -- site warehouse docs/methods scripts` puts them back.
- 15:06 the stack to landing 37 (39 rows) built here and read: every mend holds, C990-38 in part. `tools/after_landings.mjs` says
  what each page still needs. **When a landing is on main: set its pages' verdicts (`patch_verdicts.mjs`), and its rows to "on
  main".** The site's files in this worktree are now `wip/c970-land59`'s, uncommitted; the same command puts them back.
- 15:26 chain 995's LNG report has 8 and 8, read alone: question 4 rewritten. A third reader's score is awaited there. The local
  server on 3990 was stopped for low memory and stays off until a landing needs a read.
- 15:59 the stack to landing 43 (48 rows) built here and read: it holds; 4,444 of 4,444 figures match. This build left out the type
  check for want of memory (window 1's gate runs it). The server is off: start it only for the length of a check. LNG has four
  readers of four at 8.
- 17:06 the stack to landing 53 built here and all 105 addresses read at both widths; 45 of the value check's finds explained (carbon
  loaded after the build, held grids, the paused Roundup). Rows C990-55 to 57 new: no landing yet, window 1 has not been told but by this branch.
- 17:10 window 1 has written landings 54 to 56 (the queues tab's labels, plan numbering out of the words, the car game's answer first); not
  read here yet. Still nothing past landing 17 on main.
- 18:00 the stack to landing 59 built here; rows C990-55 to 57 mended by window 1 within the half hour and read: they hold. The network's
  phone picture is blank in a whole-page capture only (`tools/net_scroll.mjs` scrolls to it: drawn within a second). Server off.
- 18:35 the daily run's commit a624b18baa is on main (site data only, no landing). Its `board.json` still has the 25 dated Texas rows at 27 to
  29 November, as before: row C990-7 is not mended until landing 40 is on main and a night has run. Window 1 has merged main into landing 18.
- 19:47 landing 18 on main (4d1649b8ba, merged 19:45): none of this audit's rows. 19 and 20 are older rows too; the audit's begin at 21.
- 20:21 landing 19 on main (397a3ac190): older faults, no row of this audit. Chain 990 closes: nothing running, nothing landed by it, model
  spend USD 0, the whole test suite not run on this laptop (window 1's gate runs it for each landing).

## Settled, so that nobody looks again

- The battery game ends properly on a phone in all three modes. In Normal and Hard its two buttons stand 666 to 748 px down:
  off a 664 px screen, in view at 844 (`tools/play_tap.mjs`; `play.mjs` moved the page before it measured).
- `check-holds.mjs` lists 23 figures (Texas's and California's bills, a load the reader types): none is of a held grid.
- `check-values` fails 18 pages and no figure: `/policy` has none, and 17 addresses of held grids answer 404.
- The board's strip does not compare different days: it falls back to the last day all its grids hold.
