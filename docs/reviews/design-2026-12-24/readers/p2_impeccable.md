# Pass 2: a critique by the Impeccable method, and an audit for machine-made tells

**How it was made.** DEGRADED: single context. The method asks for two isolated readers and its detector; the brief forbade its commands, so one reader did both parts by eye, by reading code and by arithmetic. No browser was opened. What a browser must still confirm is marked "not run".

**What was read.** All 38 stills of `stills/pass2` (seven pages; there is no still of Sources or Full text, so those two are judged from code only). `components/news/`, `components/thesis/paper/`, the route's `page.tsx`, and three files the drawings lean on (`lib/thesis/paper.ts`, `data/thesis/us-lng-export-terminals.pages.json`, `useWidth` in `components/svgchart`). The code was being edited while it was read: `Rows.tsx`, `news.css` and a new `Landing.tsx` changed at 09:43 and 09:44 UTC. Line numbers are those of 09:44 UTC. `Landing.tsx` has no still and is not one of these pages; it is not judged here.

Short names below: `news.css`, `Rows.tsx`, `Drawings.tsx`, `Pages.tsx`, `PaperShell.tsx`. A still is named without `.jpg`.

## 1. Verdict

This is authored work. Cover the masthead and it could not be another product's page: the stair of plants, the shaded gap, the strips of owners and the ruled table of beliefs each exist because of what they say. It has no P0.

It is not finished. Three drawings or tables fail a reader who cannot see them, and one of those is the page of beliefs, where a screen reader on a desktop is never told which evidence is for and which is against. The written law of color is broken on every one of the seven pages, by its red or by its outline (P1.7). The small print runs to 119 characters a line. The page recipe is so constant that by the third page the reader sees the template before the news.

**The one largest gain:** make cardinal mean one thing on every page, and take away everything that competes with it (kickers, numerals, plum, teal).

## 2. Scores

### Heuristics (Read surface; applicable maximum 36)

| # | Heuristic | Score | The reason |
|---|---|---|---|
| 1 | Visibility of system status | 3 | The current page is always marked. The strip of pages shifts by up to 6 px at each change. |
| 2 | Match with the real world | 3 | Plain words, a glossary. "The niche" and "Not known" are the maker's labels. |
| 3 | User control and freedom | 3 | Back returns to the sentence that was left, which is rare and good. A fold opens and cannot close; the narrow menu drops the focus. |
| 4 | Consistency and standards | 2 | Red, outline and range each change meaning from drawing to drawing. Two marks that look alike do two different things. |
| 5 | Error prevention | 3 | Little to get wrong. One tap on a source mark leaves the page, though the note says it reads a line. |
| 6 | Recognition rather than recall | 2 | The meaning of red is relearned on each page. The glossary is on page one only. Company groups lose their names on a phone. |
| 7 | Flexibility and efficiency | 3 | Real addresses for pages and sources, arrow keys, Home and End. |
| 8 | Aesthetic and minimalist design | 3 | Calm, dense, no decoration. 19 kickers and the captions' small print are the excess. |
| 9 | Error recovery | n/a | No input and no error state on these pages. |
| 10 | Help and documentation | 3 | Every drawing has a unit and a source. |
| | **Total** | **25 / 36** | Good, with real gaps (69%). |

### Technical audit

| Dimension | Score | The main finding |
|---|---|---|
| Accessibility | 2 | Text contrast passes everywhere. Beliefs, Gap, Owners and the source card fail by structure. |
| Performance | 3 | Server-drawn rows, no motion, no images. All nine pages are in the HTML, and a drawing is first laid out at a guessed width. |
| Theming | 3 | Tokens are used. `#fff` is typed 14 times in `Drawings.tsx` and `#CDC7BB` once, outside the tokens; no forced-colors rule. |
| Responsive | 3 | Drawings are redrawn for a phone, not shrunk. The menu and two phone drawings fail. |
| Implementation integrity | 3 | One coherent system, with its own color law not kept. |
| **Total** | **14 / 20** | Good. |

