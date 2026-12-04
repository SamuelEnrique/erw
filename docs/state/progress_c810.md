# Progress of chain 810 (the portable laptop, one window: Research one finding a day in the motion layout, the ERW's new mark, the brand read of every page a reviewer reaches)

**Part D, 20:05 UTC on 4 December 2026 (Samuel's word of 12:00 PST): the laptop has taken the seven daily findings for 18 to 24 December; desktop window 2 leaves them. The laptop writes new files only (a second builder, `checks2.json`, `research-queue-2.md` and its stills, branch `wip/c810-queue2`) and edits no file window 2 has. Done at 20:25 UTC (session 12610): seven findings, 511 figures agreeing two ways, each in a chart form the fourteen do not have, every one `approved: false`; for Samuel's yes or no in `docs/reviews/scv-2026-12-04/research-queue-2.md`. Window 2's own seven for the same days (`40fa4305e`, `30a676bf6` on `wip/c810-research`) were found already built and are untouched: Samuel chooses between the two sevens, or runs both. The laptop's keep-awake process is stopped.**

Energy Research Warehouse (ERW). The chain's file: `queue/done/810-night-4-december-portable-research-mark-brand.md`. Sessions 12600 to 12799. One line a step, its state and session. States: `done` with the commit, `waiting` with what for, `ruling` with the default taken, `not built` with the free memory read.

## Continued in desktop window 2 from 18:16 UTC on 4 December 2026

Samuel's word at 10:15 PST: the laptop is closed and chain 810 moves to desktop window 2 (chain 805's window, folder `C:\Users\Shared\Documents\erw-w2`, worktrees beside it). Its rules hold, except: that window's folder and Python; it does not land, its rows go in `docs/state/landing_request_window2.md`; sessions stay 12600 to 12799, each checked free (12602 on). Research first, then the brand read. No model API is called. Samuel also ruled that every question on `docs/reviews/scv-2026-12-04.md` takes its default. Code is on `wip/c810-research` in `C:\Users\Shared\Documents\erw-c810`; the laptop's table cache (`runs/c810/cache/`) is not on this machine, so the builder is not run here.

## Stopped at about 18:30 UTC on 4 December 2026, on Samuel's word (he closed the laptop). Where it stands

**Finished and pushed**

- The start: this chain's file taken, chain 780 closed, the resume file `queue/next/811-resume-chain-810.md`, this file, the note.
- **Part B, the mark:** built on `wip/c810-mark` (`369de173c`), its tests passing, **landing row 76 requested** (`docs/state/landing_request_portable.md`). Not built and not seen in a browser (memory). The sheet for Samuel: `docs/brand/mark-2026-12-04.md` on that branch.
- **Part A, the queue's figures:** fourteen findings for 4 to 17 December, fourteen chart types, none about a battery, 734 figures agreeing two ways, each from a warehouse table read from Redivis's draft today. The builder and its checks: `docs/reviews/scv-2026-12-04/research-queue/build_queue.py` and `checks.json`; the findings: `site/data/findings/daily/findings.json` (every one `approved: false`). All on `wip/c810-research`.
- **Part A, the frame and the page, as code:** the motion frame and its fourteen chart parts (`site/components/research/motion/`), the day's finding and the days before it (`site/components/research/Daily.tsx`), the route that serves the waiting findings to the internal view alone (`site/app/internal/research/queue/route.ts`), the page's new order with what it had kept for the internal view, the library's battery cards hidden from a reviewer. Type check clean; the Node render test passes (`site/scripts/test-research-daily-render.mjs`: 14 findings, each drawn at two sizes and three instants).
- The last frames as pictures, drawn without a browser: `docs/reviews/scv-2026-12-04/research-queue-stills/` on main (28 PNG files, a wide and a tall one for each finding).

**Half done**

