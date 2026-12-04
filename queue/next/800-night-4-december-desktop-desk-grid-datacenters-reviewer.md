# Chain of 4 December 2026, overnight: sessions 12200 to 12399, data machine (lab-desktop), window 1, unattended: the ERW made ready for the Stanford Climate Ventures review committee: the waiting work landed, the Grid tool and the Datacenters page correct and usable by a stranger, a reviewer link that opens only what Samuel lists, and a start page

machine: data

Written by Claude in chat with Samuel on 4 December 2026 at about 01:15 PST and uploaded by him to `queue/next`. It is not a machine's successor file, and no machine writes a successor to it. Folder: `C:\Users\Shared\Documents\erw`. Model: Opus 5.5, high effort. Window 1 of two on the desktop. Run it unattended. Do not stop to ask questions. Model spend USD 0: call no model API. No heredocs or long inline scripts: use the Edit and Write tools, and put scripts in `runs/`.

## Why this chain

Samuel pitched the ERW to Stanford Climate Ventures (SCV) on 3 December and it went well. SCV is a selective cohort. On Sunday 6 December he sends the review committee a link to the ERW itself. They will use it, not watch it, so every page they can reach must be correct, clear and good to look at. Two of the reviewers are venture investors. He opens only the pieces that make the ERW "click": the Grid tool, the Datacenters page, Ask, Research, Thesis Builder, and the About pages, behind one start page. He reviews everything on Friday and Saturday. Nothing opens to anyone before he says so.