**Cognitive load:** three of eight checks fail, so moderate. Nine choices in one strip; color meanings that must be remembered or relearned; 18 financings standing open on a phone.

## 3. P0

None. Every page can be read to its end at both widths, and no text falls below its contrast floor.

## 4. P1

**P1.1 On a desktop, a screen reader is not told which evidence is for a belief and which is against.**
`Rows.tsx:214` hides the column heads (`aria-hidden="true"`), and `news.css:247` hides the per-list labels (`.belief .only { display: none }`) above 899 px. Both labels are gone at once, so each of the six beliefs is two lists with no name. This reverses the sense of the page. WCAG 1.3.1.
Mend, `news.css:247`: `.np .belief .only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }`. In the phone block at `news.css:251` add `position: static; width: auto; height: auto; clip-path: none; white-space: normal;`. Give the figure the same label, "What it turns on": it has none at any width except the hidden head.

**P1.2 The price drawing has no text equivalent.**
`Drawings.tsx:131` sets the svg to `aria-hidden`; its parent (`:130`) is a `group` whose name says only that the arrow keys read values. In a screen reader's browse mode the arrow keys move the reader, not the drawing, and a phone has no arrow keys. 40 or so monthly prices, the evidence for "Europe's price more than doubled", cannot be reached. WCAG 1.1.1.
Mend: after the svg add `<div className="sr"><table><caption>USD per MMBtu by month, 2026</caption>...</table></div>`, a row a month, a column each for Europe, Asia, Sabine Pass and Henry Hub, an empty value written "not published". Then keep one `role="status"` element always in the page and change its text; at `:146` it is created with its text already in it, which many screen readers do not announce.

**P1.3 The kinds of owner are told by color alone.**
`Rows.tsx:116` to `119` and `:132` to `:136`. Still `capital_1440_3`. No owner's kind is in words, beside it or for a screen reader. The fills are nearly one tone: ink against plum 1.09 to 1, cardinal against teal 1.24, cardinal against plum 1.34, ink against cardinal 1.47. In gray, or to many color-blind readers, Woodside and Stonepeak are one owner. WCAG 1.4.1.
Mend: use three fills. Cardinal for the four firms the headline names, ink for the operator, and the stone of `buyer` for every other named owner (`fund`, `state` and `buyer` alike); white stays for "not named". Say the kind in words in the list under the strip: "Stonepeak, 40%, investment firm". Plum and teal then leave the page, and the key drops from six entries to four.
Also, `capital_1440_3`, Port Arthur Phase 2: "Blackstone, KKR, Apollo, Goldman Sachs 40.0%" is all cardinal, though two of the four are not among the firms the key names. Add "with two others" to its line.

**P1.4 On a phone the company groups lose their names.**
`news.css:202` clips the table head, and the group's name lives only in that head (`Rows.tsx:190`). Stills `companies_390_2` and `companies_390_3`: a 60 px gap before NextDecade and before Texas LNG, and nothing says that the first is "Being built" and the second "Planned, stopped or undecided". A reader takes Texas LNG and Alaska LNG for companies that build.
Mend, `Rows.tsx:188`: before the table draw `<h2 className="subhead" style={{ marginBottom: 10 }}>{name}</h2>` at every width, make the first column head "Company", and drop the hidden caption in favor of `aria-labelledby`.

**P1.5 The menu of pages fails at narrow widths and at 200% zoom.**
It replaces the strip below 1100 px, so a 1440 px desktop at 200% gets it too.
- It is a vertical list that answers only to the left and right arrows, and eight of its nine entries have `tabIndex=-1` (`PaperShell.tsx:62`, `:79`). Tab reaches only the current page; the next Tab leaves the menu, and the down arrow does nothing.
- Choosing a page closes the menu around the focused link (`:46`), and `inPanel` is false for a link in the menu, so the focus falls to the document.
- The strip is `sticky` and the open list is about 451 px tall (46 + 9 x 45). In a window shorter than that, a phone on its side or a desktop at 400%, the last pages cannot be scrolled to once it sticks (`news.css:107`, `:118`). WCAG 2.4.3, 1.4.10. (By reading; not run.)

