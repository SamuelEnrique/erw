not yet ready for the desk: pass 1 is being drawn (see "If this window stops here")

# Chain 1017: the new home page as a preview at /design/home

Energy Research Warehouse (ERW). lab-desktop, window 3, 1 January 2027, sessions 49600 onward (49600 to 49699 checked free: no file or
note on origin/main names one). Worktree `C:/Users/Shared/Documents/erw-c1017`, branch `wip/c1017-home` from origin/main at
`6efb17e842`. It lands nothing; window 1 (chain 1015) lands it. Model spend USD 0. Ends 21:45 UTC.

**If this window stops here:** the page's source is in `site/app/design/home/` and type-checks; its tests
(`tests/test_session49600_home_preview.py`, 22) and the site-wide tests for a new page (408, 469, 177, 5153, 5161, 5171, 30064, 78,
49200, 49201, 147) pass. No still or film has been taken yet and no reader has seen it. To go on: in the worktree's `site/`,
`npm run dev -- -p 4317`, then `bash docs/state/c1017/tools/capture.sh 01` once the capture tool is in `docs/state/c1017/tools/`.
After a dev server start, `git checkout -- site/AGENTS.md site/data/policy/paused.json` (the dev server rewrites both).

## What was asked

The roadmap's recommendation (`docs/reviews/review-2026-12-31-design-roadmap.md` on `origin/wip/c1014-roadmap`, section 6a): version A's
first screen with version B's cards. Seven rules, in the chain's prompt: the fact of twelve words over the map playing the week, a play
control, five live tiles that are doors; cards in three sizes, the day's chart and approved findings only (never items 159 and 114);
300 words, 40 on the first screen at 1440 and 25 at 390; motion in CSS with a reduced-motion twin each; the head with the mark in ink
and the Pacific date at the left, six tabs, Ask at the right, About and Data in the foot; held grids show no price; stills at 1440 and
390 and a ten-second film after each pass.

## Decisions made without a person (each the safe reading)

1. **Items 159 and 114** are the two findings of the year-end page that rest on SPP's curtailed wind (`docs/reviews/rulings-2026-12-17.md`
   item 7; found false on the mended total, `docs/reviews/review-2026-12-24-labs.md`). The page can only ever read the approved daily
   findings (`lib/daily.ts`), which hold neither; as a second lock, no card may rest on a table matching SPP curtailment.
2. **Where the words are counted.** The roadmap's budget (section 6c) counts "words a reader sees with nothing opened, the menu and
   foot not counted". The page is measured that way, and the head's and foot's words are reported beside it. A figure counts as a word.
3. **"CSS only"** is read as: no animation library and no frame loop in script. The dots on the map, the count-up, the tile's tick, the
   card's lift, the source card and the page transition are keyframes, transitions and a view transition. The one script in the motion
   is a 140 ms timer that tells each line of the map which hour of the week it is showing; the easing between hours is CSS.
4. **The map's week** is the one the front design's files hold (20 to 26 December 2026, rebuilt by chain 1011 on 30 December): on
   1 January that is still the last whole week. The five tiles are read from the live set on each render.
5. **The tiles' doors**: Texas power to `/prices?tab=ercot`, natural gas to `/board`, US oil to `/supply`, US demand to `/grid`,
   batteries to `/storage`. The six tabs lead to each section's first page as the roadmap's table gives it. All are in review.
6. **The day's chart's sentence** is the first sentence of the record's own fact, with its dates written as a reader writes them; no
   word of it is rewritten. A findings card is shown only if its sentence has 26 words or fewer and its chart type is one the page
   draws (ten of fourteen types in pass 1), newest first, seven at most.
7. **The map lies back** (a CSS perspective): the ink map fills the width of the first screen without cutting a coast. If the readers
   or Samuel find it a trick, one line of `home.css` (`.hm-plane`) lays it flat.

## The design, in short (made with frontend-design, choreograph and animate from the first pass)

- One thing to remember: the first screen is one instrument in ink, the week's power moving across it, the fact set into it.
- Palette: ink `#2E2D29`, fog `#F7F3EA`, cardinal `#8C1515`, white; amber `#F2A33A` only where power is moving or a figure is live.
- Type: Source Serif 4 for the fact, the figures and the cards' sentences; IBM Plex Sans for labels. No capitals as labels, no mono.
- First-screen timeline: the fact's three lines rise (0, 90, 160 ms, 700 ms each); its number counts up as they land (250 ms, 1 s,
  once); the map only fades; the player and the five tiles follow in one wave with shrinking gaps (300 to 520 ms). Then only the
  data moves. What does not move: the head, the ink band, the cards (no entrance on scroll; the lead card's line draws with the scroll).
- Cards: plates in three tones (ink, fog or white, one cardinal), no rounded corners, no soft shadow; a plate lifts off a solid edge.

## Passes

(each pass: what changed, the stills and the film, the three readers' two answers)
