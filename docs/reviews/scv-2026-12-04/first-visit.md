# First-visit read, 4 December 2026

A venture investor from Stanford Climate Ventures, first visit, ten seconds of patience a page. Read from the source at origin/main and the screenshots in this folder. No browser, no build: every line below is from source and must be seen once in a browser by the window that applies it.

## How far this got

- 13 page files in [`first-visit/`](first-visit/), one a page or view, each with: what a reviewer sees in order, the ten-second read, a cuts table with file and line, the battery, storage and game flags, and the count before and after.
- A second reader challenged every cut on **6 of 13**: `/start`, Grid Mix, Grid Ask panel, All grids, `/ask`, `/thesis`. Each of those files ends with `## Challenge`.
- **7 of 13 were not challenged**: Grid Network, Grid Clean, Grid Gravity, `/cost-of-power`, `/research`, `/about`, `/data`. Their second readers stopped on the account's usage limit at about 13:22 PST, and it reset at 14:00, after the 13:50 stop. Their cuts are one reader's word: check the line before applying.
- The Grid tool has four tabs (Network, Mix, Clean, Gravity, `site/lib/gridtool.ts:32-34`) and the Ask panel beside them. Those are the five views read here.
- Not repeated: what `brand-read.md` and `hostile-read.md` already found. Each page file lists what it skipped.

## The ten that matter most

Marked **C** when a second reader confirmed it, **1** when only one reader has seen it.

1. **C. A reviewer can open a held grid's mix.** `site/lib/reviewer.ts:53`: `const GRID_KEYS = ["grid", "grids", "area", "iso"];` -> add `"ba"`. The "Grid operator (hourly)" select at `site/components/grid/MixView.tsx:113` lists PJM, MISO, NYISO and ISO-NE and submits under `ba`, a word the reviewer door does not check. Detail: `first-visit/grid-2.md`.
2. **C. All grids draws the four held grids' rows for a reviewer.** `site/lib/siting.ts:139-162` makes a row for every grid of `GRID_ORDER` (`:93`), and `site/app/cost-of-power/page.tsx:120`, `AllGridsView.tsx` and `AllGridsForm.tsx` have no reviewer branch: 29 of the 48 rows. Their price cell is words; other columns can draw figures. First step: `site/app/cost-of-power/AllGridsForm.tsx:105`, add `data-grid={g}` to the "Grids shown" label so the rule at `site/app/globals.css:81-90` hides the four boxes; then filter the rows and the A and B lists (`AllGridsView.tsx:546`, `:554`, `:612`). Detail: `first-visit/cost-of-power-all-grids.md`, "Held grids in a reviewer's view".
3. **1. Clean view: held grids' figures may be drawn.** `site/components/mix/views.tsx:269-273`, the table "The seven grids", skips the `held(g)` test the same file makes at `:235` and `:241`, while `site/data/license_status.json` holds `clean_energy_summary` for ISO-NE, MISO and NYISO. If true, those three read "license needed" at the top of the panel and show a share at its foot. Not challenged: trace it before the review. Detail: `first-visit/grid-3.md`.
4. **C. The header's first menu holds one page under two names.** `site/components/Nav.tsx:50` (data `site/lib/pages.ts:43`, `:66`): "Economics" menu holding the grey label "Infrastructure Economics" and "Datacenters" -> one plain header link "Datacenters".
5. **C. The ways in do not look like links.** `site/app/start/page.tsx:47`: the six door titles -> same words with `className="underline"`. `site/app/thesis/page.tsx:124-125`: the report card titles -> underlined the same way. `site/app/tokens.css:189-193` underlines links only inside `p`, `li` and `td`; a phone shows no hover.
6. **C. `/thesis` offers a five-minute wait before its proof.** `site/app/thesis/page.tsx:204-210`: the form, then "Finished reports" -> the reports first and wide, the form to their right. Swap the grid columns in the same edit, or the cards land in the 22 rem column.
7. **C. `/ask` never says a starter only fills the box.** `site/app/ask/AskWarehouse.tsx:148` (and the `aria-label` at `:147`): "Questions to start with" -> "Pick a question, then press Ask". `:133`: "For example: what was the average real-time price at ERCOT's Houston hub over the last 7 days?" -> "Type a question, or pick one below." (it repeats starter 1 word for word and is cut off at 390 px).
8. **1. The Grid tool opens on jargon and 33 controls above the picture.** `site/app/grid/page.tsx:68`: "The balancing authorities that report to EIA-930 and the power they exchange, with this grid in view." -> "Who sends power to whom across the US grid, hour by hour." `site/components/grid/NetworkView.tsx:70` -> "Click a grid to see who supplies it."
9. **1. Four of the seven grid choices on `/cost-of-power` cannot be chosen.** `site/app/cost-of-power/LoadForm.tsx:36-47`: the radios NYISO "license needed", ISO-NE "license needed", MISO "paused while terms are reviewed", PJM "licensed source needed" -> the three open grids, and one grey line "Not priced here: NYISO, ISO-NE, MISO, PJM."
10. **1. On Gravity, five buttons each replace the picture with an apology.** `site/app/network/Network.tsx:559-572`: "Watch: / Live now / Texas during Uri / The June 2025 heat / A day since 2019 / Play the year" -> not drawn on the Gravity shape (each leads to "The gravity shape is drawn for the live week only", `site/app/network/NetworkGravity.tsx:34`). This also closes the way to the battery story notes of hostile-read G5.