Mend: at `:62` add `ArrowDown` beside `ArrowRight` and `ArrowUp` beside `ArrowLeft`; at `:78` add `aria-orientation={menu ? "vertical" : undefined}`; at `:46` write `inPanel.current = menu || !a.closest('[role="tablist"]')`, so the new page's heading takes the focus; on Escape return the focus to the button. At `news.css:118` add `max-height: calc(100dvh - 50px); overflow-y: auto; overscroll-behavior: contain;`.

**P1.6 The keyboard cannot reach the sources behind a "+n" mark.**
`PaperShell.tsx:41`, `:75`, `:92`. The button opens a card of links, but the card is the last thing in the document. The next Tab goes to the next link in the text, the blur closes the card, and the links are never reached. "S13 +8" hides nine sources this way. The card also carries `role="tooltip"`, which may not hold links. WCAG 2.1.1, 4.1.2. (By reading; not run.)
Mend: keep the opener in a ref; when the button is worked from the keyboard (`e.detail === 0`) move the focus to the first `.card-src a` with `preventScroll`; use `role="dialog"` with `aria-label="Sources"` when pinned and `tooltip` when hovered; on Escape return the focus to the opener. Add `aria-expanded` and `aria-haspopup="dialog"` at `Rows.tsx:25`.

**P1.7 The law of color is written down and not kept.**
`news.css:7` to `:9`: "cardinal is the one thing the headline is about ... an outline is not built, not closed or not published". What is drawn:

| Drawing | The headline is about | What is cardinal |
|---|---|---|
| Split (`capital_1440_1`, `Rows.tsx:76`) | Loans | The owners. Loans are ink. |
| Belief 5 (`believe_1440_1`) | Loans carry two dollars in three | Nothing |
| Belief 6 | Gas stays cheap | The January spike, the evidence against |
| Sold (`niche_1440_1`) | Three plants still being built | Nothing; Cheniere is not told apart |
| Calendar (`unknown_1440_1`, `Rows.tsx:228`) | Seven of nine questions | One court hearing |
| Companies (`companies_1440_1`) | Two companies that ship 70% | Every plant being built |

The outline has seven further meanings: supply that was lost (Fleet), the rest of a range (Fees), a fall (Rise), the same project counted another way (Cost), an estimate (Loadings), a sum over twenty years (belief 4), the unsold part (Sold). A key with eight meanings is not a key.
Mend: Split, loans cardinal, the owners' published sum ink, the unpublished sum an ink outline. Belief 5 cardinal. Belief 6, the 2027 forecast cardinal and January stone. Sold, the three plants cardinal and Cheniere ink. Calendar, every bar ink, since the kind is already in words in each row. Companies, see P2.2. For the outline keep "not built, not closed, not published" and "the rest of a range"; draw Freeport's fall as a stone bar under the strip running back from its end; make belief 4's third bar stone; make December in Loadings solid with "about" beside its figure; add to the law "a dashed outline is what is missing", which is what Fleet does.

## 5. P2

**P2.1 The small print is far too long a line.** `news.css:136`, `:137`, `:302`. Measured on the stills: the caption of Fleet 119 characters, the foot note 107, the caption of Rise 104, the source of Fees 103, all at 13 px in gray. This text is the reading key of the drawings. The body passes the method's ceiling of 75 too: 79 to 85 characters (`niche_1440_1`, `unknown_1440_1`). The cause is `ch`: Plex Sans's zero is 0.6 em wide and its running text averages near half an em, so `66ch` is not 66 characters. Mend: `.body` at `news.css:63` to `56ch` (538 px, about 69 characters); `.plate-unit`, `.plate-src` and `.turn .note` to `54ch` (about 75).

