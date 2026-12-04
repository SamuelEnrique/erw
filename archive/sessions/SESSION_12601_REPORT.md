# Session 12601 report: the ERW's mark is the three bars (chain 810, part B)

Energy Research Warehouse (ERW). 4 December 2026, portable-laptop (code role), a second worker of chain 810's one window, in its own worktree (`erw-c810-mark`). Branch `wip/c810-mark`, cut from origin/main at `b45af242ce`. Model spend USD 0: no model API called. No table written, no lock taken, nothing landed, `site/lib/release.ts` untouched.

## What was asked

- Chain 810, part B (`queue/done/810-night-4-december-portable-research-mark-brand.md`): Samuel's ruling of 30 November 2026. The mark is the three bars from the character's chest, with no circle and no square, in the proportions he approved on the poster and the pitch deck.

## What was built

- **Step 1, the files.** Six SVG files in `docs/brand/` and the same six in `site/public/brand/`: `erw-mark-bars.svg`, `erw-mark-bars-ink.svg`, `erw-mark-bars-on-cardinal.svg`, `erw-lockup.svg`, `erw-lockup-on-cardinal.svg`, `erw-favicon.svg`. Each is written from the ruling's numbers by `docs/brand/mark-2026-12-04/build_mark.py` (bars: x 10; tops 13, 41.5, 70; 17 high; widths 80, 56, 80; radius 2.72). The word "ERW" is outlines read from the font file the site bundles (`site/public/fonts/SourceSerif4-Variable.ttf`, weight 600), so no file needs a font. Each was rendered at 200, 64, 32 and 16 px and looked at.
- **Step 2, where it is drawn.** `site/components/Wordmark.tsx` (the header: the lockup, 24 px tall), `site/app/icon.svg` (the favicon file), `motion/src/Frame.tsx` (the bars, cardinal, no square). `docs/brand.md` section 8: one dated line with the ruling, the numbers, the files; what stood there is kept under it as the record of the retired mark. `docs/brand/README.md` says which files are in use and marks `erw-mark.svg` and `erw-wordmark.svg` retired; both are kept untouched.
- **Step 3, the other places.** `docs/brand/mark-2026-12-04.md`: five places where code draws the old E (the emails' masthead, the weekly charts' corner mark, the finding cards' and daily chart's corner mark, the demo films' end card, the character's chest), two sets of old files kept, two places whose words still call the E the mark, and the kinds of stored pictures that carry it. None was changed.
- **Step 4, the sheet.** The same document, with four pictures in `docs/brand/mark-2026-12-04/`: the mark at 200, 64, 32 and 16 px on white, on fog, in ink and on cardinal; the favicon in a drawn browser tab at 16 and 32 px, before and after; the lockup on white, fog and cardinal; the header's left end before and after.

## How it was seen

- Rendered with sharp (librsvg) and composed with Pillow; the scripts are beside the pictures. **No browser and no site build:** about 1.5 GB of memory was free. The header and the tab are drawings from the header's own measures and the real renders, and the document says so.
- At 16 px the three bars stay apart and their upper and lower edges are soft (a bar is 2.72 px tall, a gap 1.84 px).
- `site/components/Wordmark.tsx` passes the type check without a build (`tsc`, exit 0). `motion/src/Frame.tsx` was not type checked: the motion folder's packages are not installed on this laptop; its change is three `rect` elements in place of five.

## Tests

- `tests/test_session12600_mark.py`, new, 13 tests: the three bars' geometry in each of the twelve files, the colors, no ground but the stated ones, docs and site alike, the icon is the favicon file, the lockup's gap and its outlines against `letters.json`, the header and the motion frame, the brand file's dated line, the old files kept and said to be retired, each file as the builder writes it.
- `tests/test_session203.py`: its mark test now holds the old files to what they were and the header to the bars (it pinned the E's square in the header).
- Run from the worktree with the main folder's interpreter, output to a file, exit code read. The three files that pin the mark: 36 passed, exit 0. Then every test file that names `Wordmark`, `icon.svg`, `Frame.tsx`, `brand.md`, the layout, the motion folder or the brand folders (46 files), with every test file that walks the site or the docs (168 files), 197 files in all, on head `d3f919654`: **2,792 passed, 125 skipped, 405 subtests passed, none failed, exit 0** (17 minutes).
- After this report and the sheet's last words were added (head `7a1b9eee4`): the 30 test files that walk the session reports, with the mark's two, 538 passed, 16 skipped, 222 subtests passed, none failed, exit 0. The commit after it changes this line only.
- A first run of that list named compiled files under `tests/__pycache__` and ran nothing (exit 4); the list was rebuilt from `.py` files only.
- The whole suite (`scripts/suite_batches.py`) was not run: the chain's rule for this machine. No site build, so no value check and no route check here.

## What a landing changes for a visitor

- Every page's header and the browser tab's icon, the in-review page included. Four pages are open to visitors (`/demos` and its three single pages): a visitor sees the new mark there from the landing on. Rule 8's comparison will list the header's inline SVG on each of the 29 pages it reads: expected. No figure, table or route changes.

## Decisions made without you

- The word's size in the lockup: capitals as tall as the three bars together (74 of 100), on the lowest bar's lower edge. The ruling does not give it. To undo: one number in `build_mark.py`, then the script.
- The word is outlines from the bundled font file, at its default optical size, with the font's own kerning.
- The header draws the lockup 24 px tall (the old square was 26 px). To undo: the default `height` in `Wordmark.tsx`.
- New file names; the old E's files and session 203's two proposals are kept where they were and marked retired.
- The on-cardinal files carry a plain cardinal ground of their own, so they can be opened alone.
- The session's test file is named `tests/test_session12600_mark.py`, as the chain's window asked; this report's number is 12601.

## For Samuel's ruling

- Whether the word's size is the poster's and the pitch deck's: neither file is in the repository, so it could not be compared. Today: capitals as tall as the bars.
- The header's size. Today 24 px tall and 105 px wide; the old wordmark was 84 px wide. At 20 px it would be 88 px wide.
- The 16 px favicon. Today the ruling's proportions with soft edges. A pixel-snapped variant is described in the sheet (bars 3 px tall on rows 1, 6 and 11, widths 12, 8 and 12), not built: it would make the bars a tenth taller and the middle bar 67 percent of the others.
- Session 203's two proposal files are still served under `/brand/`. They could move to `docs/brand/` only.
- The character's chest and the emails' masthead still draw the E: listed, not changed, by the chain's rule.

## Could not be done

- The header and the favicon were not seen in a real browser on a build (memory). The main window's next build of Research will show both.
- The poster and the pitch deck could not be opened to compare proportions (not in the repository).
