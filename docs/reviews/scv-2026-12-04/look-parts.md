# The look parts: seven shared components for the reviewer pages

Chain 820 (sessions 12801 to 12821), the personal laptop, 4 December 2026, 12:10 to 13:50 PST. Samuel's word of 12:10:
the site still reads machine-made in look; he is choosing between two mockups of the Datacenters page, and both share
these parts. The desktop windows wire them into pages on Saturday.

- **Nothing here was built or seen in a browser.** No site build, no dev server, no browser ran on this laptop (under
  2 GB of free memory). Every check below is static: the parts drawn to markup with react-dom/server, the node test
  runner, tsc. How a part looks on a screen is not known until a desktop window draws it.
- **Seen since, elsewhere:** window 3 (chain 830) built Samuel's look B, inputs left, on `wip/c830-lookb` with these
  parts and took pictures at 1280 and 390 px before and after (`lookb/README.md`, on main at 13:14 PST). Its wiring
  is its own; this folder's `datacenters-look-a-inputs-left.patch` is the same layout, not the same lines.
  Its pictures showed two faults in the parts (CostTable's first column narrow and not bold; every ViewTabs tab
  cardinal), and the search of the brand's stylesheet they started found three more (CostTable's "not held" in
  mono; ViewTabs' underline and button edge), all fixed here from 13:22 PST: a branch built on the parts before then merges
  `wip/c820-look` again to take them, and its pictures are of the parts before the fixes.
- **Branch:** `wip/c820-look`, merged with origin/main at 12:33, 12:44, 12:57, 13:19 and 13:28 PST. Nothing landed. This file is meant for main and
  reaches it when the branch lands.