**P2.2 On Companies the drawing does not show the headline.** `companies_1440_1`: "Two companies ship 70% of US LNG" stands over capacity, not shipments, and 70 is nowhere on the drawing. Venture Global's bar also adds 30 at nameplate to 29 at peak. Mend: open with one strip of US exports, Cheniere 41.2, Venture Global 29.1, the others 29.7, the first two cardinal; keep the capacities as the second drawing, with what is being built in stone.

**P2.3 The figure of the headline is not on the drawing.** `capital_1440_1` says 68% and prints 16.55, 2.61 and 5.34. `trends_1440_2` says 84% and prints 460.4 and 232.2. Mend: print "68%" in the ink part, and "84% of the rise" over a hair bracket across the two red parts, each with its dagger.

**P2.4 Qatar's bars print a number that is not their height.** `Drawings.tsx:177` and `:178`, `trends_1440_2`. The height is cargoes a day; the label is "21 cargoes", "35 cargoes", "41 by the 27th", and there is no scale. Mend: print the rate above each bar (0.7, 1.1, 1.5, about 2) and keep the count below in gray. The source line already carries the dagger for the division.

**P2.5 The capacity line cuts the columns into pieces.** `Drawings.tsx:102`, `trends_1440_1`, `trends_390_1`. A 5 px white underlay leaves white bands across the columns, so 2026 looks like three stacked parts. On the page before, white bands inside a column mean separate plants. Mend: no underlay; draw the line in ink over stone and in white where it crosses the two cardinal columns. Label both lines at their right end (11.42 and 16.06) in a 46 px margin, so that "16.06" leaves the inside of the bar whose value is 17.34. The first step, 2019, has no figure; print it.

**P2.6 A range is drawn five ways.** Fees: solid to the low end, then open (`Rows.tsx:59`). Capacities: solid to the high end, 58 for "56 to 58". Belief 3: solid to 21 for "21.00 to 22.00", the same fact Fees draws with an open end. Cost: a bar from low to high. Rates: two dots and a line. Mend: on a scale from zero use the Fees form; on a scale that does not start at zero use the two dots and a line. Nothing else.

**P2.7 Numbers part from their units.** One table on `capital_1440_1` and `_2` breaks eight times: "USD 3.55 / billion", "575.0 / million", "750 / million", "1.0 / billion" twice, "1.41 / billion", "4.14 / billion", "4 / billion". Also "9 / Bcf/d" (`believe_1440_1`), "USD / 21.00" and "30 / Mt/y" (`niche_390_1`), "0.69 / Bcf/d" (`trends_390_4`). Mend, in `curly` at `Rows.tsx:10`, append `.replace(/USD (?=\d)/g, "USD\u00a0").replace(/(\d) (?=(?:billion|million|Mt\/y|Bcf|MMBtu)\b)/g, "$1\u00a0")`, and let the test that holds the page to the report's words read a no-break space as a space. Set docket numbers with U+2011: `trends_1440_3` breaks "RM26- / 2-001".

**P2.8 A mark can start a line by itself.** `companies_390_3`, Delfin: "decided on 3 June 2026" and then "S64 +2." alone on the next line. A `button` is an atomic inline, so a break is allowed before it; the plain links do not do this. Mend: put U+2060 before the button at `Rows.tsx:25`, and see it in a browser; if it still breaks, wrap the last word and its mark in a `nowrap` span.

**P2.9 Two looks alike, two acts.** The note says "Press one to read its line". Pressing "S25" leaves the page for Sources; pressing "S25 +2" opens a card where the reader stands. On a phone, where nothing hovers, the first is a surprise. Mend: on touch let both open the card, whose S number goes on to Sources; or change the note to "Press one to go to its line in Sources".

**P2.10 A card opened by the keyboard closes itself.** `PaperShell.tsx:68` closes the card at any scroll. When Tab reaches a mark outside the window the browser scrolls to it, and the card is gone at once. (By reading; not run.) Mend, `:75`: open it inside `requestAnimationFrame`, which runs after that frame's scroll event.

