# Chain 990 progress: the launch audit

Energy Research Warehouse (ERW). portable-laptop (a code machine), one window, sessions 35000 to 35999 (35000 free on
origin/main at 10:51 UTC, 22 December 2026). Branch `wip/c990-launch-audit` only, worktree `erw-c990`, cut from origin/main
at `578d7259fe`. Unattended, 10 hours from 10:51 UTC. Model spend USD 0: no model API is called; the fresh readers are
Claude Code subagents. Nothing lands from this chain. Builds are local only. `held_public` runs before every push.

The page: `docs/reviews/launch-audit-2026-12-22.md`. Samuel's word of 21 December 2026: the ERW goes public on
4 January 2027 with every tool that is ready.

**If this window stops here:** fetch, take the worktree `erw-c990` (or `git worktree add ../erw-c990 wip/c990-launch-audit`),
`npm ci` in `site/`, `python docs/state/c990/tools/open_all.py <main checkout>` (the two public-read keys, and every page
opened in an uncommitted `site/lib/release.ts`), `bash docs/state/c990/tools/build.sh`, serve with `npx next start -p 3990`,
measure with `node docs/state/c990/tools/audit.mjs http://localhost:3990 runs/c990/pages 0 1 --pages <a,b>`, and go on from
the last line below.

## Steps

- 10:51 UTC (s35000): start. Chain 985's branch `wip/c985-launch` holds its measuring script and no audit page, so its
  method is kept: a local production build with every page open and no cookie, which is what a stranger will get on
  4 January.
- 10:56 UTC (s35000): precheck exit 0, no freeze, no other window running here. Build started under the build lock, with no
  model key, no service key and no internal token in the worktree.
- 10:57 UTC (s35000): the measuring script extended: a finger's tap at 390 px, the visible text kept for the fresh readers,
  marks of unfinished text.
