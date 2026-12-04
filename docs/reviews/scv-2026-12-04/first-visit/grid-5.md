# First visit: /grid, view 5 (Ask, the panel beside every tab)

- Views in order: the switch shows FOUR tabs, not five: Network, Mix, Clean, Gravity (`site/lib/gridtool.ts:32-34`). The fifth view, Ask, stopped being a tab in session 299: `view=ask` now opens the Mix tab with the Ask panel (`site/lib/gridtool.ts:36`, `:74`). This file covers that panel, which sits to the right of every tab at 1280 px and under it on a phone. If "view 5" was meant to be Gravity, it is not covered here.
- Files read: `site/app/grid/page.tsx`, `site/app/grid/RegionTool.tsx` (the Ask lines), `site/lib/gridtool.ts`, `site/lib/gridask.ts`, `site/components/grid/AskView.tsx`, `site/components/grid/AskExamples.tsx`, `site/app/ask/AskForm.tsx`, `site/components/ask/AskPanel.tsx` (grep), `site/components/tool/ToolPage.tsx` (SourceLine), `site/data/grid_ask_examples.json` (questions only), `brand-read.md` and `hostile-read.md` (grep for the Grid tool).
- Also read: `site/lib/reviewer.ts` (grep) and the screenshot `brand-read/grid-mix-1280.png`, which shows this panel on the Lower 48 as listed below (N is 49 there). Not read, for lack of time: `docs/voice.md` and the network screenshot.
- Gating: nothing in the panel's own files tests for a reviewer or the internal view (grep for internal, reviewer, isInternal in `page.tsx`, `RegionTool.tsx`, `AskView.tsx`, `AskExamples.tsx`: no match), so a reviewer sees the whole panel. A reviewer reaches four grids only: ERCOT, CAISO, SPP and the Lower 48 (the screenshot's chooser; PJM, MISO, NYISO and ISO-NE are held, `site/lib/reviewer.ts:48`, `:52`). `/ask` is open to a reviewer (`site/lib/reviewer.ts:36`), so item 8 is a working link.
- Under every tab, in the main column, also sits the fold "Decisions on this page (the owner's rulings of 18 October 2026, session 299)" (`site/app/grid/page.tsx:78-85`). It is not part of the panel; see G5-13.

## What a reviewer sees, in order

The page opens on the Lower 48 (`site/lib/gridtool.ts:41`), so that case is listed first.

1. "Ask" (heading). `site/app/grid/page.tsx:148`
2. "On screen: the Lower 48, the Mix tab. The answer comes only from the warehouse's tables, each number with its table." `site/app/grid/page.tsx:149`
3. "Tables read, with their licenses: the public tables of the site's live set, through the panel's tools; the N tables held for a license are refused by name or, for a table held by grid, read without the held grids' rows." `site/app/grid/page.tsx:151-153`
4. "Ask the warehouse a question about US energy prices, demand, generation, projects or news. Every number in an answer comes from a query of a table, and the answer names the table. Public tables only; at most 10 questions per hour." `site/components/grid/AskView.tsx:30-33`
5. [control] Text box. Hidden label "Question" (`site/app/ask/AskForm.tsx:66-68`); placeholder "For example: what was the median ERCOT HB_WEST real-time price last week?" (`site/app/ask/AskForm.tsx:74`)
6. [control] Button "Ask", greyed until something is typed. `site/app/ask/AskForm.tsx:77-79`
7. "Source: ERW tables the live set, through four read-only tools." `site/components/tool/ToolPage.tsx:171`, called at `site/components/grid/AskView.tsx:45`
8. [control] Link "Ask about the whole warehouse", to `/ask`. `site/components/grid/AskView.tsx:45`
9. "Stored answers" (heading). `site/components/grid/AskExamples.tsx:20`
10. "[N] stored answers for the Lower 48 so far, asked of the warehouse and graded right. Each is the text a recorded evaluation of this box stored, with the table and filter behind each figure and the day it was asked; nothing here is sent or asked again, so the figures are as of that day." `site/lib/gridask.ts:73-75` and `site/components/grid/AskExamples.tsx:22`
11. [control] Fold: "What was the average monthly carbon intensity of US Lower 48 generation over 2024?" `site/components/grid/AskExamples.tsx:26`, text at `site/data/grid_ask_examples.json:1240`
12. [control] Fold: "How many electric vehicles were registered in Texas in 2025?" `site/data/grid_ask_examples.json:1285`
13. [control] Fold: "What was the average monthly carbon intensity of US Lower 48 generation over 2025?" `site/data/grid_ask_examples.json:1301`
14. Inside each fold, once opened: the stored answer; a line per figure, "[figures]: [table], [tool] with [filter], read [day]."; and "From [run]: [file], question [id]." `site/components/grid/AskExamples.tsx:33-49`