**P2.11 The strip of pages moves at each change.** The current label goes from weight 400 to 600 and the space is shared out again (`news.css:108`, `:111`). "The trends" starts at x = 476, 480 and 474 on three stills. Mend: give each link `data-label={p.label}` and reserve the bold width: `.np .pages-in a { flex-direction: column; justify-content: center; align-items: flex-start } .np .pages-in a::before { content: attr(data-label); font-weight: 600; height: 0; overflow: hidden; visibility: hidden }`.

**P2.12 The report's own name is the smallest thing on the page.** "US LNG export terminals" is 13 px in the folio; the tool's name is 30 px. A reader who lands on "Seven of the nine dated questions" must search for the subject. Mend: `.folio > :first-child` in the serif at 19 px, weight 640; `.mast .name` from 30 to 24 px.

**P2.13 The order of rows is not a rule.** Capacities runs 58, 30, 13.9, 17, 2.5, then 30, 9.5, 16.5, 26, 4.4, then 4, 20, 25. Cost rises from 1,000 to 1,675 and then ends at 929 (`unit_1440_1`). Mend: sort each group from large to small; sort Cost by its low end, `rows` at `Drawings.tsx:226`.

**P2.14 Labels touch.** (a) `Drawings.tsx:223`: the names have 196 px and "Sabine Pass expansion, first phase" is about 208, so it ends 9 px from its bar. Set `L` to 216. (b) `Drawings.tsx:245`: on a phone "5.25 to 6.15" sits on the rule of the next row (`capital_390_1`). Set the phone's `line` from 52 to 60. (c) `Drawings.tsx:104`: on a phone "10.10" touches the riser. Center it in its slot.

**P2.15 Every bar disappears on a black ground.** `forced-color-adjust: none` (`news.css:149` and four more) and svg fills keep ink on whatever ground the reader's theme sets. Ink on black is 1.52 to 1, plum 1.66, cardinal 2.23. Mend: add a token `--paper: #FFFFFF`, use it for the 14 `#fff` of `Drawings.tsx` and the six `#FFFFFF` of `Rows.tsx`, then `@media (forced-colors: active) { .np { --paper: Canvas; --ink: CanvasText; --cardinal: LinkText; --grey: CanvasText; --quiet: GrayText; --hair: GrayText; --fog: Canvas } }`. See it in both a black and a white theme. (Not run.)

**P2.16 A straight apostrophe.** `capital_1440_1`, "Venture Global's Calcasieu companies" in Rates; the same name is right in the table below. Mend: `curly(p.name)` on what `Rates` is given, `Pages.tsx:128`.

**P2.17 18 financings stand open on a phone.** About 3,500 px of `capital_390`, with the date under the bar as a third voice in each row, while 20 agreements on the page before fold after five. Mend: fold each group after its three largest, with the group's sum always seen, and put the date on the line of terms.

**P2.18 Headings skip a level.** Companies goes from h1 to h3 (`Rows.tsx:178`); its first h2 is the suppliers' at the foot. The three names of groups in Capacities are plain paragraphs (`:164`). Mend: h2 for the two profiles, and see P1.4.

**P2.19 Opening a fold drops the focus.** `Fold.tsx:11` removes the button that was pressed. Mend: keep it as "Show the first five" with `aria-expanded`, or move the focus to the sixth row.

**P2.20 The Strait's bar stands on the line of years.** `niche_1440_1`: Today, a dashed bar, 2027. It reads as something between now and 2027. Mend: end the base line after Today, leave a gap, set the dashed bar in it over its own short line, and start the base line again at 2027.

**P2.21 The way back can wrap into a block.** `news.css:306`: `left: 50%` leaves the fixed button half the window, 195 px on a phone, for "Back to what you would have to believe". Mend: `left: 0; right: 0; margin: 0 auto; width: max-content; max-width: calc(100vw - 36px); transform: none`.

## 6. P3, only what is cheap