## The next ones

- **C.** `site/components/grid/AskView.tsx:31-32`: three sentences of rules before the box -> "Ask about US energy prices, demand, generation, projects or news. The answer names the table behind each number." Safe only if the refusal at the eleventh question states the hourly limit: not checked.
- **C.** `site/app/grid/page.tsx:151-153` (same at `site/app/grid/RegionTool.tsx:96-98`): "Tables read, with their licenses: ..." -> "Reads the public tables of the site's live set only; tables and rows held for a license are not read."
- **C.** `site/app/ask/AskForm.tsx:74`: "For example: what was the median ERCOT HB_WEST real-time price last week?" -> "Which grid used the most power yesterday?" (passed from `AskView.tsx:34`).
- **C.** `site/components/grid/NowView.tsx:122`: "The mix over days, months and years" -> cut the link, keep the sentence (it links to the tab the reader is on).
- **C.** `site/app/cost-of-power/AllGridsView.tsx:464`: "Choose A and B under "A and B, side by side" in the box ..." -> cut. `:90`: "da", "rt" -> "day-ahead", "real time".
- **C.** `site/app/ask/AskWarehouse.tsx:142`: "An answer takes several queries, up to a minute." -> "This can take up to two minutes." (the route allows 120 seconds).
- **C.** `site/lib/start.ts:19`: "What a large load pays for power, grid by grid." -> "What a datacenter pays for power, grid by grid."
- **C.** `site/app/thesis/page.tsx:126`: "3 of 5 trends drawn from a real series, 34 sources cited" -> "{c.drawn} charts from published data, {c.sources} sources cited".
- **1.** `site/app/data/page.tsx:90`, `:208`, `:296`: "The ERW data standard" is plain text for a reviewer (`/data/standard` is not in `REVIEWER_PAGES`) -> link to `#dictionary`, or add the page after `site/lib/reviewer.ts:41`. The same dead target leaves the "derived" chip a grey boxed word four times on Clean (`site/components/grid/Emissions.tsx:131`, `:170`, `:206`, `site/components/grid/YourGrid.tsx:468`).
- **1.** `site/app/research/page.tsx:123-125`: "Grid: ERCOT, CAISO, SPP. Topic: Fuel prices, Power prices." above every card title -> cut. `site/components/analysis/FindingCard.tsx:182-184`: "Renders: 1080 x 1350 1600 x 900" -> internal only.
- **1.** `site/app/cost-of-power/page.tsx:313`: "The grid's own figures" tip holds five links, three of them plain text for a reviewer (`/demand`, `/queues`, `/datacenters`) -> keep the two that open. `:257`: "What will it cost" -> "The cost, line by line" (repeats the heading above it). `:295`: "average averaged", a doubled word.
- **1.** `site/app/about/page.tsx:136-138`: "How the Digest and the Roundup are made: their method." -> not drawn for a reviewer, who can open neither. `site/components/about/LineageMap.tsx:68`: "erw:cost_of_power" -> "computed from other ERW tables".
- **1.** Process words in a reviewer's view: session numbers at `site/app/cost-of-power/page.tsx:317`, `:394`, `:435`; "Session 29:" and "Session 28, from Ben Domingue's review ..." from `docs/datastandard.md:58`, `:59`, `:103`, drawn by `site/app/data/page.tsx:298`.