- **Research's tests, on `wip/c810-research` at `f4407c223`.** The run before the stop: 507 passed, 4 failed (the new test's two own slips, test 181's scanner heading, test 401's count of index links). All four are mended in that commit and **not run again**: the run was stopped half way.
- **Research has never been built or opened in a browser** (1.4 to 1.9 GB of memory free all session, under the 2 GB a build needs). The hover card, the replay, reduced motion, 60 frames a second, the two-second opening and the back button are code and tests only.
- **`docs/reviews/scv-2026-12-04/research-queue.md` is not written.** Its pictures and figures are ready (the stills folder, `checks.json`).
- **No landing row for Research yet.**
- The audit's faults: finding 1 (no word of a daily finding claims more than a figure; a sign-flip test of the yearly changes is in the builder, pinned on simulated walks), finding 7 (a floor of eight full years) and findings 3 and 4 (drafts 3 and 6 are not in the queue) are done for the daily findings. **Finding 8 (the chart of the week's caption) is not done**; that chart is now in the internal view only.

**Not started**

- The four posted findings (the queue, NVIDIA, Thanksgiving's peak hours, Black Friday's gasoline) with their films: their specs and films are on `origin/wip/linkedin-posts-2026-11-25`.
- Part C, the brand read. Part D.

**The exact next step**