- `news.css:32`: every size is in px, so a reader's own browser text size is ignored. Set `.np` to `1rem` and the ramp in rem.
- `Drawings.tsx:99`: stone `#CDC7BB` in Volume, `--quiet` in Share, for the same role on the same page. Use one.
- "Seven" red rows can be counted under a headline that says eight projects (`capital_1440_3`); Rio Grande is the eighth. Say "seven of the eight are drawn" in the unit line.
- `capital_1440_1`: the headline gives term loans 5.25% to 7.05%, and the text beside it gives one at 13.00%. Say in the headline what is left out.
- The note on raised marks stands twice on page one, in the left column and at the foot. Keep the first.

## 7. The machine-made tells, one by one

| Tell | Found | Where, and what to do |
|---|---|---|
| A kicker over every headline | **Yes, the worst** | 19 drawn on five pages. The method bans them outright. A newspaper does use them, but sparingly, to say a desk or a series; "The price", "The build", "The deals" only repeat the headline. Keep "For an investor", "Inside this report" and "Words used here", which are true headings. Delete the other 16. |
| Numbered sections | **Yes** | "Trend 1: volume" to "Trend 5: at home". The order carries nothing. Delete. The beliefs' 1 to 6 are weak but let two people speak of "belief 3"; keep. The year's 1 to 18 is a ranking; earned. |
| One recipe for every section | **Yes, the second worst** | Rule, kicker, headline, one or two short paragraphs: 14 times, and 12 of them go on to plate title, gray unit, drawing, gray source. The opening, headline over eight columns and deck over four, is the same on every page but the first. Mend: let Trends open on the price drawing at full width, with its headline above it; let Capital open on the strip with no deck. |
| Monospace as a costume | **Yes, the third worst** | Words set in Plex Mono: "about 8 of 9.5 Mt/y", "1.5 from 2030", "25.49 against 6.71", "1,625 to 1,675 on nameplate", "931 without the payment". Mono is for the digits of a column. Mend: in `Sold`, `Sales`, `Fees`, `Cost`, `Gap` and `Measure` put the figure in `.fig` and its words in the sans. |
| An accent sprinkled about | **Yes** | Cardinal is the kicker, the current page, numerals, links in the index, the "show" button, source ids and the data. Leave it to the current page and the data. The index names, the "show" button and the numerals go to ink. |
| Headlines on one pattern | **Yes, mild** | "X, and Y" in three of the seven page headlines; the turn at the end in "not when the price does", "against three before the war" and "that is still shut". Vary two. |
| The neat closing line | **Yes, mild** | "The unsold cargo is another business altogether." "What stays unsold is where the money moves." Neither adds a fact. Delete. |
| Captions that explain the drawing | **Yes, mild** | "Black runs today, red is being built, an outline is only planned." Label the first row instead. |
| Labels placed by a rule, not a hand | **Yes, mild** | Fleet: names at the left, right, left, under, left (`Drawings.tsx:54`). Put 2027 to 2029 and 2031 at the left; keep 2030 under. |
| Even spacing throughout | **Partly** | Every band is 52 above and 18 below, large story or small. Give the lead drawing of a page 72 and minor bands 40. |
| Browser parts left as they come | **Yes** | No `::selection`. Add `.np ::selection { background: var(--cardinal); color: #fff }`. |
| Equal boxes in a row | Mild | Four suppliers in four equal columns, one of six lines and one of two (`companies_1440_2`). A ruled table like the one above it is truer. |
| Cards, shadows, round corners, gradients, glass | No | None in code or stills. |
| One big number as the hero | No | 14.27 is at 25 px, inside its drawing. |
| Cream paper, dark mode by habit | No | White. Fog is used once, for the gap. |
| Side stripes, icons, emoji, stock pictures | No | None. |
| Motion on every section | No | None at all. |
| Invented detail, false quotation | No | Marks go to real lines. |
| Em dashes, "not just X but Y", inflated words | No | None seen in the stills. |

## 8. Accessibility, by code

**Contrast, computed.**

