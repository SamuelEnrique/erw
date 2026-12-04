# Chain of 4 December 2026, overnight: sessions 12600 to 12799, portable-laptop (code role), one window, unattended: Research taken toward its final form, one finding a day in the motion layout; the ERW's new mark; and a brand read of every page a reviewer will reach

machine: portable-laptop

Written by Claude in chat with Samuel on 4 December 2026 at about 01:15 PST, uploaded by him to `queue/next` and started by him by name on the personal laptop. It is not a machine's successor file, and no machine writes a successor to it. Folder: `$HOME\Documents\erw`. Model: Fable, high effort. One Claude Code window. Run it unattended. Do not stop to ask questions. Model spend USD 0: call no model API. No heredocs or long inline scripts: use the Edit and Write tools, and put scripts in `runs/`.

It runs until Samuel stops the window or the Fable limit stops it. The limit gives no warning, so every step is committed and pushed as it is finished and the note is kept current from the first hour.

## Why this chain

Samuel pitched the ERW to Stanford Climate Ventures (SCV) on 3 December. On Sunday 6 December he sends the review committee a link to the ERW itself, and they will use it. Research is the tool behind his LinkedIn, X and Instagram posts: it is how the ERW finds something worth saying in its own data. His vision (29 November): one thing that lets a reader find an insight on everything in the ERW. For the committee he wants it as near its final form as tonight allows: one finding a day, shown in the motion layout he designed for the posts. He also judged the site "still very Claude-looking", and the site still carries the old E-in-a-square mark he replaced on 30 November.

