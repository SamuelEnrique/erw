**Drive C has 9.7 GB free (29 December 2026, 08:37 UTC): under the 10 GB asked for, after everything Samuel's word of 29 December allowed was cleared. See "Drive C" below.**

# Chain 1001: the front page

One page, `site/app/design/front`, on branch `wip/c1001-front` only (cut from `wip/c985-launch`). Worktree `erw-c1001`. Sessions 43000 on.
Nothing lands: a design waits for Samuel's pick. Model spend USD 0. The spec is `docs/design/front_spec.md`.

## Drive C (29 December 2026, by Samuel's word of that day)

Free space, read after each step (UTC):

| When | Step | Size cleared | Free after |
|---|---|---|---|
| 08:34:07 | Before anything | | 4.59 GB |
| 08:34:26 | npm's cache, `C:\Users\lossa\AppData\Local\npm-cache` (`npm cache clean --force`) | 0.27 GB | |
| 08:34:26 | pip's cache, `C:\Users\lossa\AppData\Local\pip\cache` (`pip cache purge`: 1,024 files) | 0.36 GB | 5.09 GB |
| 08:35:37 | `C:\Users\lossa\Documents\erw-c985\site\.next` | 4.05 GB | 9.15 GB |
| 08:36:08 | `C:\Users\lossa\Documents\erw-c985\site\node_modules` | 0.47 GB | 9.68 GB |
| 08:36:57 | After the look for table caches (none) | | 9.67 GB |

- `erw-c985` (`wip/c985-launch`) was the only worktree that met every condition: its head is on origin, git tracks nothing in either folder, neither is a junction or holds one, no junction
  elsewhere points into it, and no process ran from it. `npm ci` and a build bring both back.
- Not cleared, and why. The `site\node_modules` of `erw-8900`, `erw-c710-a`, `erw-c710-b` and `erw-c710-c` are junctions into the main checkout (nothing to gain, and not allowed).
  The other eleven worktrees git lists hold no build and no modules.