Other grids, same places, different words:

- ERCOT, in place of 4: "Ask ERCOT a question. The answer comes from the ERW's tables for Texas and appears below the box, with a chart or a table where the question calls for one." `site/components/grid/AskView.tsx:24`. Placeholder: "For example: how does ERCOT set prices? What was the Hub Average price yesterday?" `site/components/ask/AskPanel.tsx:243`
- CAISO, SPP and the rest, in place of 4: "Ask [grid] a question. This chat speaks for [grid name] only: it reads the tables and rows that carry [grid], and the text written about it. Every number in an answer comes from a query of a table. Public tables only; at most 10 questions per hour." `site/components/grid/AskView.tsx:39-40`. Placeholder: "For example: what was [grid]'s highest demand this week?" `site/components/grid/AskView.tsx:42`
- A region (`region=`) draws the Lower 48 panel again: `site/app/grid/RegionTool.tsx:93-101`, with line 3 repeated at `:97`.

After a question is sent (not counted below): "Querying the warehouse", "Each answer takes several queries; this can take up to a minute.", the answer, "Ask next", "New conversation", and a foot line with the seconds, the query count, the model and "model cost USD". `site/app/ask/AskForm.tsx:78-114`

## After ten seconds

- They understand there is a question box about the grid on screen. They do not learn what it is good for: four paragraphs of rules (2, 3, 4, 10) stand around one box, and the word "license" comes before any example.
- "Stored answers" reads as a filing label. That they are example questions with real answers is not said.
- What the page wants first: unclear. The button is greyed, the sample question sits in faint placeholder type and names a node code (HB_WEST), and the three questions a reader could click only open a fold; none fills the box.

## Cuts

| id | file:line | current string | fault | replacement |
|---|---|---|---|---|
| G5-1 | `site/app/grid/page.tsx:151-153` (and `site/app/grid/RegionTool.tsx:97`) | "Tables read, with their licenses: the public tables of the site's live set, through the panel's tools; the N tables held for a license are refused by name ..." | jargon | cut |
| G5-2 | `site/app/grid/page.tsx:149` | "On screen: the Lower 48, the Mix tab. The answer comes only from the warehouse's tables, each number with its table." | repeat (of line 4) | "About the Lower 48, the Mix tab." (keep the grid and tab, drop the second sentence) |
| G5-3 | `site/components/grid/AskView.tsx:31-32` | "Ask the warehouse a question about US energy prices, demand, generation, projects or news. Every number in an answer comes from a query of a table, and the answer names the table. Public tables only; at most 10 questions per hour." | too long | "Ask about US power prices, demand, generation or projects. Every number in the answer names its table." |
| G5-4 | `site/components/grid/AskView.tsx:39-40` | "This chat speaks for [grid name] only: it reads the tables and rows that carry [grid], and the text written about it. Every number in an answer comes from a query of a table. Public tables only; at most 10 questions per hour." | too long | "Ask about [grid]. Every number in the answer names its table." |
| G5-5 | `site/app/ask/AskForm.tsx:74` | "For example: what was the median ERCOT HB_WEST real-time price last week?" | jargon (and the 340 px panel shows only "For example: what was the median") | pass a placeholder from `site/components/grid/AskView.tsx:34`: "Which grid used the most power yesterday?" (the wording already at `site/components/grid/AskView.tsx:58`) |
| G5-6 | `site/components/grid/AskView.tsx:45` | "Source: ERW tables the live set, through four read-only tools." | jargon | cut (the sentence also does not parse: "tables the live set") |
| G5-7 | `site/components/grid/AskView.tsx:45` | "Ask about the whole warehouse" | leads nowhere (on the Lower 48 this box already is the whole warehouse) | cut on the Lower 48 and a region; keep on a single grid |
| G5-8 | `site/components/grid/AskExamples.tsx:20` | "Stored answers" | jargon | "Example questions" |
| G5-9 | `site/components/grid/AskExamples.tsx:22` with `site/lib/gridask.ts:73-75` | "... asked of the warehouse and graded right. Each is the text a recorded evaluation of this box stored, with the table and filter behind each figure and the day it was asked; nothing here is sent or asked again, so the figures are as of that day." | too long | "Answers given earlier, each dated. Open one to read it." |
| G5-10 | `site/components/grid/AskExamples.tsx:47-49` | "From [run]: [file], question [id]." | jargon | cut |
| G5-11 | `site/data/grid_ask_examples.json:1301` | "What was the average monthly carbon intensity of US Lower 48 generation over 2025?" | repeat (of the 2024 question at `:1240`) | cut one of the two |
| G5-12 | `site/components/grid/AskExamples.tsx:26` | the question in a fold | not a control (drawn as an underlined link; it opens a stored text, and a reader expects it to ask) | leave as a fold, and say so in G5-9's line; or make it fill the box |
| G5-13 | `site/app/grid/page.tsx:78-85` | "Decisions on this page (the owner's rulings of 18 October 2026, session 299)" and its five bullets ("ruling 4b", "(1a)", "(2c)", "(6a)", "(3c)", "check key") | jargon (session notes, for the builders) | cut for a reviewer, or show to the internal view only |