| Pair | Ratio | |
|---|---|---|
| Ink on white | 13.78 | passes |
| Cardinal on white, white on cardinal | 9.40 | passes |
| Gray text on white; on fog | 5.63; 5.08 | passes |
| White on teal; on plum | 7.59; 12.62 | passes |
| Ink on stone `#E4DED1`; on `#CDC7BB` | 10.28; 8.19 | passes |
| `--quiet` as a bar on white | 3.21 | passes the 3 to 1 for graphics |
| `#CDC7BB` columns on white | 1.68 | fails 3 to 1; excused only because each prints its value |
| `--hair` | 1.63 | a divider; no floor applies |
| Ink against cardinal, parts that touch in Split and Capacities | 1.47 | weak; put the 1.5 px white gap of Owners between them |

**Names and roles.** The strip is a true tab list with real addresses; panels are named by their tabs. Marks are named "Source S25" and "9 sources: ...", which is right. The dagger has words for a screen reader. `aria-describedby="source-card"` is set by hand at `PaperShell.tsx:52` and never removed, so it points at nothing once the card closes; remove it in the same place that clears the card. The site's "Skip to content" goes with the site's header (`news.css:44`); with one stop in the strip the cost is three Tabs, which is acceptable.

**Stacked tables.** `news.css:201` to `:203` give table parts `display: block` and `grid`, which can strip a table's roles in some browsers. Add `role="table"`, `row`, `rowheader` and `cell` in `Deals`, `CompanyTable` and the rules table, or test with VoiceOver on a phone. (Not run.)

**Focus.** A 2 px ink ring with a 2 px gap, 13.78 to 1. The heading takes the focus after a move without a ring, which is right. `scroll-padding-top` keeps a target clear of the sticky strip. What fails: P1.5, P1.6, P2.10, P2.19.

**Target size.** Strip and buttons are 44 px or more. A mark is about 27 px high, but "S6" is 13 px wide and "S1 S2" are 18 px from center to center, under 24. They pass WCAG 2.5.8 only by its exception for links within a sentence. For a thumb they are hard. Mend: `padding: 6px 3px` on `.mark a`, with the 4 px margin at `news.css:72` cut to 0; same look, 19 to 20 px of target.

**Reduced motion.** No transition, animation or smooth scroll in the look or in the site's sheet. Passes with nothing to do.

**What a screen reader hears from each drawing.**

| Drawing | What is read | Verdict |
|---|---|---|
| Fleet | Unit, both parts of today, each plant with its year, the total, the Strait | Good. "Golden Pass 2 0.80" runs two numbers together; write "Golden Pass 2: 0.80" at `Drawings.tsx:29`. |
| Sold, Fees, Capacities, Sales | Name, figure, sources, in order; bars silent | Good |
| Volume | Exports and running capacity by year; then three bare numbers for the dashed line | Add their years at `Drawings.tsx:98` |
| Gap | "Prices by month. The arrow keys read each month's values." | **Fails**, P1.2 |
| Rise | Names and figures, no unit; Freeport as "-15.5", whose minus is often not spoken | Add "Bcf"; write "fell 15.5" at `:195` |
| Terminals | Seven pictures, each with its years | Good, but outside any figure; its title is a loose paragraph (`Pages.tsx:72`) |
| Loadings | "September: 21 cargoes" | Says the count, not the rate drawn; see P2.4 |
| Share, Cost, Rates | Every value, with its unit | Good |
| Income | Name and figure by row | Good; a table would be truer |
| Split | The words under the bar | Good |
| Deals | A real table with groups | Good |
| Owners | Name and share | Kind is missing, P1.3 |
| Beliefs | Two lists with no names | **Fails** above 899 px, P1.1 |
| Calendar | When, what, what kind | Good; the best of them, since nothing is left to the bar |

## 9. Typography

**Families.** The pairing holds. Source Serif 4 with its optical sizes is the voice: compare the 60 px headline with the 19 px names. Plex Sans is a sound caption face. Mono has a true job in columns only (section 7).