**Batteries are out (Samuel's ruling of 4 December).** No finding shown to a reviewer is about a battery or storage, and no battery page is linked from Research.

## The three windows tonight (who owns what)

| Window | Chain | Owns |
|---|---|---|
| Desktop window 1 | 800 | every landing; every warehouse table; the Grid tool; Datacenters; the reviewer link; `/start`; `docs/reviews/scv-2026-12-04.md` |
| Desktop window 2 | 805 | Thesis Builder; Ask; `/about`, `/data`, `/terms` |
| Personal laptop (this one) | 810 | Research (`/research`, its card and view files, `site/data/findings/`); the mark (`site/components/Wordmark.tsx`, `site/app/icon.svg`, `docs/brand/`, `site/public/brand/`, `motion/src/Frame.tsx`'s mark); `docs/reviews/scv-2026-12-04/brand-read.md` |

A window edits only what it owns. A fault on another window's page is a row in that window's landing request file.

## Rules

- **The rules of chain 780 hold word for word** (`queue/done/780-night-28-november-portable-allgrids-regions-browser-read.md`), except its twelve-hour stop, with these changes:
- **Session numbers** 12600 to 12799, each checked free on origin/main and every branch first.
- **This machine does not land.** Work is on `wip/c810-*`; requests are rows in `docs/state/landing_request_portable.md`, each with its tests run here. It writes no warehouse table.
- **The site stays private.** `site/lib/release.ts` is untouched.
- **Nothing is published by a machine's choice.** A finding reaches a reader only once Samuel has approved it (his standing rule). Tonight builds the tool and the queue he approves from.
- **Every number is the warehouse's.** A finding's figure is computed from a table, recomputed a second way, and shown with its table, publisher and read date. No held grid's figure. No placeholder ever drawn as real.
- **The mark is Samuel's ruling of 30 November, not a new brand decision.** Everything else of the brand is `docs/brand.md` as it stands.
- **Titles are plain and descriptive, never a joke** (his rule of 26 November). The wit lives in post copy, which is his, and is not written here.
- **The chart type varies from finding to finding; the format does not** (his rule of 26 November): the same frame, header, length and motion, a different chart.
- **Checks run against a local build, never production.**
- **Never end idle.** After part C, part D.

## The start (session 12600, long end 0:20)

1. `git fetch origin`; `main` at `origin/main`; anything local pushed first as `wip/c810-local-2026-12-04`. Chain 780 is closed: `queue/next/781-resume-chain-780.md` removed in one commit, its open items one line each in `docs/state/progress_c810.md` under "Taken over".
2. This chain's file moved to `queue/done`. The resume file `queue/next/811-resume-chain-810.md`, committed alone and pushed, in the form of 781.
3. `docs/state/progress_c810.md`: one line a step, pushed after each.

## Part A: Research, one finding a day (first, and most of the night)

1. **Read it as it stands:** the page, `docs/reviews/analysis-model-audit-2026-11-26.md` (thirteen findings), the audited shortlist of forty (`site/data/findings_audit.json`), the findings library, and the motion layout (`motion/src/`, the posts already made).
2. **The audit's open faults that touch what a reader sees are fixed first.** Above all finding 1, the five tests that are not a test against chance: either the test is made a real one, or every word on the page that claims significance goes. Findings 3, 4, 7 and 8 the same way: fixed at the cause with a test, or the claim removed. A finding that cannot stand after this leaves the queue.
3. **The page, in this order:**
   - **Today's finding,** full width, in the motion layout, playing by itself.
   - **The days before it,** one card a day, newest first, each opening its finding.
   - **The library,** by grid and topic, as it is today but tidied.
   - The "ask for an analysis" form stays in the internal view only tonight.
4. **A finding in the motion layout, drawn in the page.** Not a rendered video: the chart itself animates in the browser, so a daily finding never depends on a render finishing. It carries the post's frame exactly: the kicker "ERW Research" (ERW in cardinal, Research in ink), a plain title of at most two lines, the chart taking most of the frame and moving from the first instant at an even pace for about ten seconds, then the source line with its "Source:" label. No character. Nothing left highlighted on the last frame. A replay control; with reduced motion set, the last frame is shown still. Hovering the finished chart gives the values. Under it: the figure in one sentence, the table, the publisher, the read date, and the data as a CSV.
5. **At least five chart types** built as parts of this one frame (for example ranked bars, a line over time, a small-multiple by grid, a treemap, a day-by-hour heat map), so that a week of findings does not repeat a chart.
6. **Where a film already exists** for a finding he posted (the interconnection queue, the NVIDIA comparison, Thanksgiving's peak hours, Black Friday's gasoline), the film is offered beside the in-page chart, not in place of it.
7. **The queue Samuel approves from:** fourteen findings prepared, one for each day from 4 to 17 December, drawn from the audited shortlist, spread across the system (power prices, demand, generation mix, interchange, queues, gas, oil, nuclear, datacenters, emissions), none about a battery, no two alike in chart. Each with its figure computed two ways. `docs/reviews/scv-2026-12-04/research-queue.md` shows each as a still of its last frame with one line, a default order, and "yes" or "no" beside it. The page shows a day's finding only when it is approved; a day with none approved shows the newest approved one with its own date, never an empty frame. Until he rules, the internal view shows all fourteen marked "awaiting approval" and a reviewer's view shows none.
8. **How a day turns over:** the day's finding is chosen by date from the approved list by the page itself; no scheduled job and no machine is needed for the page to move to the next day.
9. At 1280 px and at 390 px: opens in under two seconds on a local build, the animation holds 60 frames a second on this laptop, nothing overlaps, the back button holds.

## Part B: the mark

Samuel's ruling of 30 November: the mark is the three bars from the character's chest, drawn very professionally, with no circle and no square around it. The proportions are the ones he approved on the poster and the pitch deck:

- In a 100 by 100 box: three bars, left edges at x = 10, tops at y = 13, 41.5 and 70, each 17 high, widths 80, 56 and 80 (top and bottom equal, the middle 70 percent), corner radius 2.72.
- Colors: cardinal `#8C1515` on white or fog; white on cardinal; ink `#2E2D29` for one-color use.
- The lockup: the bars, a gap of one quarter of their width, then "ERW" in Source Serif 4 at weight 600, in ink. On a cardinal ground the bars and the word are white.
- The favicon: white bars on a cardinal tile with the radius the site's icon has today.

1. The SVGs written to `docs/brand/` and `site/public/brand/` (mark, lockup, on-cardinal, favicon), each opened and looked at, at 200, 64, 32 and 16 px.
2. `site/components/Wordmark.tsx`, `site/app/icon.svg` and the mark of `motion/src/Frame.tsx` drawn from them. `docs/brand.md`'s section 8 brought up to date with one dated line citing his ruling; the old E files kept, marked retired.
3. Every other place the old E is drawn (the emails, the weekly charts) listed with its file for a later landing, not changed tonight.
4. A sheet for Samuel: the header before and after, the favicon in a browser tab, the lockup on white, fog and cardinal.

## Part C: the brand read of every page a reviewer reaches

His words: "still very Claude-looking and not that pretty". The rules are already in `docs/brand.md`; the pages do not all keep them.

1. A checklist written first from `docs/brand.md`, one line a rule, each checkable from a screenshot or the page's styles: the three type families and six sizes; cardinal's three jobs and no other; no colored header band on a table; one dark rule under a table's header; numbers right-aligned in mono; charts with direct labels, no legend box, no frame, the source line under each; a paragraph at most 68 characters a line; no visible grey explanatory text; sentence case labels; no gradient, shadow or rounded card; up and down never green and red.
2. Every page of the reviewer's list (`/start`, the Grid tool's five views, Datacenters and its All grids view, `/ask`, `/research`, `/thesis`, `/about`, `/data`, `/terms`) read against it on a local build at 1280 px and 390 px, as each window pushes its work. Every breach is a row for the page's owner, with the screenshot, the rule and the fix in one line. Breaches on Research are fixed here.
3. Beyond the rules, the look: for each page, the three things that most make it read as machine-made (sameness of every panel, text where a picture would do, even spacing with no emphasis, too many boxes) named plainly with a screenshot, and one concrete change for each. These are proposals for Samuel's ruling, built for Research only, so that he can see one page done and say whether the others follow.
4. `docs/reviews/scv-2026-12-04/brand-read.md`: a table of pages by rules, then the proposals, with before and after pictures of Research.

## Part D: after part C, until stopped

- Research seen again after each landing; the queue's stills redrawn if a figure moved.
- Seven more findings prepared for 18 to 24 December, by the same rules.
- The brand read repeated on each page after its owner's fixes land.

## For Samuel, kept current

`docs/state/note_2026-12-04_portable_c810.md` in short bullets: Research's full address, what to click step by step and what he should see; the fourteen findings and where to say yes or no; the mark's sheet; the brand read's five worst breaches; what waits for him, in plain words.