## Batteries, storage, games

- Lower 48 (the opening grid) and ERCOT: none found in the panel's questions.
- CAISO: "What was a 4-hour battery's capture rate at CAISO's SP15 hub in March 2025?" `site/data/grid_ask_examples.json:389` (hostile-read G3, not repeated in Cuts).
- NYISO: "What was a 4-hour battery's capture rate at NYISO's N.Y.C. zone in January 2025?" `site/data/grid_ask_examples.json:787`; "How many active energy storage projects are in NYISO's interconnection queue ..." `site/data/grid_ask_examples.json:830`. NYISO is held from a reviewer (`site/lib/reviewer.ts:52`), so a reviewer does not see these; the internal view does.
- SPP: the stored wind-queue answer ends "Hybrid projects such as Wind/Solar and Wind/Storage are not included." `site/data/grid_ask_examples.json:1196`. One word, inside the fifth fold; SPP shows five folds (`max_examples` 5, `site/data/grid_ask_examples.json:4`), so a reviewer who opens it sees it.
- Games: none found.

## Count

- Before: 14 on the Lower 48 (items 1 to 14: 8 strings, 6 controls). The Decisions fold of G5-13 is outside the panel and not counted.
- After: 10 (6 strings: "Ask", the short on-screen line, the lead sentence, "Example questions", its one line, and a fold's answer with its figure lines; 4 controls: the box, the button and two folds). Cut whole: items 3, 7, 8 and 13, and the run line inside 14.

## Already found elsewhere, not repeated

- brand-read B3 (the folds' summaries drawn in cardinal at rest) and hostile-read G3 (the CAISO battery example); hostile-read G1, G2, G4 to G9 belong to the tabs and the header, not the panel.

## Challenge

Second reader, 4 December 2026. Each row's file and line was opened; each replacement was read against `docs/voice.md` (plain, no em dash, no exclamation mark, USD before a figure, datacenter one word: no replacement here carries a figure or the word). Pins were looked for in `tests/*.py` and `site/scripts/test-grid*.mjs`.

- G5-1: change. Line and quote are right, but a whole cut leaves the panel with no word on licenses once G5-3 and G5-4 drop "Public tables only". Shorten instead, at `site/app/grid/page.tsx:151-153` and `site/app/grid/RegionTool.tsx:96-98`: "Reads the public tables of the site's live set only; tables and rows held for a license are not read." Keep the `data-ask-licenses` attribute. Pinned: `tests/test_session502.py:142-143` asserts that attribute and the words "the public tables of the site&apos;s live set" in `page.tsx`; the wording above keeps both, a whole cut fails the test.
- G5-2: change. Line and quote are right and the second sentence is a repeat. Keep "On screen:" (plain, and it is what the line says): "On screen: the Lower 48, the Mix tab." "About" is no clearer. The region's line at `site/app/grid/RegionTool.tsx:95` carries the same sentence: cut it there too and keep its last clause ("the panel is asked as for the Lower 48 and does not read this region's page file"). No test pins the words.
- G5-3: change. Lines 31-32 and the quote are right. The replacement narrows "energy" to "power" (the warehouse holds gas and oil too), drops "news", which the box answers, and makes a number name a table. Wording: "Ask about US energy prices, demand, generation, projects or news. The answer names the table behind each number." The hourly limit may go only if the refusal at the eleventh question says it (not checked here). No test pins the words (`tests/test_session137.py:120` reads `site/app/ask/ercot/page.tsx`, not this file).
- G5-4: change. Lines 39-40 are right; the quote leaves out the first sentence, "Ask [grid] a question.", which is replaced too. The replacement loses "only", and a reviewer who asks the SPP box about ERCOT needs it. Wording: "Ask about [grid] only. The answer names the table behind each number." No test pins the words.
- G5-5: keep. `site/app/ask/AskForm.tsx:74` is the default and the quote is right; passing a placeholder from `site/components/grid/AskView.tsx:34` leaves `/ask` as it is. An example question is not a rhetorical one, so the voice page allows it. No test pins the old words.
- G5-6: change. The fault is real (the sentence does not parse), but the link of G5-7 is the `note` of this same `SourceLine` (`site/components/grid/AskView.tsx:45`), so cutting the line whole cuts the link on a single grid as well. Cut the `SourceLine`; on a single grid draw the link alone in a short line of its own. G5-1's shortened line then says the source. No test pins the words.
- G5-7: keep. On the Lower 48 and a region the box is the general chat (`data-ask-scope="general"`, `site/components/grid/AskView.tsx:20`), so the link leads to the same chat. It depends on G5-6 as changed above. No test pins the words.
- G5-8: change. "Example questions" promises that a click asks, which is the fault of G5-12. The folds hold answers: "Example answers". No test pins the heading.
- G5-9: change. Files and lines are right. "Answers given earlier" does not say by whom, and the replacement drops what stands behind each figure and that nothing is sent. Wording for the whole line (the count sentence of `site/lib/gridask.ts:73-75` and the sentence at `site/components/grid/AskExamples.tsx:22`): "Answers this box gave earlier, each with its tables and the day it was asked. Opening one sends nothing." Pinned: `site/scripts/test-grid-ask.mjs:94` asserts the exact output of `examplesLine(2, "SPP")`, and `tests/test_session1157.py:63-66` runs that script; change both in the same sitting.
- G5-10: drop. The line is inside a closed fold, so it costs nothing in the first ten seconds, and it is the trace from the stored answer to its recorded run (rule 5: every number traces to its source). Leave it.
- G5-11: change. The repeat is real, but `site/data/grid_ask_examples.json` is written by `site/scripts/build-grid-ask-examples.mjs`: a hand edit at `:1301` returns at the next build. Make the builder pass over a question that differs from a kept one only by its year, keep the later year (2025), and rebuild. Pinned: `site/scripts/test-grid-ask.mjs` checks the built file (run by `tests/test_session1157.py:63-66`); `tests/test_session1157.py:47-58` holds either way.
- G5-12: drop. It names no string to cut. G5-9's line as changed ("Opening one sends nothing") says what the fold does, and brand-read B3 already has the colour. Making a fold fill the box is new work, not a cut.
- G5-13: drop. The block is the owner's: it carries his rulings of 18 October 2026 and the chain prompt of 19 October asked for it (`site/app/grid/page.tsx:74`). Only he removes it; it belongs under "For Samuel's ruling", not in a cut list. It is a closed fold outside the panel. Pinned if he does rule: `tests/test_session299.py:103-105`, `tests/test_session237.py:172`, `tests/test_session1743.py:50-52`.

### After the challenge

- Kept: 2 (G5-5, G5-7). Changed: 8 (G5-1, G5-2, G5-3, G5-4, G5-6, G5-8, G5-9, G5-11). Dropped: 3 (G5-10, G5-12, G5-13).
- After the cuts, on the Lower 48: 11 on screen, against 14 before and the first reader's 10. 7 strings: "Ask", the on-screen line, the one license line (kept short, not cut), the lead sentence, "Example answers", its one line, and a fold's answer with its figure lines and its run line. 4 controls: the box, the button and two folds. Cut whole: item 7 (the source line), item 8 on the Lower 48 and a region, and item 13 through the builder.

### This page's three cuts that matter most

- site/components/grid/AskView.tsx:31-32: "Ask the warehouse a question about US energy prices, demand, generation, projects or news. Every number in an answer comes from a query of a table, and the answer names the table. Public tables only; at most 10 questions per hour." -> "Ask about US energy prices, demand, generation, projects or news. The answer names the table behind each number." (three sentences of rules stand before the box; one says what it is for)
- site/app/grid/page.tsx:151-153: "Tables read, with their licenses: the public tables of the site's live set, through the panel's tools; the N tables held for a license are refused by name or, for a table held by grid, read without the held grids' rows." -> "Reads the public tables of the site's live set only; tables and rows held for a license are not read." (license talk before any example; one line keeps the fact and the test)
- site/app/ask/AskForm.tsx:74: "For example: what was the median ERCOT HB_WEST real-time price last week?" -> "Which grid used the most power yesterday?" (a node code means nothing to an investor; pass it from AskView.tsx:34)