## Batteries, storage, games still in a reviewer's view

Games: none found on any page. By source the reviewer's header shows no Games menu (`site/components/Nav.tsx:28-29`, `site/lib/reviewer.ts:48`).

Battery and storage, each to be confirmed in a browser:

- **`/data`, Tables** (1): no filter at `site/app/data/page.tsx:135`. Thirteen battery and storage table names are expected, with working "Download CSV" links.
- **`/data`, Sources** (1): 24 report lines with "battery" or "storage" in the Reports column.
- **`/data`, "Every method note"** (1): filtered by slug only (`page.tsx:40`), so five notes whose titles name batteries or storage are listed and open, one of them "What real batteries earned: scoping ERCOT's 60-day disclosure data".
- **Grid, Network and Gravity** (1): the source line at `site/components/grid/NetworkView.tsx:101-102` names `eia930_all_storage` and `caiso_battery_storage`. The authority panel's "Its own facts" names storage as a fuel.
- **Grid, Mix** (C for the lines, the ruling open): Storage is a fuel in the share bars, colour keys, the fuel table rows ("battery", "pumped storage") and a table column, and in three sentences (`site/components/grid/Conditions.tsx:230`, `:304`, `site/components/grid/YourGrid.tsx:160`). For Samuel's ruling: does EIA's "Storage" fuel count as a battery mention.
- **Grid, Ask panel** (C): SPP has one stored answer with "Wind/Storage" (`site/data/grid_ask_examples.json:1196`). The file is written by `site/scripts/build-grid-ask-examples.mjs`: change the builder, not the file. CAISO's battery example is hostile-read G3.
- **All grids** (C): hover strings with "storage" at `site/app/cost-of-power/AllGridsView.tsx:224`, `:230`, and in the ERCOT nodes view `AllGridsNodes.tsx:23` and `:29` ("What a battery or a load that shifts its hours reads").
- **`/research`** (1): `site/data/findings/queue_divorce.json:206`, a footnote in the Method fold, names "Battery", "Solar and battery", "wind and battery". `site/data/findings/peak_hour_grids.json` lines 284, 515, 714, 943, 947, 951 hold six caveats ending "weather or batteries."; where a caveat is drawn was not traced.
- **`/thesis`** (C): a reviewer who types "storage" or "battery" gets three storage suggestion chips (`site/lib/thesis/niche.ts:101`), and a buildings topic gets "Thermal storage for commercial HVAC" (`:115`). For Samuel's ruling.
- **Every page**: "storage" in the meta description, `site/app/layout.tsx:17`. Seen in link previews, not on screen.
- **`/start`, `/ask`, `/about`, `/cost-of-power` (Your load), Grid Clean**: none on screen. On `/cost-of-power` no tabs are drawn for a reviewer (`Tabs.tsx:18-19`), so the battery tab is gone; the picture `cost_of_power_1280_after.jpg` still shows tabs.

## Each page

Counts are strings plus controls. Each reader counted by its own rule, so compare a page with itself, not with another.

| Page | File | Second reader | Before | After | After ten seconds |
|---|---|---|---|---|---|
| `/start`, header, footer | [start.md](first-visit/start.md) | yes: 10 kept, 3 changed, 6 dropped | 74 | 63 | "Stanford energy data, large." What to do first is unclear: six equal boxes, 18 numbered steps |
| Grid, Network and shared parts | [grid-1.md](first-visit/grid-1.md) | no | 107 | 73 | 33 controls stand above the picture; a second chooser of 13 regions before the tabs |
| Grid, Mix (the view `/grid` opens on) | [grid-2.md](first-visit/grid-2.md) | yes: 17 kept, 6 changed, 4 dropped | 56 | 50 (reviewer: 52 to 46) | The US grid's latest hour from EIA. Nothing asks for one action; three grid choosers |
| Grid, Clean | [grid-3.md](first-visit/grid-3.md) | no | 55 | 49 | On the Lower 48 the first line a reviewer reads is about California |
| Grid, Gravity | [grid-4.md](first-visit/grid-4.md) | no | 41 | 22 | The first line describes the Network tab, not gravity; the hour is stated four times |
| Grid, Ask panel | [grid-5.md](first-visit/grid-5.md) | yes: 2 kept, 8 changed, 3 dropped | 14 | 11 | Three sentences of rules and a license line stand before the box |
| `/cost-of-power`, Your load | [cost-of-power.md](first-visit/cost-of-power.md) | no | 60 | 51 | The summary sentence lands one number. The only filled button is "Show", at the foot of a long form |
| `/cost-of-power`, All grids | [cost-of-power-all-grids.md](first-visit/cost-of-power-all-grids.md) | yes: 5 kept, 11 changed, 3 dropped | 50 | 46 | A 48-row table and no finding; the first rows read "CAISO TH_NP15_GEN-APND (hub)" |
| `/ask` | [ask.md](first-visit/ask.md) | yes: 5 kept, 4 changed, 7 dropped | 18 | 18 | A box and eight starters. The "Ask" button is pale and reads as switched off. The kept cuts shorten, none removes |
| `/research` | [research.md](first-visit/research.md) | no | 33 kinds, about 174 on screen | 27 kinds, about 127 | "No finding has been approved yet." under a lead that promises one a day (hostile-read R3) |
| `/thesis` | [thesis.md](first-visit/thesis.md) | yes: 10 kept, 5 changed, 2 dropped | 63 | 59 | The only filled button offers a 3 to 5 minute wait; the five finished reports sit last |
| `/about` | [about.md](first-visit/about.md) | no | 82 | 74 | The first control is a 10 px "i"; the only onward link ends a small-type sentence |
| `/data` | [data.md](first-visit/data.md) | no | 59 | 52 | Download is the eleventh column of the third section, about 207 rows down |