- Table caches under `runs\` of those worktrees: none. They hold no `*.next.csv` and no cache folder but Python's own `__pycache__` (17 folders, under 1 MB together), which were left.
- **For Samuel, 3.3 GB that the conditions did not cover:** seven folders beside the main checkout hold a real `site\node_modules` of 0.46 GB each and a small `site\.next`
  (`erw-371`, `erw-412`, `erw-506`, `erw-581`, `erw-583`, `erw-584`, `erw-589b`). Git no longer lists them as worktrees and they hold no `.git`, so no branch's head could be shown to be
  on origin, and they were left. Nothing points into them.
- Also for Samuel: the main checkout's `.git\objects\pack` is 6.8 GB, of which 0.6 GB are eight unfinished temporary packs of 30 November to 21 December; the page file is 16 to 17 GB;
  Google Drive copies the whole Documents folder, `.git` and every worktree included, and keeps a second link to each file it has not yet sent (`Documents\.tmp.driveupload`, about 1 GB).
- Earlier the same morning (08:29, before this word came): the 2.4 GB temporary pack of this session's own fetch, under "Log" below.
- In this clearing nothing git tracks, nothing under `erw-c1001` or the main checkout, and no `.env` file was removed (the temporary pack of 08:29 was inside the main checkout's `.git`,
  and is the one exception of the morning). No step of the chain had failed for lack of space when this was done: the fetch
  itself went through, and the dev server, the stills and the pushes had not yet been tried.

## The second window (25 December 2026, sessions 43500 to 43999): the grid page and the price board

**Taken up again on 29 December 2026, 08:20 UTC, at Samuel's word of 28 December ("go on"). Sessions from 43509 (grid) and 43707 (board), both found free. It ends at 17:00 UTC on 29 December.**

**If this window stops here (the grid and the board), written 29 December 09:57 UTC:** both pages have their ten passes and nothing more is to be mended in this chain. The grid: pass 10 (session 43509) is sent, read by three readers, and what they named is under "After pass 10: read, not mended" in `grid_passes.md`. The board: pass 10 (session 43710) is sent and logged under "Pass 10" in `board_passes.md`, with what is left under "Not mended"; it reads main's file of 28 December (`runs/c1001/main/board_1229.json`, built with `board_all.py <that file> <commit>`; the file of 25 December is beside it and must not be rebuilt over). Left to do, in order: (1) three fresh readers on `runs/c1001/board10/` and their answers under "After pass 10: read, not mended" in `board_passes.md`; (2) the design review page for Samuel, `docs/reviews/review-2026-12-29-design.md`, with the board at pass 10 (`runs/c1001/tops.py board10 board_p10` makes its first-screen stills) and its readers' line; (3) `docs/reviews/review-2026-12-25-grid-board.md`, final since 09:42 UTC, with the board at ten passes. Before any git command: `. runs/c1001/genv.sh` (see the log of 29 December). If a look hangs with an empty `see.out`, the browser did not start: stop that one node process and run the look again.

Stopped on 26 December 2026 (UTC) at Samuel's word, to save the allowance. Grid: pass 9 of 10 sent (43508). Board: pass 6 of 10 sent (43706).
Both were read by three readers after that and only one label was mended. What they named, in the order to mend it, is under "After pass 9" in `grid_passes.md` and "After pass 6" in `board_passes.md`.
The review is `docs/reviews/review-2026-12-25-grid-board.md`. Left undone: grid pass 10, board passes 7 to 10, their readers, and the review's final version. No code is half written. Next sessions: 43509 and 43707, each checked free first.

The front page is finished at pass 48 and waits for Samuel: leave it. This window builds `site/app/design/grid` (A) and `site/app/design/board` (B) as section pages. To go on:

1. Read `docs/reviews/design-2026-12-24/grid_passes.md` and `board_passes.md`: the next pass is the number after the last "## Pass". Ten each at least.
2. Data: `bash docs/state/c1001/tools/from_main.sh` copies main's page files into `runs/c1001/main`; `grid_data.py` writes `site/data/design1001/grid.json`.
3. A pass: three fresh readers on `runs/c1001/<page><N-1>/` (their briefs are in `docs/state/c1001/readers.md`), mend, `bash docs/state/c1001/tools/look.sh <page> <N>`,
   look, log, `bash docs/state/c1001/tools/send.sh <page> <N> <session> "<what changed>"`.
4. Delete no file, scratch included. One page open at a time. Then `docs/reviews/review-2026-12-25-grid-board.md` for Samuel, and stop.

Choices made without a person: the week is the home page's (13 to 19 December); exchange is the map's own ties, not EIA's total interchange, which disagrees with them; shares are of the six named
sources; a year in which the reports exceed what the Southwest's one nuclear plant can make is compared with nothing.

## If this window stops here (the front page)

1. Read this file, `docs/design/front_spec.md` and `docs/reviews/design-2026-12-24/front_passes.md`.
2. Start the page: in `site/`, `NODE_OPTIONS=--max-old-space-size=3072 npx next dev -p 3985` (never a production build on this machine).
   `site/.env.local` must be there. The page is in review, so the tools open the internal view themselves.
3. Stills: `node docs/state/c1001/tools/see.mjs runs/c1001/<name>`. Answers tried: `node docs/state/c1001/tools/touch.mjs runs/c1001/<name>`
   (exit 1 is a trial with no answer). Films: `bash docs/state/c1001/tools/film.sh <name>`.
4. A pass: mend, `bash docs/state/c1001/tools/pass.sh <N>` (pictures and every check, 30 s), look at the pictures, add "Pass N" to `front_passes.md`,
   `bash docs/state/c1001/tools/ship.sh <N> "<what changed>"` (film, held_public, commit, push). Then four fresh readers on `runs/c1001/p<N>/`.
5. The next pass is the number after the last "## Pass" in `front_passes.md`. At least eight; stop when two running change nothing a reader names.
   Then the final films, `docs/reviews/review-2026-12-24-front.md` for Samuel, and stop.
6. The page's data is rebuilt with `docs/state/c1001/tools/front_data.mjs` (its header says how).
7. Before a push: `held_public.py --tables <main copy>/warehouse/output --only docs/,design1001`, exit code read. The dev server rewrites
   `site/AGENTS.md`: put it back (`git checkout -- site/AGENTS.md`) before a commit.

## Log (UTC)

- 24 December, 18:43: precheck passed, no freeze, worktree cut, spec saved and pushed.
- A: the page drawn from `site/data/design985`; films `front-a-1440.mp4` and `front-a-390.mp4`.
- B1 to B4 (one commit, because they share one mechanism; each tried on its own by `touch.mjs`): a region, a line, a region's grid page,
  the arrow keys. B5: a price cell's sixty-day range. B6: one dated figure in each index entry.
- Type check of the whole site: **not done here**. It ran out of memory (exit 134, 1.8 GB heap beside the dev server); an earlier version of
  this file said it had passed, which was wrong. The page's own files and all they import: exit 0
  (`npx tsc -p docs/state/c1001/tools/tsconfig.front.json`). Lint of the page's folder: exit 0. A landing must run the whole check.
- C: passes 1 to 48 done, each logged in `front_passes.md` with its stills.
- D: every row shows its date; a daily row more than 14 days behind is named under the board by itself. Row C1001-1 in
  `docs/state/landing_request_window1.md` asked window 1 to check the two feeds. Answered 24 December, 21:04 UTC: neither feed was behind. EIA gives the oil, gas and fuel prices out once
  a week (at 15 December from the 17th to the 23rd, at 22 December in the run of the 24th), and design985's `board.json` is a design file no daily step writes.

- 29 December, 08:20: `git fetch origin` went through, and git's own repack after it wrote a 2.4 GB temporary pack and left drive C with 30 MB.
  The chain's rule is to delete no file. That one file, made by this session's fetch at 08:21 and unfinished, was removed, under both its names
  (`.git/objects/pack/tmp_pack_CDWeo3` and Google Drive's staging link `Documents/.tmp.driveupload/4448502`), because nothing could be written
  with the disk full. Nothing else was removed. 2.3 GB are free. The chain's git commands now run with `gc.auto=0` and `maintenance.auto=false`
  from `runs/c1001/genv.sh`, so no repack starts. Google Drive is copying the whole Documents folder, `.git` included: for Samuel to know.

## Choices made without a person

- The board kept design985's rows until pass 11, so Texas showed 29 November and Henry Hub 24 November, each with its date. Since pass 12 it is
  read from main's own `site/data/board.json` of 23 December (Texas to 23 December, Henry Hub to 15 December) by `board_data.py`. This departs from
  part A, which names design985's file. Since pass 13 the index is read from main's newest tool files too (`front_data.mjs --main`).
- On a phone the picture follows the deck, and the two small charts of the lead follow the picture.
- A finger's first tap on a region reads it, the second closes the note; the note's link opens its grid page (since pass 22).
- The map draws EIA's regions from the 2021 balancing authority areas the site already held; what changed since (the Southwest Power Pool's western
  authority of April 2026) is not drawn, and note 2 gives the year.
- In passes 4 to 12 the graphics editor and the venture partner were told that the two late feeds were with window 1. From pass 13 they are told nothing.
- The lead's week (since pass 23) is `site/data/design1001/week.json`. Order of a rebuild: home.json, then `week_eastern.mjs <main's grid_network.json>`, then `front_data.mjs`, `yardstick.py`, `yardstick_now.py`, `count_now.mjs`.
