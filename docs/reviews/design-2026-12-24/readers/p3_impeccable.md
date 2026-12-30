DEGRADED: single-context. The skill asks for two isolated sub-agents; this reader is itself a sub-agent, so it made the design review first, wrote its marks down, and ran the detector after.

# Pass 3, the impeccable read: /thesis/us-lng-export-terminals

24 December 2026. Read at commit 78cae1f728: the stills of p5w and p5n, the code, and the page in a browser at 1440 and 390 px. **The code changed while this was read**: session 44008 landed as 3fc4ecff0c before the end. Line numbers are those of 78cae1f728. A fault that 3fc4ecff0c seems to mend is marked "mended in 3fc4ecff0c"; that was read in the diff and not seen drawn. `PaperShell.tsx` and the lines of `news.css` named here did not change, and there is still no print rule.

Method: `impeccable` critique and audit references. The detector ran twice: on the source (exit 0, no finding) and attached to the drawn page, a page at a time. It failed on #capital with a protocol error and was not run again there. The overlay was not used (it starts a server). No PRODUCT.md, DESIGN.md or .impeccable was written, so there is no snapshot and no trend line. Mode: Read.

## The two scores

**Heuristics: 26 of 36 (72%, Good).** Heuristic 9 is n/a: the page takes no input and has no error state.

| # | Heuristic | Score | Why |
|---|---|---|---|
| 1 | Visibility of status | 3 | The current page is named, underlined and in the tab's title. The line a mark opens is lit at 1.11 to 1, which is hardly seen |
| 2 | Match with the real world | 3 | Plain words, a short glossary. SOFR, FTA, nameplate and baseload are used and not explained |
| 3 | Control and freedom | 3 | Back returns to the sentence, Escape closes. Tab past the card loses the reader's place |
| 4 | Consistency | 2 | An outline means six things and red at least five |
| 5 | Error prevention | 3 | Little can go wrong. A mark after a year can be read as part of the figure |
| 6 | Recognition | 3 | Things are named beside themselves. The glossary is on the first page only |
| 7 | Flexibility | 3 | Arrow keys, addresses for every page, line and section. No find across the pages |
| 8 | Aesthetic, minimal | 3 | Calm and exact. The same facts come back too often |
| 9 | Error recovery | n/a | |
| 10 | Help | 3 | The marks are explained at every foot, which is once too often |

**Audit: 14 of 20 (Good).**

| # | Dimension | Score | Key finding |
|---|---|---|---|
| 1 | Accessibility | 3 | All text passes AA. Focus is lost after the card; one page skips a heading level |
| 2 | Performance | 3 | Layout shift of about 0.16 on load at 1440 (development server) |
| 3 | Theming | 3 | Tokens throughout, but two stones are typed by hand in three places |
| 4 | Responsive | 2 | No page scrolls sideways at 390 or 320. Paper is broken, and marks are 7 to 22 px wide |
| 5 | Integrity | 3 | A made thing, not a template. A few isolated faults |

Integrity verdict: pass. Cognitive load: 2 of 8 items fail (nine pages in one row of choices; the color keys must be learned again on each page), which is moderate.

## Specificity

It could not be another product's page. The stair of the fleet, the wall and the needle, the gap at the dock and the calendar in two panels each exist because of one fact. What is still generic is the frame around them: see "The tells".

## Faults

No P0.

### P1

**1. Paper is broken.** Evidence: all nine pages printed to Letter from the 1440 window; The niche and The trends were then read sheet by sheet. There is no `@media print` in `news.css` or in the site's own sheets.
- Every drawing is cut at the right margin, because an `svg` has a fixed pixel width and no `viewBox`. The Trends page loses the figure it is about: 18.78 prints as "1". The stair loses 2029 to 2031.
- The seven small drawings print over one another.
- The investor's words are squeezed to a narrow column and run on over the next page's headline.
- Paper is under 900 px, so the folds close: 13 of the 18 events do not print, and the sheet says "Show the other 13 events".
- Where: `Drawings.tsx:40, 82, 93, 131, 165, 196, 211, 231, 247, 264, 283, 298, 317`; `news.css:138, 275, 276, 351, 352, 367`.
- Mend: give each `svg` a `viewBox`, and add one print block: `svg { width: 100%; height: auto }`, folded rows shown, `.more`, `.pages`, `.goback` and `.card-src` not drawn, `.lead-slot` and `.foot-slot` static, `.plate` with `break-inside: avoid`. "No print control" is a decision about a button; Ctrl+P still exists.
- 3fc4ecff0c folds the companies and the owners too, so paper now loses those rows as well.