Sum of the thirteen counts: 712 before, 595 after.

## Tests and scripts to change in the same sitting

- `/start`, cutting the three filler "Read ..." steps (S5 to S7): `tests/test_session12202_start.py:29-36` requires three steps a door; loosen the type at `site/lib/start.ts:7` from `[string, string, string]` to `string[]`. The footer change (S11) is on the four live pages: rule 8's snapshot applies.
- Grid Ask panel: `tests/test_session502.py:142-143` pins `data-ask-licenses` and the words "the public tables of the site's live set" (the shortened line keeps both). `site/scripts/test-grid-ask.mjs:94` and `tests/test_session1157.py:63-66` pin the examples line.
- `/thesis`: `site/scripts/check-thesis.mjs:104` pins the "Run" button; `:108` and `site/scripts/test-thesis-niche.mjs:27-28` pin the form's label and placeholder.
- `/data`: `tests/test_session1007.py:46`, `tests/test_session1016.py:2`, `tests/test_session410.py:115`, `:124-127`.
- `/ask`, `/cost-of-power`, All grids and Mix: see each file's `## Challenge`. The seven unchallenged files had no full test search.

## For Samuel's ruling

- `site/lib/start.ts:5`, his own sentence ("harmonized reservoir", "GSE"), pinned by a test. Not cut.
- `/about`: `site/app/about/page.tsx:52-53` ("Two things. ... one context layer ...") and the heading at `:84` are his words of 23 November. The reader's plainer line: "Every source is reshaped into one standard. Every tool reads the same tables."
- The header's six menu names are the ruling of 12 October 2026; flattening Analysis and About (S16, S17) waits for his yes.
- The Grid tool's "Decisions on this page" fold under every tab (`site/app/grid/page.tsx:78-85`): his block. If cut, `tests/test_session299.py:103-105`, `tests/test_session237.py:172` and `tests/test_session1743.py:50-52` pin it.
- `/thesis`: the form's label and placeholder are his words (`site/lib/thesis/niche.ts:23`); the placeholder is cut off at both widths.
- Grid: fold the 13 EIA regions into one closed control, rename the Gravity tab, reduce the shape buttons "Map / Network / Gravity" that repeat the view switch.
- Held grids named with figures in the seven-grid carbon tables on Clean (`site/components/grid/Emissions.tsx:29-37`, `:148-157`, `:187-194`): the carbon tables are public, so this may be meant.
- The Network view's list of 70 authorities (`site/app/network/Network.tsx:738`) still names the four held grids; the hiding rule misses it because the list has no `name`.

## Not read

- Each page file ends with what its reader skipped. The largest: the eight other mix sub-views in `site/components/mix/views.tsx`, the ERCOT nodes view and the open A and B panel of All grids, the lower sections of `/cost-of-power` (listed from a label search), an opened thesis report, `site/app/grid/RegionTool.tsx`.
- The screenshots in this folder show the retired E-in-a-square mark and, on `/cost-of-power`, tabs a reviewer no longer sees: they predate the source read here.
