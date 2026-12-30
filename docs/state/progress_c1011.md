# Chain 1011: the three designs as in-review pages on main

lab-desktop, window 1 (the only window that lands). Sessions 49200 on. Branch `wip/c1011-design-preview`, worktree `erw-c1011`. Model spend USD 0.
Samuel's word of 30 December 2026, 03:20 Pacific: he cannot review designs from stills and wants to click through the real pages on the live site.
The chain puts `/design/front`, `/design/grid` and `/design/board` on main as in-review pages. It replaces nothing: `/`, `/grid`, `/board` and the menu stay as they are.

**If this window stops here (written 30 December, 11:48 UTC):** step 1 is done and pushed. Nothing has landed. The branch is origin/main of 29 December (`68446dd37d`) with `origin/wip/c1001-front` merged in (commit `a920d66dbe`). Steps 2 to 7 of the chain's prompt are open: the banner's logo and the Games link (session 49200, in hand), the data for 20 to 26 December and the daily step (session 49201, an agent, in hand), the release status, the gate, the landing, the read of the live pages and the click-through review page. Start again from "Log" below. No landing between 14:00 and 16:15 UTC.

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

## Choices made without a person

- The merge is landed whole, as the prompt's step 1 says, though it brings the stills, chain 985's pages and the skills listed above. Those pages are in review and no menu lists them. The safe alternative (a branch with only the three pages' files) would have gone against the step's own words and left the review page's pictures off main.