**2. A source's number reads as part of the figure before it.** "Notes, 6.43%, due 2048" with source 18 reads as 204818; "1 December 2026" with source 8 as 20268. The mark is 12 px beside 14 px text, raised 4 px, with a 1 px gap; in the financings table it is also the same grey as the words. In the composed words alone, 19 marks stand straight after a figure with no stop between; the tables taken from the report add more.
- Where: `news.css:69, 70`; `Rows.tsx:26, 118`.
- Mend: a gap of 3 px, a raise of 6 px in `td`, `dd` and `.note`, and the financings' words in ink so that grey means "mark" or "caption" only. Keep 12 px, the page's own floor.

### P2

**3. The key changes from drawing to drawing.** The law at `news.css:7` says an outline is "not built, not closed or not published". It is also: EIA's forecast (`Drawings.tsx:57`), a fee's upper range (`:318`), the same project counted another way (`:271`), an amount called "up to" (`Rows.tsx:168`), and years 12 to 20 of fees that are signed (`Drawings.tsx:300`), which is the opposite of the law. Red is being built, unsold, owners' money, four named firms, a court, and the last two years.
- Mend: keep the outline for "not firm". Draw years 12 to 20 as pale red or red at a lighter weight. Say red's meaning in the unit line wherever it is not in the headline.

**4. Black touches red with 1.47 to 1 between them.** For a reader who sees red darkly the two are one bar. Loans and owners, what runs and what is built, and belief 5.
- Where: `Rows.tsx:96` (a white line only between parts of the same color), `:182`, `:222`. The owners' strips do it right (`news.css:214`).
- Mend: a 2 px white line between any two filled parts.

**5. Tab past the card's last line drops the focus.** Seen: 80, 69, 64, 14, then the body, then the masthead. The card is last in the page and is removed on blur. Escape does return to the mark. (WCAG 2.4.3)
- Where: `PaperShell.tsx:81, 98`. Mend: on Tab from the last line, or Shift+Tab from the first, close the card and focus the opener.
- With it: `aria-describedby="source-card"` is set at `:52` and never taken off. 56 marks pointed at nothing after a walk of one page.

**6. The keyboard does not always get the card.** Of 44 marks reached by Tab on Trends, 10 showed none: the focus scrolls the page, and the scroll closes the card.
- Where: `PaperShell.tsx:74`. Mend: ignore a scroll within about 150 ms of a focus, or place the card again instead of closing it.

**7. Small targets on a phone.** The "3 sources" button is 52 by 12 px, since a button with line height 0 has no more. In the card only the number is a link, 15 by 17 px, though the words beside it look like the thing to press. Single marks are 7 to 22 px wide; 28 of 52 on the Capital page stand closer than 24 px to another.
- Where: `news.css:73`; `PaperShell.tsx:99`; `Rows.tsx:28`. Marks inside a sentence have WCAG 2.5.8's inline exception; the card and the button should not need it.
- Mend: the whole line of the card as the link, with 10 px of padding; the button `line-height: 1` with padding to 24 px; 8 px between marks on a phone.

**8. Headings.** The Companies page goes from h1 to h3 (`Rows.tsx:194`, under `Pages.tsx:154`); the detector says the same. Chart titles are paragraphs (`News.tsx`, Plate), so "What each company runs, builds and plans" is not in the outline of any page.
- Mend: h2 for the two lead companies; a heading element, with the same look, for a chart title that has no story head above it.

**9. A bracket that never closes.** "The Defense Production Act determination (full text, 8." and one more on Trends. The first part of the event is drawn outside `Marked`, which then removes only the closing one.
- Where: `Pages.tsx:96, 97` with `Rows.tsx:36`. Mended in 3fc4ecff0c.

**10. On a phone the first chart's source stands about 450 px below it,** after the whole investor's answer, and reads as that answer's source.
- Where: `Pages.tsx:47, 49`; `Drawings.tsx:30`. Mend: draw the source before `foot` when narrow.

**11. The seven terminals' yearly bars cannot be read.** Pale stone on white is 1.68 to 1, under the 3 to 1 of WCAG 1.4.11, and no value is printed; only a screen reader is told them.
- Where: `Drawings.tsx:10, 197`. Mend: use `--quiet` (3.21 to 1) for the years and ink for both nine-month bars, or print the first and last value. The other pale bars carry their figures and may stay.

**12. The first page moves as it loads.** Two shifts, 0.069 and 0.095, together above the 0.1 line. The stair is drawn on the server for 812 px, then again for the real width, in another composition.
- Where: `Drawings.tsx:27, 31`. Mend: start from 1240, or hold the figure's height until it is measured. Measure again on a production build.

**13. The phone's menu drops the focus on Escape.** It closes, and the focus goes to the body.
- Where: `PaperShell.tsx:74`. Mend: focus `.pages-open`. Space also does nothing on a row, though its role is a tab.

### P3