**Batteries are out (Samuel's ruling of 4 December, said twice).** No battery tool, page, game or film is opened, linked or named on anything a reviewer reaches. This is about what is shown, not about the data: a grid's own figures that include batteries (a generation mix, a fuel list) stay whole, since taking them out would make the totals wrong. Where that leaves a battery figure on a reviewer's page, it is one line in the note for Samuel, with the page left as it is.

## The three windows tonight (who owns what)

| Window | Chain | Folder | Owns |
|---|---|---|---|
| Desktop window 1 (this one) | 800 | `C:\Users\Shared\Documents\erw` | every landing; every warehouse table; the workflows; the Grid tool (`/grid` and its views) and Datacenters (`/cost-of-power`); the reviewer link (`site/proxy.ts`, a new `site/lib/reviewer.ts`); the start page (`/start`); the review page for Samuel |
| Desktop window 2 | 805 | `C:\Users\Shared\Documents\erw-w2` | Thesis Builder (`/thesis`), Ask (`/ask`), About, Data and methods, Terms |
| Personal laptop | 810 | `$HOME\Documents\erw` | Research (`/research`); the new mark; the brand read of every page a reviewer reaches |

A window edits only what it owns. A fault found on another window's page is a row in that window's landing request file, not a fix.

## Rules

- **The rules of chain 790 hold word for word** (`queue/done/790-evening-29-november-desktop-demos-poster-pitch.md`, and through it chains 760 and 701 and the owner's rules of 16 November), with these changes:
- **Session numbers** 12200 to 12399, each checked free on origin/main and every branch first.
- **The site stays private.** `site/lib/release.ts` gains no live line. The reviewer link is built switched off. Opening anything is Samuel's word alone.
- **What this window decides** (Samuel's words of 18 October and 28 November): anything that one branch can undo is decided here and written under "Decisions made without you" with the commit that reverses it. What waits for him: anything that opens a page, spends money, touches a license or a hold, deletes data that cannot be rebuilt, or is a brand decision.
- **Checks run against a local build, never production** (the Vercel pause of 23 October). Production is read only to confirm a landing.
- **Deploy cutoffs:** no landing between 14:00 and 16:15 UTC.
- **No held figure on any page a reviewer reaches.** A held grid's cell reads "license needed". PJM stays internal.
- **The brand is `docs/brand.md` and the brandbook's rules as that file states them.** On this window's pages: a paragraph runs at most 68 characters a line; explanation lives in hover tips, not visible grey text (the owner's rule of 14 October); analysis on a page is a visual, never a paragraph; the left box holds every input and the right side only results. No new brand decision.
- **No watching and no waiting.** While a gate runs, the next part is worked in another worktree.
- **The note is kept current from the first hour,** because the weekly limit (Friday 14:00 PST) stops a window without warning.
- **Never end idle.** After part E, part F, until Samuel stops the window or the weekly limit.

## The start (session 12200, long end 0:20)

1. Precheck. `git fetch origin`; `main` at `origin/main`; anything local not on origin pushed first as `wip/c800-local-2026-12-04`, nothing discarded. Free disk and memory written down.
2. This chain's file taken. Chain 790 is closed: `queue/next/791-resume-chain-790.md` removed in one commit, its open items copied one line each into `docs/state/progress_c800.md` under "Taken over".
3. The resume file `queue/next/801-resume-chain-800.md`, committed alone and pushed, in the form of 791.
4. `docs/state/progress_c800.md`: one line a step, pushed after each.

## Part A: the desk (first, then between parts all night)

1. Everything requested and waiting, gate by gate: rows 203 to 208 and 215 to 218 (held until 1 December, now due), rows 220 and 221, the header's Digest, Roundup and Email buttons removed (`wip/c795-buttons`), the held prices out of both places (`wip/c795-heldout2`), the newest battery film (`wip/c790-films2`), `wip/c790-g8` and `wip/c790-g8gen`, and every other requested row in the landing request files. A branch that no longer applies is closed with one line saying why.
2. The battery's after-tax work (`wip/c795-tax`) lands behind the curtain if it passes its gate. It opens nothing.
3. Rows from windows 2 and the laptop are landed between parts, never in the middle of one, in the order they arrive.

## Part B: the reviewer link (built, switched off)

A way for Samuel to let a named reviewer into the pages he lists and no others, without making the site public.

1. `site/lib/reviewer.ts`: one list of the paths a reviewer may open, and one expiry date. Tonight's list: `/start`, `/grid` and its views, `/cost-of-power` (the Datacenters page and its All grids view only), `/ask`, `/research`, `/thesis`, `/about`, `/data` and its methods index, `/terms`, `/privacy`. A test fails if any battery, storage or game path is in the list or reachable under it (`/cost-of-power/battery`, `/cost-of-power/seller`, `/battery`, `/storage`, `/shoulder`, `/play`, `/demos/battery`).
2. An address `/r/<token>` sets one httpOnly cookie holding a digest and goes to `/start`. Tokens are made by a script under `scripts/`, kept as digests in an environment variable, never in the repository, and labelled reviewer-1 to reviewer-8, with no names. One token can be switched off without touching the others.
3. One switch, an environment variable, off by default. Off: every `/r/` address answers the in-review page. The proxy compares in constant time, as session 371 did.
4. What a reviewer sees: the menu shows only the pages they can open, with no greyed "in review" entries and no Digest, Roundup or Email buttons. Any other address answers the in-review page. The internal view is unchanged.
5. Visits are counted per token label with no cookie beyond the one above and no identifier (the usage counts of session 177), on `/internal/usage`.
6. Limits other windows read from here: a Thesis Builder run cap per token (default two) and an Ask question cap per token a day (default twenty). Window 2 enforces them on its pages.
7. Tests: with the switch off nothing opens; with it on, each listed page opens and five unlisted ones do not; the transport addresses (`.rsc`, `.segments`) of an unlisted page answer 404 to a reviewer; an expired date closes everything.
8. For Samuel, in the note, step by step: how to turn the switch on in Vercel, how to make a token, what to send.
9. `/privacy` says what the site records. One line about the reviewer cookie and the visit counts is drafted for it and marked "for your read" on the review page; the page's words are Samuel's and are not changed without his yes.

## Part C: the Grid tool, correct and usable by a stranger

Views: now, network, mix, clean, exchange. The Ask panel leaves this tool tonight (window 2 gives Ask its own page); when window 2's row lands, the panel's entry here becomes a link to `/ask`.

1. **Every figure against its table.** For each view and for ERCOT, CAISO, SPP and the Lower 48: every figure on screen written beside the table, the row and the value it should be, by the check-values script. A difference is a fault. A plain error is fixed with a test. A change of definition is decided by the order of chain 795's rules and logged.
2. **A stranger's walk,** at 1280 px and at 390 px: five things a first-time reader would try on each view (a grid chosen, a day replayed, a hover, the back button, a shared address opened cold). Opens in under two seconds on a local build; nothing overlaps; every hover answers; nothing needs explaining to be used.
3. **When EIA is down** (the hourly network job failed four times on 2 December with HTTP 503): the page shows the last good hour and says which hour it is. It never shows an empty chart or an old hour as "now".
4. **Words.** Any paragraph on these views becomes a hover tip or goes. Titles and labels are plain nouns.
5. **The battery switch on the network view** is hidden in a reviewer's view. One line for Samuel.

## Part D: the Datacenters page, correct and no longer a wall of text

`/cost-of-power` and its All grids view. Samuel's words on 4 December: "it has SO MUCH TEXT".

1. `wip/c795-datacenter` and `wip/c795-allgrids` read first and landed or closed.
2. The page takes the brandbook's anatomy of a tool page: the title; one summary sentence with its figures; the tabs; the left box with every input, long lists collapsed into sections; the right side with only results, each panel one chart or one figure with its source line. Every other sentence on the page becomes a hover tip on the thing it explains, or is cut. The count of visible words before and after is written down, with screenshots of both.
3. Every figure against its table, as in part C, for the default case and for four more loads (100 MW flexible, 500 MW firm, a second grid, the All grids view sorted by cost).
4. The stranger's walk, as in part C. The links to the battery and generator pages do not show in a reviewer's view.
5. No figure moves without a line in "Decisions made without you" giving the old and new value and the commit that reverses it.

## Part E: the start page, `/start` (new, in review)

What a reviewer lands on. One screen at 1280 px.

1. One sentence on what the ERW is, in Samuel's one-line description of 16 November, word for word: "The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools."
2. Live counts read from the status file, never typed: tables, rows, publishers, the time of the newest refresh.
3. Six doors, each a title, one line, and "Try this" in three short steps: the Grid, Datacenters, Ask, Research, Thesis Builder, About the ERW. Each door's steps are tried by hand before they are written.
4. No battery, no price board, no other tool named. The new mark, once the laptop's row lands.

## Part F: after part E, until stopped

- The desk, as rows arrive.
- Every page in part B's list opened as a reviewer on a local build with the switch on: the whole path from `/r/<token>` through each door and back, at both widths. Every fault a row for its owner or a fix here.
- The hourly network job's failures of the last 14 days, each with its cause, in `queue/summary/`.
- Chain 790's open items, as the start copied them.

## The review page for Samuel, kept current

`docs/reviews/scv-2026-12-04.md`, short bullets, no prose paragraphs, at most ten yes or no questions, each with a default that applies if he says nothing:

- For each page a reviewer reaches: its full address, what to click step by step, what he should see, one screenshot before and one after.
- What landed tonight, in one line each. What is switched off and how to switch it on.
- "Decisions made without you", each with the commit that reverses it.
- Windows 2 and the laptop write their own sections in `docs/reviews/scv-2026-12-04/`; this page links them.

## The last session

- `docs/state/note_2026-12-04_data_c800.md` in short bullets, kept current: every address in full; what is real and what is still blank, and why; what waits for Samuel, in plain words.
- The resume file removed; `.venv\Scripts\python.exe scripts\chain_queue.py next`, and the file it prints run the same way. No file: part F goes on.
