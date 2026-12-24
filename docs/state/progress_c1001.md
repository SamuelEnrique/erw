# Chain 1001: the front page

One page, `site/app/design/front`, on branch `wip/c1001-front` only (cut from `wip/c985-launch`). Worktree `erw-c1001`. Sessions 43000 on.
Nothing lands: a design waits for Samuel's pick. Model spend USD 0. The spec is `docs/design/front_spec.md`.

## If this window stops here

1. Read this file, `docs/design/front_spec.md` and `docs/reviews/design-2026-12-24/front_passes.md`.
2. Start the page: in `site/`, `NODE_OPTIONS=--max-old-space-size=3072 npx next dev -p 3985` (never a production build on this machine).
   `site/.env.local` must be there. The page is in review, so the tools open the internal view themselves.
3. Stills: `node docs/state/c1001/tools/see.mjs runs/c1001/<name>`. Answers tried: `node docs/state/c1001/tools/touch.mjs runs/c1001/<name>`
   (exit 1 is a trial with no answer). Films: `bash docs/state/c1001/tools/film.sh <name>`.
4. A pass: mend, `bash docs/state/c1001/tools/pass.sh <N>` (pictures and every check, 30 s), look at the pictures, add "Pass N" to `front_passes.md`,
   `bash docs/state/c1001/tools/ship.sh <N> "<what changed>"` (film, held_public, commit, push). Then four fresh readers on `runs/c1001/p<N>/`.
5. The next pass is the number after the last "## Pass" in `front_passes.md`. At least eight; stop when two running change nothing a reader names.
   Then the final films, `docs/reviews/review-2026-12-24-front.md` for Samuel, and stop.
4. Go on with the next pass in the pass log. The page's data is rebuilt with `docs/state/c1001/tools/front_data.mjs` (its header says how).
5. Before a push: `held_public.py --tables <main copy>/warehouse/output --only docs/,design1001`, exit code read. The dev server rewrites
   `site/AGENTS.md`: put it back (`git checkout -- site/AGENTS.md`) before a commit.

## Log (UTC)

- 24 December, 18:43: precheck passed, no freeze, worktree cut, spec saved and pushed.
- A: the page drawn from `site/data/design985`; films `front-a-1440.mp4` and `front-a-390.mp4`.
- B1 to B4 (one commit, because they share one mechanism; each tried on its own by `touch.mjs`): a region, a line, a region's grid page,
  the arrow keys. B5: a price cell's sixty-day range. B6: one dated figure in each index entry.
- Type check of the whole site: **not done here**. It ran out of memory (exit 134, 1.8 GB heap beside the dev server); an earlier version of
  this file said it had passed, which was wrong. The page's own files and all they import: exit 0
  (`npx tsc -p docs/state/c1001/tools/tsconfig.front.json`). Lint of the page's folder: exit 0. A landing must run the whole check.
- C: passes 1 to 11 done, each logged in `front_passes.md` with its stills.

## Choices made without a person

- The board keeps design985's rows as the spec says, so Texas shows 29 November and Henry Hub 24 November, each with its date. The feeds
  themselves are newer; the landing row for window 1 says so.
- On a phone the picture follows the deck, and the two small charts of the lead follow the picture.
- A finger's first tap on a region reads it; the second opens its grid page.
- The map draws EIA's regions from the 2021 balancing authority areas the site already held; what changed since (the Southwest Power Pool's western
  authority of April 2026) is not drawn, and note 2 gives the year.
- From pass 4 the graphics editor and the venture partner are told that the two late feeds are with window 1.