- The line a mark opens is lit with fog at 1.11 to 1 (`news.css:307`). Add a 3 px cardinal rule at its left.
- Notes and source lines run to about 95 letters a line (`news.css:136, 137`). 60ch would hold them near 75.
- `#CDC7BB` and `#DDD7CB` are typed at `Rows.tsx:90, 131, 132` and `Drawings.tsx:10, 132`. Make them tokens.
- The forecast's box hangs below the line everything else stands on, so it reads as a fall (`Drawings.tsx:57`). Stand it on the line.

## The tells of machine-made design, by hand

| Tell | Found? | What was seen |
|---|---|---|
| Uniform rhythm | Yes, P2 | All 19 bands have the same ink rule, 52 px and 18 px (`news.css:82`), and nearly all go headline, words, title, unit, drawing, source. Nothing is loud after the first screen. Let one drawing a page run wide or tall, and join bands that make one point |
| One sentence shape | Yes, P2 | Five of the nine h1s are "X, and Y": niche, trends, capital, companies, sources. So are five of the six lines of "Inside this report". This is the strongest tell on the page. Recast three |
| Kicker over every head | Mostly mended | Six on the first page, none inside. "The shock", "The price", "The contracts" could go; the heads say it |
| Threes | Partly | Three stories, and three columns four times (`news.css:266, 285, 290`). The content counts are honest: 4, 6, 7, 9 |
| Decorative color | No | Every color stands for something. Teal and plum on the calendar were one key too many; mended in 3fc4ecff0c |
| Identical cards | No | No cards. "Inside this report" is six equal cells that repeat the menu above and the Next link below; a phone gives it 700 px |
| Filler copy | Little | "The unsold cargo is another business altogether." "These are owners of plants that cost billions, not young companies." |
| Over-explaining | Yes, P2 | "The first two bars have no width to read." "In the drawing its year is as wide as its cargoes: a wall, and a needle." The note on marks is at the foot of eight pages; one is enough, with the card doing the rest |
| Repeats | Yes, P2 | Rio Grande's 25.3 of 30 is on the first page three times: the investor's answer, the story, the bar. 21.00 to 22.00 is written five times in the words of three pages, and again on Not known. Say it where it is drawn, and refer to it elsewhere |

## Contrast, computed from the CSS

| Pair | Ratio | |
|---|---|---|
| Ink on white, white on ink | 13.78 | pass |
| Cardinal on white, white on cardinal | 9.40 | pass |
| Grey captions and marks on white | 5.63 | pass |
| Grey on fog | 5.08 | pass |
| Ink on the owners' stone | 9.62 | pass |
| Quiet stone on white (lines, bars) | 3.21 | passes 3 to 1 |
| Pale stone on white (bars) | 1.68 | under 3 to 1 |
| Owners' stone on white | 1.43 | under 3 to 1, but named in or under the strip |
| Ink beside cardinal | 1.47 | see fault 4 |

## Keyboard and order

- Order: masthead, sources, the selected page, then the marks in reading order. Every stop had a 2 px outline.
- The arrow keys, Home and End turn the pages as a tab list should. Each turn adds an entry to the history, so three arrows need three Backs.
- A mark, its card, Escape and the return all work, apart from faults 5 and 6.
- Turning a page from its foot puts the focus on the new headline.
- No animation, so nothing to reduce.

## The detector, and what was made of it

- True: the skipped heading; the long source lines.
- Partly true: the two body paragraphs on What a plant earns (95 letters). The count seems to take in the marks' hidden words; the stills show about 80.
- False: "tight leading" is a 19 px headline at 1.26; "decorative stripes" is the one hatch for a mixed owner, and it has a key.

## People

- **Alex, the investor in a hurry:** gets the answer on the first screen. Prints it for a meeting and loses the figure.
- **Sam, by keyboard and screen reader:** can do everything, but falls out of the card and cannot jump to a chart by its title.
- **Casey, on a phone:** the drawings are redrawn, not shrunk. The Capital page is 7,193 px, and the card asks for a tap of 15 px.

## What is good

1. The drawings are made for one fact each, and are redrawn for a phone.
2. Every claim leads to its line and back to the same sentence, by finger, mouse or key.
3. What is not known, not published or not drawn is said beside the drawing.
4. Type and rules do the work: no card, shadow, round corner or gradient, and no text under AA.
5. The headlines state findings, with their figures.

## Order of work

`adapt` (1, 7, 10), `typeset` (2), `harden` (5, 6, 13), `colorize` (3, 4, 11), `clarify` (8, 9, the sentence shape, the repeats), `layout` (12, the rhythm), then `polish`.

Questions skipped: the brief says nobody will answer. The one that would have been asked: may a reader print this report? If not, fault 1 falls to P3; if so, it comes first.