1. In the main folder (`C:\Users\lossa\Documents\erw`, on `wip/c810-research`): `powershell -NoProfile -ExecutionPolicy Bypass -File runs\c810\run_tests.ps1 runs\c810\tests2.out runs\c810\tests1.txt` and read its exit line; then `cd site; node node_modules\typescript\bin\tsc -p ..\runs\c810\tsconfig.research.json` (one error is expected and is not this work's: `content/docs.json`, a file the build writes).
2. Write `docs/reviews/scv-2026-12-04/research-queue.md` on main: each finding's still, its sentence, its test (from `checks.json`: sign-flip p 0.25 for the ERCOT midday price, 0.30 for the queue wait, 0.57 for gasoline over crude, 0.057 for the US share of oil; the others under 0.01 or not a series over time), a default order, yes or no. Say that finding 13's table in the warehouse's draft is behind the data machine's (the US total 1,493 TWh here against 1,503 in the draft of 19 November), and that finding 9 names New York and New England as EIA's regions.
3. With 2 GB free: merge `origin/main` into `wip/c810-research`, build through `scripts/buildlock.py`, open `/research` in the internal view at 1280 and 390 px, then write the landing row (port 3813 is free).
4. The cache of tables (`runs/c810/cache/`, 2.3 GB, not in git) is on this laptop; `python runs/c810/wh.py <table>` pulls one again.

**The keep-awake process is stopped** and no background task is left. The laptop was on battery all session (75 percent at 18:12 UTC).

**The first commit: 09:22:41 UTC on 4 December 2026** (`c247cb885e`, this chain's file taken from the queue; 01:22 PST). The chain runs until Samuel stops the window or the model's limit stops it; every step is committed and pushed as it is finished.

**The laptop is on battery, not on mains (read 09:20 UTC: 99 percent, discharging).** Its sleep setting on battery is 3 idle minutes; on mains it is never. The settings are left as they are (changing them needs Samuel's word). A notice was sent to him at 09:24 UTC. If the battery runs out or the laptop sleeps, the chain stops where its last push stands; chain 780 lost 6 hours 40 minutes to a sleep on 28 November.

**The laptop slept from about 09:32 UTC to about 17:28 UTC (7 hours 56 minutes).** Its clock read 09:31 at one command and 17:29 at the next, and GitHub's server gave the same time (17:29:45 GMT). A pull of warehouse tables was cut in the middle (8 tables read, 14 failed on waking; pulled again). Nothing was built in those hours. At 17:30 UTC it was still on battery (93 percent). From 17:31 UTC this window holds a keep-awake request in a process of its own (`runs/c810/keep_awake.ps1`): no power setting is changed, and it ends when the window closes, when the battery reaches 15 percent off mains, or after 20 hours.

## The start

| Step | State | Session |
|---|---|---|
| 1. Precheck: `scripts/precheck.py` from the main folder passed (on duty until 01:21 UTC on 5 December); no freeze (`scripts/freeze.py status`, exit 0); `git fetch origin`; local `main` was 612 commits behind `origin/main` and none ahead, fast-forwarded in the documents folder (`erw-c720-docs`) | done | 12600 |
| 1. Anything local not on origin: no commit of work is on no origin branch (the 105 commits not on origin are all merges on `local/...` look branches, made to see several branches in one build). Nothing to push as `wip/c810-local-2026-12-04`; nothing discarded, every local branch and folder left as it was | done | 12600 |
| 1. Free memory: 2.35 GB of 15.6 GB at 09:20 UTC | written | 12600 |
| 1. Session numbers 12600 to 12799: no report, branch or commit on origin names one | free | 12600 |
| 1. Chain 780 closed: `queue/next/781-resume-chain-780.md` removed in one commit, one line at the end of its note, its open items under "Taken over" below | done, `2197acd950` | 12600 |
| 2. This chain's file taken (`scripts/chain_queue.py next --file`, from the documents folder) | done, `c247cb885e` | 12600 |
| 2. `queue/next/811-resume-chain-810.md`, committed alone and pushed, in the form of 781 | done, `fc392efa97` | 12600 |
| 3. This file | done | 12600 |

## Taken over

From chain 780 (the All grids tab's section and the browser read of 28 November; its note `docs/state/note_2026-11-28_portable_c780.md`):

| Item | State | Session |
|---|---|---|
| Row CH9 (the research event card: dates end to end at 390 px, a line's name on the last date): mended on `wip/c780-chart-names` (`4a68d0b67`), seen in a build, never asked for landing because the whole suite had not finished when the laptop slept. Not on main | open: Research is this chain's page, so the mend is looked at again in part A where the card is redrawn | 12600 |
| Row P13 (a place's three large-load list captions run past the frame at 390 px on the All grids tab): mended on `wip/c780-regions-caption` (`585d7b654`), not built, not seen in a browser, not asked for landing. Not on main | open: the All grids tab is chain 800's tonight; one row for its desk in part C's read, not built here | 12600 |
| `/forecast` read whole a third time: 1280 px done, 390 px cut by the sleep | not taken: `/forecast` is not on the reviewer's list of this chain | 12600 |
| Data request 591 (a held grid's price on a research card, in its data file and in two pictures open to any visitor): taken by the desk on 28 November | open: read again in part A, step 1 (whether the mend is on main) | 12600 |
| Data request 573 (the board's older row "Energy equities") and the problem set "a segment beside an energy price" | waiting on the desk, as chain 780 left them; not this chain's pages | 12600 |
| The 14 lines under "What waits for you" in chain 780's note | for Samuel's ruling, each page left as it is; not copied here | 12600 |

## Part A: Research, one finding a day

| Step | State | Session |
|---|---|---|
| 1. Read as it stands: the page (`site/app/research/page.tsx`, its 15 test files), the audit's thirteen findings, the forty of `site/data/findings_audit.json`, the 15 cards of the library, the motion layout (`motion/src/Post.tsx` on main; the blocks and the nine posts' chart parts on `origin/wip/linkedin-posts-2026-11-25`, with the format's rules in that branch's session 9901 prompt) | done, 09:31 UTC | 12600 |
| 1. The warehouse's tables for the queue's figures: read from Redivis's draft into `runs/c810/cache/` (this laptop holds 11 tables). 8 read before the sleep; the rest pulled again from 17:31 UTC | in hand | 12600 |
| Taken over in desktop window 2: worktree erw-c810 on wip/c810-research, origin/main merged (7 commits behind) | done, 18:17 UTC | 12602 |
| Research's tests at the laptop's head with main merged: the 45 files of runs/c810/tests1.txt, 508 passed, 6 skipped; the render test passes; the type check is clean (runs/c810/tsconfig.window2.json, this folder's paths) | done, 18:18 to 18:34 UTC | 12602 |
| Research built for the first time (exit 0) and opened on a local server (port 4810): the internal view at 1280 and 390 px with no console error and no overflow; the reviewer's view shows no battery in the menu and says no finding is approved yet | done, 18:26 UTC | 12602 |
| The daily findings in the house style (docs/voice.md): datacenter as one word, USD before the figure, never a dollar sign; findings 1 and 11 carry the unit in their titles; the builder changed the same way | done, ee578d1d2 on wip/c810-research | 12602 |
| docs/reviews/scv-2026-12-04/research-queue.md: the fourteen findings with their stills, sentences, tests and checks, default no; four stills redrawn | done, committed; pushed after window 1's merge of row 18 | 12602 |
| Research checked in headless Chrome on a local build at 1280 and 390 px (runs/c810w2/motion.mjs): loads in 0.2 s, 57 to 59 frames a second, finished at 10.6 s; hover, replay, reduced motion, a day card and the back button hold; no overflow, no console error | done, 18:41 UTC | 12602 |
| Landing row 19 in docs/state/landing_request_window2.md: wip/c810-research at 397e88ad4 | requested, 2026-12-04 18:41 UTC | 12602 |

## Part B: the mark

| Step | State | Session |
|---|---|---|
| The mark built for the first time (wip/c810-mark with origin/main merged, 51deb5a86; exit 0) and seen in headless Chrome as a reviewer at 1280 and 390 px; its 24 test files 369 passed; landing row 20 in landing_request_window2.md replaces row 76 | requested, 2026-12-04 18:45 UTC | 12602 |

## Part C: the brand read

| Step | State | Session |
|---|---|---|
| The brand read's checker written (runs/c810w2/brandcheck.mjs: computed styles in headless Chrome, as a reviewer, at 1280 and 390 px) and run on the fourteen addresses of the reviewer's list | done, 18:49 UTC | 12602 |
| Research's breaches fixed: Use in Roundup internal only, text under 12 px and figures off the scale on the library card; row 19 moved to 85a02f188 before its first push | done, 85a02f188 | 12602 |
| docs/reviews/scv-2026-12-04/brand-read.md, first pass: the checklist, pages by rules, 8 rows for window 1, 7 for window 2, Research's 6 done, Research's three machine-made traits and four questions | done, 19:09 UTC | 12602 |
| The brand read's second and third passes: the machine-made look of /start, Grid Mix, Datacenters, All grids, Thesis, About and Data, three traits and a change each, with pictures; row B9 (114 tables against 107) | done, 19:21 UTC | 12602 |

## Part D

| Step | State | Session |
|---|---|---|
| Seven more findings for 18 to 24 December, by the same rules | built 19:39 UTC (207 of 207 figures two ways), then withdrawn at 20:06 on Samuel's word that the laptop takes them (20:05, above): out of `wip/c810-research` (`867cef54b`) and of `research-queue.md`; kept on `wip/c810-d7-window2` (`c31ec280f`), not for landing | 12602 |
| The fourteen read again from the data machine's tables (`runs/c810w2/recheck14.py`, the builder unchanged) | done 19:51 UTC: three moved (generation mix, the ten states' gas shares, commercial sales), taken into findings.json, stills redrawn, noted in `research-queue.md`; `wip/c810-research` at `f08265748`, row 22 moved to it 19:53 | 12602 |
| The stairs chart for a falling series | done: the base label above the first step (`charts-a.tsx`); the fourteen's stairs chart, which rises, unchanged | 12602 |
| Chain 805's brand fixes (W1 to W4, W6) built and read | done 19:40: built (exit 0), read as a reviewer at 1280 and 390 px, no 11 or 18 px left; row 21 requested 19:48 | 12602 |
| Research seen again after each landing | waits for rows 19, 20 and 22 (row 22 moved to `867cef54b`: the fourteen read again, the two chart fixes) | |
| The brand read again after owners' fixes | waits for the landings of rows 21 and window 1's B rows | |

## Decisions made without you

- **Where the chain's file was taken and where documents go.** As chain 780: the queue's commits, this file, the note and the review documents go to `main` directly from the documents folder (no page is open to visitors and no file a page reads is changed by them). Code goes to `wip/c810-*` only, and a landing is a row in `docs/state/landing_request_portable.md`.
- **"Anything local pushed first."** Read as work commits, as chain 780 read it: none was found.
- **The power settings are not changed.** The laptop was found on battery with a 3 minute sleep on battery. A notice was sent; nothing was set.
- **A keep-awake request from 17:31 UTC, after the sleep of eight hours.** The chain is to run unattended and the laptop slept through most of the night. The window now runs `runs/c810/keep_awake.ps1`, which asks Windows to stay awake with the screen on while that process lives. No setting is changed. To undo: stop that process or close the window; the laptop's own timer applies again at once. It lets go by itself at 15 percent of battery off mains.

## For Samuel's ruling