- **New files only:** `site/components/look/` (seven parts, `index.ts`, `testkit.mjs`, eight test files) and, in this
  folder, this file, seven patches (two for Datacenters, five `wiring-*.patch` since Samuel's ruling of 13:00 PST) and
  three static previews (`look-preview/`). No existing page or component was edited: every change to one is in a
  patch, not applied.

## How to check them

- Tests, from `site/`: `node --import ./scripts/tsx-register.mjs --test components/look/*.test.mjs` (64 tests, all
  pass: one file a part, and `edges.test.mjs` for awkward inputs: no years, every year not held, one
  year, a negative year, zeros, an empty table; none throws or writes NaN). They are not in `scripts/suite_batches.py`: a desktop window that lands the parts can add a Python wrapper, as
  `tests/test_session10802_datacenter.py` does for its node tests.
- Types: tsc on the new files alone, with the site's own `tsconfig.json` extended: exit 0. From `site/`:
  `node node_modules/typescript/bin/tsc -p ../docs/reviews/scv-2026-12-04/tools/tsconfig.look.json`. A planted type error was
  caught (exit 2), so the check is real.
- Imports: `import { YearBars, CostTable } from "@/components/look"`.
- Classes: the site's stylesheet compiled by Tailwind's own compiler over `components/look` alone (no build): every
  class the parts write produces CSS, the arbitrary ones included (`h-[34px]`, `text-[44px]`, `[font-size:inherit]`,
  `group-open:hidden`, `[&+&]:border-t-0`); a made-up class is reported, so the check can fail. The script is
  `tools/tw_check.mjs` in this folder (since 13:32 PST; it was in the ignored `runs/` until then): it compiles
  `app/globals.css` and scans the folder with `@tailwindcss/oxide`. Run from `site/`:
  `node ../docs/reviews/scv-2026-12-04/tools/tw_check.mjs`.
- The repository's Python tests that walk `site/components` (37 modules, 505 tests) were run: 3 failures and 9 errors,
  every one of them the same with `components/look` moved away (the `/supply` and `/ask` page tests, and modules that
  need numpy or requests, which this laptop lacks). None comes from these files. Run again at 12:49 PST on the
  final parts: the same 3 and 9.

- Contrast, computed from the brand's values (WCAG 2.2): ink on white 13.78, on fog 12.45; grey on white 5.63, on fog
  5.08 (the hover card's months line, the Fold marker); cardinal on white 9.40, on fog 8.49; white on the cardinal
  button 9.40. Every text pair passes AA (4.5). A field's edge is the grey (5.63, over the 3 a control's edge needs);
  the rule color (1.34) edges only panels and rows, never a control.

## The parts

Every color is a token class (`text-accent`, `text-ink`, `text-muted`, `border-rule`, `border-ink`, `bg-paper`,
`bg-surface`); no hex value, no rounded corner, no shadow, no gradient, no capitals by style, no em dash. Each test
file checks these as well as the part's own rules below.

1. **HeadlineFigure** (`HeadlineFigure.tsx`, 8 tests)
   - Props: `value: string`, `unit: string`, `label: string` (one line over the figure), `secondary?: { value: ReactNode; unit?: string; label: string }[]`, `sentence?: ReactNode`, `stat?: string` (the page's `data-stat` check key), `source?: ReactNode` (the source line under it).
   - The figure in the serif, cardinal, 64 px (44 on a phone); its unit beside it in ink. At most two secondary
     figures in mono, each with a one-line label (a third is not drawn). One sentence under it, `max-w-[68ch]`. No
     border, no fill. The label is one line over the figure in the captions grey, as each secondary figure's is, so
     no figure stands bare; a screen reader hears it first.
2. **YearBars** (`YearBars.tsx`, client, 13 tests)
   - Props: `id`, `bars: { year: string; value: number | null; months?: number; partial?: boolean }[]`, `unit`, `label`, `title?`, `highlight?` (a year), `note?` (60 characters at most), `source?`, `fmt?`, `breaks?` (default true), `partialWords?` (default "2026, to date").
   - Every bar ink; exactly one cardinal, the last full year with a figure unless `highlight` names another full one.
     An incomplete year hatched, its words written on the bar (across it, up it, or above its figure when the bar
     is too small, on two lines when wider than the bar's column, and always inside the drawing: with ERCOT's twelve
     years they read "2026," over "to date"). Each value above its bar in mono. No legend, no frame, no grid: the zero line in ink only.
   - A year more than twice the next highest is broken: its bar stops at 1.25 times the next highest with a white
     break across it, and its figure is written whole (ERCOT's 2021, USD 150.61, is broken on the Datacenters page).
   - The note goes in the first span, from the left, where no bar or figure reaches; with none it goes under the chart.
   - Hover, a tap and the arrow keys (Home, End, Escape) show a year's card (fog, a rule-colored edge: year, value, months
     held; a year not held claims no months), and a live region says it to a screen reader. A hidden table holds the
     same figures.
3. **CostTable** (`CostTable.tsx`, 9 tests)
   - Props: `columns: { key; label; numeric? }[]`, `rows: { key; cells: Record<string, ReactNode | number | null>; highlight?; wide? }[]`, `caption`, `total?`, `fmt?`, `source?`.
   - Rows 34 px (a line of text and 6 px above and below; a row whose words wrap grows, its lines kept off the
     rules). One ink rule under the header, rule-colored lines between rows, none after the last, no outer border,
     no header band (the header is 12 px grey). Numbers right-aligned in mono, each on one line; text left in sans, and it wraps (the first column at
     most 32 characters wide, so on a phone it never fills the box). The first column the only bold one. A `null` cell says "not held" in grey. A `wide` row is one cell of words across the figure
     columns. At phone width the table scrolls inside its own named box, the first column held in place.
   - Fixed at 13:22 PST from window 3's pictures of look B (the first time a part was seen on a screen): the brand's
     stylesheet held the first column to 5.5em (`.brand-a table th[scope="row"]:first-child`) and set `.font-sans` to
     weight 400, both outranking a class, so "Market energy, a flat load, last twelve months" wrapped to three lines
     and was not bold. The first column's widths now carry Tailwind's `!` (12 characters on a phone, 24 wider), and it
     no longer takes `font-sans`. Two test lines hold both.
   - The same search of `app/tokens.css` for rules that outrank a part's class found two more, fixed at 13:22 PST:
     "not held" in a figure column was mono (`.brand-a tbody td.text-right span`), now `font-sans!`; and ViewTabs
     drawn as buttons (tabs without an address) would take the unpressed button's grey edge, ink and fog hover
     (`.brand-a button[type="button"]:not([aria-pressed="true"])`), now held off with `!`. No patch here uses button
     tabs. And in both of window 3's pictures every ViewTabs tab was cardinal: `a { color: var(--color-accent) }` in
     `app/globals.css` stands outside the cascade layers and beats every color class on a link; the tabs' ink and grey
     now carry `!`, and so does their `no-underline` (`.brand-a li a` underlines a link in a list item).
     **For a desktop window:** `app/tokens.css` is imported outside the cascade layers, like `globals.css`, so every
     `.brand-a` rule beats every class a part writes, whatever its specificity; a part's class that disagrees with
     one needs `!`. Fold, InputPanel and HeadlineFigure were read against the same rules at 13:28 PST and agree
     with every one that reaches them (the panel's edge, the fields' grey edge and 16 px on a phone, the serif's
     weight and the 20 px title); the one disagreement is the fields' mono face, question 8. YearBars meets the brand's
     phone rule for a bar chart (its drawing box, the figure's own child, keeps 600 px and scrolls, so its 12 px labels
     read at about 9.5 px): that is why window 3's phone picture ends at 2021. A 64th test pins that shape. Others checked and harmless: the chart's text rule (YearBars sets its mono inline, which wins), the white
     line between touching bars, the serif's weight, the 68-character measure.
4. **Fold** (`Fold.tsx`, 5 tests)
   - Props: `label`, `value?` (the current value, in words), `open?`, `id?`, `name?`, `children`.
   - A native `details`, closed by default. Its summary reads "Price years: the last twelve months", with a plus or
     minus marker hidden from screen readers. Ruled above and below, opening in place, 44 px tall.
5. **InputPanel** (`InputPanel.tsx`, 8 tests)
   - `InputPanel` props: `title`, `showTitle?`, `submit` (the button's words), `action?`, `method?` (default get), `onSubmit?`, `children`. Also `Field` (`id`, `label`, `children`), `Select` (with `options`), `NumberInput`, `CONTROL` (a control's class), and `InputsAndResults` (`inputs`, `children`: 320 px at the left, the results at the right, one column on a phone).
   - The fog panel with a rule-colored edge. Every field has a visible label tied to it and is at least 44 px tall.
     Long lists go in Folds. One button, in cardinal, at the end. No visible grey paragraph.
6. **SentenceInputs** (`SentenceInputs.tsx`, 7 tests; out of every wiring since Samuel's ruling of 13:00 PST)
   - Props: `parts: (string | { kind: "select"; name; label; value; options } | { kind: "number"; name; label; value; min?; max?; step?; width? })[]`, `label`, `submit?` (null for none), `action?`, `onChange?` (selects), `onSubmit?`, `after?`, `children?` (Folds inside the same form).
   - The headline sentence in the serif, `max-w-[68ch]`; each underlined word a real select or number input with a
     screen-reader label, underlined in cardinal, 44 px tall; a select is as wide as the word chosen where the
     browser sizes fields to their content (Chrome and Edge), elsewhere its native width. Never wider than the line: a long
     name ("Lower Colorado River Authority load zone") is cut short on a phone, not pushed past the screen's edge. A chosen word can redraw the page at once; a typed
     figure goes only with Enter or the button. A plain GET form, so it works without script.
   - Found after the ruling, from window 3's pictures: its words would not be serif on the site. The brand's rule
     above (fields in mono) outranks the part's `font-serif` class; a revival needs `font-serif!` on its controls.
7. **ViewTabs** (`ViewTabs.tsx`, client, 6 tests)
   - Props: `tabs: { key; label; href? }[]`, `current`, `label` (the nav's name), `onSelect?`, `reviewerHides?` (keys
     not drawn for a reviewer: the held grids).
   - Plain text tabs: the current one in ink with a cardinal underline, the others grey. A tab with an address is a
     link through the release gate (SiteLink) with `aria-current="page"`; a tab without one is a button with
     `aria-pressed`. 44 px tall, no box.
   - **A picker of grids moved to ViewTabs must pass `reviewerHides={["pjm", "miso", "nyiso", "isone"]}`.** The
     reviewer's view hides held grids by CSS keyed on `nav[data-segments] [data-segment=...]` (`app/globals.css`, line
     81 on); ViewTabs does not carry that mark (it would also take the segments' white-on-ink style), so without the
     prop PJM, MISO, NYISO and ISO-NE would show to a reviewer. Like every reviewer check, it is decided in the
     browser (the hostile read's D4).

## Which parts replace what, page by page

Since 13:00 PST (Samuel's ruling of look B, inputs left): `/start`, the Grid's Mix view, the Thesis Builder, About
and Data each have a wiring patch in this folder (`wiring-*.patch`, not applied); "The other pages, wired" below says
what each does. The bullets here are the plan they followed.

The file and the element are named as they stand at origin/main of 12:33 PST.

- **/start** (`app/start/page.tsx`)
  - The four boxed counts (`dl` with `data-start-count`): one sentence under the title (no part needed), or
    HeadlineFigure with the tables count as the figure and rows and publishers as its two secondary figures. The
    hostile read's eighth worst (S1, S2, M3) finds two counts for one warehouse (114 here and on `/data`, 107 on
    `/about`): a larger figure makes that worse, so the one shared count comes first, with held tables out.
  - The six cards with "Try this" in capitals: no card part. The Grid and Datacenters doors wide, each with its own
    YearBars or HeadlineFigure as the picture; the other four as a list ruled between rows. The "Try this" steps go
    into a Fold each ("Try this: three steps").
- **Grid** (`app/grid/page.tsx`, every view)
  - `ToolPicker` (the grids as boxed buttons): ViewTabs, label "Grid", with `reviewerHides` naming the four held
    grids (see ViewTabs above), or the held grids show to a reviewer.
  - `RegionPicker` (fourteen boxed EIA regions): one `Select` inside a Fold ("Region: none chosen").
  - `ToolTabs` (the views): already plain text tabs with a cardinal underline, as ViewTabs draws; swap it only for
    one look across tools.
  - `TableLicenses` under the title (the grey list of tables and licenses): a Fold at the foot, its summary
    "Tables and licenses" with the count the view reads (not typed here: read it from `GRID_VIEW_TABLES`). The hostile
    read's G4 asks for this Fold too, and for the battery tables' names to leave it for a reviewer: the Fold moves
    the list, it does not filter it.
  - The three figures with a grey paragraph each: HeadlineFigure (one figure, two secondary), the paragraphs into the
    hover card or cut.
  - Any table of figures on a view: CostTable.
  - The Ask panel beside every view (`aside[data-ask-side]`): its two grey lines ("On screen: ...",
    `data-ask-on-screen`; "Tables read, with their licenses: ...", `data-ask-licenses`) into one Fold under the box,
    "About these answers"; the stored example answers (`AskExamples`) are folded already.
- **Datacenters** (`app/cost-of-power/page.tsx`, the Your load view): the two patches below.
- **All grids** (`app/cost-of-power/AllGridsView.tsx`, `AllGridsForm.tsx`)
  - The main table (the one with `minWidth: 960`) and the two small ones: CostTable. Day-ahead and real time as two
    numeric columns with their own headers, so no "da 34.11 rt 33.16" in a cell; rows at 34 px; the figures plain
    (no `tipCls` dotted underline on every figure; one tip a column header if needed).
  - "Sorted by ..." and "Choose A and B ..." lines: the sort into the column header, the A and B words into a Fold
    in the form ("A and B: not chosen").
  - The form: InputPanel, with the grid list, the filters and A and B in Folds.
  - The view switch: ViewTabs (shared with the Your load view through the page's `ViewNav`, which patch A or B
    already changes).
- **Ask** (`app/ask/AskForm.tsx`)
  - The example buttons in boxes (`data-ask-examples`, as many as the page passes): one line, "Try: ...", each
    still a button (it fills the box, it goes nowhere) drawn as plain underlined words; no part needed.
  - The field and its button: `Field` and `CONTROL` for the field (44 px, a labelled field); the button stays the one
    cardinal button.
  - A table in an answer: CostTable.
- **Research** (`app/research/page.tsx`, `components/research/`; main changed these today, read them first)
  - The library cards' three callout boxes: the two figures written on the chart at their bars (YearBars `note`, or
    the card's own chart labels), the third into the card's sentence.
  - The legend row above a chart ("ERCOT CAISO SPP"): YearBars for a one-series card; for several series, each named
    at its last bar (no part covers several series).
  - The library's eight cards: a Fold each, one open.
- **Thesis Builder** (`app/thesis/page.tsx`, `components/thesis/HowItWorks.tsx`)
  - "How a run works", seven numbered boxes: one line under the title, the seven inside a Fold ("How a run works:
    seven stages, each cited").
  - The input box: InputPanel (the niche as a labelled field, the one button).
  - The example chips under the field (`data-thesis-examples`, and the refusal's `data-thesis-suggestions`): one
    line, "Try: Geothermal mapping and sensing, ..." (`NICHE_EXAMPLES`), as on Ask; each still a button.
  - The report cards in a grid of boxes: a list ruled between rows, or CostTable when the counts are columns.
- **About** (`app/about/page.tsx`)
  - The bordered `article` frame (`data-about`): removed; no part needed.
  - The boxed counts (`data-about-counts`): one sentence, or HeadlineFigure as on /start, from the same shared count.
  - The tables edged in cardinal or in boxes: CostTable (its edge is ink rules only, so the cardinal edge goes).
  - "How data gets in", five columns each with a cardinal top rule: a numbered list, or one line of five verbs.
- **Data** (`app/data/page.tsx`)
  - The publishers table (`data-sources-index`) and the tables table: CostTable, the publisher in the first (bold)
    column, the license only where it is not public.
  - The publishers with no public table: a Fold ("Other publishers" and their count), counted as `/about` counts;
    the count is read from the source registry, not typed.
  - The page index `nav` ("On this page"): ViewTabs if it stays, or plain links.

## The Datacenters page, wired twice (not applied)

- **Look A, inputs at the left:** `datacenters-look-a-inputs-left.patch`. **Look B, inputs in the sentence:**
  `datacenters-look-b-sentence.patch`. Each applies alone to `wip/c820-look` and to origin/main of 12:44 PST.
- To apply one: `git apply docs/reviews/scv-2026-12-04/datacenters-look-a-inputs-left.patch` (or `-b-sentence`)
  on a branch that holds `site/components/look/`.
  The patches are stored with plain line endings. On Windows with `core.autocrlf` true, `git apply` reports
  trailing whitespace on the new files' lines (the checkout's carriage returns) and applies them all the same.
- Both change `site/app/cost-of-power/page.tsx` and add one client file: `LoadPanel.tsx` (A) or `LoadSentence.tsx`
  (B). Both also change one line or two in `tests/test_session195.py`, `test_session236.py` and `test_session317.py`,
  which pin the old parts (see the checks below). `LoadForm.tsx`, `LoadHeadline.tsx` and `LoadCharts.tsx` stay on disk, undrawn, so one revert restores the page.
- What both do:
  - The views (`ViewNav`): ViewTabs, in place of three boxed links with a cardinal fill.
  - The summary sentence and the three boxed headline numbers: HeadlineFigure. Market energy over the last twelve
    months as the figure (`data-stat="l12_per"`), the bad month and the power per GPU-hour (`data-stat="gpu_hour"`)
    beside it, and a source line naming the case's own price table (`side.tables`; `ercot_zone_prices_history` by
    default).
  - The year chart and its key: YearBars (ink bars, 2025 in cardinal, "2026, to date" hatched, 2021 broken, no key).
  - "What will it cost": CostTable, its rows exactly the ToolTable rows they were (headers "Cost", "USD per MWh",
    "USD, <the load's size>", "Note").
  - The three grey lines under it (what the figure leaves out, the grid's own figures, the CSV links): one Fold,
    "Notes and downloads".
  - The price years and the four summer peaks: Folds that say their value ("Price years: the last twelve months").
  - The "Will the power be there?", "How clean?", "How soon?" sections and the scenarios are not touched.
- Look A: the left fog panel (`LoadPanel.tsx`): grid, region, size, how it runs and how it buys as labelled fields
  44 px tall. The hours, percent and share a flexible load needs go in a "Flexibility" Fold. The price years and the
  four peaks are Folds inside the panel. One "Show" button; "Reset your load" stays as a link.
- Look B: one column, no panel. The load is the sentence: "A [100] MW load, running [flat], at [North load zone] in [ERCOT],
  buying at [real-time prices], paid USD 29.85 million over the last twelve months, wholesale energy only, before delivery and fees." Each bracket is a real control.
  The Flexibility, price years and four peaks Folds sit under the sentence, inside the same form. HeadlineFigure
  follows, without a sentence of its own.
- Checked, statically (the patch applied in a scratch worktree of `site/`, never in this folder):
  - `git apply --check` passes for both, against the branch and against origin/main.
  - tsc on the patched page and its new file: exit 0 for A and for B.
  - ESLint (the site's config) on the patched page and its new file: no error, no warning, for A and for B. The
    two names only the old chart read (`off`, `ysH`) leave the page's destructuring. ESLint on `components/look`: clean.
  - The page drawn to HTML with the site's own no-build draw script (the one in `docs/reviews/ask-model-audit-2026-11-26/draw.mjs`;
    no database, so the large-load reads fail as they would with Supabase down): both draw with no error. One
    cardinal bar (2025), one hatched (2026, "2026, to date"), one broken (2021). The check keys `l12_per`, `l12_cost`
    and `gpu_hour` are present in both, as in the page today.
  - In the drawn HTML of each look: no id twice, every label points at a control, every field and select has a
    name (22 ids in each look, 14 today).
  - The figures each look draws (34.07 USD/MWh, USD 29.85 million, the bad month 37.88 in August 2026, USD 0.0678
    per GPU-hour) are the ones window 3 recomputed from `ercot_zone_prices_history` (`hostile-read.md`, section 5):
    the parts move the page's figures, they compute none.
  - Grey paragraphs still shown (outside a closed Fold, 12 words or more): 18 today, 14 in each look. What goes:
    the two lines under the inputs (the contract share, the scenario A note), the price years' default line, and the
    three "i" notes under the cost table (now in "Notes and downloads"): six gone, and the two source lines new.
    What stays: the large-load counts note, the
    node basis line, and the scenarios' "Default ..." lines under each assumption (the scenarios are not touched by
    either patch; they are the next place to fold, for their owner). The source line is drawn twice, under the
    headline and under the chart, as the hostile read's D8 asks for both.
  - Visible words in "What will it pay?" (closed Folds, tips and screen-reader text left out): **410 today, 362 in
    look A, 335 in look B** (the figure's label, now shown, is 9 of them). On the whole Your load view: 1,791, 1,605
    and 1,584. Most of what remains is the cost
    table.
- **Static previews to open on the desktop:** `look-preview/today.html`, `look-preview/look-a.html` and
  `look-preview/look-b.html`, in this folder. Each is the Your load view as the server draws it first, on the files in
  `site/data` (no database, so the three large-load answers say they could not be read), with the site's stylesheet
  compiled by Tailwind and set inline. Open them in a browser side by side. No script runs in them, so hover cards
  and the chart's keyboard do not work, Folds open, and the web fonts are not loaded (Georgia and system fonts show). A long dash in the site's
  data (a tariff's name in the delivery table) is written there as a colon, since no file here may hold one.
  They were searched for held figures before they were committed: none (the only grid names are the stylesheet's
  reviewer selectors and today's "license needed" labels).
- The repository's Python tests that read the page or its parts (104 modules, found by name in `tests/`), run in
  the scratch worktree unpatched, with look A and with look B, one module at a time. 35 pass unpatched on this laptop
  (the rest fail the same way in all three runs: no `tzdata` or numpy here, files outside the sparse checkout).
  **Each look breaks the same three, and no other:**
  - `test_session195` line 167: counts one `<LoadHeadline ` in the page. Its next line, two `<GpuHourOfA `, still
    holds in both looks.
  - `test_session236` line 60: looks for the old legend's token strings in the page (`color: "var(--color-muted)"`).
  - `test_session317` line 91: counts one `<YearCost` in the page.
  Each pins a part the patch removes on purpose. **Both patches now carry the three updates** (the last three files
  of each patch), so a page and its tests land together: one `<HeadlineFigure ` in place of `<LoadHeadline `, one `<YearBars` in place of `<YearCost`, and
  the token strings of the view switch and the legend, which the patch removes, out of line 59. A module that fails here at setup could hide a
  fourth: the gate's own run, with every package, is the one to trust.
  With the updates, the three pass with either look (the whole of `ScenarioASetsTheHeadline` too), and fail on
  today's page, so they test the new parts and not nothing.
- Not checked: how either looks on a screen (the previews are made, not seen); `scripts/check-values.mjs` on a served build; the suite. A desktop window
  runs those before a landing.

## The other pages, wired (not applied)

Samuel's ruling of 13:00 PST: look B (inputs left, answer right) for every page, SentenceInputs in none. Five patches,
written 13:10 to 13:15 PST by five subagents in parallel, each from the brand read's three changes for its page,
then checked here one at a time in the scratch worktree. Each applies alone to `wip/c820-look`.

- **Checks, each patch:** `git apply --check` exit 0; tsc on the files it changes: no error of its own (the only
  errors are two this laptop gives with or without a patch: `@/content/docs.json`, a build output, and `three`'s
  types); ESLint: no error of its own (Grid and Thesis show one error each that today's file has at the same
  line); no long dash. Not drawn and not seen: these pages read the database or their build's files.
- **`/start`** (`wiring-start.patch`; `app/start/page.tsx`, +75 -20). Parts: Fold.
  1. Six cards alike: each door a title link and one line, its three steps in a Fold ("Try this: three steps").
     No picture: the page reads no chart data, and none was invented.
  2. Four boxed counts: one ink sentence under the title, the same values (`data-start-count` kept on each); the tips'
     words in a Fold at the foot, "How these are counted". No HeadlineFigure (the two counts of window 3's S1).
  3. One weight: the Grid and Datacenters wide, side by side; the other four a list ruled between rows.
  - 13:29 PST: the four smaller doors' titles are `h2`s, and `.brand-a h2` (unlayered) would draw them 20 px serif;
    they now carry `font-sans! text-sm! font-medium!` (one line of the patch; it applies, tsc and ESLint as before).
  - **Against the first-visit read of /start** (`first-visit/start.md`, on main since 13:20 PST, merged here at 13:28): the
    read's cuts S12 to S15 (the tiles' words, `page.tsx:26-29`) sit in this patch's second hunk; applied first, they
    stop the patch applying (tried in the scratch tree). Whichever lands second is redone by hand. The patch also
    keeps "Try this", which S9 cuts (it is the Fold's label here, "Try this: three steps"), and draws the door titles
    as links with no underline, S2's fault (cardinal by `globals.css`, no `underline` class). S3 (the tab title)
    and the cuts in `lib/start.ts`, `layout.tsx` and `Nav.tsx` do not touch the patch.
- **The Grid, Mix view** (`wiring-grid-mix.patch`; `app/grid/page.tsx`, `components/grid/NowView.tsx`, new
  `components/grid/RegionSelect.tsx`, +80 -24). Parts: ViewTabs, Select, Field, Fold, HeadlineFigure.
  1. Tables and licenses: out from under the title into a Fold at the foot, "Tables and licenses: N tables", N
     counted from `GRID_VIEW_TABLES[view]`.
  2. The grids: ViewTabs with `reviewerHides` for the four held grids; the regions: one Select in a Fold, a plain
     GET form to the same addresses. `ToolTabs` and `Choose.tsx` unchanged (other pages use them).
  3. The three figures: one HeadlineFigure (demand the figure, net exchange and carbon its two secondary figures,
     their check keys kept); their notes word for word in a Fold "About these figures"; the Ask panel's two lines in
     a Fold "About these answers". The header, pickers and Ask panel are shared, so 1, 2 and the panel change every
     Grid view; only the figures are Mix's.
  - The big demand figure is text, so it carries no `data-check` of its own; the same figure under the same key
    stays in the sentence above.
  - Breaks pins: `test_session502.py:134` (TableLicenses under the title), `test_session8602.py:155, 175`,
    `test_session237.py:170`, `test_session299.py:93` (ToolPicker, RegionPicker), `test_session1898.py:74`; and the
    browser scripts `check-ask-panel.mjs:38`, `check-grid-regions.mjs:54, 81, 209` read `nav[data-segments]`.
  - **Against the first-visit read of the Ask panel** (`first-visit/grid-5.md`, on main since 13:20 PST, merged here at
    13:28): its G5-1 (cut the licenses paragraph, `page.tsx:151-153`) and G5-2 ("About the Lower 48, the Mix tab.",
    `:149`) fall in this patch's fourth hunk; applied first, they stop it applying (tried in the scratch tree). This
    patch moves those same two lines under the box into a Fold, "About these answers". If Samuel rules for G5-1 and
    G5-2, that Fold would hold one short line: drop the Fold and keep the line, grey, above the box. G5-13 (the
    Decisions list, `:78-85`) and the cuts in `AskView.tsx`, `AskExamples.tsx` and `AskForm.tsx` do not touch it.
- **Thesis Builder** (`wiring-thesis.patch`; `app/thesis/page.tsx`, `components/thesis/HowItWorks.tsx`,
  `RunForm.tsx`, +108 -54). Parts: InputsAndResults, Field, CONTROL, Fold, CostTable.
  1. How a run works: one line under the title from the stage names in `lib/thesis/progress.ts`, the seven in a Fold
     "How a run works: seven stages, each cited" (the count from the list). The watch of a running report keeps its
     numbered stages.
  2. The five reports: one CostTable, "Finished reports", the niche the row's link, four figure columns from
     `SHOWCASE`, the open report highlighted.
  3. The examples: one line, "Try: Geothermal mapping and sensing, ...", each still a button; the refusal's
     suggestions the same.
  - The Run box at the left with labelled Fields and one cardinal button. It copies InputPanel's look rather than
    using it: RunForm needs a disabled state, the gate and alerts InputPanel does not have.
  - For Samuel: "each cited" is the brief's phrase; two stages read the warehouse's series and policy monitor, not
    cited web sources.
  - The internal view's "Runs" `h2` (`text-sm font-semibold`) is today's line moved: `.brand-a h2` draws it 20 px
    serif today too. Left as it is.
  - Each report's link (in CostTable's first column) carries today's card classes, `font-serif font-normal text-ink`;
    the unlayered `a { color }` and `.brand-a .font-serif` draw it cardinal at weight 600, as today's cards are drawn.
    Left as it is: a link in cardinal is the brand's rule, and the reviewer sees what they saw. For ink and normal
    weight, mark the two classes with `!`.
  - 13:36 PST: the examples' new word buttons (`chip`) would take the brand's unpressed-button rule, ink under the
    pointer on a fog ground; they now carry `hover:text-accent! hover:bg-transparent!`, cardinal on no ground, as
    designed (one line of the patch; it applies).
- **About** (`wiring-about.patch`; `app/about/page.tsx`, `components/about/BeforeAfter.tsx`, `LineageMap.tsx`,
  +35 -44). Parts: CostTable.
  1. The frame gone (`data-about` kept); the counts one sentence, the same values, `data-about-counts` kept.
  2. The After table and the three Before tables: CostTables, the cardinal edge gone; the published strings shown
     as they are.
  3. How data gets in: one numbered list in ink, the verb bold.
- **Data** (`wiring-data.patch`; `app/data/page.tsx`, +53 -28). Parts: CostTable, Fold.
  1. The method notes and the tables first; the publishers with a public table in a CostTable
     (`data-sources-index` kept on its wrapper); the rest in a Fold, "Other publishers", with their count, all
     counted from the list.
  2. The publisher bold in ink, reports and dates grey, a license only where it is not public.
  3. The page index unchanged, as the brand read says (it waits for Research's decision).
  - Not done: the tables table stays hand-written: CostTable has no row id for its anchors, and two tests pin its
    markup (`test_session410.py:112`, `test_session1586.py:19`). The method-note list's filter is untouched.
- The repository's Python tests that read each patched file (found by its path or name: 1 module for `/start`, 20
  for the Grid, 6 for Thesis, 9 for About, 16 for Data), run in the scratch worktree unpatched and patched. `/start`,
  Thesis, About and Data: no test fails that did not fail before. The Grid: six, the pins listed above
  (`test_session237`, `test_session299`, `test_session502`, two in `test_session8602`, and `test_session1898` on the
  net export card's unit). **The Grid patch now carries those six updates** (its last five files): with them the six
  pass on the patched page and fail on today's, and the module failures left are the ones this laptop gives without
  the patch. Of the two browser scripts that read `nav[data-segments]`, the patch updates `check-ask-panel.mjs`
  (one selector: the Grid's tabs as ViewTabs, `nav[data-look="view-tabs"][aria-label="Grid"]`), not run here;
  `check-grid-regions.mjs` clicks region buttons that become a Select, so it is a desktop window's to rewrite and run.
- Not checked for any of the five: a screen, `check-values.mjs` on a served build, the suite.

## Window 3's hostile read: what the patches fix

`hostile-read.md`, section 5 (on main since 12:26 PST), names three faults in what the patches redraw. Both patches fix
them, so the faults are not wired back in:

- **D1** (the headline never says wholesale energy only; seventh of the hostile read's ten worst): the sentence now ends "wholesale energy only, before
  delivery and fees", in both looks, and the label shown over the figure reads "Wholesale energy only, last twelve months, LZ_NORTH in ERCOT".
- **D8** (no source beside the headline figures or the chart): a source line under each, naming the case's price
  table.
- **D15** ("one month in ten of the 36", where it is 4 of 36): the bad month's label is "A bad month, August 2026"
  (the month from the page's own figure), with no claim of a tenth. The cost table's "A bad month" row is unchanged.

The patches do not touch D2 to D7 or D9 to D14 (the checked-against line, the Decisions fold, the server-side menu,
All grids' columns, the waits, the scenarios, the hub file). The All grids table (D5, D9 to D11) is not wired to
CostTable here: its cells are components of their own (energy, transmission, connection, each with a hover and
several lines), a change for its owner.

## Changes a desktop window should know before it wires the page

Each is undone by reverting the patch.

- The headline no longer follows scenario A. Today `LoadHeadline` redraws its three figures as scenario A's
  assumptions change (a contract share, a power per GPU). In both looks the big figure is the load as "Your load"
  describes it, the same figure the summary sentence gives today; scenario A's figures stay in its own section. The
  power per GPU-hour still follows scenario A's power per GPU (`GpuHourOfA`).
- For a flexible load, the year chart draws the load's own bars only. The flat load and the foreseen cost, drawn
  beside them today, are in the cost table's rows.
- The foreseen saving in the summary sentence (`data-stat="l12_saved_foreseen"`) leaves the sentence. It stays in
  the table's "This load, if perfectly foreseen" row (`data-foreseen="per"`).
- Look B only: the region is a word in the sentence, so its list drops each region's years held ("LZ_NORTH (2015
  to 2026)") and the split into load zones and trading hubs, and names a zone by its name. Look A keeps both, as today.
- The grid list shows only the grids the page prices. Today the others are drawn as disabled radios with their
  reason. An address naming one still gets the `BlankGrid` line.
- Before any of the seven patches: merge `wip/c820-look` (the parts as they stand at 13:50 PST, with the five fixes
  from window 3's pictures), and settle the order with the first-visit reads on main. The /start and Grid patches
  meet cuts of `first-visit/start.md` and `first-visit/grid-5.md` (each patch's notes above); whichever lands second
  is redone by hand. `git apply --check` says at once which way round a branch stands.
- The brand's stylesheet (`app/tokens.css`) is imported outside Tailwind's cascade layers, as is `globals.css`: any
  `.brand-a` rule, and `a { color }`, beats a class whatever its specificity. Where a page's new markup means to
  differ from one (a smaller `h2`, a grey link, a first column wider than 5.5em), its class needs Tailwind's `!`.
  `tools/tw_rule.mjs` in this folder prints the CSS a class compiles to, and `tools/tw_check.mjs` lists any class the
  parts write that compiles to nothing; both run from `site/`, without a build.

## Decisions made here without a person

Each is one constant or one line to change.

- YearBars breaks a year more than twice the next highest (`BREAK_RATIO = 2`), drawn to 1.25 times the next. At 2.5,
  ERCOT's 2021 (2.39 times its 2022) was not broken and flattened every other year.
- YearBars' note is 60 characters at most (`NOTE_MAX`); a longer one goes under the chart.
- The default highlight is the last full year with a figure; a page names another with `highlight`.
- CostTable's first column is at least 12 characters wide on a phone and 24 wider (since 13:22 PST, from window 3's
  pictures), 32 at most; figures never wrap, words do.
- The hostile read's D1, D8 and D15 fixes are in both patches (they redraw those lines anyway); its other rows are
  left to their owner.
- A picker of grids on ViewTabs hides the held grids from a reviewer only when the page passes `reviewerHides`;
  the part does not know which grids are held, so it names none itself.
- Look B shows a region by its name where the index holds one.
- The previews write a long dash in the data as a colon.
- Where a brand rule outranks a class: markup new in a part or a patch carries `!` so that it draws as designed (the
  parts, the /start list's door titles); markup carried over from today is left to draw as it does today (the Thesis
  report links, the internal "Runs" heading).

## For Samuel's ruling (defaults hold if you say nothing)

1. The headline figure is cardinal, as you asked. `docs/brand.md` gives cardinal three jobs (a link, an active
   control, the highlighted series), so this is a fourth. Keep it? Default: yes.
2. The figure is 64 px. The brand's scale stops at 36 px (the page title) and gives a headline number 24 px. Keep
   64? Default: yes.
3. The secondary figures and the chart's values are in mono. The brand keeps mono for table figures and hover cards.
   Keep mono there? Default: yes.
4. The brand asks for a fade at the edge a wide table scrolls past. CostTable draws none, because a fade is a
   gradient and the brand forbids gradients. Leave it out? Default: yes.
5. The cost table's fourth column ("Note") keeps its short grey notes. Cut them into hover tips? Default: no, until
   you have seen the table.
6. Look A or look B? **Ruled 13:00 PST: Samuel's "look B", inputs left and the answer right**, which is this
   file's look A (`datacenters-look-a-inputs-left.patch`); his letters and these differ, his words decide.
   SentenceInputs stays as built, out of every wiring, and `datacenters-look-b-sentence.patch` is not to be applied.
7. ERCOT's 2021 is drawn broken at USD 150.61 with no word of why. Write the chart's one note, "February 2021:
   Winter Storm Uri", on ERCOT's chart? It is a fact the warehouse does not hold as a row. Default: no.
8. Every field and select is in mono, by the brand's own stylesheet (`app/tokens.css`, the rule
   `.brand-a input, .brand-a select { font-family: var(--font-mono) }`, which outranks a part's class). In window 3's
   pictures of look B the words of a select ("Flat: the same in every hour", "LZ_NORTH (from Jan 2015)") read in
   mono beside sans labels. Keep mono for words in a select, or mono for typed figures only? Default: keep, the
   brand's rule.
9. (Moot since the ruling: the sentence layout is not applied.) This file's look B names a region by its name where the page's index holds one ("North load zone"); CAISO's and SPP's hubs
   have none there, so they read as codes ("TH_SP15_GEN-APND", "SPPNORTH_HUB"). Add names to the index? Default: no,
   the codes stay until the index has names from a source.