**Scale.** Too many steps to be a scale: 17 fixed sizes (12, 12.5, 13, 13.5, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 30, 32) and four fluid ones; 13 to 17 are five roles inside 4 px. Weights 600, 640, 650 and 700 cannot be told apart. Line heights take more than 15 values. Mend: 12 marks; 13 captions and units; 14 tables and rows; 16 body and plate titles; 19 small serif heads; 24; 34; 48; 60; the deck at 21. So 12.5 and 13.5 become 13, 15 becomes 14 (Fees) or 16 (beliefs), 17 becomes 16 at 600, 18 and 20 become 19, 22 becomes 24, 25 becomes 24, 30 becomes 24 and 32 becomes 34. Serif heads 640, sans bold 600, nothing else.

**Measure.** P2.1. The decks (35 characters) and the beliefs (41) are right for their columns. The phone's 45 is right.

**Rags.** `balance` on every heading makes narrow blocks with a hole at the right: `believe_1440_1` fills 552 of 813 px and leaves 300 empty before the deck; `niche_1440_1` breaks "Three plants still being / built have sold about / four fifths of their output". Keep `balance` for heads of two lines; at 48 px use `pretty` and see it.

**Widows.** Single words on a last line: "side." (`niche_1440_2`); "went.", "arrive.", "processes." (`unknown_1440_2`, three of seven items); "year" and "projects" (`trends_1440_2`, `_3`); "each" (`niche_390_2`). `pretty` is set on `p` only. Mend: `news.css:49` to `.np p, .np li, .np dd, .np td, .np .gloss > div, .np .inside .t { text-wrap: pretty; }`.

**Numerals.** Lining throughout and tabular in tables, which is right. The points do not line up in Deals, since 9.75, 4.075 and 0.121 are set flush right; at `Rows.tsx:91` replace the dropped zero with a no-break space, one digit wide in the mono: `.replace(/0$/, "\u00a0")`. Group sums read 25.15, 15.125, 5.0 and 2.61; write 5.00. Sales has "4" and "1.0" in one column, Rates "5.350" and "6.43" in one drawing: these are the report's own cells, so either keep them and say so once, or set all to the longest. Split sets its figures in the sans while every other drawing uses the mono.

## 10. Three readers

- **An investor on a phone.** Gets the headline, the deck and the stair in two screens: good. On Capital scrolls about 8,300 px. On Companies cannot tell a builder from a plan.
- **A reader with a screen reader.** Moves well by headings and marks; then loses the price story and the sense of the six beliefs, the two things this report is for.
- **A partner who opens one link, to Not known.** Reads the headline and does not know the subject until the 13 px folio.

## 11. What works and must stay

1. **Fleet.** One drawing carries the page's claim: what runs, what starts, what comes and when, and what was lost, on one scale, every part named beside itself. Its phone version is a different drawing, turned on its side.
2. **Gap.** The shaded distance with its own words, "The gap in September, 25.49 against 6.71". The best mark on these pages.
3. **The beliefs as one ruled table.** For, against, and the one measure each turns on. No cards, no verdict.
4. **The splash headline** at 60 px, and headlines that are findings, not topics.
5. **Rules of three weights** (3 px, 1 px ink, 1 px hair) that alone carry the structure.
6. **Marks and the way back.** Small, gray, at every claim, with Back returning to the sentence that was left.
7. **Saying what is missing.** "The report holds no such figure for CP2", "Not published: a return on equity, for any plant."
8. **Two panels in the calendar**, said to be on two scales, and the kind of each question in words.
9. **White paper, no motion, no card, no legend box** where a name can stand beside its mark.

## 12. Order of work

1. P1.1, P1.4 and P2.16: few lines each, and the first two change what a reader understands.
2. P1.2, P1.5 and P1.6: the keyboard and the screen reader.
3. P1.7 with P1.3: one pass over color, all drawings at once.
4. The 16 kickers, the measures, the units that part, the widows: one pass over `news.css` and `curly`.
5. P2.2 to P2.6: the drawings that say less than their headlines.
6. Then stills of Sources and Full text, which this pass did not have, and a run in a browser of every line marked "not run".
